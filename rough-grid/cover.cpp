// Test all subsets cheaper than the indicated initial segment.
// The input file, including its interval data, is validated by check_prices.py.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

using Bits = std::uint64_t;
using Cost = std::int64_t;
constexpr int bound = 63;
using namespace std;

struct Problem {
    int k, a, b, n;
    array<Cost, bound> price{};
    array<vector<Bits>, bound + 1> needs;
    uint64_t nodes = 0;

    void constraints() {
        vector<Bits> all;
        for (int j = 1; j <= n; ++j) {
            for (int i = 0; i < j; ++i) {
                const int p = b * i + a;
                const int q = b * j;
                Bits hit = 0;
                for (int m = 1; m <= n; ++m) {
                    const int r = (p * m) % q;
                    if (b * min(r, q - r) < a * q)
                        hit |= Bits{1} << (m - 1);
                }
                all.push_back(hit);
            }
        }
        sort(all.begin(), all.end(), [](Bits l, Bits r) {
            if (popcount(l) != popcount(r)) return popcount(l) < popcount(r);
            return l < r;
        });
        for (Bits row : all) {
            bool redundant = false;
            for (Bits earlier : needs[0]) {
                if ((row & earlier) == earlier) {
                    redundant = true;
                    break;
                }
            }
            if (!redundant) needs[0].push_back(row);
        }
    }

    // For each selected label, delete the tests it hits.
    // Exclude previous choices on the same row in the later branches.
    bool search(int depth, Bits allowed, Cost budget) {
        ++nodes;
        if (budget < 0) return false;
        if (needs[depth].empty()) return true;
        // A feasible weighting of the outstanding tests bounds
        // the cost of any completion from below.
        auto residual = price;
        Cost available = budget;
        Bits choices = 0;
        int fewest = n + 1;
        for (Bits row : needs[depth]) {
            const Bits keep = row & allowed;
            if (!keep) return false;
            if (popcount(keep) < fewest) {
                choices = keep;
                fewest = popcount(keep);
                if (fewest == 1) break;
            }
            Cost payment = available + 1;
            for (Bits z = keep; z && payment; z &= z-1)
                payment = min(payment, residual[countr_zero(z)]);
            if (payment > available) return false;
            if (payment) {
                available -= payment;
                for (Bits z = keep; z; z &= z-1)
                    residual[countr_zero(z)] -= payment;
            }
        }
        while (choices != 0) {
            const int index = countr_zero(choices);
            const Bits choice = Bits{1} << index;
            allowed ^= choice;
            choices ^= choice;
            if (price[index] > budget) continue;
            auto &next = needs[depth + 1];
            next.clear();
            for (Bits row : needs[depth]) {
                if (!(row & choice)) next.push_back(row);
            }
            if (search(depth + 1, allowed, budget - price[index])) return true;
        }
        return false;
    }

    bool run() {
        assert(1 <= a && a <= b && b <= 100);
        assert(1 <= k && k <= n && n <= bound);
        Cost base = 0;
        for (int i=0; i<n; ++i) {
            if (!(cin >> price[i]) || price[i] < 0 || price[i] > 1000000) return false;
            if (i < k) base += price[i];
        }
        constraints();
        return !search(0, (Bits{1} << n) - 1, base - 1);
    }
};

int main() {
    int count;
    if (!(cin >> count)) return 1;
    uint64_t total = 0;
    for (int l=0; l<count; ++l) {
        Problem p;
        if (!(cin >> p.k >> p.a >> p.b >> p.n) || !p.run()) {
            cerr << "Failure on row " << l + 1 << '\n';
            return 1;
        }
        total += p.nodes;
    }
    cout << count << " price lists verified in " << total << " search nodes\n";
}
