// Registers kept at their only writer. Which executions allowed by release-acquire
// fit no fixed positions? See FORWARD.md, "Nine and twelve are minimal".
//
//   broadcast_search <operations> [--directed]
//
// Prints every execution for which no fixed table was found, then a line of counts. A table gives
// the delay from each writer to each reader and obeys the triangle inequality. It is symmetric
// unless --directed is given. All arithmetic is on integers, so a table that is found is a proof.
// A printed execution still needs an argument.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <random>
#include <string>
#include <vector>
using namespace std;

struct Op { int thread; bool write; int reg, version; };   // a read of version 0 sees the initial value
using Table = vector<long>;                                 // delay from thread i to thread j at i*k+j

static int n;
static bool directed;
static vector<int> length, owner, versions;                 // per thread; per register
static vector<vector<int>> writes;                          // writes[reg][version] is an operation
static vector<Op> op;
static vector<vector<Table>> known;                         // tables that worked before, by number of threads
static mt19937 rng(5);
static long long tried, allowed, failed;

static bool fits(const Table &d, int k) {                   // is there a schedule with gaps of one unit?
    struct Edge { int a, b; long w; };
    static vector<Edge> edges;
    edges.clear();
    for (int i = 0; i + 1 < n; i++)
        if (op[i].thread == op[i+1].thread) edges.push_back({i, i + 1, 1});
    for (int i = 0; i < n; i++) if (!op[i].write) {
        int r = op[i].reg, v = op[i].version;
        long delay = d[owner[r]*k + op[i].thread];
        if (v) edges.push_back({writes[r][v], i, delay + 1});
        if (v < versions[r]) edges.push_back({i, writes[r][v+1], 1 - delay});
    }
    array<long, 16> t{};
    for (int round = 0; round <= n; round++) {
        bool change = false;
        for (auto &e : edges) if (t[e.a] + e.w > t[e.b]) t[e.b] = t[e.a] + e.w, change = true;
        if (!change) return true;
    }
    return false;
}

static Table random_table(int k, int kind) {
    uniform_real_distribution<double> u;
    Table d(k*k, 0);
    for (int i = 0; i < k; i++) for (int j = 0; j < (directed ? k : i); j++) if (i != j) {
        double x = kind == 0 ? 1 + u(rng) : kind == 1 ? exp(4*u(rng)) : kind == 2 ? (u(rng) < .5 ? 1 : 2) : exp(2*u(rng));
        d[i*k+j] = lround(1000*x);
        if (!directed) d[j*k+i] = d[i*k+j];
    }
    for (int m = 0; m < k; m++) for (int i = 0; i < k; i++) for (int j = 0; j < k; j++)
        d[i*k+j] = min(d[i*k+j], d[i*k+m] + d[m*k+j]);
    return d;
}

static void check() {
    tried++;
    array<unsigned, 16> hb{}, all{};
    for (int i = 0; i + 1 < n; i++) if (op[i].thread == op[i+1].thread) hb[i] |= 1u << (i+1);
    for (int i = 0; i < n; i++) if (!op[i].write && op[i].version) hb[writes[op[i].reg][op[i].version]] |= 1u << i;
    all = hb;
    auto close = [](array<unsigned, 16> &r) {
        for (int m = 0; m < n; m++) for (int i = 0; i < n; i++) if (r[i] >> m & 1) r[i] |= r[m];
    };
    close(hb);
    for (int i = 0; i < n; i++) if (hb[i] >> i & 1) return;
    for (int i = 0; i < n; i++) if (!op[i].write && op[i].version < versions[op[i].reg]) {
        int missed = writes[op[i].reg][op[i].version + 1];
        if (hb[missed] >> i & 1) return;                    // release-acquire: a known write is seen
        all[i] |= 1u << missed;
    }
    close(all);
    for (int i = 0; i < n; i++) if (!(all[i] >> i & 1)) return;     // every operation is on a loop
    allowed++;
    int k = length.size();
    auto &list = known[k];
    for (size_t q = 0; q < list.size(); q++) if (fits(list[q], k)) {
        if (q > 8) swap(list[q], list[q/2]);
        return;
    }
    for (int round = 0; round < 4000; round++) {
        Table d = random_table(k, round % 4);
        if (fits(d, k)) { list.push_back(d); return; }
    }
    failed++;
    string text;
    for (int i = 0; i < n; i++) {
        if (i) text += op[i].thread != op[i-1].thread ? " | " : " ";
        text += op[i].write ? 'W' : 'R';
        text += char('a' + op[i].reg);
        text += to_string(op[i].version);
    }
    puts(text.c_str());
}

