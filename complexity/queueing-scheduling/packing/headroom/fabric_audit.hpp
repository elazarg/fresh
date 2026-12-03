// One full BF16 KV cache image per transfer. Time is in us and work in tokens.
#pragma once
#include <deque>
#include <iomanip>
#include <optional>
#include <utility>

namespace fabric {
using Int = std::int64_t;
using Wide = __int128_t;
constexpr Int bytes_per_token = 196608;

struct Point { Int time, work; };
inline bool slope_ge(Point a, Point b, Point c, Point d) {
    return Wide(b.work-a.work)*(d.time-c.time) >= Wide(d.work-c.work)*(b.time-a.time);
}

struct Density {
    Int tokens = 0, duration = 1, begin = 0;
    double gbps() const { return double(tokens)*bytes_per_token/(1000.0*duration); }
};

class Channel {
    std::vector<Point> hull;
    std::deque<Point> active;
    Int last = -1, total = 0, overlapping = 0;
public:
    Int count = 0, window_peak = 0;
    Density fifo;
    void add(Int r, int tokens, Int window) {
        if (r < last || tokens <= 0 || window <= 0) throw std::runtime_error("Invalid copy");
        // The earliest prefix at a repeated release dominates the others.
        if (r != last) {
            Point start{r,total};
            while (hull.size() >= 2 &&
                   slope_ge(hull[hull.size()-2],hull.back(),hull.back(),start)) hull.pop_back();
            hull.push_back(start);
        }
        last = r;
        ++count;
        total += tokens;
        Point end{r+window,total};
        // Slopes from the lower convex hull to end are unimodal.
        size_t lo = 0, hi = hull.size()-1;
        while (lo < hi) {
            size_t mid = lo+(hi-lo)/2;
            if (slope_ge(hull[mid+1],end,hull[mid],end)) lo = mid+1;
            else hi = mid;
        }
        auto start = hull[lo];
        Int n = end.work-start.work, d = end.time-start.time;
        if (Wide(n)*fifo.duration > Wide(fifo.tokens)*d) fifo = {n,d,start.time};
        // The distinct, constructive schedule gives each transfer a constant rate.
        while (!active.empty() && active.front().time <= r-window) {
            overlapping -= active.front().work;
            active.pop_front();
        }
        active.push_back({r,tokens});
        overlapping += tokens;
        window_peak = std::max(window_peak,overlapping);
    }
};

struct Copy {
    Int time;
    int worker, tokens;
    bool premium;
    bool operator>(const Copy& e) const { return time > e.time; }
};
class Audit {
    Int window;
    std::priority_queue<Copy,std::vector<Copy>,std::greater<Copy>> pending;
    Channel shared, pair;
    std::vector<Channel> ordinary;
    int largest_prefill = 0;
    void consume() {
        auto e = pending.top(); pending.pop();
        shared.add(e.time,e.tokens,window);
        if (e.premium) pair.add(e.time,e.tokens,window);
        else largest_prefill = std::max(largest_prefill,e.tokens);
        if (static_cast<size_t>(e.worker) >= ordinary.size()) ordinary.resize(e.worker+1);
        ordinary[e.worker].add(e.time,e.tokens,window);
    }
public:
    explicit Audit(Int latency) : window(latency) {
        if (window <= 0) throw std::runtime_error("Fabric auditing requires a positive handoff window");
    }
    void record(Int time, int worker, int tokens, bool premium) {
        pending.push({time,worker,tokens,premium});
    }
    void before(Int time) {
        while (!pending.empty() && pending.top().time < time) consume();
    }
    void report() {
        while (!pending.empty()) consume();
        auto uniform_rate = [&](Int tokens) { return Density{tokens,window,0}.gbps(); };
        Int ordinary_peak = 0;
        double ordinary_fifo = 0;
        for (const auto& c : ordinary) {
            ordinary_peak = std::max(ordinary_peak,c.window_peak);
            ordinary_fifo = std::max(ordinary_fifo,c.fifo.gbps());
        }
        auto w = shared.fifo;
        std::cout << std::fixed << std::setprecision(6)
                  << "handoff_us=" << window << " copies=" << shared.count
                  << " premium_copies=" << pair.count << " shared_fifo_GBps=" << w.gbps()
                  << " witness_start_us=" << w.begin << " witness_span_us=" << w.duration
                  << " witness_tokens=" << w.tokens
                  << " premium_fifo_GBps=" << pair.fifo.gbps()
                  << " ordinary_endpoint_fifo_GBps=" << ordinary_fifo
                  << " uniform_shared_GBps=" << uniform_rate(shared.window_peak)
                  << " uniform_premium_GBps=" << uniform_rate(pair.window_peak)
                  << " uniform_ordinary_endpoint_GBps=" << uniform_rate(ordinary_peak)
                  << " uniform_prefill_endpoint_GBps=" << uniform_rate(largest_prefill) << '\n';
    }
};
}  // namespace fabric
