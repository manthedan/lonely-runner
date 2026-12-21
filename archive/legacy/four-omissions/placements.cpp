// Exhaustive order averages. Each input row gives conditional means scaled by 10^6.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <utility>
#include <vector>

namespace {
constexpr int unit = 1000000;
using Tuple = std::array<int, 10>;

struct Form {
    int word, blocked;
};

template <int h>
int evaluate(const Tuple& x, Form f) {
    int value[] = {0, 5 * unit, 5 * unit, 5 * unit, 5 * unit};
    for (int g = 0; g < 7; ++g) {
        const bool high = f.word & (1 << g);
        const bool once = f.blocked & (1 << g);
        for (int j = 0; j < h; ++j) {
            const int i = once ? h - 1 - j : j;
            const int z = x[g + i];
            const int cost = high ? unit - z : z;
            value[i + 1] = std::min(value[i + 1], value[i] + cost);
        }
    }
    assert(value[h] <= h * unit);
    return value[h];
}

template <int h>
void run(int left, int right, int size, int count, int rows) {
    constexpr int k = h + 6;
    std::vector<Form> forms(size);
    for (auto& f : forms) {
        std::cin >> f.word >> f.blocked;
        assert(0 <= f.word && f.word < 64);
        assert(0 <= f.blocked && f.blocked < 64);
    }
    std::vector<std::pair<int, int>> queries(count);
    for (auto& [i, j] : queries) {
        std::cin >> i >> j;
        assert(0 <= i && i < size && 0 <= j && j < size);
    }
    Tuple perm;
    std::iota(perm.begin(), perm.end(), 0);
    std::vector<Tuple> orders;
    if (left || right) {
        assert(left > 0 && right > 0 && left + right == 7);
        do {
            if (std::is_sorted(perm.begin(), perm.begin() + left) &&
                std::is_sorted(perm.begin() + k - right, perm.begin() + k))
                orders.push_back(perm);
        } while (std::next_permutation(perm.begin(), perm.begin() + k));
        assert(!orders.empty());
    }
    for (int row = 0; row < rows; ++row) {
        Tuple y{};
        for (int i = 0; i < k; ++i) {
            std::cin >> y[i];
            assert(0 <= y[i] && y[i] <= unit);
        }
        assert(std::cin);
        std::vector<int> values(size);
        std::vector<std::int64_t> sums(count);
        int n = 0;
        auto visit = [&](const Tuple& p) {
            Tuple x{};
            for (int i = 0; i < k; ++i) x[i] = y[p[i]];
            for (int i = 0; i < size; ++i) values[i] = evaluate<h>(x, forms[i]);
            for (int i = 0; i < count; ++i) {
                const auto [u, v] = queries[i];
                sums[i] += std::min(values[u], values[v]);
            }
            ++n;
        };
        if (orders.empty()) {
            do {
                visit(perm);
            } while (std::next_permutation(perm.begin(), perm.begin() + k));
        } else {
            for (const auto& p : orders) visit(p);
        }
        std::cout << n;
        for (const auto value : sums) std::cout << ' ' << value;
        std::cout << '\n';
    }
}
}  // namespace

int main() {
    int k, left, right, size, count, rows;
    if (!(std::cin >> k >> left >> right >> size >> count >> rows)) return 1;
    assert(k == 9 || k == 10);
    if (k == 9) run<3>(left, right, size, count, rows);
    else run<4>(left, right, size, count, rows);
}
