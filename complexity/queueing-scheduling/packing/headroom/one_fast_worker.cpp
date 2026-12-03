// Replay aligned, decode-only batches using interval endpoints instead of per-token events.
// C++17. All times are UTC microseconds. The premium decode tick is configurable.
#include <algorithm>
#include <charconv>
#include <cstdint>
#include <ctime>
#include <fstream>
#include <iostream>
#include <queue>
#include <stdexcept>
#include <string>
#include <string_view>
#include <tuple>
#include <vector>
#include "fabric_audit.hpp"

using Time = std::int64_t;
constexpr Time slow = 46750, deadline = 30000000;
constexpr int slots = 32, kv_limit = 65536, decode_limit = 2048;

int integer(std::string_view s) {
    int value;
    auto p = std::from_chars(s.data(), s.data() + s.size(), value);
    if (p.ec != std::errc{} || p.ptr != s.data() + s.size()) throw std::runtime_error("Invalid integer");
    return value;
}

Time round_up(Time t, Time quantum) { return (t + quantum - 1) / quantum * quantum; }

class Utc {
    std::string previous_date;
    Time midnight = 0;
public:
    Time parse(std::string_view stamp) {
        if (stamp.size() < 25 || stamp.substr(stamp.size()-6) != "+00:00")
            throw std::runtime_error("Expected an Azure UTC timestamp");
        if (stamp.substr(0,10) != previous_date) {
            previous_date = std::string(stamp.substr(0,10));
            std::tm tm{};
            tm.tm_year = integer(stamp.substr(0,4)) - 1900;
            tm.tm_mon = integer(stamp.substr(5,2)) - 1;
            tm.tm_mday = integer(stamp.substr(8,2));
            midnight = static_cast<Time>(timegm(&tm)) * 1000000;
        }
        auto frac = stamp.substr(19, stamp.size()-25);
        int us = 0;
        if (!frac.empty()) {
            if (frac[0] != '.' || frac.size() > 7) throw std::runtime_error("Expected microseconds");
            for (size_t i = 1; i <= 6; ++i) {
                us *= 10;
                if (i < frac.size()) us += integer(frac.substr(i,1));
            }
        }
        return midnight + (integer(stamp.substr(11,2))*3600 + integer(stamp.substr(14,2))*60
                         + integer(stamp.substr(17,2))) * 1000000LL + us;
    }
};

struct Device {
    int active = 0, kv = 0;
    bool fits(int reservation) const { return active < slots && kv + reservation <= kv_limit; }
    void take(int reservation) { ++active; kv += reservation; }
    void release(int reservation) {
        --active; kv -= reservation;
        if (active < 0 || kv < 0) throw std::runtime_error("Unbalanced release");
    }
};

enum Kind { finish, leave_fast, enter_fast };
struct Event {
    Time time, arrival, id;
    Kind kind;
    int worker, ordinary_kv, fast_kv, remaining, boost, prefix;
    bool operator>(const Event& e) const {
        return std::tie(time,kind,id) > std::tie(e.time,e.kind,e.id);
    }
};

std::pair<int,int> coverage(Time slack, Time setup, Time fast, int cap) {
    int k = 0, h = 0;
    if (slack >= 0) {
        k = static_cast<int>(slack/slow);
        if (slack >= setup)
            k = std::max<int>(k, std::min((slack-setup)/fast, (slack-setup+(slow-fast)*cap)/slow));
        if (k*slow > slack)
            h = static_cast<int>((k*slow+setup-slack+slow-fast-1)/(slow-fast));
    }
    return {k,h};
}

class Fleet {
    int cap;
    int prefill_limit;
    Time handoff;
    Time fast;
    std::optional<fabric::Audit> fabric_audit;
    Device premium;
    std::vector<Device> ordinary;
    std::priority_queue<Time,std::vector<Time>,std::greater<Time>> prefills;
    std::priority_queue<Event,std::vector<Event>,std::greater<Event>> events;
    Time n = 0, completed = 0, misses = 0, denied = 0, touched = 0, fast_tokens = 0, all_tokens = 0;
    int prefill_peak = 0, fast_slots_peak = 0, fast_kv_peak = 0;
    Time previous_arrival = -1;

