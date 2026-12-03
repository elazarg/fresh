// Event-driven replay with one FIFO bottleneck shared by every KV transfer.
// Included after the fixed-window replay's timing, device, and cap definitions.
#pragma once
#include <memory>
#include <map>
#include <set>

class LinkedFleet {
    enum Phase { finish_job, release_premium, continue_prompt, finish_prompt, end_boost, enter_premium };
    struct Job {
        Time arrival, id;
        int prompt, decode, worker, prefix = 0, boost = 0, fast_kv = 0, source = -1;
        Time priority = 0;
    };
    using Ptr = std::shared_ptr<Job>;
    struct Event {
        Time time;
        Phase phase;
        Ptr job;
        bool operator>(const Event& other) const {
            return std::tie(time,phase,job->id) > std::tie(other.time,other.phase,other.job->id);
        }
    };
    std::priority_queue<Event,std::vector<Event>,std::greater<Event>> events;
    std::queue<Ptr> waiting, inlet;
    struct ShortFirst {
        bool operator()(const Ptr& a, const Ptr& b) const {
            return std::tie(a->priority,a->id) < std::tie(b->priority,b->id);
        }
    };
    std::set<Ptr,ShortFirst> by_prompt;
    std::map<Time,Ptr> by_arrival;
    Time age_limit;
    int prompt_cutoff;
    std::vector<Device> ordinary;
    Device premium;
    struct Source { bool busy = false; int contexts = 0, tokens = 0; };
    std::vector<Source> sources;
    int cap, buffers, rate, ordinary_limit, output_limit;
    std::string discipline;
    Time setup, fast, link_free = 0, previous_arrival = -1;
    Time n = 0, misses = 0, done = 0, copies = 0, fast_steps = 0, denied = 0;
    Time group_n[3]{}, group_miss[3]{}, max_latency = 0;
    Time worst_copy = 0, fast_jobs = 0, all_steps = 0;
    int prompt_peak = 0, source_kv_peak = 0, pair_kv_peak = 0, pair_slots_peak = 0;

