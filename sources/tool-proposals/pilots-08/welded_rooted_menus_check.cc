// Enumerate ordinary and repeated twist menus up to dihedral symmetry.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <unordered_map>
#include <vector>

using Menu = std::vector<unsigned>;

struct Grid {
    unsigned n;
    unsigned mask;
    std::vector<unsigned> reflection;

    explicit Grid(unsigned size)
        : n(size), mask((1u << size) - 1), reflection(mask + 1, 0) {
        for (unsigned set = 1; set <= mask; ++set) {
            unsigned first = __builtin_ctz(set);
            reflection[set] = reflection[set & (set - 1)] | (1u << ((n - first) % n));
        }
    }

    unsigned rotate(unsigned set, unsigned origin) const {
        return ((set >> origin) | (set << (n - origin))) & mask;
    }

    bool canonical(unsigned set) const {
        for (unsigned origin = 0; origin < n; ++origin) {
            if (rotate(set, origin) < set || rotate(reflection[set], origin) < set)
                return false;
        }
        return true;
    }

    Menu signature(unsigned set) const {
        Menu histograms;
        for (unsigned roots = set; roots; roots &= roots - 1) {
            unsigned centered = rotate(set, __builtin_ctz(roots));
            unsigned reverse = reflection[centered];
            unsigned histogram = 1;
            for (unsigned d = 1; d <= n / 2; ++d) {
                unsigned count = (centered >> d) & 1;
                if (2 * d != n)
                    count += (reverse >> d) & 1;
                histogram |= count << (2 * d);
            }
            histograms.push_back(histogram);
        }
        std::sort(histograms.begin(), histograms.end());
        return histograms;
    }
};

void check_subsets(unsigned n) {
    Grid grid(n);
    // Hashes only index candidates. Compare every collision with exact signatures.
    std::unordered_multimap<std::uint64_t, unsigned> seen;
    for (unsigned set = 1; set <= grid.mask; ++set) {
        if (__builtin_popcount(set) < 4 || !grid.canonical(set))
            continue;
        Menu signature = grid.signature(set);
        std::uint64_t hash = signature.size();
        for (unsigned row : signature)
            hash = (hash ^ row) * 0x9e3779b97f4a7c15ULL + (hash >> 17);
        auto range = seen.equal_range(hash);
        for (auto it = range.first; it != range.second; ++it)
            if (grid.signature(it->second) == signature)
                std::abort();
        seen.emplace(hash, set);
    }
    std::cout << "Subsets, grid " << n << ": " << seen.size() << " orbits\n";
}

bool canonical(const Menu& menu, unsigned n) {
    for (unsigned origin : menu) {
        for (bool reflect : {false, true}) {
            Menu image;
            for (unsigned angle : menu)
                image.push_back((n + (reflect ? origin : angle)
                                   - (reflect ? angle : origin)) % n);
            std::sort(image.begin(), image.end());
            if (image < menu)
                return false;
        }
    }
    return true;
}

void check_weighted(Menu& menu, unsigned n, unsigned size,
                    std::map<std::vector<Menu>, Menu>& seen) {
    if (menu.size() < size) {
        for (unsigned angle = menu.back(); angle < n; ++angle) {
            menu.push_back(angle);
            check_weighted(menu, n, size, seen);
            menu.pop_back();
        }
        return;
    }
    if (!canonical(menu, n))
        return;
    std::vector<Menu> signature;
    for (unsigned root : menu) {
        Menu row(n / 2 + 1, 0);
        for (unsigned angle : menu) {
            unsigned clockwise = (n + angle - root) % n;
            ++row[std::min(clockwise, n - clockwise)];
        }
        signature.push_back(row);
    }
    std::sort(signature.begin(), signature.end());
    if (!seen.emplace(signature, menu).second)
        std::abort();
}

int main() {
    for (unsigned n = 6; n <= 24; ++n)
        check_subsets(n);
    for (unsigned n = 6; n <= 14; ++n) {
        std::size_t orbits = 0;
        for (unsigned size = 4; size <= 7; ++size) {
            Menu menu{0};
            std::map<std::vector<Menu>, Menu> seen;
            check_weighted(menu, n, size, seen);
            orbits += seen.size();
        }
        std::cout << "Multisets, grid " << n << ": " << orbits << " orbits\n";
    }
}
