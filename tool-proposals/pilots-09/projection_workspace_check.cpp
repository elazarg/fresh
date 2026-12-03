// Compile with c++ -std=c++17 -O2 projection_workspace_check.cpp -o projection_check.
// Check the one-spare-short cases n=3 and n=4. Adding inert points covers smaller s.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
#include <set>
#include <vector>

constexpr int max_points = 7;
constexpr int max_subsets = 1 << max_points;
using Map = std::array<int, max_points>;

struct Projection {
    Map map;
    int moved;
    std::array<int, max_subsets> next{};
};

void enumerate(int position, int points, int moved, Map map,
               std::vector<Projection>& projections) {
    if (position == points) {
        projections.push_back({map, moved});
        return;
    }
    if (!(moved & (1 << position))) {
        enumerate(position + 1, points, moved, map, projections);
        return;
    }
    for (int target = 0; target < points; ++target) {
        if (!(moved & (1 << target))) {
            map[position] = target;
            enumerate(position + 1, points, moved, map, projections);
        }
    }
}

void check(int n) {
    const int spares = n - 1;
    const int points = n + spares;
    const int named = (1 << n) - 1;
    Map identity;
    std::iota(identity.begin(), identity.end(), 0);
    std::vector<Projection> projections;
    for (int moved = 1; moved < (1 << points); ++moved) {
        // Every letter in a return capable of realizing S_n has rank at least n.
        if (__builtin_popcount(unsigned(moved)) <= spares) {
            enumerate(0, points, moved, identity, projections);
        }
    }

    for (auto& projection : projections) {
        for (int occupied = 1; occupied < (1 << points); ++occupied) {
            if (__builtin_popcount(unsigned(occupied)) != n) continue;
            int image = 0;
            for (int position = 0; position < points; ++position) {
                if (occupied & (1 << position)) {
                    image |= 1 << projection.map[position];
                }
            }
            if (__builtin_popcount(unsigned(image)) == n) {
                projection.next[occupied] = image;
            }
        }
    }

    unsigned long long triples = 0;
    std::set<Map> signatures;
    for (const auto& e : projections) {
        if (e.moved & named) continue;
        // Classify e under permutations preserving the named set. Its moved
        // points are all spare, so its nontrivial fibers are described by the
        // preimage counts at each named target and each fixed spare target.
        Map signature{};
        for (int i = n; i < points; ++i) {
            if (e.moved & (1 << i)) ++signature[e.map[i]];
        }
        std::sort(signature.begin(), signature.begin() + n);
        std::sort(signature.begin() + n, signature.begin() + points);
        if (!signatures.insert(signature).second) continue;

        for (std::size_t i = 0; i < projections.size(); ++i) {
            const auto& f = projections[i];
            for (std::size_t j = 0; j <= i; ++j) {
                const auto& g = projections[j];
                // Transitivity requires every named point to move.
                if (((f.moved | g.moved) & named) != named) continue;
                ++triples;
                const std::array<const Projection*, 3> letters{&e, &f, &g};

                std::array<bool, max_subsets> reached{};
                std::array<int, max_subsets> queue{named};
                reached[named] = true;
                int queued = 1;
                for (int index = 0; index < queued; ++index) {
                    for (const auto* letter : letters) {
                        int target = letter->next[queue[index]];
                        if (target && !reached[target]) {
                            reached[target] = true;
                            queue[queued++] = target;
                        }
                    }
                }

                std::array<bool, max_subsets> returning{};
                returning[named] = true;
                bool changed = true;
                while (changed) {
                    changed = false;
                    for (int index = 1; index < queued; ++index) {
                        const int occupied = queue[index];
                        if (returning[occupied]) continue;
                        for (const auto* letter : letters) {
                            if (returning[letter->next[occupied]]) {
                                returning[occupied] = true;
                                changed = true;
                                break;
                            }
                        }
                    }
                }

                int vertices = 0;
                int arcs = 0;
                for (int index = 0; index < queued; ++index) {
                    const int occupied = queue[index];
                    if (!returning[occupied]) continue;
                    ++vertices;
                    for (const auto* letter : letters) {
                        int target = letter->next[occupied];
                        if (target != occupied && returning[target]) ++arcs;
                    }
                }
                // The return component, with its identity steps removed, is
                // a directed cycle or an isolated vertex if arcs <= vertices.
                assert(arcs <= vertices);
            }
        }
    }
    std::cout << "n=" << n << ": " << projections.size() << " projections, "
              << signatures.size() << " choices of e up to relabeling, "
              << triples << " triples checked\n";
}

int main() {
    check(3);
    check(4);
}
