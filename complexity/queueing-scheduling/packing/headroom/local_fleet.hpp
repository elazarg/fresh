// In-place prefill and decode, shared FIFO admission. Each batch and its
// completion are represented once. Hidden length is consulted only for EOS.
#pragma once
#include "local_ledger.hpp"
#include <deque>

class LocalFleet {
    struct Job {
        Time id, arrival;
        int prompt, prompt_left, decode_left;
    };
    struct Worker {
        std::vector<Job> jobs;
        int reserved = 0;
    };
    using Event = std::pair<Time, int>;
    std::priority_queue<Event, std::vector<Event>, std::greater<Event>> events;
    std::vector<Worker> workers;
    std::vector<int> idle;
    std::deque<Job> waiting;
    int mixed_cap, output_bound, timing_bps;
    std::optional<LocalLedger> ledger;
    Time next_id = 0, last = -1, completed = 0, late = 0, worst = 0, floor_late = 0, floor_worst = 0;
    int peak_kv = 0, peak_slots = 0;
    std::array<Time, 3> group_n{}, group_late{}, group_floor{};
    Time tick(int n) const {
        return ((11280LL + 35470LL * ((n + 127) / 128)) * timing_bps + 9999) / 10000;
    }
    void dispatch(Time t, int id) {
        Worker &w = workers[id];
        int token_count = 0, operations = 0;
        bool has_decoders = false;
        std::array<LocalOperation, slots> ops;
        for (auto &j : w.jobs) {
            if (j.prompt_left == 0) {
                --j.decode_left; // issue one decode; EOS processed at batch end
                if (ledger)
                    ops[operations] = {j.id, 0};
                ++operations;
                ++token_count;
                has_decoders = true;
            }
        }
        int target = has_decoders ? mixed_cap : 1024;
        for (auto &j : w.jobs) {
            if (j.prompt_left > 0 && token_count < target && operations < slots) {
                int chunk = std::min(target - token_count, j.prompt_left);
                if (ledger)
                    ops[operations] = {j.id, chunk};
                j.prompt_left -= chunk;
                token_count += chunk;
                ++operations;
            }
        }
        while (!waiting.empty() && token_count < target && operations < slots && w.jobs.size() < slots &&
               waiting.front().prompt + output_bound + w.reserved <= kv_limit) {
            Job j = waiting.front();
            waiting.pop_front();
            int chunk = std::min(target - token_count, j.prompt_left);
            if (ledger)
                ops[operations] = {j.id, chunk};
            j.prompt_left -= chunk;
            token_count += chunk;
            ++operations;
            w.reserved += j.prompt + output_bound;
            w.jobs.push_back(j);
        }
        if (token_count == 0) {
            idle.push_back(id);
            return;
        }
        if (token_count > 1024 || operations > slots)
            throw std::logic_error("Batch overflow");
        peak_kv = std::max(peak_kv, w.reserved);
        peak_slots = std::max<int>(peak_slots, w.jobs.size());
        Time end = t + tick(token_count);
        if (ledger)
            ledger->batch(id, t, end, ops, operations);
        events.emplace(end, id);
    }
    void complete(Time t, int id) {
        auto &w = workers[id];
        auto out = w.jobs.begin();
        for (const auto &j : w.jobs) {
            if (j.prompt_left || j.decode_left) {
                *out++ = j;
                continue;
            }
            int group = (j.prompt >= 1024) + (j.prompt >= 4096);
            ++completed;
            ++group_n[group];
            if (t - j.arrival > deadline) {
                ++late;
                ++group_late[group];
            }
            worst = std::max(worst, t - j.arrival);
            w.reserved -= j.prompt + output_bound;
        }
        w.jobs.erase(out, w.jobs.end());
        dispatch(t, id);
    }
    void advance(Time limit) {
        // At an arrival epoch idle workers take from FIFO first. Active batch
        // completions tied with the epoch follow, in ascending worker ID.
        while (!waiting.empty() && !idle.empty()) {
            int id = idle.back();
            idle.pop_back();
            dispatch(last, id);
        }
        while (!events.empty() && events.top().first < limit) {
            auto [t, id] = events.top();
            events.pop();
            complete(t, id);
        }
    }

  public:
    LocalFleet(int n, int cap, int bound, int scale, bool verify)
        : mixed_cap(cap), output_bound(bound), timing_bps(scale) {
        if (scale <= 0 || scale > 100000 || n <= 0 || cap < slots || cap > 1024 || bound < 0 ||
            bound >= kv_limit)
            throw std::runtime_error("Invalid local configuration");
        if (verify)
            ledger.emplace(n, bound, scale);
        workers.resize(n);
        for (int i = n - 1; i >= 0; --i)
            idle.push_back(i);
    }
    void arrive(Time r, int p, int d) {
        if (r < last || p <= 0 || p > kv_limit - output_bound || d < 0 || d > output_bound)
            throw std::runtime_error("Invalid request for local service");
        if (r > last) {
            advance(r);
            last = r;
        }
        if (ledger)
            ledger->arrive(next_id, r, p, d);
        waiting.push_back({next_id++, r, p, p, d});
        // At non-nominal timings use a lower bound rounded only after the
        // unscaled summed charge; individual batch durations round upward.
        Time nominal = 11280LL * ((p + 1023) / 1024) + 35470LL * ((p + 127) / 128) + d * slow;
        Time floor = (nominal * timing_bps + 9999) / 10000;
        floor_worst = std::max(floor_worst, floor);
        if (floor > deadline) {
            ++floor_late;
            ++group_floor[(p >= 1024) + (p >= 4096)];
        }
    }
    void report() {
        advance(INT64_MAX);
        if (!completed || !waiting.empty() || workers.size() != idle.size())
            throw std::runtime_error("Incomplete trace");
        if (ledger)
            ledger->check(completed, late, worst, group_late);
        std::cout << "gpus=" << workers.size() << " timing_bps=" << timing_bps
                  << " mixed_cap=" << mixed_cap << " requests=" << completed << " misses=" << late
                  << " ordinary_floor=" << floor_late << " worst_us=" << worst
                  << " floor_worst_us=" << floor_worst << " peak_reserved_kv=" << peak_kv
                  << " peak_slots=" << peak_slots;
        for (int i = 0; i < 3; i++)
            std::cout << " group" << i << "=" << group_late[i] << "/" << group_n[i] << " floor" << i
                      << "=" << group_floor[i];
        std::cout << '\n';
    }
};
