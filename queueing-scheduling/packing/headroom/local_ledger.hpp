// Streaming witness checker. Only (request ID, prompt-token count) operations
// and their start/end times cross from the scheduling code into this ledger.
#pragma once
#include <array>
#include <unordered_map>

struct LocalOperation {
    Time id;
    int prompt_tokens;
}; // zero is a single decode

class LocalLedger {
    struct Record {
        Time release;
        int prompt, pending_prompt, pending_decode, owner;
    };
    struct Worker {
        Time free_at = -1;
        int reserved = 0, live = 0;
    };
    std::unordered_map<Time, Record> jobs;
    std::vector<Worker> workers;
    int bound, scale;
    Time arrivals = 0, finished = 0, misses = 0, longest = 0, batches = 0;
    std::array<Time, 3> group_misses{};

  public:
    LocalLedger(int n, int output_bound, int timing_bps)
        : workers(n), bound(output_bound), scale(timing_bps) {}
    void arrive(Time id, Time t, int p, int d) {
        if (id != arrivals++ || !jobs.emplace(id, Record{t, p, p, d, -1}).second)
            throw std::logic_error("Ledger: duplicate arrival");
    }
    void batch(int worker, Time start, Time end, const std::array<LocalOperation, slots> &ops,
               int count) {
        auto &w = workers.at(worker);
        if (count < 1 || count > 32 || start < w.free_at)
            throw std::logic_error("Ledger: overlapping or invalid batch");
        int tokens = 0;
        for (int i = 0; i < count; ++i) {
            auto op = ops[i];
            for (int k = 0; k < i; ++k)
                if (ops[k].id == op.id)
                    throw std::logic_error("Ledger: duplicate operation");
            auto &j = jobs.at(op.id);
            if (start < j.release)
                throw std::logic_error("Ledger: unreleased request");
            if (j.owner < 0) {
                j.owner = worker;
                ++w.live;
                w.reserved += j.prompt + bound;
            }
            if (j.owner != worker)
                throw std::logic_error("Ledger: migration");
            if (op.prompt_tokens) {
                if (op.prompt_tokens < 0 || op.prompt_tokens > j.pending_prompt)
                    throw std::logic_error("Ledger: invalid prompt chunk");
                j.pending_prompt -= op.prompt_tokens;
                tokens += op.prompt_tokens;
            } else {
                if (j.pending_prompt || j.pending_decode <= 0)
                    throw std::logic_error("Ledger: illegal decode");
                --j.pending_decode;
                ++tokens;
            }
        }
        Time fitted = 11280LL + 35470LL * ((tokens + 127) / 128);
        if (tokens > 1024 || w.reserved > 65536 || w.live > 32 ||
            end - start != (fitted * scale + 9999) / 10000)
            throw std::logic_error("Ledger: invalid capacity or time");
        for (int i = 0; i < count; ++i) {
            auto it = jobs.find(ops[i].id);
            const auto &j = it->second;
            if (j.pending_decode || j.pending_prompt)
                continue;
            Time response = end - j.release;
            if (response > 30000000) {
                ++misses;
                ++group_misses[(j.prompt >= 1024) + (j.prompt >= 4096)];
            }
            longest = std::max(longest, response);
            w.reserved -= j.prompt + bound;
            --w.live;
            ++finished;
            jobs.erase(it);
        }
        w.free_at = end;
        ++batches;
    }
    void check(Time n, Time late, Time worst, const std::array<Time, 3> &expected_groups) const {
        if (!jobs.empty() || finished != arrivals || finished != n || misses != late ||
            longest != worst || group_misses != expected_groups)
            throw std::logic_error("Ledger: completion counters disagree");
        for (const auto &w : workers)
            if (w.live || w.reserved)
                throw std::logic_error("Ledger: unreturned reservation");
        std::cout << "verified_batches=" << batches << " ";
    }
};
