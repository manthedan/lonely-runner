// Two levels of projected residue grids for orders that are powers of five.
// The local headers require no external library.
#include <algorithm>
#include <array>
#include <bitset>
#include <cstdint>
#include <iostream>
#include <set>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using Five = array<int, 5>;
using Cells = array<int, 25>;
constexpr int all = (1 << 25) - 1;
void require(bool ok) {
    if (!ok)
        throw runtime_error("check failed");
}
int mod(int v) { return (v % 5 + 5) % 5; }
int bits(int x) { return int(bitset<32>(x).count()); }

// Low cells are indexed by 5*i+s for row i and residue s.
// Low points are indexed by 5*y+x with second coordinate rescaled
// to put all slopes equal to their row indices modulo five.
struct Task {
    int high, doubled, deficient, points;
};
Five t;
#include "low.hpp"
#include "masks.hpp"

int main() {
    low::initialize();
    low::nine();
    for (const string w : {"00144", "00234", "00243", "00324", "00333", "00414", "01134", "01143",
                           "01242", "01422", "11232", "12222"}) {
        for (int j = 0; j < 5; j++)
            t[j] = w[j] - '0';
        vector<Task> tasks{{0, 0, 0, all ^ 1}};
        for (int i = 0; i < 5; i++) {
            int row = 1 << (5 * i);
            int need = all;
            if (t[i] == 4)
                for (int q = 0; q < 25; q++)
                    if (low::projection[q] & row)
                        need ^= 1 << q;
            tasks.push_back({row, 0, 0, need});
        }
        masks::run(tasks, false);
    }
    cout << masks::cases << " weight-nine mask problems, " << masks::nodes << " nodes" << endl;
    for (const string w : {"01223", "01331"}) {
        for (int j = 0; j < 5; j++)
            t[j] = w[j] - '0';
        auto tasks = low::eight();
        cout << w << " has " << tasks.size() << " residual patterns" << endl;
        masks::run(tasks, true);
    }
    cout << low::tests << " weight-eight counts, " << low::simplex << " packing LP checks" << endl;
    cout << masks::cases << " total mask problems, " << masks::nodes << " nodes" << endl;
    cout << masks::transversals << " normalized transversals, " << masks::ordinary << " assignments"
         << endl;
    cout << masks::direct << " direct, " << masks::permuted << " reordered, " << masks::congestion
         << " congestion, " << masks::branched << " split" << endl;
    cout << "PASS" << endl;
}
