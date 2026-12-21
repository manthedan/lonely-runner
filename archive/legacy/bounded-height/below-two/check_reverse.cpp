// Independent certificate from smallest upper-endpoint potentials.
// Bins i = 4,...,13. The first p bits are A and the next p bits B.
#ifdef NDEBUG
#error Assertions required
#endif
#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
int main() {
    for (int p : {5, 7}) {
        int n = 1 << p, count = n * n, total = 3 * (p - 1) / 2;
        vector<int> weight(n);
        for (int u = 1; u < n; ++u)
            weight[u] = weight[u & (u - 1)] + ((u & 1) ? (p - 1) / 2 : 1);
        vector<int> debt(count), terminal(count), corners[3];
        for (auto &C : corners)
            C.assign(count, count - 1);
        for (int u = 0; u < count; ++u) {
            int a = u % n, b = u / n;
            debt[u] = weight[a] + weight[b] - total;
            int d = 0, g = 0, v = 0;
            for (int q = 0; q < p; ++q)
                for (int x = 0; x < p; ++x) {
                    if (!(a >> x & 1))
                        continue;
                    v |= 1 << (2 * x % p);
                    if ((q == 0 && x == 0) || !(b >> ((q + p - x) % p) & 1))
                        continue;
                    d |= 1 << ((q + 2 * p - 2 * x) % p);
                    g |= 1 << (2 * x % p);
                }
            corners[0][u] ^= g | (n * d);
            corners[1][u] ^= d | (n * g);
            corners[2][u] ^= d | (n * v);
            terminal[u] = weight[d];
        }
        vector<vector<int>> table(14, vector<int>(count));
        int rounds = 0;
        while (1) {
            auto prev = table;
            vector<vector<int>> due(14, vector<int>(count));
            for (int i = 4; i <= 11; ++i)
                for (int u = 0; u < count; ++u) {
                    int j = corners[(i >= 7) + (i == 11)][u];
                    for (int r : {2 * i, 2 * i + 1}) {
                        int dest = r < 14 ? r : 27 - r;
                        due[dest][j] = max(due[dest][j], prev[i][u]);
                    }
                }
            for (int i = 4; i <= 13; ++i)
                for (int u = count - 1; u >= 0; --u) {
                    for (int t = 1; t < count; t *= 2)
                        if (u & t)
                            due[i][u - t] = max(due[i][u - t], due[i][u]);
                    table[i][u] = max(0, debt[u] + due[i][u]);
                    assert(table[i][u] >= prev[i][u] &&
                           table[i][u] <= (i >= 12 ? terminal[u] : total));
                }
            ++rounds;
            if (prev == table)
                break;
        }
        for (int i = 4; i <= 13; ++i)
            for (int u = 0; u < count; ++u)
                assert(max(0, debt[u]) <= table[i][u] &&
                       table[i][u] <= (i >= 12 ? terminal[u] : total));
        long long edges = 0;
        for (int i = 4; i <= 11; ++i)
            for (int u = 0; u < count; ++u) {
                int j = corners[(i >= 7) + (i == 11)][u];
                for (int r : {2 * i, 2 * i + 1}) {
                    int dest = r < 14 ? r : 27 - r;
                    for (int v = j;; v = (v - 1) & j) {
                        assert(table[dest][v] - debt[v] >= table[i][u]);
                        ++edges;
                        if (!v)
                            break;
                    }
                }
            }
        assert(edges == (p == 5 ? 1459996 : 91760764));
        cout << "Prime " << p << " rounds " << rounds << " states " << 10 * count << " edges " << edges
             << endl;
    }
}