static void choose_reads(int i) {
    if (i == n) {
        auto read = [&](int reg, int version) {
            return any_of(op.begin(), op.end(), [&](const Op &o) {
                return !o.write && o.reg == reg && (version < 0 || o.version == version); });
        };
        for (size_t r = 0; r < versions.size(); r++) if (!read(r, -1)) return;
        for (int t = 0, p = 0; t < (int)length.size(); p += length[t++]) {
            const Op &first = op[p], &last = op[p + length[t] - 1];
            if (first.write && !read(first.reg, first.version - 1)) return;
            if (last.write && !read(last.reg, last.version)) return;
        }
        check();
        return;
    }
    if (op[i].write) { choose_reads(i + 1); return; }
    int t = op[i].thread;
    bool first = i == 0 || op[i-1].thread != t, last = i == n-1 || op[i+1].thread != t;
    if (first && last) return;
    for (int r = 0; r < (int)versions.size(); r++) if (owner[r] != t) {
        int low = first ? 1 : 0, high = versions[r] - (last ? 1 : 0);
        for (int q = i-1; q >= 0 && op[q].thread == t; q--)
            if (!op[q].write && op[q].reg == r) { low = max(low, op[q].version); break; }
        for (int v = low; v <= high; v++) {
            if (!first && !op[i-1].write && op[i-1].reg == r && op[i-1].version == v) continue;
            op[i].reg = r;
            op[i].version = v;
            choose_reads(i + 1);
        }
    }
}

static void choose_writes(int i, int base) {                // registers are named by first use
    if (i == n) { if (!versions.empty()) choose_reads(0); return; }
    int t = op[i].thread;
    if (i == 0 || op[i-1].thread != t) base = versions.size();
    op[i].write = false;
    choose_writes(i + 1, base);
    for (int r = base, end = versions.size(); r <= end; r++) {
        if (r == end) { versions.push_back(0); owner.push_back(t); writes.push_back({-1}); }
        writes[r].push_back(i);
        op[i] = {t, true, r, ++versions[r]};
        choose_writes(i + 1, base);
        versions[r]--;
        writes[r].pop_back();
        if (r == end) { versions.pop_back(); owner.pop_back(); writes.pop_back(); }
    }
    op[i].write = false;
}

static void choose_lengths(int rest, int most) {
    if (!rest) {
        if (length.size() < 2 || length[1] < 2) return;     // two threads do more than one operation
        op.assign(n, {});
        for (int t = 0, p = 0; t < (int)length.size(); t++) for (int k = 0; k < length[t]; k++) op[p++].thread = t;
        choose_writes(0, 0);
        return;
    }
    for (int l = min(rest, most); l; l--) {
        length.push_back(l);
        choose_lengths(rest - l, l);
        length.pop_back();
    }
}

int main(int argc, char **argv) {
    n = argc > 1 ? atoi(argv[1]) : 0;
    directed = argc > 2 && !strcmp(argv[2], "--directed");
    if (n < 4 || n > 14) return fputs("broadcast_search <4 to 14> [--directed]\n", stderr), 2;
    known.resize(n + 1);
    for (int k = 1; k <= n; k++) {
        Table d(k*k, 1000);
        for (int i = 0; i < k; i++) d[i*k+i] = 0;
        known[k].push_back(d);
    }
    choose_lengths(n, n);
    printf("%d %lld %lld %lld\n", n, tried, allowed, failed);
}
