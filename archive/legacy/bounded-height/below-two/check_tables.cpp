// Ordered lower potentials including changes to two successor rows.
// Build with C++17, keeping assertions enabled.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <utility>
#include <vector>
#ifdef NDEBUG
#error Assertions required
#endif
using std::max;
using std::min;
using std::vector;
constexpr int S = 10000;
enum Mode { A0, A1, B0, B1, C2, C1, F };
struct Digit {
    int p;
    vector<vector<int>> terms;
    Digit(int prime, int slope) : p(prime) {
        // All products (1+lambda T)^i (1+T)^j for i,j<p.
        // Direct binomial formula with Pascal coefficients.
        vector<vector<int>> choose(p, vector<int>(p));
        vector<int> pow(p, 1);
        for (int i = 0; i < p; ++i) {
            if (i)
                pow[i] = pow[i - 1] * (slope + p) % p;
            choose[i][0] = choose[i][i] = 1;
            for (int j = 1; j < i; ++j)
                choose[i][j] = (choose[i - 1][j] + choose[i - 1][j - 1]) % p;
        }
        for (int i = 0; i < p; ++i)
            for (int j = 0; j < p; ++j) {
                vector<int> t(2 * p);
                for (int u = 0; u <= i; ++u)
                    for (int v = 0; v <= j; ++v)
                        t[u + v] = (t[u + v] + choose[i][u] * pow[u] * choose[j][v]) % p;
                terms.push_back(t);
            }
    }
    vector<int> expand(int d, int k) const {
        if (d < p && k < p)
            return terms[d * p + k];
        auto high = expand(d / p, k / p);
        const auto &low = terms[(d % p) * p + k % p];
        vector<int> result(d + k + 1);
        for (int j = 0; j <= d + k; ++j) {
            int q = j / p, rem = j % p;
            assert(q <= int(high.size()));
            int v = q < int(high.size()) ? high[q] * low[rem] : 0;
            if (q)
                v += high[q - 1] * low[rem + p];
            result[j] = v % p;
        }
        return result;
    }
};

int ceil_div(int n, int d) { return (n + d - 1) / d; }

struct Trial {
    int p, h, n, N;
    vector<Digit> polys;
    Trial(int prime, int size) : p(prime), h(size), n(p * h), N(n + 1) {
        assert(p >= 7 && p <= 263 && h > 0 && h <= 49 && n <= 510);
        for (int i = 2; i * i <= p; ++i)
            assert(p % i);
        if (p < 67)
            for (int slope : {-1, 2, -2})
                polys.emplace_back(p, slope);
    }
    vector<int> projections(int k, int j) const {
        vector<int> out(N * N);
        if (p < 67) {
            const int q = p <= 17 ? p * p : p;
            const int K = ceil_div(k * q, h);
            assert(0 < K && K < p * q);
            // Shifted witnesses alone suffice. A nonzero coefficient at
            // the next degree descends from a nonzero adjacent coefficient.
            for (int d = 1; d <= p * q; ++d) {
                int value = d * h / q;
                if (value == (d - 1) * h / q)
                    continue;
                auto coef = polys[j].expand(d - 1, K);
                for (int i = 0; i <= d - 1 + K; ++i)
                    if (coef[i]) {
                        int r = d - 1 + K - i;
                        auto witness = [&](int a, int b) {
                            if (a <= n && b <= n)
                                out[a * N + b] = value;
                        };
                        witness(1 + ceil_div((i + 1) * h, q), 2 + r * h / q);
                        witness(2 + i * h / q, 1 + ceil_div((r + 1) * h, q));
                    }
            }
        }
        for (int a = 0; a <= n; ++a)
            for (int b = 0; b <= n; ++b) {
                int pos = a * N + b;
                out[pos] = max({out[pos], 0, a - k - 1, b - k - 1, a + b - k - 2 * h - 1});
                if (a)
                    out[pos] = max(out[pos], out[pos - N]);
                if (b)
                    out[pos] = max(out[pos], out[pos - 1]);
                if (j == 0 && a && b && p < 67)
                    out[pos] = max(out[pos], h * ((a - 1) / h + (b - 1) / h) - k);
                if (a + b > n + k)
                    out[pos] = n;
                assert(0 <= out[pos] && out[pos] <= n);
            }
        return out;
    }