    void event(Event e) {
        if (e.kind == finish) {
            ordinary[e.worker].release(e.ordinary_kv);
            ++completed;
            if (e.time - e.arrival > deadline) ++misses;
            return;
        }
        if (e.kind == leave_fast) {
            premium.release(e.fast_kv);
            return;
        }
        // Admission sees only current free slots, reserved KV and the known
        // fast-block limit. Remaining hidden output is used only to generate EOS.
        if (!premium.fits(e.fast_kv)) {
            ++denied;
            e.time += slow * e.remaining;
        } else {
            int prefix_kv = e.ordinary_kv - decode_limit + e.prefix;
            if (fabric_audit) fabric_audit->record(e.time,e.worker,prefix_kv,true);
            premium.take(e.fast_kv);
            fast_slots_peak = std::max(fast_slots_peak, premium.active);
            fast_kv_peak = std::max(fast_kv_peak, premium.kv);
            int used = std::min(e.remaining, e.boost);
            ++touched;
            fast_tokens += used;
            e.time = round_up(e.time + handoff, fast) + fast * used;
            e.kind = leave_fast;
            if (used < e.remaining) {
                if (fabric_audit) fabric_audit->record(e.time,e.worker,prefix_kv+used,true);
                e.time += handoff;
            }
            events.push(e);  // The fast reservation includes the return transfer.
            if (used < e.remaining) e.time = round_up(e.time, slow) + slow * (e.remaining - used);
        }
        e.kind = finish;
        events.push(e);
    }

public:
    Fleet(int limit, int prompt_workers, Time copy_us, Time fast_tick, bool track_fabric)
        : cap(limit), prefill_limit(prompt_workers), handoff(copy_us), fast(fast_tick) {
        if (track_fabric) fabric_audit.emplace(handoff);
    }
    void arrive(Time r, int p, int d) {
        if (r < previous_arrival || p <= 0 || d < 0 || d > decode_limit || p + decode_limit > kv_limit)
            throw std::runtime_error("Request outside the declared model or arrivals out of order");
        previous_arrival = r;
        while (!events.empty() && events.top().time <= r) {
            Event e = events.top(); events.pop(); event(e);
        }
        if (fabric_audit) fabric_audit->before(r);
        while (!prefills.empty() && prefills.top() <= r) prefills.pop();
        Time prompt_start = r;
        if (prefill_limit && static_cast<int>(prefills.size()) == prefill_limit) {
            prompt_start = prefills.top(); prefills.pop();
        }
        Time prompt_end = prompt_start + 11280LL*((p+1023)/1024) + 35470LL*((p+127)/128);
        prefills.push(prompt_end + handoff);  // Keep the source until the copy completes.
        prefill_peak = std::max(prefill_peak, static_cast<int>(prefills.size()));

        int worker = 0, reservation = p + decode_limit;
        while (worker < static_cast<int>(ordinary.size()) && !ordinary[worker].fits(reservation)) ++worker;
        if (worker == static_cast<int>(ordinary.size())) ordinary.emplace_back();
        ordinary[worker].take(reservation);
        if (fabric_audit && d > 0) fabric_audit->record(prompt_end,worker,p,false);

        Time start = round_up(prompt_end + handoff, slow), slack = deadline - (start-r);
        // Entry is on an ordinary tick. Allow one full fast-grid rounding
        // interval if the two grids do not divide evenly.
        Time setup = slow % fast == 0 ? round_up(handoff, fast) : handoff + fast - 1;
        auto [k,h] = coverage(slack,setup,fast,cap);
        int ordinary_prefix = k-h;
        // Reserve enough cache for the entire fast block using only the known
        // prompt, attained prefix and service contract.
        int fast_reservation = p + std::min(k, decode_limit);
        Event e{prompt_end, r, n++, finish, worker, reservation, fast_reservation, 0, h, ordinary_prefix};
        all_tokens += d;
        if (d > 0) {
            if (h && d > ordinary_prefix) {
                e.time = start + ordinary_prefix*slow;
                e.kind = enter_fast;
                e.remaining = d - ordinary_prefix;
            } else {
                e.time = start + d*slow;
            }
        }
        events.push(e);
    }

    void report() {
        while (!events.empty()) { Event e = events.top(); events.pop(); event(e); }
        if (fabric_audit) fabric_audit->report();
        if (!n || n != completed || premium.active || premium.kv) throw std::runtime_error("Incomplete trace");
        for (const auto& device : ordinary)
            if (device.active || device.kv) throw std::runtime_error("Leaked ordinary reservation");
        std::cout << "requests=" << n << " misses=" << misses << " completed=" << completed
                  << " cap=" << cap << " prefill_workers=" << prefill_peak
                  << " ordinary_decode_workers=" << ordinary.size() << " fast_workers=1"
                  << " fast_peak_slots=" << fast_slots_peak << " fast_peak_reserved_kv=" << fast_kv_peak
                  << " fast_denied=" << denied << " fast_requests=" << touched
                  << " fast_steps=" << fast_tokens << " all_decode_steps=" << all_tokens << '\n';
    }
};

