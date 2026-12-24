// Is every execution of n operations that some metric space allows also possible in the plane?
// See MINIMAL.md, "The lower bound". Built and run by minimal_check.py.
//
//   minimal_search n [part parts] [--line | --ring] [--unpruned]
//   minimal_search n [part parts] --line-reads
//
// --line-reads uses reductions for a shortest obstruction with read values alone.
// Python checks the misses on the line with all landing orders and classifies the obstructions.
//
// The layouts of thread-register pairs are dealt out to the given number of parts. --line asks about
// the line instead of the plane. --ring also tries placements around a circle.
// --unpruned keeps every execution whose threads with a single
// operation only write. A line starting with FAIL is an execution that no placement was found for.
//
// Every "possible" rests on an explicit placement, every "impossible in all metric spaces" on a
// nonnegative integer combination that is checked exactly. So no output FAIL means a proof, up to
// rounding: placements are only accepted when every loop is negative by a wide margin.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <functional>
#include <map>
#include <numeric>
#include <string>
#include <string_view>
#include <unordered_map>
#include <vector>
#ifdef __AVX2__
#include <immintrin.h>
#endif
using namespace std;

using Mask = uint32_t;
constexpr int MaxOps = 16, MaxChannels = 16, Lanes = 32;
constexpr Mask bit(int i) { return 1u << i; }
#define FOR_BITS(i, m) for (Mask rest_##i = (m); rest_##i; rest_##i &= rest_##i - 1) \
    if (int i = __builtin_ctz(rest_##i); true)

// ---------------------------------------------------------------- 32 saturating 16-bit numbers

struct Vec { alignas(32) int16_t v[Lanes]; };
#ifdef __AVX2__
#define LANEWISE(name, op) \
    inline Vec name(const Vec& a, const Vec& b) { \
        Vec r; \
        for (int k = 0; k < Lanes; k += 16) \
            _mm256_store_si256((__m256i*)(r.v + k), op(_mm256_load_si256((const __m256i*)(a.v + k)), \
                                                       _mm256_load_si256((const __m256i*)(b.v + k)))); \
        return r; \
    }
LANEWISE(add, _mm256_adds_epi16)
LANEWISE(sub, _mm256_subs_epi16)
LANEWISE(larger, _mm256_max_epi16)
inline Mask nonnegative(const Vec& a) {
    __m256i m = _mm256_set1_epi16(-1);
    __m256i p = _mm256_cmpgt_epi16(_mm256_load_si256((const __m256i*)a.v), m);
    __m256i q = _mm256_cmpgt_epi16(_mm256_load_si256((const __m256i*)(a.v + 16)), m);
    return _mm256_movemask_epi8(_mm256_permute4x64_epi64(_mm256_packs_epi16(p, q), 0xD8));
}
#else
inline int16_t clip(int x) { return max(-32768, min(32767, x)); }
inline Vec add(const Vec& a, const Vec& b) { Vec r; for (int k = 0; k < Lanes; k++) r.v[k] = clip(a.v[k] + b.v[k]); return r; }
inline Vec sub(const Vec& a, const Vec& b) { Vec r; for (int k = 0; k < Lanes; k++) r.v[k] = clip(a.v[k] - b.v[k]); return r; }
inline Vec larger(const Vec& a, const Vec& b) { Vec r; for (int k = 0; k < Lanes; k++) r.v[k] = max(a.v[k], b.v[k]); return r; }
inline Mask nonnegative(const Vec& a) { Mask m = 0; for (int k = 0; k < Lanes; k++) m |= Mask(a.v[k] >= 0) << k; return m; }
#endif
inline Vec constant(int x) { Vec r; fill(r.v, r.v + Lanes, int16_t(x)); return r; }

struct Random {
    uint64_t s = 0x9E3779B97F4A7C15ull;
    uint64_t next() { s ^= s << 13; s ^= s >> 7; s ^= s << 17; return s; }
    double uniform() { return (next() >> 11) * 0x1p-53; }
    int below(int k) { return next() % k; }
    double normal() { return sqrt(-2 * log(uniform() + 1e-300)) * cos(6.283185307179586 * uniform()); }
};

// ---------------------------------------------------------------- systems of loop inequalities

using Row = array<int8_t, MaxChannels>;
// The execution is possible at the distances d iff row.d < 0 for every row.
struct System {
    int threads, registers, channels;
    int from[MaxChannels], to[MaxChannels]; // thread and register of a channel
    vector<Row> rows;
};

// Search for a placement by linear programs in a shrinking box, from random starts at many scales.
struct Placer {
    static constexpr int MaxCoord = 2 * MaxOps, MaxRows = 400;
    Random random;
    int dim = 2;
    double best[MaxCoord];
    double table[MaxRows][2 * MaxCoord + 4];

    // Largest row value; the sum of the distances goes to `total`.
    double value(const System& s, const double* p, double* d, double& total) const {
        total = 0;
        for (int j = 0; j < s.channels; j++) {
            double q = 0;
            for (int k = 0; k < dim; k++) {
                double z = p[s.from[j] * dim + k] - p[(s.threads + s.to[j]) * dim + k];
                q += z * z;
            }
            total += d[j] = sqrt(q);
        }
        double top = -1e300;
        for (auto& r : s.rows) {
            double v = 0;
            for (int j = 0; j < s.channels; j++) v += r[j] * d[j];
            top = max(top, v);
        }
        return top;
    }
    // Minimise the largest linearised row over a box of half-widths h. Variables: positive and
    // negative parts of the moves (scaled), and the gain.
    void linear_step(const System& s, const double* p, const double* d, const double* h, double top, double* move) {
        const int coords = (s.threads + s.registers) * dim, width = 2 * coords + 1;
        int m = 0, basic[MaxRows], nonbasic[2 * MaxCoord + 4];
        for (auto& r : s.rows) {
            double g[MaxCoord] = {}, v = 0;
            for (int j = 0; j < s.channels; j++) if (r[j]) {
                v += r[j] * d[j];
                if (d[j] > 1e-14) for (int k = 0; k < dim; k++) {
                    int a = s.from[j] * dim + k, b = (s.threads + s.to[j]) * dim + k;
                    double q = r[j] * (p[a] - p[b]) / d[j];
                    g[a] += q; g[b] -= q;
                }
            }
            for (int k = 0; k < coords; k++) { table[m][k] = g[k] * h[k]; table[m][coords + k] = -g[k] * h[k]; }
            table[m][2 * coords] = 1;
            table[m][width] = top - v + 1e-13 * m;
            m++;
        }
        for (int k = 0; k < coords; k++) {
            fill(table[m], table[m] + width + 1, 0.);
            table[m][k] = table[m][coords + k] = table[m][width] = 1;
            m++;
        }
        fill(table[m], table[m] + width + 1, 0.);
        table[m][2 * coords] = -1;
        for (int i = 0; i < m; i++) basic[i] = width + i;
        iota(nonbasic, nonbasic + width, 0);
        for (int round = 0; round < 200; round++) {
            int c = -1, r = -1;
            double least = -1e-12, ratio = 1e300;
            for (int j = 0; j < width; j++) if (table[m][j] < least) { least = table[m][j]; c = j; }
            if (c < 0) break;
            for (int i = 0; i < m; i++) if (table[i][c] > 1e-11 && table[i][width] / table[i][c] < ratio) {
                ratio = table[i][width] / table[i][c]; r = i;
            }
            if (r < 0) break;
            const double pivot = 1 / table[r][c];
            for (int j = 0; j <= width; j++) table[r][j] *= pivot;
            table[r][c] = pivot;
            for (int i = 0; i <= m; i++) if (double f = table[i][c]; i != r && f != 0) {
                for (int j = 0; j <= width; j++) table[i][j] -= f * table[r][j];
                table[i][c] = -f * pivot;
            }
            swap(basic[r], nonbasic[c]);
        }
        double y[2 * MaxCoord + 1] = {};
        for (int i = 0; i < m; i++) if (basic[i] < 2 * coords) y[basic[i]] = table[i][width];
        for (int k = 0; k < coords; k++) move[k] = (y[k] - y[coords + k]) * h[k];
    }
    double descend(const System& s, double* p, int rounds, double enough) {
        const int points = s.threads + s.registers, coords = points * dim;
        double d[MaxChannels], total, top = value(s, p, d, total), radius = .3 * total / s.channels;
        int stalled = 0;
        for (int round = 0; round < rounds && radius > 1e-9 * total; round++) {
            double h[MaxCoord], move[MaxCoord], q[MaxCoord], e[MaxChannels], sum;
            for (int a = 0; a < points; a++) { // usually stay within the distance to the nearest partner
                double near = 1e300;
                for (int j = 0; j < s.channels; j++)
                    if (s.from[j] == a || s.threads + s.to[j] == a) near = min(near, max(d[j], 1e-9 * total));
                for (int k = 0; k < dim; k++) h[a * dim + k] = min(radius, round % 3 == 2 ? radius : near);
            }
            linear_step(s, p, d, h, top, move);
            for (int k = 0; k < coords; k++) q[k] = p[k] + move[k];
            double t = value(s, q, e, sum);
            if (t / sum < top / total - 1e-15) {
                stalled = t / sum > top / total - 1e-7 * max(1e-6, fabs(top / total)) ? stalled + 1 : 0;
                memcpy(p, q, coords * sizeof(double));
                memcpy(d, e, sizeof d);
                top = t; total = sum; radius *= 1.6;
            } else radius *= .35;
            if (-top / total > enough || stalled > 6) break;
        }
        return top / total;
    }
    // Best margin found: minus the largest row over the sum of the distances.
    double margin(const System& s, int starts, double enough, int rounds) {
        const int points = s.threads + s.registers;
        assert(int(s.rows.size()) + points * dim < MaxRows);
        double least = 1e9, x[MaxCoord];
        for (int start = 0; start < starts && -least <= enough; start++) {
            for (int k = 0; k < points * dim; k++) x[k] = random.normal();
            if (start % 4 == 1) { // flat
                double q = pow(10, -3 * random.uniform());
                for (int a = 0; a < points; a++) for (int k = 1; k < dim; k++) x[a * dim + k] *= q;
            }
            if (start % 4 >= 2) { // clustered
                int order[MaxOps];
                iota(order, order + points, 0);
                for (int i = points - 1; i > 0; i--) swap(order[i], order[random.below(i + 1)]);
                for (int i = 0, g = 1 + random.below(points - 1); i < g; i++) {
                    int a = order[i], b = order[i + 1 + random.below(points - 1 - i)];
                    double q = pow(10, -4 * random.uniform());
                    for (int k = 0; k < dim; k++) x[a * dim + k] = x[b * dim + k] + q * random.normal();
                }
            }
            double t = descend(s, x, rounds, enough);
            if (t < least) { least = t; memcpy(best, x, sizeof x); }
        }
        return -least;
    }
};

// Impossible in every metric space? Looks for y >= 0 with sum y_i row_i + sum z_p (d_e - path_p) >= 0
// in every coordinate and some y_i > 0. The candidate comes from a floating point simplex. It is
// rounded to integers and then checked exactly. On success `core` holds the rows used.
struct MetricCheck {
    map<string, vector<Row>> path_cache;
    vector<Row> core;
    long uncertified = 0;
    const vector<Row>& paths(const System& s) {
        string key;
        for (int j = 0; j < s.channels; j++) key += char(s.from[j] * 16 + s.to[j]);
        auto [it, fresh] = path_cache.try_emplace(key);
        if (!fresh) return it->second;
        for (int j = 0; j < s.channels; j++) {
            Row r{};
            r[j] = 1;
            function<void(int, Mask)> go = [&](int v, Mask seen) {
                if (v == s.threads + s.to[j]) { it->second.push_back(r); return; }
                for (int k = 0; k < s.channels; k++) if (k != j) {
                    int a = s.from[k], b = s.threads + s.to[k], next = v == a ? b : v == b ? a : -1;
                    if (next < 0 || (seen & bit(next))) continue;
                    r[k] = -1; go(next, seen | bit(next)); r[k] = 0;
                }
            };
            go(s.from[j], bit(s.from[j]));
        }
        return it->second;
    }
    bool impossible(const System& s) {
        const auto& metric = paths(s);
        const int strict = s.rows.size(), m = strict + metric.size() + 1, w = s.channels, width = w + 1;
        vector<double> t((m + 1) * (width + 1), 0.);
        auto at = [&](int i, int j) -> double& { return t[i * (width + 1) + j]; };
        vector<int> basic(m), nonbasic(width);
        for (int i = 0; i + 1 < m; i++) {
            const Row& r = i < strict ? s.rows[i] : metric[i - strict];
            for (int j = 0; j < w; j++) at(i, j) = r[j];
            at(i, w) = i < strict;
            at(i, width) = 1e-9 * (1 + (i * 37) % 101); // against cycling
        }
        for (int j = 0; j < w; j++) at(m - 1, j) = 1;
        at(m - 1, width) = 1;
        at(m, w) = -1;
        iota(basic.begin(), basic.end(), width);
        iota(nonbasic.begin(), nonbasic.end(), 0);
        for (int round = 0; round < 400; round++) {
            int c = -1, r = -1;
            double least = -1e-9, ratio = 1e300;
            for (int j = 0; j < width; j++) if (at(m, j) < least) { least = at(m, j); c = j; }
            if (c < 0) break;
            for (int i = 0; i < m; i++) if (at(i, c) > 1e-9 && at(i, width) / at(i, c) < ratio) {
                ratio = at(i, width) / at(i, c); r = i;
            }
            if (r < 0) return false;
            const double pivot = 1 / at(r, c);
            for (int j = 0; j <= width; j++) at(r, j) *= pivot;
            at(r, c) = pivot;
            for (int i = 0; i <= m; i++) if (double f = at(i, c); i != r && f != 0) {
                at(i, c) = 0;
                for (int j = 0; j <= width; j++) if (j != c) at(i, j) -= f * at(r, j);
                at(i, c) = -f * pivot;
            }
            swap(basic[r], nonbasic[c]);
        }
        if (at(m, width) > 1e-5) return false; // positive margin
        vector<pair<int, double>> dual;
        for (int j = 0; j < width; j++)
            if (int i = nonbasic[j] - width; i >= 0 && i < m - 1 && at(m, j) > 1e-9) dual.push_back({i, at(m, j)});
        for (int scale = 1; scale <= 240; scale++) {
            long sum[MaxChannels] = {}, used = 0;
            bool ok = true;
            for (auto [i, y] : dual) {
                long g = lrint(y * scale);
                if (fabs(y * scale - g) > 1e-4 * scale) { ok = false; break; }
                if (i < strict) used += g;
                const Row& r = i < strict ? s.rows[i] : metric[i - strict];
                for (int j = 0; j < w; j++) sum[j] += g * r[j];
            }
            for (int j = 0; j < w; j++) ok &= sum[j] >= 0;
            if (!ok || used <= 0) continue;
            core.clear();
            for (auto [i, y] : dual) if (i < strict && lrint(y * scale) > 0) core.push_back(s.rows[i]);
            return true;
        }
        uncertified++;
        return false;
    }
};

// ---------------------------------------------------------------- what can happen at one register

// The operations of a register are numbered 0..m-1: first those of the threads with two or more
// operations ("long"), in thread order, then the writes of one-operation threads ("helpers").
struct History {
    uint16_t after[8];            // operations reachable by register edges
    uint16_t writes;
    int8_t order[8];              // the landing order
    vector<uint8_t> visit;        // register steps j -> i, coded by code()
    vector<array<uint8_t, 2>> twice; // pairs of steps of a loop that comes twice
};
// A loop comes to the register at operation i and leaves it at operation j on the way to i. With
// kinds: 1 for a write.
inline int code(int i, int j, int kind_i, int kind_j) { return i * 32 + j * 4 + kind_i * 2 + kind_j; }

struct Register {
    int size, longs;
    int id;
    vector<History> histories;
};

struct Search {
    int n = 0, part = 0, parts = 1, dim = 2;
    bool ring = false;
    bool read_values = false;
    bool prune = true;
    // the layout: operations 0..ops-1 belong to long threads
    int threads = 0, helpers = 0, registers = 0, ops = 0, channels = 0;
    int length[MaxOps], first[MaxOps], thread[MaxOps], place[MaxOps], helper_count[MaxOps], index[MaxOps], channel[MaxOps];
    int from[MaxChannels], to[MaxChannels];
    Mask later[MaxOps], heads = 0, tails = 0; // later: thread order
    Register* reg[8];
    int members[8][8]; // operations of each register
    long long layouts = 0, canonical_layouts = 0, cases = 0, slow = 0, learned = 0, placed = 0, failures = 0;

    // ------------------------------------------------------------ histories
    map<string, Register*> register_cache;
    // Bits: first of its thread, last of its thread, next operation of the thread is here too.
    enum { Head = 1, Tail = 2, Next = 4 };

    Register* histories(int c) {
        string key;
        int m = 0;
        for (int i = 0; i < ops; i++) if (place[i] == c) {
            members[c][m] = i;
            index[i] = m++;
            bool tail = tails & bit(i);
            key += char(thread[i] * 8 + (heads & bit(i) ? Head : 0) + (tail ? Tail : 0) + (!tail && place[i + 1] == c ? Next : 0));
        }
        const int longs = m;
        int id = ops + accumulate(helper_count, helper_count + c, 0);
        for (int k = 0; k < helper_count[c]; k++) members[c][m++] = id++;
        key += '#';
        key += char(helper_count[c]);
        if (auto it = register_cache.find(key); it != register_cache.end()) return it->second;
        auto* r = new Register{m, longs, int(register_cache.size()), {}};
        vector<int> who(m), flags(m, 0);
        for (int i = 0; i < m; i++) who[i] = i < longs ? thread[members[c][i]] : 100 + i;
        for (int i = 0; i < longs; i++) flags[i] = key[i] & 7;
        array<int8_t, 8> order{};
        merge(*r, who, flags, bit(m) - 1, order, 0, 0);
        return register_cache[key] = r;
    }
    // Merge the threads in all ways. Reads of one version are unordered: keep them sorted. Helpers
    // are interchangeable. Pruned: a helper comes neither first nor next to another helper, and
    // no write follows it directly.
    void merge(Register& r, const vector<int>& who, const vector<int>& flags, Mask todo, array<int8_t, 8>& order, int k, Mask writes) {
        if (!todo) { finish(r, who, flags, order, writes); return; }
        assert(k < int(order.size()));
        const int previous = k ? order[k - 1] : -1;
        const bool after_read = k && !(writes & bit(previous)), after_helper = previous >= r.longs;
        int last = -1;
        FOR_BITS(i, todo) {
            if (who[i] == last || (i >= r.longs && last >= 100)) continue;
            last = who[i];
            const bool helper = i >= r.longs;
            if (!helper && !(after_read && previous > i)) { order[k] = i; merge(r, who, flags, todo & ~bit(i), order, k + 1, writes); }
            if ((prune || read_values) && (after_helper || (helper && !k))) continue;
            order[k] = i;
            merge(r, who, flags, todo & ~bit(i), order, k + 1, writes | bit(i));
        }
    }
    void finish(Register& r, const vector<int>& who, const vector<int>& flags, const array<int8_t, 8>& order, Mask writes) {
        const int m = r.size, longs = r.longs;
        auto writes_ = [&](int i) { return bool(writes & bit(i)); };
        if (read_values && (!writes || writes == bit(m) - 1)) return;                      // unused register
        if (prune && order[m - 1] >= longs) return;                                        // unread helper
        if (prune && !ring && m == 2 && !writes_(order[0]) && writes_(order[1])) return;   // put the register far away
        History h{};
        h.writes = writes;
        copy(order.begin(), order.end(), h.order);
        // Direct register edges, and where each version starts and ends.
        Mask reads = 0, entered = 0;
        int position[8], version[8], write = -1, count = 0;
        for (int k = 0; k < m; k++) {
            const int i = order[k];
            position[i] = k;
            if (writes_(i)) {
                if (write >= 0) h.after[write] |= bit(i);
                FOR_BITS(q, reads) h.after[q] |= bit(i);
                if (write >= 0 || reads) entered |= bit(i);
                write = i; reads = 0; count++;
            } else {
                if (write >= 0 && who[write] != who[i]) { h.after[write] |= bit(i); entered |= bit(i); }
                reads |= bit(i);
            }
            version[i] = count;
        }
        if (prune) {
            for (int k = 0; k < m; k++) if (order[k] >= longs) {
                // A helper matters in two ways. A thread that writes just before it and reads it waits
                // for a round trip. A read just before it precedes another thread's read of it.
                Mask before = 0, behind = 0;
                int j = k - 1;
                for (; j >= 0 && !writes_(order[j]); j--) before |= bit(who[order[j]]);
                const int owner = j >= 0 && order[j] < longs ? who[order[j]] : -1;
                for (j = k + 1; j < m && !writes_(order[j]); j++) behind |= bit(who[order[j]]);
                const bool round_trip = owner >= 0 && (behind & bit(owner));
                const bool passes = before && behind && !(before == behind && !(before & (before - 1)));
                if (!round_trip && !passes) return;
            }
        }
        if (prune || read_values) {
            for (int i = 0; i < longs; i++) if (flags[i] & Next) { // the thread's next operation j is here too
                const int j = i + 1;
                if (writes_(i) && writes_(j) && position[j] == position[i] + 1) return;
                if (!writes_(j) && version[i] == version[j]) return;
            }
        }
        for (int k = m - 1; k >= 0; k--) for (int j = k + 1; j < m; j++)
            if (h.after[order[k]] & bit(order[j])) h.after[order[k]] |= h.after[order[j]];
        if (prune || read_values) for (int i = 0; i < longs; i++) {
            if ((flags[i] & Head) && !(entered & bit(i))) return;
            if (prune && (flags[i] & Tail) && !h.after[i]) return;
        }
        // An unread thread-final write can be issued after everything else. Keep
        // thread-final reads: even one on no loop may be needed to show a landing order.
        if (read_values) for (int i = 0; i < m; i++)
            if ((i >= longs || (flags[i] & Tail)) && writes_(i) &&
                (position[i] + 1 == m || writes_(order[position[i] + 1]))) return;
        auto step = [&](int j, int i) { return i != j && (h.after[j] & bit(i)); };
        for (int j = 0; j < longs; j++) for (int i = 0; i < longs; i++) if (step(j, i))
            h.visit.push_back(code(i, j, writes_(i), writes_(j)));
        // Steps l -> i and j -> k. If j -> i and l -> k as well, the loop splits into two.
        for (int l = 0; l < longs; l++) for (int i = 0; i < longs; i++) if (step(l, i))
            for (int j = 0; j < longs; j++) for (int k = 0; k < longs; k++)
                if (step(j, k) && i != j && k != l && j != l && i != k && !(step(j, i) && step(l, k)) && i * 8 + j < k * 8 + l)
                    h.twice.push_back({uint8_t(code(i, j, writes_(i), writes_(j))), uint8_t(code(k, l, writes_(k), writes_(l)))});
        r.histories.push_back(h);
    }

    // ------------------------------------------------------------ all loops of a complete case
    Mask edges[MaxOps], write_mask = 0;
    vector<Row> rows;
    vector<array<uint64_t, 4>> row_visits; // steps of each row at the register varied last
    array<uint64_t, 4> bad_visits{};
    int varied = 0;
    bool dead = false;
    int out[MaxOps], in[MaxOps];
    System system;
    string system_key;

    void load(int c, const History& h) {
        for (int i = 0; i < reg[c]->size; i++) {
            const int a = members[c][i];
            edges[a] = 0;
            FOR_BITS(j, h.after[i]) edges[a] |= bit(members[c][j]);
            write_mask = (write_mask & ~bit(a)) | (Mask(h.writes >> i & 1) << a);
        }
    }
    void unload(int c) { for (int i = 0; i < reg[c]->size; i++) edges[members[c][i]] = 0; }
    int sign(int i) const { return write_mask & bit(i) ? 1 : -1; }
    // The loop leaves threads at out[0..depth] and comes back to them at in[0..depth-1].
    void walk(int start, int depth, Mask seen, Row row) {
        const int b = out[depth];
        FOR_BITS(d, edges[b] & ~seen & (bit(ops) - 1)) {
            if (tails & bit(d)) continue;
            bool splits = false;
            for (int q = 0; q < depth && !splits; q++)
                splits = place[out[q]] == place[b] && (edges[out[q]] & bit(d)) && (edges[b] & bit(in[q]));
            if (splits) continue;
            Row r = row;
            r[channel[d]] -= sign(d);
            in[depth] = d;
            auto thread_splits = [&](int e) {
                for (int q = 0; q < depth; q++)
                    if (thread[in[q]] == thread[d] && (later[in[q]] & bit(e)) && (later[d] & bit(out[q + 1]))) return true;
                return false;
            };
            if ((later[d] & bit(start)) && !thread_splits(start)) {
                const bool never = all_of(r.begin(), r.end(), [](int x) { return x >= 0; });
                const bool always = !never && all_of(r.begin(), r.end(), [](int x) { return x <= 0; });
                if (!always) {
                    array<uint64_t, 4> visits{};
                    for (int q = 0; q <= depth; q++) if (place[out[q]] == varied) {
                        int z = code(index[in[q]], index[out[q]], sign(in[q]) > 0, sign(out[q]) > 0);
                        visits[z >> 6] |= 1ull << (z & 63);
                    }
                    if (never) { dead = true; bad_visits = visits; return; }
                    rows.push_back(r);
                    row_visits.push_back(visits);
                }
            }
            FOR_BITS(e, later[d] & ~seen & ~((bit(start) << 1) - 1)) {
                if (thread_splits(e)) continue;
                out[depth + 1] = e;
                Row next = r;
                next[channel[e]] += sign(e);
                walk(start, depth + 1, seen | bit(d) | bit(e), next);
                if (dead) return;
            }
        }
    }
    void loops() {
        rows.clear(); row_visits.clear(); dead = false;
        for (int s = 0; s < ops && !dead; s++) if (!(heads & bit(s))) {
            out[0] = s;
            Row row{};
            row[channel[s]] = sign(s);
            walk(s, 0, bit(s), row);
        }
    }
    void maximal_rows() {
        static vector<Row> v;
        v = rows;
        sort(v.begin(), v.end());
        v.erase(unique(v.begin(), v.end()), v.end());
        system.threads = threads; system.registers = registers; system.channels = channels;
        copy(from, from + channels, system.from);
        copy(to, to + channels, system.to);
        system.rows.clear();
        for (size_t i = 0; i < v.size(); i++) {
            bool dominated = false;
            for (size_t k = 0; k < v.size() && !dominated; k++) if (k != i) {
                dominated = true;
                for (int j = 0; j < channels && dominated; j++) dominated = v[k][j] >= v[i][j];
            }
            if (!dominated) system.rows.push_back(v[i]);
        }
        system_key.assign((char*)system.rows.data(), system.rows.size() * sizeof(Row));
        for (int j = 0; j < channels; j++) system_key += char(from[j] * 16 + to[j]);
    }
    MetricCheck metric;
    unordered_map<string, char> possible_cache;
    unordered_map<string, vector<Row>> core_cache;
    bool metric_possible() {
        if (auto it = possible_cache.find(system_key); it != possible_cache.end()) return it->second;
        if (possible_cache.size() > 500000) { possible_cache.clear(); core_cache.clear(); }
        const bool possible = !metric.impossible(system);
        if (!possible) core_cache[system_key] = metric.core;
        return possible_cache[system_key] = possible;
    }

    // ------------------------------------------------------------ pairs of registers
    // Which histories of two registers are together possible in some metric space?
    struct PairTable {
        int rows, columns, words;
        vector<uint64_t> bits;
        PairTable(int r = 0, int c = 0) : rows(r), columns(c), words((c + 63) / 64), bits(size_t(r) * words) {}
        const uint64_t* row(int a) const { return &bits[size_t(a) * words]; }
        void set(int a, int b) { bits[size_t(a) * words + b / 64] |= 1ull << (b % 64); }
    };
    unordered_map<string, PairTable*> pair_cache;
    size_t pair_memory = 0;
    // A thread of two operations, a write and then a read, can be put far away.
    bool far_thread(int a, int b) const {
        for (int t = 0; t < threads; t++) if (length[t] == 2) {
            const int i = first[t], c = place[i], d = place[i + 1];
            if ((c == a || c == b) && (d == a || d == b) && (write_mask & bit(i)) && !(write_mask & bit(i + 1))) return true;
        }
        return false;
    }
    PairTable* compatible(int a, int b) {
        string key;
        for (int c : {a, b}) for (int k = 0; k < 24; k += 8) key += char(reg[c]->id >> k & 255);
        for (int i = 0; i < ops; i++) if (place[i] == a || place[i] == b)
            key += char(thread[i] * 4 + (length[thread[i]] == 2 ? 2 : 0) + (place[i] == b));
        if (auto it = pair_cache.find(key); it != pair_cache.end()) return it->second;
        auto* table = new PairTable(reg[a]->histories.size(), reg[b]->histories.size());
        for (int c = 0; c < registers; c++) unload(c);
        for (int x = 0; x < table->rows; x++) {
            load(a, reg[a]->histories[x]);
            for (int y = 0; y < table->columns; y++) {
                load(b, reg[b]->histories[y]);
                if (prune && !ring && far_thread(a, b)) continue;
                loops();
                if (dead) continue;
                if (!rows.empty()) { maximal_rows(); if (!metric_possible()) continue; }
                table->set(x, y);
            }
        }
        unload(a); unload(b);
        pair_memory += table->bits.size() * 8 + 200;
        return pair_cache[key] = table;
    }

    // ------------------------------------------------------------ a library of placements
    using Points = array<float, 4 * MaxOps>; // threads, then registers
    struct Library { vector<Points> points; vector<float> use; };
    map<int, Library> libraries;
    Library* library = nullptr;
    vector<float> library_distance; // channel, placement
    int padded = 0;
    Vec distance[MaxChannels]; // of the first 32 placements, in rounded units
    bool reorder = false;
    Placer placer;

    void set_library() {
        library = &libraries[threads * 16 + registers];
        while (int(library->points.size()) < Lanes) {
            Points p{};
            if (library->points.empty()) for (int c = 0; c < MaxOps / 2; c++) p[MaxOps + 2 * c] = 1; // all threads here, all registers there
            else for (int i = 0; i < threads + registers; i++) for (int k = 0; k < dim; k++)
                p[2 * (i < threads ? i : MaxOps / 2 + i - threads) + k] = placer.random.normal();
            library->points.push_back(p);
            library->use.push_back(0);
        }
        for (auto& u : library->use) u *= .7f;
        measure(); load_lanes();
    }
    void measure() {
        const int size = library->points.size();
        padded = (size + 7) / 8 * 8;
        library_distance.assign(MaxChannels * padded, 0);
        for (int c = 0; c < channels; c++) for (int k = 0; k < size; k++) {
            const Points& p = library->points[k];
            float a = p[2 * from[c]] - p[MaxOps + 2 * to[c]], b = p[2 * from[c] + 1] - p[MaxOps + 2 * to[c] + 1];
            library_distance[c * padded + k] = sqrtf(a * a + b * b);
        }
    }
    // Only between cases of the first register: partial sums of a case must not mix two tables.
    void load_lanes() {
        for (int k = 0; k < Lanes; k++) {
            bool fits = true;
            for (int c = 0; c < channels; c++) fits &= library_distance[c * padded + k] * 300 < 1199;
            for (int c = 0; c < channels; c++) distance[c].v[k] = fits ? lrintf(library_distance[c * padded + k] * 300) : 0;
        }
    }
    bool in_library() {
        const int size = library->points.size();
        for (int k = 0; k < padded; k += 8) {
            bool ok[8];
            fill(ok, ok + 8, true);
            for (auto& r : rows) {
                float s[8];
                fill(s, s + 8, 1e-3f);
                for (int j = 0; j < channels; j++) if (r[j]) {
                    const float *d = &library_distance[j * padded + k], x = r[j];
                    for (int q = 0; q < 8; q++) s[q] += x * d[q];
                }
                bool any = false;
                for (int q = 0; q < 8; q++) { ok[q] &= s[q] < 0; any |= ok[q]; }
                if (!any) break;
            }
            for (int q = k; q < min(k + 8, size); q++) if (ok[q - k]) {
                auto& use = library->use;
                if (++use[q]; q >= Lanes) { // promote a useful placement
                    use[q] += 3;
                    int least = 1;
                    for (int j = 2; j < Lanes; j++) if (use[j] < use[least]) least = j;
                    if (use[q] > use[least] + 2) {
                        swap(library->points[q], library->points[least]);
                        swap(use[q], use[least]);
                        reorder = true;
                    }
                }
                return true;
            }
        }
        return false;
    }

    // ------------------------------------------------------------ cases
    int chosen[8];
    vector<array<uint64_t, 4>> conflicts; // sets of steps at the varied register that no metric space allows
    // A line placement fits on a short arc. When it fails, try integral
    // coordinates on the circle. A miss is reported for exact checking.
    bool fits_ring() const {
        static Random rng;
        for (int trial = 0; trial < 4000; trial++) {
            int x[MaxOps], d[MaxChannels];
            const int size = 1 << (3 + trial % 5);
            for (int i = 0; i < threads + registers; i++) x[i] = rng.below(size);
            for (int j = 0; j < channels; j++) {
                int v = abs(x[from[j]] - x[threads + to[j]]);
                d[j] = min(v, size - v);
            }
            bool ok = true;
            for (const Row& r : rows) {
                int cost = 0;
                for (int j = 0; j < channels; j++) cost += d[j] * r[j];
                if (cost >= 0) { ok = false; break; }
            }
            if (ok) return true;
        }
        return false;
    }
    void complete_case() {
        slow++;
        for (int c = 0; c < registers; c++) load(c, reg[c]->histories[chosen[c]]);
        loops();
        if (dead) { conflicts.push_back(bad_visits); return; }
        if (rows.empty()) return;
        maximal_rows();
        auto known = possible_cache.find(system_key);
        const bool impossible = known != possible_cache.end() && !known->second;
        if (!impossible && in_library()) return;
        if (impossible || !metric_possible()) { learn(); return; }
        double margin = placer.margin(system, ring ? 5 : read_values ? 12 : 60, 2e-3, ring ? 40 : 60);
        if (margin < 1e-6 && ring && fits_ring()) return;
        if (margin < 1e-6 && !ring && !read_values) margin = placer.margin(system, 3000, 1e-6, 90);
        if (margin < 1e-6) { report(margin); return; }
        placed++;
        if (margin > 3e-3 && library->points.size() < 6000) {
            double d[MaxChannels], total;
            placer.value(system, placer.best, d, total);
            Points p{};
            for (int i = 0; i < threads + registers; i++) for (int k = 0; k < dim; k++)
                p[2 * (i < threads ? i : MaxOps / 2 + i - threads) + k] = (placer.best[dim * i + k] - placer.best[k]) * channels / total;
            library->points.push_back(p);
            library->use.push_back(0);
            measure();
        }
    }
    void learn() {
        auto it = core_cache.find(system_key);
        if (it == core_cache.end() || conflicts.size() >= 64) return;
        array<uint64_t, 4> all{};
        for (auto& r : it->second) {
            size_t i = find(rows.begin(), rows.end(), r) - rows.begin();
            if (i == rows.size()) return;
            for (int q = 0; q < 4; q++) all[q] |= row_visits[i][q];
        }
        conflicts.push_back(all);
    }
    void report(double margin) {
        failures++;
        printf("FAIL %.7f ", margin);
        for (int i = 0; i < n; i++) {
            const int c = place[i];
            const History& h = reg[c]->histories[chosen[c]];
            int rank = 0;
            for (int k = 0; k < reg[c]->size; k++) {
                rank += h.writes >> h.order[k] & 1;
                if (members[c][h.order[k]] == i) break;
            }
            if (i && (i >= ops || (heads & bit(i)))) printf("| ");
            printf("%c%c%d ", write_mask & bit(i) ? 'W' : 'R', "xyzuvwst"[c], rank);
        }
        puts("");
        fflush(stdout);
    }

    // Longest paths between operations, for 32 placements at once. A thread edge costs 0. A register
    // edge j -> i costs +-d_j -+ d_i, plus 1. Rounding moves an operation's distance by at most 1/2,
    // so a loop whose rounded sum is negative is negative.
    Vec path[8][MaxOps][MaxOps];
    bool reach[8][MaxOps][MaxOps];
    int sequence[8];
    PairTable* pair[8][8];
    Vec step_cost(int i, int j, bool write_i, bool write_j) const {
        const Vec &a = distance[channel[i]], &b = distance[channel[j]];
        Vec z = constant(1);
        z = write_i ? add(z, a) : sub(z, a);
        return write_j ? sub(z, b) : add(z, b);
    }
    // Close the paths between the operations of register c, with its own edges. Returns bad lanes.
    Mask close(int level, int c, const History& h, Vec (*b)[8], bool (*r)[8]) {
        const int m = reg[c]->longs;
        for (int i = 0; i < m; i++) for (int j = 0; j < m; j++) {
            const int x = members[c][i], y = members[c][j];
            r[i][j] = reach[level][x][y];
            if (r[i][j]) b[i][j] = path[level][x][y];
            if (h.after[i] & bit(j)) {
                Vec z = step_cost(x, y, h.writes >> i & 1, h.writes >> j & 1);
                b[i][j] = r[i][j] ? larger(b[i][j], z) : z;
                r[i][j] = true;
            }
        }
        for (int k = 0; k < m; k++) for (int i = 0; i < m; i++) if (r[i][k]) for (int j = 0; j < m; j++) if (r[k][j]) {
            Vec z = add(b[i][k], b[k][j]);
            b[i][j] = r[i][j] ? larger(b[i][j], z) : z;
            r[i][j] = true;
        }
        Mask bad = 0;
        for (int i = 0; i < m; i++) if (r[i][i]) bad |= nonnegative(b[i][i]);
        return bad;
    }
    void choose(int level, Mask bad, const uint64_t* const* allowed) {
        if (level < 0 || level > 7) abort();
        const int c = sequence[level];
        if (level == registers - 1) { last_register(level, bad, allowed[c]); return; }
        assert(level + 1 < registers && registers <= 8);
        const Register& r = *reg[c];
        const int m = r.longs;
        vector<int> rest;
        for (int i = 0; i < ops; i++) if (find(sequence + level + 1, sequence + registers, place[i]) != sequence + registers) rest.push_back(i);
        static vector<uint64_t> buffer[8][8];
        for (int x = 0; x < int(r.histories.size()); x++) {
            if (allowed[c] && !(allowed[c][x / 64] >> (x % 64) & 1)) continue;
            chosen[c] = x;
            const uint64_t* next[8] = {};
            bool any = true;
            for (int q = level + 1; q < registers && any; q++) {
                const int e = sequence[q];
                auto& b = buffer[level][q];
                b.assign(pair[c][e]->row(x), pair[c][e]->row(x) + pair[c][e]->words);
                uint64_t all = 0;
                for (size_t z = 0; z < b.size(); z++) { if (allowed[e]) b[z] &= allowed[e][z]; all |= b[z]; }
                next[e] = b.data();
                any = all;
            }
            if (!any) continue;
            Vec b[8][8], z[8][MaxOps];
            bool rb[8][8], rz[8][MaxOps];
            const Mask now_bad = bad | close(level, c, r.histories[x], b, rb);
            for (int i = 0; i < m; i++) for (int v : rest) {
                const int a = members[c][i];
                rz[i][v] = reach[level][a][v];
                if (rz[i][v]) z[i][v] = path[level][a][v];
                for (int k = 0; k < m; k++) if (k != i && rb[i][k] && reach[level][members[c][k]][v]) {
                    Vec y = add(b[i][k], path[level][members[c][k]][v]);
                    z[i][v] = rz[i][v] ? larger(z[i][v], y) : y;
                    rz[i][v] = true;
                }
            }
            for (int u : rest) for (int v : rest) {
                bool& t = reach[level + 1][u][v] = reach[level][u][v];
                Vec& w = path[level + 1][u][v];
                if (t) w = path[level][u][v];
                for (int i = 0; i < m; i++) if (reach[level][u][members[c][i]] && rz[i][v]) {
                    Vec y = add(path[level][u][members[c][i]], z[i][v]);
                    w = t ? larger(w, y) : y;
                    t = true;
                }
            }
            choose(level + 1, now_bad, next);
            if (reorder && level == 0) { reorder = false; measure(); load_lanes(); }
        }
    }
    void last_register(int level, Mask bad, const uint64_t* allowed) {
        const int c = sequence[level], m = reg[c]->longs;
        Vec cost[256];
        Mask bad_step[256];
        bool ready[256] = {}, open[8][8];
        for (int i = 0; i < m; i++) for (int j = 0; j < m; j++) open[i][j] = reach[level][members[c][i]][members[c][j]];
        auto usable = [&](int z) { return open[z >> 5][z >> 2 & 7]; };
        auto prepare = [&](int z) {
            if (ready[z]) return;
            const int i = members[c][z >> 5], j = members[c][z >> 2 & 7];
            cost[z] = add(path[level][i][j], step_cost(j, i, z & 1, z >> 1 & 1));
            bad_step[z] = nonnegative(cost[z]);
            ready[z] = true;
        };
        conflicts.clear();
        const auto& histories = reg[c]->histories;
        for (size_t block = 0; block * 64 < histories.size(); block++) for (uint64_t q = allowed[block]; q; q &= q - 1) {
            const int x = block * 64 + __builtin_ctzll(q);
            const History& h = histories[x];
            cases++;
            Mask k = bad;
            if (m >= 6) { // a loop can come three times
                if (~k) { Vec b[8][8]; bool r[8][8]; k |= close(level, c, h, b, r); }
            } else {
                for (int z : h.visit) if (usable(z)) { prepare(z); k |= bad_step[z]; if (!~k) break; }
                if (~k) for (auto [y, z] : h.twice) if (usable(y) && usable(z)) {
                    prepare(y); prepare(z);
                    k |= nonnegative(add(cost[y], cost[z]));
                    if (!~k) break;
                }
            }
            if (~k) { library->use[__builtin_ctz(~k)]++; continue; }
            uint64_t steps[4] = {};
            for (int z : h.visit) steps[z >> 6] |= 1ull << (z & 63);
            const bool conflict = any_of(conflicts.begin(), conflicts.end(), [&](auto& g) {
                return !((g[0] & ~steps[0]) | (g[1] & ~steps[1]) | (g[2] & ~steps[2]) | (g[3] & ~steps[3]));
            });
            if (conflict) { learned++; continue; }
            chosen[c] = x;
            varied = c;
            complete_case();
        }
    }

    // ------------------------------------------------------------ layouts
    // The used pairs form a graph. Without a K4 minor (for the line: without a cycle) every metric
    // on it is realized in the plane. Removing vertices of degree at most two decides this.
    bool needs_shape() const {
        Mask g[MaxOps] = {};
        for (int i = 0; i < ops; i++) { g[thread[i]] |= bit(threads + place[i]); g[threads + place[i]] |= bit(thread[i]); }
        const int points = threads + registers;
        for (bool change = true; change;) {
            change = false;
            for (int v = 0; v < points; v++) if (g[v] && __builtin_popcount(g[v]) <= dim) {
                const int a = __builtin_ctz(g[v]), b = 31 - __builtin_clz(g[v]);
                g[a] &= ~bit(v); g[b] &= ~bit(v);
                if (a != b) { g[a] |= bit(b); g[b] |= bit(a); }
                g[v] = 0;
                change = true;
            }
        }
        return any_of(g, g + points, [](Mask m) { return m; });
    }
    bool canonical() const {
        vector<int> mine(place, place + ops), p(threads);
        mine.insert(mine.end(), helper_count, helper_count + registers);
        iota(p.begin(), p.end(), 0);
        do {
            bool fits = true;
            for (int t = 0; t < threads; t++) fits &= length[p[t]] == length[t];
            if (!fits) continue;
            int name[8], used = 0;
            fill(name, name + 8, -1);
            vector<int> other, count(registers);
            for (int t = 0; t < threads; t++) for (int a = 0; a < length[t]; a++) {
                int& c = name[place[first[p[t]] + a]];
                if (c < 0) c = used++;
                other.push_back(c);
            }
            for (int c = 0; c < registers; c++) count[name[c]] = helper_count[c];
            other.insert(other.end(), count.begin(), count.end());
            if (other < mine) return false;
        } while (next_permutation(p.begin(), p.end()));
        return true;
    }
    void layout() {
        // With two registers, if one is used only twice we can keep all
        // distances to the other on a line and satisfy the one comparison.
        if (read_values && registers == 2)
            for (int c = 0; c < 2; c++) if (count(place, place + ops, c) + helper_count[c] == 2) return;
        if (!canonical() || canonical_layouts++ % parts != part) return;
        layouts++;
        for (int c = 0, i = ops; c < registers; c++) for (int k = 0; k < helper_count[c]; k++, i++) {
            place[i] = c; thread[i] = threads + i - ops; later[i] = 0;
        }
        channels = 0;
        for (int i = 0; i < ops; i++) {
            int j = 0;
            while (j < channels && (from[j] != thread[i] || to[j] != place[i])) j++;
            if (j == channels) { from[j] = thread[i]; to[j] = place[i]; channels++; }
            channel[i] = j;
        }
        for (int c = 0; c < registers; c++) {
            if (count(place, place + ops, c) + helper_count[c] > 8) { puts("register too long"); exit(1); }
            reg[c] = histories(c);
            if (reg[c]->histories.empty()) return;
        }
        if (pair_memory > 300'000'000) {
            for (auto& [key, table] : pair_cache) delete table;
            pair_cache.clear();
            pair_memory = 0;
        }
        static PairTable transposed[8][8];
        for (int a = 0; a < registers; a++) for (int b = a + 1; b < registers; b++) {
            const PairTable* p = pair[a][b] = compatible(a, b);
            auto& t = transposed[b][a] = PairTable(p->columns, p->rows);
            for (int x = 0; x < p->rows; x++) for (int w = 0; w < p->words; w++)
                for (uint64_t q = p->row(x)[w]; q; q &= q - 1) t.set(w * 64 + __builtin_ctzll(q), x);
            pair[b][a] = &t;
        }
        iota(sequence, sequence + registers, 0);
        stable_sort(sequence, sequence + registers, [&](int a, int b) { return reg[a]->histories.size() < reg[b]->histories.size(); });
        set_library();
        for (int i = 0; i < ops; i++) for (int j = 0; j < ops; j++) {
            reach[0][i][j] = later[i] & bit(j);
            path[0][i][j] = constant(0);
        }
        const uint64_t* any[8] = {};
        choose(0, 0, any);
    }
    void place_helpers(int c, int left) {
        if (c == registers - 1) { helper_count[c] = left; layout(); return; }
        for (int k = 0; k <= left; k++) { helper_count[c] = k; place_helpers(c + 1, left - k); }
    }
    void places(int i) {
        if (i == ops) {
            if (registers < 2) return; // no loop leaves its register
            // A four-cycle of metric lengths fits its own circumference.
            if (ring && threads == 2 && registers == 2) return;
            if (prune || read_values) {
                Mask users[8] = {}, uses[MaxOps] = {};
                for (int k = 0; k < ops; k++) { users[place[k]] |= bit(thread[k]); uses[thread[k]] |= bit(place[k]); }
                for (int c = 0; c < registers; c++) if (__builtin_popcount(users[c]) < 2) return;
                if (prune) for (int t = 0; t < threads; t++) if (__builtin_popcount(uses[t]) < 2) return;
                if (!needs_shape()) return;
            }
            place_helpers(0, helpers);
            return;
        }
        const int t = thread[i];
        int low = 0; // threads of one length come in nondecreasing order
        if (t && length[t] == length[t - 1] && equal(place + first[t], place + i, place + first[t - 1])) low = place[i - length[t]];
        for (int c = low; c <= registers && c < 8; c++) {
            const bool fresh = c == registers;
            place[i] = c;
            registers += fresh;
            places(i + 1);
            registers -= fresh;
        }
    }
    void shapes(int i, int longest) {
        if (i == ops) {
            if (threads < 2) return;
            heads = tails = 0;
            for (int t = 0; t < threads; t++) {
                const int end = first[t] + length[t];
                heads |= bit(first[t]); tails |= bit(end - 1);
                for (int a = first[t]; a < end; a++) { thread[a] = t; later[a] = bit(end) - bit(a + 1); }
            }
            places(0);
            return;
        }
        for (int s = min(ops - i, longest); s >= 2; s--) {
            first[threads] = i; length[threads++] = s;
            shapes(i + s, s);
            threads--;
        }
    }
    void run() {
        placer.dim = dim;
        for (helpers = 0; n - helpers >= 4; helpers++) { ops = n - helpers; shapes(0, ops); }
        printf("n %d part %d of %d: layouts %lld cases %lld closer %lld learned %lld placed %lld uncertified %ld failures %lld\n",
               n, part, parts, layouts, cases, slow, learned, placed, metric.uncertified, failures);
    }
};

int main(int argc, char** argv) {
    static Search s;
    vector<int> numbers;
    for (int i = 1; i < argc; i++) {
        if (string_view(argv[i]) == "--line") s.dim = 1;
        else if (string_view(argv[i]) == "--ring") { s.dim = 1; s.ring = true; }
        else if (string_view(argv[i]) == "--line-reads") {
            s.dim = 1;
            s.read_values = true;
            s.prune = false;
        }
        else if (string_view(argv[i]) == "--unpruned") s.prune = false;
        else numbers.push_back(atoi(argv[i]));
    }
    assert(numbers.size() == 1 || numbers.size() == 3);
    s.n = numbers[0];
    if (numbers.size() == 3) { s.part = numbers[1]; s.parts = numbers[2]; }
    assert(4 <= s.n && s.n < MaxOps && 0 <= s.part && s.part < s.parts);
    if (s.read_values) assert(!s.ring && s.n <= 11);
    s.run();
}