    // For the ordinary rate use modes 2*f+g with the two flags f,g.
    // In the tagged case only the tag position has a flag.
    int verify(int k, int t, bool tagged) const {
        assert(h < k && k < n);
        if (tagged)
            assert(p >= 13 && 0 < t && t <= 7500);
        else
            assert(0 < t && 2 * t <= n);
        const int M = tagged ? 7 : 4;
        const int size = M * N * N;
        const int total = tagged ? S * n : n + t;
        const auto diff = projections(k, 0), high = projections(k, 1), third = projections(k, 2);

        // The terminal surplus in a target with two deficient positions.
        int low = n;
        for (int i = 0; i <= n; ++i)
            for (int j = 0; j <= n; ++j) {
                const int z = high[i * N + j];
                if (z < n)
                    low = min(low, n - i - j + z - 1);
            }
        low = max(low, n - k - 2 * h);
        const int direct = n - k - h;
        assert(0 < low && low <= direct);
        assert(tagged ? S * low >= t * n : low >= t);
        vector<int> loss(size), upper(size), slack(size);

        for (int a = 0; a <= n; ++a)
            for (int b = 0; b <= n; ++b) {
                const int z = a * N + b;
                for (int m = 0; m < M; ++m) {
                    const int pos = M * z + m;
                    const int u = tagged ? (m <= A1 ? (S - t) * a + t * n * (m == A1) : S * a)
                                         : a + (m / 2) * t;
                    const int v =
                        tagged ? (m == B0 || m == B1 ? (S - t) * b + t * n * (m == B1) : S * b)
                               : b + (m % 2) * t;
                    loss[pos] = u + v - total;
                    // The extra q+h can be tagged only in mode F.
                    const int end = high[z] == n ? total
                                                 : high[z] * (tagged && m == F ? S - t
                                                              : tagged         ? S
                                                                               : 1);
                    upper[pos] = min({u, v, end});
                    // Alternative extra 2(q-h). For larger A, B*=B.
                    if (a <= k) {
                        const int j = max({0, b - k - 1, a + b - k - h - 1});
                        const int unit = tagged ? (m == B0 || m == B1 ? S - t : S) : 1;
                        upper[pos] = min(upper[pos], unit * j);
                    }
                    // Split successors x+y -> (2x,y-x) or (3x,y-2x).
                    const int delta = max(0, a + b - n - k - 1);
                    const int cover =
                        max({0, a - k - 1, b - k - 1, a + b - k - 3 * h - 1, 2 * delta});
                    int &c = upper[pos];
                    if (!tagged) {
                        if (diff[z] < n)
                            c = min(c, diff[z]);
                        if (third[z] < n)
                            c = min(c, third[z]);
                        if (a + b <= n + k)
                            c = min(c, direct - t);
                        c = min({c, cover, low - t + delta});
                    } else {
                        const bool later = (m == C1 || m == F);
                        if (diff[z] < n)
                            c = min(c, (m == F ? S - t : S) * diff[z]);
                        if (third[z] < n)
                            c = min(c, (later ? S - t : S) * third[z]);
                        if (a + b <= n + k) {
                            c = min(c, S * direct - ((later || m == A0) ? t * n : 0));
                            if (m == A1)
                                c = min(c, S * direct - t * n +
                                               min({t * n, S * max(0, b - k - 1), S * low}));
                        }
                        c = min(c, later ? (S - t) * cover + t * delta : S * cover);
                        c = min(c, S * (low + delta) - ((later || m == A0) ? t * n : 0));
                    }
                    assert(upper[pos] >= max(0, loss[pos]));
                }
            }

        auto fill_slack = [&](const vector<int> &value) {
            for (int a = 0; a <= n; ++a)
                for (int b = 0; b <= n; ++b)
                    for (int m = 0; m < M; ++m) {
                        const int pos = M * (a * N + b) + m;
                        int w = value[pos] - loss[pos];
                        if (a)
                            w = min(w, slack[pos - M * N]);
                        if (b)
                            w = min(w, slack[pos - M]);
                        if (tagged) {
                            if (m == A1 || m == B1)
                                w = min(w, slack[pos - 1]);
                        } else {
                            if (m & 1)
                                w = min(w, slack[pos - 1]);
                            if (m & 2)
                                w = min(w, slack[pos - 2]);
                        }
                        slack[pos] = w;
                    }
        };
        // Starting at the simultaneous upper bounds, lower each entry
        // as required by the inequalities to its possible successors.
        vector<int> value = upper;
        for (int round = 0; round < 200; ++round) {
            fill_slack(value);
            bool stable = true;
            for (int z = 0; z < N * N; ++z) {
                const int child = M * ((n - z / N) * N + n - diff[z]);
                for (int m = 0; m < M; ++m) {
                    int bound;
                    if (!tagged) {
                        bound = slack[child + 2 * (1 - m / 2) + (diff[z] < n)];
                    } else if (m <= A1) {
                        bound = slack[child + (m == A0 ? A1 : A0)];
                    } else if (m == B0 || m == B1) {
                        bound = slack[child + C2];
                    } else if (m == C2) {
                        bound = slack[child + C1];
                    } else {
                        bound = slack[child + F];
                        if (m == F)
                            bound = min(bound, slack[child + (diff[z] < n ? B1 : B0)]);
                    }
                    // One-step deletion inequalities in the first input.
                    if (z >= N)
                        bound = min(bound,
                                    value[M * (z - N) + m] + (tagged ? (m <= A1 ? S - t : S) : 1));
                    if (tagged && m == A1)
                        bound = min(bound, value[M * z + A0] + t * n);
                    if (!tagged && m >= 2)
                        bound = min(bound, value[M * z + m - 2] + t);
                    int &v = value[M * z + m];
                    if (v > bound) {
                        v = bound;
                        stable = false;
                    }
                }
            }
            if (stable)
                break;
        }
        // Verify the final bounds and every edge. No convergence assumption.
        fill_slack(value);
        for (int i = 0; i < size; ++i)
            assert(max(0, loss[i]) <= value[i] && value[i] <= upper[i]);
        for (int a = 0; a <= n; ++a)
            for (int b = 0; b <= n; ++b) {
                const int z = a * N + b;
                const int i = M * z;
                const int j = M * ((n - a) * N + n - diff[z]);
                if (a)
                    for (int m = 0; m < M; ++m) {
                        const int unit = tagged ? (m <= A1 ? S - t : S) : 1;
                        assert(value[i + m] <= value[i - M * N + m] + unit);
                    }
                if (tagged) {
                    assert(value[i + A1] <= value[i + A0] + t * n);
                } else {
                    for (int g = 0; g <= 1; ++g)
                        assert(value[i + 2 + g] <= value[i + g] + t);
                }
                if (!tagged) {
                    for (int f = 0; f <= 1; ++f)
                        for (int g = 0; g <= 1; ++g)
                            assert(value[i + 2 * f + g] <= slack[j + 2 * (1 - f) + (diff[z] < n)]);
                } else {
                    assert(value[i + A0] <= slack[j + A1]);
                    assert(value[i + A1] <= slack[j + A0]);
                    assert(value[i + B0] <= slack[j + C2]);
                    assert(value[i + B1] <= slack[j + C2]);
                    assert(value[i + C2] <= slack[j + C1]);
                    assert(value[i + C1] <= slack[j + F]);
                    assert(value[i + F] <= slack[j + F]);
                    assert(value[i + F] <= slack[j + (diff[z] < n ? B1 : B0)]);
                }
            }
        return size;
    }
};

