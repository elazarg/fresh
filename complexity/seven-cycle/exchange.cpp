// Test the expansion inequality in exchange.md for up to seven deletions.
// Read the same 357 + 10 + 10 vertices as census.cpp.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <unordered_set>
#include <vector>

namespace {
constexpr int limit = 7, slots = 367, size = 16807;
std::array<std::array<int, 5>, size> digits;
bool near(int x, int y) {
    for (int i=0; i<5; ++i) {
        int d = std::abs(digits[x][i] - digits[y][i]);
        if (d>1 && d<6) return false;
    }
    return true;
}

struct Support {
    int n = 0;
    std::array<int, limit> at{};
    std::uint64_t mask = 0;
    void add(int i) {
        if (n < limit) at[n] = i;
        ++n;
        mask |= std::uint64_t{1} << (i%64);
    }
    bool has(int i) const {
        for (int j=0; j<n; ++j) if (i==at[j]) return true;
        return false;
    }
    bool contains(Support const &s) const {
        if (s.n>n || (s.mask & ~mask)) return false;
        for (int j=0; j<s.n; ++j) if (!has(s.at[j])) return false;
        return true;
    }
    std::uint64_t key() const {
        auto sorted = at;
        std::sort(sorted.begin(), sorted.begin()+n);
        std::uint64_t k = 0;
        for (int i=0; i<n; ++i) k = (k<<9) | (sorted[i]+1);
        return k;
    }
};
struct Entry {
    std::uint64_t mask;
    int word;
};
Support block[size];
std::vector<Entry> by[slots], first[slots];
std::unordered_set<std::uint64_t> seen;
std::uint64_t counts[limit+1];

bool independent(std::vector<int> const &pool, int start, int need,
                 std::vector<int> &chosen) {
    if (!need) return true;
    for (int i=start; i+need<=int(pool.size()); ++i) {
        int x = pool[i];
        if (std::any_of(chosen.begin(),chosen.end(),[&](int y){return near(x,y);}))
            continue;
        chosen.push_back(x);
        if (independent(pool,i+1,need-1,chosen)) return true;
        chosen.pop_back();
    }
    return false;
}

void visit(Support const &s) {
    // At the last level, allow repetitions to keep the memory small.
    if (s.n<limit && !seen.insert(s.key()).second) return;
    ++counts[s.n];
    if (s.n==limit) {
        // A minimum counterexample must cover each slot at least twice.
        int i = s.at[0];
        for (int j=1; j<s.n; ++j)
            if (by[s.at[j]].size()<by[i].size()) i=s.at[j];
        int x = -1;
        bool pair = false;
        for (auto e : by[i]) {
            if ((e.mask & ~s.mask) || !s.contains(block[e.word])) continue;
            if (x>=0) { pair=true; break; }
            x=e.word;
        }
        if (!pair) return;
    }
    std::vector<int> pool;
    for (int i=0; i<s.n; ++i)
        for (auto e : first[s.at[i]])
            if (!(e.mask & ~s.mask) && s.contains(block[e.word])) pool.push_back(e.word);
    if (int(pool.size())>=s.n) {
        std::vector<int> chosen;
        if (independent(pool,0,s.n,chosen)) {
            std::cerr << "Counterexample";
            for (int x : chosen) std::cerr << ' ' << x;
            std::cerr << '\n';
            std::exit(1);
        }
    }
    if (s.n==limit) return;
    for (int i=0; i<s.n; ++i) {
        for (auto e : by[s.at[i]]) {
            // Bits may collide. Their count only lower bounds new slots.
            if (std::popcount(e.mask & ~s.mask) > limit-s.n) continue;
            auto const &t = block[e.word];
            Support u=s;
            for (int j=0; j<t.n && u.n<=limit; ++j)
                if (!s.has(t.at[j])) u.add(t.at[j]);
            if (s.n<u.n && u.n<=limit) visit(u);
        }
    }
}
}

int main() {
    std::array<int,377> words;
    for (int &x : words) if (!(std::cin>>x) || x<0 || x>=size) return 1;
    for (int x=0; x<size; ++x) {
        int a=x;
        for (int &d : digits[x]) { d=a%7; a/=7; }
    }
    for (int x=0; x<size; ++x) {
        if (std::find(words.begin(),words.end(),x)!=words.end()) continue;
        auto &s = block[x];
        for (int i=0; i<357; ++i) if (near(x,words[i])) s.add(i);
        for (int j=357; j<367; j+=2) {
            int a=near(x,words[j]), b=near(x,words[j+1]);
            int c=near(x,words[j+10]), d=near(x,words[j+11]);
            int cost=std::min({a+b,a+d,b+c});
            for (int h=0; h<cost; ++h) s.add(j+h);
        }
        assert(s.n>=2);
        if (s.n>limit) continue;
        first[s.at[0]].push_back({s.mask,x});
        for (int j=0; j<s.n; ++j) by[s.at[j]].push_back({s.mask,x});
    }
    for (auto const &s : block) if (s.n && s.n<=limit) visit(s);
    std::cout << "Expansion verified. Visits at sizes 2 through " << limit;
    for (int i=2; i<=limit; ++i) std::cout << ' ' << counts[i];
    std::cout << '\n';
}
