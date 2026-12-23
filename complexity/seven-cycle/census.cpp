// Search all signed coordinate permutations and translations of the side code.
// Input is the common core, the ten endpoints and the ten internal vertices,
// in the order produced and checked by check.py.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>

namespace {
constexpr int size = 16807;
constexpr int power[] = {1, 7, 49, 343, 2401};
using Core = std::array<std::uint64_t, 6>;
using Perm = std::array<int, 5>;
std::array<int, 377> words;
std::uint16_t neighbor[size][243], probe[size][20];
Core core[size];
unsigned paths[size];
int best[11], histogram[11];
struct Witness {
    int shift, signs;
    unsigned ports, orientation, side;
    Perm permutation;
} witness[11];

int digit(int x, int i) { return x / power[i] % 7; }

std::uint16_t translate(int x, int y, int sign) {
    int sum = 0;
    for (int i=0; i<5; ++i)
        sum += (digit(x,i) + sign*digit(y,i) + 7) % 7 * power[i];
    assert(0 <= sum && sum < size);
    return static_cast<std::uint16_t>(sum);
}

int rotate(int x, Perm const &p, int signs) {
    int sum = 0;
    for (int i=0; i<5; ++i) {
        int a = digit(x,i);
        if ((signs >> i) & 1) a = (7-a) % 7;
        sum += a * power[p[i]];
    }
    return sum;
}

bool intersect(Core const &a, Core const &b) {
    std::uint64_t common = 0;
    for (int i=0; i<6; ++i) common |= a[i] & b[i];
    return common != 0;
}

void prepare(Perm const &p, int signs) {
    std::fill_n(core, size, Core{});
    std::fill_n(paths, size, 0u);
    for (int j=0; j<377; ++j) {
        for (int h : neighbor[rotate(words[j], p, signs)]) {
            if (j < 357) core[h][j/64] |= std::uint64_t(1) << (j%64);
            else paths[h] |= 1u << (j-357);
        }
    }
}

void evaluate(int shift, Perm const &p, int signs) {
    // A common contact in the fixed part already rules out this pair.
    auto const &at = probe[shift];
    unsigned allowed = 0;
    for (int j=0; j<10; ++j)
        if (!intersect(core[at[j]], core[at[j+10]])) allowed |= 1u << j;
    ++histogram[std::popcount(allowed)];
    for (unsigned h=allowed; h; h=(h-1)&allowed) {
        int k = std::popcount(h);
        if (best[k] == 2) continue; // Both ends have a contact by maximality.
        Core touched{};
        for (unsigned f=h; f; f&=f-1) {
            int j = std::countr_zero(f);
            for (int l=0; l<6; ++l)
                touched[l] |= core[at[j]][l] | core[at[j+10]][l];
        }
        int fixed = 0;
        for (auto bits : touched) fixed += std::popcount(bits);
        if (fixed >= best[k]) continue;
        // For each port, choose which transversal gets the internal vertex.
        // Bits 0, 2, 4, 6, 8 mark the first member of a matched pair.
        for (int orient=int(h); orient>=0; orient=orient ? ((orient-1)&int(h)) : -1) {
            unsigned opposite = h ^ orient;
            constexpr unsigned first = 0x155;
            if ((orient & (orient>>1) & first) ||
                (opposite & (opposite>>1) & first)) continue;
            Core left{}, right{};
            unsigned L = 0, R = 0;
            for (unsigned f=h; f; f&=f-1) {
                int j = std::countr_zero(f);
                int x = at[j + 10*((orient >> j)&1)];
                int y = at[j + 10*((opposite >> j)&1)];
                for (int l=0; l<6; ++l) {
                    left[l] |= core[x][l];
                    right[l] |= core[y][l];
                }
                L |= paths[x];
                R |= paths[y];
            }
            if (intersect(left, right)) continue;
            int cost = fixed;
            unsigned chosen = 0;
            for (int j=0; j<10; j+=2) {
                int cheapest = 500;
                unsigned pick = 0;
                // Two outer vertices, or either outer plus the opposite inner.
                for (unsigned pair : {3u, 1u|(1u<<11), 2u|(1u<<10)}) {
                    unsigned use = pair << j;
                    int price = std::popcount((L|R)&use);
                    if (!(use & L & R) && price < cheapest) {
                        cheapest = price;
                        pick = use;
                    }
                }
                cost += cheapest;
                chosen |= pick;
            }
            if (cost < best[k]) {
                best[k] = cost;
                witness[k] = {shift, signs, h, unsigned(orient), chosen, p};
            }
        }
    }
}
} // namespace

int main() {
    for (int &x : words) {
        if (!(std::cin >> x) || x<0 || x>=size) return 1;
    }
    for (int y=0; y<size; ++y) {
        for (int j=0; j<20; ++j)
            probe[y][j] = translate(words[357+j], y, -1);
        for (int j=0; j<243; ++j) {
            int shift = 0, t = j;
            for (int i=0; i<5; ++i, t/=3) shift += (t%3+6)%7 * power[i];
            neighbor[y][j] = translate(y, shift, 1);
        }
    }
    std::fill_n(best+1, 10, 500);
    Perm p{0,1,2,3,4};
    do {
        for (int s=0; s<32; ++s) {
            prepare(p,s);
            for (int y=0; y<size; ++y) evaluate(y,p,s);
        }
    } while (std::next_permutation(p.begin(),p.end()));
    for (int k=1; k<=10; ++k) if (best[k]<500) {
        const auto &w = witness[k];
        std::cout << k << ' ' << w.shift << ' ' << w.signs << ' ' << w.ports
                  << ' ' << w.orientation << ' ' << w.side;
        for (int v : w.permutation) std::cout << ' ' << v;
        std::cout << '\n';
    }
    std::cout << "Eligible pairs before testing orientations and the five paths\n";
    for (int x : histogram) std::cout << x << ' ';
    std::cout << "\nMinimum contacts by number of pairs (500 means infeasible)\n";
    for (int x : best) std::cout << x << ' ';
    std::cout << '\n';
}