#include "linked_fleet.hpp"
#include "link_lower.hpp"
#include "local_fleet.hpp"

template <class T>
void read_trace(T& fleet, const char* path, std::string_view start_date) {
    Utc utc;
    std::ifstream stream(path);
    std::string row;
    std::getline(stream,row);
    if (row != "TIMESTAMP,ContextTokens,GeneratedTokens\r" && row != "TIMESTAMP,ContextTokens,GeneratedTokens")
        throw std::runtime_error("Unrecognized CSV header");
    while (std::getline(stream,row)) {
        if (!row.empty() && row.back() == '\r') row.pop_back();
        std::string_view s(row);
        if (start_date != "-" && s.substr(0,10) < start_date) continue;
        auto a = s.find(','), b = s.find(',',a+1);
        if (a == s.npos || b == s.npos) throw std::runtime_error("Missing CSV field");
        auto arrival = utc.parse(s.substr(0,a));
        fleet.arrive(arrival, integer(s.substr(a+1,b-a-1)), integer(s.substr(b+1))-1);
    }
    fleet.report();
}

int main(int argc, char** argv) {
    if ((argc == 7 || argc == 8) && (std::string_view(argv[2]) == "--local" || std::string_view(argv[2]) == "--local-verify")) {
        LocalFleet fleet(integer(argv[4]),integer(argv[5]),integer(argv[6]),argc == 8 ? integer(argv[7]) : 10000,
                         std::string_view(argv[2]) == "--local-verify");
        read_trace(fleet,argv[1],argv[3]);
        return 0;
    }
    if (argc == 4 && (std::string_view(argv[2]) == "--cut-bound" || std::string_view(argv[2]) == "--bytes-bound")) {
        CutBound bound(std::string_view(argv[2]) == "--bytes-bound");
        read_trace(bound,argv[1],argv[3]);
        return 0;
    }
    if (argc >= 9 && std::string_view(argv[7]) == "--link") {
        int output_bound = decode_limit;
        std::string_view last(argv[argc-1]), flag("--decode-bound=");
        if (last.substr(0,flag.size()) == flag) {
            output_bound = integer(last.substr(flag.size()));
            --argc;
        }
        if (argc < 9 || argc > 14) throw std::runtime_error("Invalid link arguments");
        // In link mode the fifth numeric argument is fixed per-copy setup (us).
        LinkedFleet fleet(integer(argv[2]),integer(argv[4]),integer(argv[5]),integer(argv[6]),integer(argv[8]),argc >= 10 ? integer(argv[9]) : 0,
                          argc >= 11 ? integer(argv[10]) : 1, argc >= 12 ? argv[11] : "reserve",
                          argc >= 13 ? integer(argv[12]) : 0, argc == 14 ? integer(argv[13]) : 0, output_bound);
        read_trace(fleet,argv[1],argv[3]);
        return 0;
    }
    if (argc < 3 || argc > 8 || (argc == 8 && std::string_view(argv[7]) != "--fabric")) {
        std::cerr << "Usage: one_fast_worker CSV --local|--local-verify first-date gpu-count mixed-token-cap output-bound [timing-bps]\n       one_fast_worker CSV --cut-bound|--bytes-bound first-date\n       one_fast_worker CSV CAP [first-UTC-date|-] [prefill-limit|0] [handoff-us] [fast-tick-us] [--fabric]\n       one_fast_worker CSV CAP first-date prefill-limit copy-setup-us fast-tick-us --link payload-MBps [ordinary-limit|0] [source-buffers] [reserve|fifo-ready|short-ready] [age-seconds|0] [long-prompt-cutoff|0] [--decode-bound=N]\n";
        return 2;
    }
    int cap = integer(argv[2]);
    int prefills = argc >= 5 ? integer(argv[4]) : 0;
    int handoff = argc >= 6 ? integer(argv[5]) : 0;
    int fast_tick = argc >= 7 ? integer(argv[6]) : 23375;
    if (cap < 0 || cap > decode_limit || prefills < 0 || handoff < 0 || fast_tick <= 0 || fast_tick >= slow)
        throw std::runtime_error("Invalid limits");
    Fleet fleet(cap, prefills, handoff, fast_tick, argc == 8);
    read_trace(fleet,argv[1],argc >= 4 ? argv[3] : "-");
}
