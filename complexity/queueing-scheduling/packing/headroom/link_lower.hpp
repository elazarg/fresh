// Scheduler-independent miss lower bound for a mandatory full-cache transfer.
// Each level is a partition by arrival time. Miss counts add across its bins.
#pragma once
#include <array>
#include <limits>

class CutBound {
    static constexpr int levels = 7, rate_count = 451;
    struct Bin {
        Time index = -1, earliest = INT64_MAX, latest = 0, work = 0;
        std::vector<int> counts = std::vector<int>(kv_limit+1);
        int largest = 0;
        std::array<Time,rate_count> lost{};
        void close() {
            if (!work) return;
            // Iterate rates in descending order, consuming the largest payloads.
            int p = largest;
            Time discarded = 0, removed = 0;
            for (int rate = rate_count-1; rate >= 0; --rate) {
                Time mbps = 5000 + 100*rate;
                Time excess = work - mbps*(latest-earliest)/fabric::bytes_per_token;
                if (excess <= 0) continue;
                while (p > 0 && discarded + Time(p)*counts[p] < excess) {
                    discarded += Time(p)*counts[p];
                    removed += counts[p--];
                }
                if (!p) throw std::runtime_error("Invalid cut-bound accounting");
                lost[rate] += removed + (excess-discarded+p-1)/p;
            }
            std::fill(counts.begin(),counts.begin()+largest+1,0);
            earliest = INT64_MAX; latest = 0; work = 0; largest = 0;
        }
        void add(Time bin, Time start, Time end, int p) {
            if (index != bin) { close(); index = bin; }
            earliest = std::min(earliest,start); latest = std::max(latest,end);
            largest = std::max(largest,p);
            work += p;
            ++counts[p];
        }
    };
    std::array<Bin,levels> bins;
    bool byte_only;
    Time n = 0, intrinsic = 0;
public:
    explicit CutBound(bool bytes) : byte_only(bytes) {}
    void arrive(Time r, int p, int d) {
        if (p <= 0 || p > kv_limit || d < 0)
            throw std::runtime_error("Invalid request");
        ++n;
        Time earliest = r + 11280LL*((p+1023)/1024) + 35470LL*((p+127)/128);
        Time latest = r + deadline - 25270LL*d;
        if (byte_only) {
            earliest = r;
            latest = r+deadline;
        }
        if (earliest > latest) { ++intrinsic; return; }
        if (!d) return;
        for (int i = 0; i < levels; ++i) {
            Time width = 30000000LL << (2*i);
            bins[i].add(r/width,earliest,latest,p);
        }
    }
    void report() {
        if (!n) throw std::runtime_error("No arrivals in selected dates");
        for (auto& bin : bins) bin.close();
        for (int i = 0; i < rate_count; ++i) {
            Time loss = 0; int best = 0;
            for (int j = 0; j < levels; ++j)
                if (bins[j].lost[i] > loss) { loss = bins[j].lost[i]; best = j; }
            std::cout << "link_MBps=" << 5000+100*i << " requests=" << n << " intrinsic=" << intrinsic
                      << " extra_cut_misses=" << loss << " forced_misses=" << intrinsic+loss
                      << " bin_seconds=" << (30LL << (2*best)) << '\n';
        }
    }
};