int main(int argc, char **argv) {
    assert(argc == 3);
    std::ifstream ordinary(argv[1]), tagged(argv[2]);
    assert(ordinary && tagged);
    std::int64_t states = 0;
    int n1 = 0, n2 = 0;
    for (auto [k, t] : std::vector<std::pair<int, int>>{
             {82, 49}, {83, 48}, {89, 46}, {90, 45}, {95, 43}, {97, 42}})
        states += Trial(7, 49).verify(k, t, false);
    std::cout << "Seven rates 6" << std::endl;
    for (int p, h, k, t; ordinary >> p >> h >> k >> t;) {
        states += Trial(p, h).verify(k, t, false);
        ++n1;
    }
    assert(ordinary.eof() && n1 == 434);
    std::cout << "Ordinary rates " << n1 << std::endl;
    std::string line;
    while (std::getline(tagged, line)) {
        std::istringstream row(line);
        int p, h, step;
        row >> p >> h >> step;
        assert(row && step > 0 && step <= 300);
        Trial test(p, h);
        int k = h;
        for (int t; row >> t;) {
            k += step;
            states += test.verify(k, t, true);
            ++n2;
        }
        assert(k > h && row.eof());
    }
    assert(tagged.eof() && n2 == 586);
    std::cout << "Tagged rates " << n2 << std::endl;
    assert(states == 336244642);
    std::cout << "Total states " << states << std::endl;
}
