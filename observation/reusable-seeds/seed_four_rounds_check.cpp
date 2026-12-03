#include <algorithm>
#include <array>
#include <bit>
#include <bitset>
#include <iostream>
#include <vector>

constexpr int card_count = 9;
constexpr int cell_count = 84;
constexpr int threshold = 332;
using Parities = std::bitset<cell_count>;

struct Pattern {
    int mass{};
    Parities odd;
};

Pattern pattern_for(const std::vector<unsigned>& cells,
                    const std::array<int, card_count>& weights, int residue) {
    Pattern pattern;
    for (int i = 0; i < cell_count; ++i) {
        int value = residue;
        for (int card = 0; card < card_count; ++card) {
            if ((cells[i] >> card) & 1U) {
                value += weights[card];
            }
        }
        value %= 3;
        pattern.mass += value;
        pattern.odd[i] = value % 2;
    }
    return pattern;
}

int minimum_odd_rows(const std::vector<Parities>& low, Parities fixed,
                     int remaining, int first) {
    if (remaining == 0) {
        return static_cast<int>(fixed.count());
    }
    int minimum = cell_count;
    for (int i = first; i < static_cast<int>(low.size()); ++i) {
        minimum = std::min(minimum, minimum_odd_rows(low, fixed ^ low[i],
                                                    remaining - 1, i));
    }
    return minimum;
}

bool check_residue(const std::vector<unsigned>& cells, int residue) {
    std::vector<Parities> low;
    int low_mass = cell_count * 2;
    for (unsigned distinguished : cells) {
        std::array<int, card_count> weights{};
        for (int card = 0; card < card_count; ++card) {
            if ((distinguished >> card) & 1U) {
                weights[card] = 3 - residue;
            }
        }
        Pattern pattern = pattern_for(cells, weights, residue);
        low_mass = std::min(low_mass, pattern.mass);
        low.push_back(pattern.odd);
    }

    // Relabel cards so that one distinguished triple is the first triple.
    int all_low = 5 * low_mass + 3 * minimum_odd_rows(low, low.front(), 4, 0);
    std::cout << residue << " all-low " << 5 * low_mass << ' ' << all_low << '\n';
    bool passes = all_low >= threshold && low_mass == (residue == 1 ? 57 : 60);

    for (int zeros = 0; zeros <= card_count; ++zeros) {
        for (int ones = 0; zeros + ones <= card_count; ++ones) {
            int twos = card_count - zeros - ones;
            std::array counts{zeros, ones, twos};
            if ((ones + 2 * twos) % 3 != 0 ||
                counts > std::array{ones, twos, zeros} ||
                counts > std::array{twos, zeros, ones}) {
                continue;
            }

            std::array<int, card_count> weights{};
            std::fill_n(weights.begin() + zeros, ones, 1);
            std::fill(weights.begin() + zeros + ones, weights.end(), 2);
            Pattern high = pattern_for(cells, weights, residue);
            if (high.mass == low_mass) {
                // Check that the only skipped class is the low family already used.
                std::array low_counts = residue == 1 ? std::array{0, 3, 6}
                                                     : std::array{0, 6, 3};
                passes &= counts == low_counts;
                continue;
            }
            // If at least two rows use high patterns, their masses suffice alone.
            passes &= high.mass >= (residue == 1 ? 84 : 78);
            passes &= 3 * low_mass + 2 * high.mass >= threshold;
            int mass = 4 * low_mass + high.mass;
            std::cout << residue << ' ' << zeros << ones << twos << ' ' << mass << ' ';
            if (mass >= threshold) {
                std::cout << "mass alone\n";
            } else {
                // The high pattern's weights are fixed by relabeling. Every
                // multiset of four low triples is still allowed.
                int bound = mass + 3 * minimum_odd_rows(low, high.odd, 4, 0);
                std::cout << bound << '\n';
                passes &= bound >= threshold;
            }
        }
    }
    return passes;
}

int main() {
    std::vector<unsigned> cells;
    for (unsigned mask = 0; mask < (1U << card_count); ++mask) {
        if (std::popcount(mask) == 3) {
            cells.push_back(mask);
        }
    }
    std::cout << "residue weight-counts least-residue-sum parity-bound\n";
    bool residue_one = check_residue(cells, 1);
    bool residue_two = check_residue(cells, 2);
    return residue_one && residue_two ? 0 : 1;
}