    Time service(int tokens) const {
        // 1 decimal MB/s is 1 byte per microsecond. Round each copy upward.
        return setup + (tokens*fabric::bytes_per_token + rate-1)/rate;
    }
    Time copy(Time t, int tokens) {
        ++copies;
        link_free = std::max(link_free,t) + service(tokens);
        worst_copy = std::max(worst_copy,link_free-t);
        return link_free;
    }
    void start_prompt(Time t, const Ptr& job) {
        int p = job->prompt;
        Time end = t + 11280LL*((p+1023)/1024) + 35470LL*((p+127)/128);
        events.push({end,finish_prompt,job});
    }
    int source_for(int tokens) const {
        for (int w = 0; w < static_cast<int>(sources.size()); ++w) {
            const auto& s = sources[w];
            if (!s.busy && s.contexts < buffers && s.tokens+tokens <= kv_limit) return w;
        }
        return -1;
    }
    void assign_source(Time t, const Ptr& j, int w) {
        auto& s = sources[w];
        s.busy = true;
        ++s.contexts;
        s.tokens += j->prompt;
        j->source = w;
        prompt_peak = std::max(prompt_peak,w+1);
        source_kv_peak = std::max(source_kv_peak,s.tokens);
        start_prompt(t,j);
    }
    void issue_prompts(Time t) {
        if (discipline != "reserve") {
            dispatch_waiting(t);
            return;
        }
        while (!waiting.empty()) {
            auto j = waiting.front();
            int w = source_for(j->prompt);
            if (w < 0) return;
            waiting.pop();
            assign_source(t,j,w);
        }
    }
    void release_source(const Ptr& j) {
        auto& s = sources[j->source];
        --s.contexts;
        s.tokens -= j->prompt;
        if (s.contexts < 0 || s.tokens < 0) throw std::runtime_error("Invalid source release");
    }
    void process(Event e) {
        auto j = e.job;
        Time t = e.time;
        switch (e.phase) {
        case finish_job: {
            ordinary[j->worker].release(j->prompt+output_limit);
            ++done;
            misses += t-j->arrival > deadline;
            int group = j->prompt < 1024 ? 0 : (j->prompt < 4096 ? 1 : 2);
            ++group_n[group];
            group_miss[group] += t-j->arrival > deadline;
            max_latency = std::max(max_latency,t-j->arrival);
            dispatch_waiting(t);
            break;
        }
        case release_premium:
            premium.release(j->fast_kv);
            break;
        case continue_prompt:
            release_source(j);
            issue_prompts(t);
            break;
        case finish_prompt: {
            sources[j->source].busy = false;
            if (!j->decode) {
                events.push({t,finish_job,j});
                release_source(j);
                issue_prompts(t);
                break;
            }
            Time end = copy(t,j->prompt);
            events.push({end,continue_prompt,j});
            issue_prompts(t);
            Time start = round_up(end,slow);
            Time slack = deadline - (start-j->arrival);
            // Select the prefix using only the FCFS completion time of the
            // accepted prompt transfer and an unloaded upper estimate for entry.
            int possible_prefix = static_cast<int>(std::max<Time>(0,slack)/slow);
            Time entry = service(j->prompt+possible_prefix) + fast-1;
            auto [k,h] = coverage(slack,entry,fast,cap);
            j->prefix = k-h;
            j->boost = h;
            j->fast_kv = j->prompt+std::min(k,output_limit);
            if (h && j->decode > j->prefix) events.push({start+j->prefix*slow,enter_premium,j});
            else events.push({start+j->decode*slow,finish_job,j});
            break;
        }
        case enter_premium: {
            if (!premium.fits(j->fast_kv)) {
                ++denied;
                events.push({t+(j->decode-j->prefix)*slow,finish_job,j});
                break;
            }
            premium.take(j->fast_kv);
            ++fast_jobs;
            pair_kv_peak = std::max(pair_kv_peak,premium.kv);
            pair_slots_peak = std::max(pair_slots_peak,premium.active);
            Time end = copy(t,j->prompt+j->prefix);
            int used = std::min(j->boost,j->decode-j->prefix);
            fast_steps += used;
            events.push({round_up(end,fast)+used*fast,end_boost,j});
            break;
        }
        case end_boost: {
            int left = j->decode-j->prefix-j->boost;
            if (left <= 0) {
                // Release synchronously before any same-time admission.
                premium.release(j->fast_kv);
                events.push({t,finish_job,j});
            } else {
                Time end = copy(t,j->prompt+j->prefix+j->boost);
                events.push({end,release_premium,j});
                events.push({round_up(end,slow)+left*slow,finish_job,j});
            }
            break;
        }
        }
    }
    void dispatch_waiting(Time t) {
        while (!inlet.empty() || !by_prompt.empty()) {
            auto job = by_prompt.empty() ? inlet.front() : *by_prompt.begin();
            if (!by_arrival.empty() && t-by_arrival.begin()->second->arrival >= age_limit)
                job = by_arrival.begin()->second;
            int source = discipline == "reserve" ? -1 : source_for(job->prompt);
            if (source < 0 && discipline != "reserve") break;
            int reservation = job->prompt+output_limit;
            int worker = 0;
            while (worker < static_cast<int>(ordinary.size()) && !ordinary[worker].fits(reservation)) ++worker;
            if (worker == static_cast<int>(ordinary.size())) {
                if (ordinary_limit && worker == ordinary_limit) break;
                ordinary.emplace_back();
            }
            if (by_prompt.empty()) inlet.pop();
            else {
                by_prompt.erase(job);
                if (age_limit) by_arrival.erase(job->id);
            }
            job->worker = worker;
            ordinary[worker].take(reservation);
            if (source >= 0) assign_source(t,job,source);
            else {
                waiting.push(job);
                issue_prompts(t);
            }
        }
    }
    void drain(Time t) {
        while (!events.empty() && events.top().time <= t) {
            Event e = events.top();
            events.pop();
            process(e);
        }
    }
public:
    LinkedFleet(int limit, int prompts, Time fixed_us, Time fast_tick, int mbps, int decoders, int context_buffers, std::string policy, int age_seconds, int long_prompt, int bound)
        : age_limit(Time(age_seconds)*1000000), prompt_cutoff(long_prompt), cap(limit), buffers(context_buffers), rate(mbps), ordinary_limit(decoders), output_limit(bound), discipline(std::move(policy)), setup(fixed_us), fast(fast_tick) {
        if (bound < 1 || bound >= kv_limit || buffers < 1 || ordinary_limit < 0 || cap < 0 || cap > output_limit || prompts <= 0 || rate <= 0 || setup < 0 ||
            fast <= 0 || fast >= slow) throw std::runtime_error("Invalid link configuration");
        if (prompt_cutoff < 0 || (prompt_cutoff && discipline != "short-ready"))
            throw std::runtime_error("Prompt cutoff requires short-ready admission");
        if (age_seconds < 0 || (age_seconds && discipline != "short-ready"))
            throw std::runtime_error("Age limit requires short-ready admission");
        if (discipline != "reserve" && discipline != "fifo-ready" && discipline != "short-ready")
            throw std::runtime_error("Unknown admission policy");
        sources.resize(prompts);
    }
    void arrive(Time r, int p, int d) {
        if (r < previous_arrival || p <= 0 || d < 0 || d > output_limit || p+output_limit > kv_limit)
            throw std::runtime_error("Invalid request");
        drain(r);
        previous_arrival = r;
        auto j = std::make_shared<Job>(Job{r,n++,p,d,-1});
        if (discipline == "short-ready") {
            j->priority = prompt_cutoff ? int(p >= prompt_cutoff) : p;
            by_prompt.insert(j);
            if (age_limit) by_arrival.emplace(j->id,j);
        }
        else inlet.push(j);
        all_steps += d;
        dispatch_waiting(r);
    }
    void report() {
        drain(INT64_MAX);
        if (!n || n != done || premium.active || premium.kv || !waiting.empty() || !inlet.empty() || !by_prompt.empty())
            throw std::runtime_error("Incomplete linked fleet");
        for (const auto& s : sources)
            if (s.busy || s.contexts || s.tokens) throw std::runtime_error("Leaked prompt reservation");
        for (const auto& w : ordinary)
            if (w.active || w.kv) throw std::runtime_error("Leaked ordinary reservation");
        std::cout << "output_bound=" << output_limit << " max_latency_us=" << max_latency;
        for (int g = 0; g < 3; ++g)
            std::cout << " group" << g << "_n=" << group_n[g] << " group" << g << "_misses=" << group_miss[g];
        std::cout << " link_MBps=" << rate << " copy_setup_us=" << setup << " copies=" << copies
                  << " source_buffers=" << buffers << " peak_source_kv=" << source_kv_peak
                  << " max_transfer_us=" << worst_copy << " requests=" << n << " misses=" << misses
                  << " completed=" << done << " cap=" << cap << " prefill_workers=" << prompt_peak
                  << " ordinary_decode_workers=" << ordinary.size() << " fast_workers=" << (cap > 0)
                  << " fast_peak_slots=" << pair_slots_peak << " fast_peak_reserved_kv=" << pair_kv_peak
                  << " fast_denied=" << denied << " fast_requests=" << fast_jobs << " fast_steps=" << fast_steps
                  << " all_decode_steps=" << all_steps << '\n';
    }
};
