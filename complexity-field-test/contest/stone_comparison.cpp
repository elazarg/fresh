// Compare the standard partition search with the same search applied after a certified bit split.
#include <cstdint>
#include <iostream>
#include <set>
#include <stdexcept>
#include <vector>

using Word = std::uint64_t;
struct Result {
    std::set<Word> outputs;
    Word leaves = 0;
};

void enumerate(const std::vector<Word>& input, std::size_t pos, std::vector<Word>& sums,
               Word current_xor, Result& result) {
    if (pos == input.size()) {
        ++result.leaves;
        result.outputs.insert(current_xor);
        return;
    }
    Word v = input[pos];
    for (std::size_t i = 0; i < sums.size(); ++i) {
        Word original = sums[i];
        sums[i] = original + v;
        enumerate(input, pos + 1, sums, current_xor ^ original ^ (original + v), result);
        sums[i] = original;
    }
    sums.push_back(v);
    enumerate(input, pos + 1, sums, current_xor ^ v, result);
    sums.pop_back();
}

Result search(const std::vector<Word>& values) {
    Result result;
    std::vector<Word> sums;
    enumerate(values, 0, sums, 0, result);
    return result;
}

int main() {
    const Word boundary = 32;
    std::vector<Word> low{1,2,3,4,5,6};
    std::vector<Word> high{2,3,4,6,9,11};
    std::vector<Word> full = low;
    for (Word x : high) full.push_back(x * boundary);
    Result original = search(full), left = search(low), right = search(high);
    std::set<Word> joined;
    for (Word lo : left.outputs) for (Word hi : right.outputs) joined.insert(lo + boundary * hi);
    if (original.outputs != joined) throw std::logic_error("different output sets");
    std::cout << "Full search " << original.leaves << " partition leaves and "
              << original.outputs.size() << " outputs. Two searches " << left.leaves
              << " + " << right.leaves << " leaves. Distinct partial results "
              << left.outputs.size() << " x " << right.outputs.size() << ".\n";
}
