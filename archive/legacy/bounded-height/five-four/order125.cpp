#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;
// Six orientation moments over F_5, indexed by four exponents from 0 to 24.
constexpr int N = 25, all = N * N * N * N;
using Tuple = array<int, 4>;
using Vec = array<uint8_t, 6>;
// Trial insertion returns true exactly when it increases the rank.
struct Span {
    Vec pivot[6]{};
    bool add(Vec v) {
        for (int i = 0; i < 6; i++)
            if (v[i]) {
                if (!pivot[i][i]) {
                    pivot[i] = v;
                    return true;
                }
                int a = pivot[i][i], b = v[i];
                for (int j = i; j < 6; j++)
                    v[j] = (a * v[j] + 25 - b * pivot[i][j]) % 5;
            }
        return false;
    }
};
Span rows[all];
Vec moments[all];
int basis[25][25];
int id(Tuple v) { return ((v[0] * 25 + v[1]) * 25 + v[2]) * 25 + v[3]; }
Tuple decode(int j) { return {j / 15625, j / 625 % 25, j / 25 % 25, j % 25}; }
int pc(int s) {
    int v = 0;
    while (s) {
        s &= s - 1;
        v++;
    }
    return v;
}
int downward(int j) {
    int s = 0;
    for (int x = 0; x <= j % 5; x++)
        for (int y = 0; y <= j / 5; y++)
            s |= 1 << (x + 5 * y);
    return s;
}
vector<int> ideals;
void build(int i, int maxWidth, int mask) {
    if (i == 5) {
        if (!(mask >> 24))
            ideals.push_back(mask);
        return;
    }
    for (int j = 0; j <= maxWidth; j++)
        build(i + 1, j, mask | (((1 << j) - 1) << (5 * i)));
}
int main() {
    for (int x = 0; x < N; x++) {
        basis[x][0] = 1;
        for (int y = 1; y <= x; y++)
            basis[x][y] = (basis[x - 1][y] + basis[x - 1][y - 1]) % 5;
    }
    int z = 0;
    for (int u = 1; u < 5; u++)
        for (int lead : {1, -1}) {
            if (lead == 1 && u > 2)
                continue;
            Tuple c{}, d{};
            for (int j : {1, 2, 3, lead == 1 ? 4 : -1}) {
                int i = ((j * u + 25) % 5) - 1;
                c[i] = j;
                d[i] = (j * u - i - 1) / 5;
            }
            // Physical labels as a tensor, then four successive binomial transforms.
            vector<uint8_t> w(all);
            for (int x = 0; x < N; x++)
                for (int y = 0; y < N; y++) {
                    Tuple p;
                    for (int i = 0; i < 4; i++)
                        p[i] = (x + c[i] * y + d[i] + 50) % 25;
                    w[id(p)]++;
                }
            for (int q = 1; q < all; q *= 25) {
                vector<uint8_t> v(all);
                for (int j = 0; j < all; j++)
                    if (w[j]) {
                        int x = (j / q) % 25;
                        for (int k = 0; k <= x; k++) {
                            auto &r = v[j + q * (k - x)];
                            r = (r + w[j] * basis[x][k]) % 5;
                        }
                    }
                w.swap(v);
            }
            for (int j = 0; j < all; j++)
                moments[j][z] = w[j];
            z++;
        }
    // Inclusive spans of ordinary coordinate boxes.
    vector<Tuple> bad;
    array<int, 97> counts{};
    for (int j = 0; j < all; j++) {
        Tuple v = decode(j);
        for (int q = 1; q < all; q *= 25)
            if ((j / q) % 25)
                for (Vec t : rows[j - q].pivot)
                    rows[j].add(t);
        if (rows[j].add(moments[j])) {
            bad.push_back(v);
            counts[v[0] + v[1] + v[2] + v[3]]++;
        }
    }
    cout << bad.size() << " witnesses";
    for (int i = 0; i <= 96; i++)
        if (counts[i])
            cout << " " << i << "=" << counts[i];
    cout << endl;
    build(0, 5, 0);
    cout << ideals.size() << " ideals" << endl;
    // For each triple of proper digit ideals compute the least fourth ideal.
    int best = 101;
    for (int A : ideals) {
        int T[25][25]{};
        for (auto [a, b, c, d] : bad)
            if (!(A >> a & 1))
                T[b][c] |= downward(d);
        for (int B : ideals) {
            int U[25]{};
            for (int b = 0; b < N; b++)
                if (!(B >> b & 1))
                    for (int c = 0; c < N; c++)
                        U[c] |= T[b][c];
            for (int C : ideals) {
                int D = 0;
                for (int c = 0; c < N; c++)
                    if (!(C >> c & 1))
                        D |= U[c];
                if (!(D >> 24))
                    best = min(best, pc(A) + pc(B) + pc(C) + pc(D));
            }
        }
    }
    cout << "minimum " << best << endl;
    if (z != 6 || best != 50 || bad.size() != 32073 || ideals.size() != 251)
        throw runtime_error("check failed");
    cout << "PASS" << endl;
}
