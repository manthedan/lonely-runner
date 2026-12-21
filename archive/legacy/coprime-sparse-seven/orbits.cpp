// Exact finite-path checks for orbits.md.
// Compile with c++ -O2 -std=c++17 orbits.cpp -o orbits
#ifdef NDEBUG
#error "Run with assertions enabled"
#endif

#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <utility>
#include <vector>

namespace {
constexpr int n = 29;
using Rows = std::array<int, n>;
using Price = std::array<int, 6>;

constexpr Rows targets = {
    0, 0, 83, 165, 90, 178, 89, 167, 97, 85, 91, 90, 85, 95, 97,
    95, 92, 93, 98, 94, 98, 94, 95, 99, 99, 86, 95, 95, 99,
};

Rows bits, flip, first, width, size;

void make_rows() {
    int count = 0;
    for (int u = 0; u < 128; ++u) {
        int b = 0;
        for (int i = 0; i < 7; ++i) b += (u >> i) & 1;
        int z = u | (u << 7);
        if (b >= 4) continue;
        if (b == 3 && !(u & (z >> 1) & (z >> 2))) continue;
        if (b == 2 && (u & (z >> 3))) continue;
        assert(count < n);
        bits[count] = u;
        size[count] = b;
        for (int i = 1; i < 7; ++i) {
            if (!(u & (1 << i))) continue;
            int w = 0;
            for (int k = 1; k < 7; ++k) {
                if (u & (1 << k)) w = std::max(w, (k - i + 7) % 7);
            }
            if (w <= 2) {
                first[count] = i;
                width[count] = w;
                break;
            }
        }
        assert(u <= 1 || first[count] > 0);
        ++count;
    }
    assert(count == n);
    for (int i = 0; i < n; ++i) {
        int u = 0;
        for (int j = 0; j < 7; ++j) {
            if (bits[i] & (1 << j)) u |= 1 << ((7 - j) % 7);
        }
        flip[i] = std::find(bits.begin(), bits.end(), u) - bits.begin();
        assert(flip[i] < n);
    }
}

// A large grid covers all orders above cutoff. It is divisible by 28.
constexpr int cutoff = 350;
constexpr int large = 2100;
static_assert(large % 28 == 0 && large > cutoff);

std::vector<int> orders() {
    std::vector<int> out;
    for (int r = 1; r <= cutoff; ++r) {
        int a = r;
        for (int p = 2; p <= a; ++p) {
            if (a % p) continue;
            if (p < 13 || p % 6 != 1) break;
            while (a % p == 0) a /= p;
        }
        if (a == 1) out.push_back(r);
    }
    out.push_back(large);
    return out;
}

// Each entry of a price is in hundredths. In order, the features are
// membership of zero, R, failure of the phase test, and the three K_i.
std::vector<Price> prices(int j, bool low) {
    if (low) {
        return {{50, 0, 200, 0, 0, 0}, {0, 0, 200, 0, 0, 0},
                {100, 0, 200, 0, 0, 0}};
    }
    if (j == 0) {
        return {{45, 0, 245, 21, 10, 23}, {45, 0, 200, 0, 0, 0},
                {0, 0, 200, 0, 0, 0}, {60, 0, 250, 0, 0, 0},
                {30, 0, 250, 25, 15, 25}};
    }
    if (j == 4) {
        return {{15, 0, 230, 0, 18, 0}, {10, 4, 230, 4, 22, 0},
                {20, 15, 250, 0, 0, 0}, {35, 0, 200, 0, 0, 0}};
    }
    return {{0, 0, 200, 0, 0, 0}, {25, 10, 250, 0, 0, 0},
            {40, 0, 200, 0, 0, 0}};
}

struct Paths {
    Price price;
    Rows reward;
    std::vector<int> prev[n];
    std::vector<int> allowed, free_best;

    // Cache a vector of optimal scores up to a common additive offset.
    std::map<Rows, int> state;
    std::vector<Rows> scores;
    std::map<std::pair<int, int>, std::pair<int, int>> memo;

    Paths(int j, Price p) : price(p) {
        for (int i = 0; i < n; ++i) {
            int u = bits[i];
            int R = 2 * (size[i] == 3) - (u == 7 || u == 97);
            reward[i] = 100 * size[i] - p[0] * (u & 1) - p[1] * R;
            for (int d = 1; d <= 3; ++d) {
                int K = (u & 1) + ((u >> d) & 1) + ((u >> (7 - d)) & 1);
                reward[i] -= p[d + 2] * K;
            }
            for (int k = 0; k < n; ++k) {
                int v = bits[k];
                if (j == 0) v &= 126;  // The all-zero triple is permitted.
                int shifted = ((v << j) | (v >> (7 - j))) & 127;
                if (!(u & shifted)) prev[i].push_back(k);
            }
            assert(!prev[i].empty());
        }
        Rows zero = {};
        state[zero] = 0;
        scores.push_back(zero);
    }

    // One layer of the longest-path recurrence. On the first layer the
    // input is the zero vector, so any state can be reached.
    std::pair<int, int> step(int u, int ok) {
        auto key = std::make_pair(u, ok);
        auto pos = memo.find(key);
        if (pos != memo.end()) return pos->second;
        Rows f = {};
        int top = -100000;
        for (int i = 0; i < n; ++i) {
            int best = -100000;
            for (int h : prev[i]) best = std::max(best, scores[u][h]);
            f[i] = best + reward[i] - ((ok >> i) & 1 ? 0 : price[2]);
            top = std::max(top, f[i]);
        }
        for (int& a : f) a -= top;
        auto t = state.emplace(f, int(state.size()));
        if (t.second) scores.push_back(f);
        return memo[key] = std::make_pair(t.first->second, top);
    }

    // Set up the eligibility masks and unrestricted maxima at phases 7t/r.
    void grid(int r, int extra) {
        allowed.resize(r);
        free_best.resize(r);
        for (int t = 0; t < r; ++t) {
            allowed[t] = 0;
            free_best[t] = -100000;
            for (int i = 0; i < n; ++i) {
                int a = (700 * t + 100 * first[i] * r) % (700 * r);
                bool ok = i <= 1 ||
                    (a >= (100 + targets[i] - extra) * r &&
                     a <= (600 - 100 * width[i] - targets[flip[i]] + extra) * r);
                if (ok) allowed[t] |= 1 << i;
                free_best[t] = std::max(free_best[t], reward[i] - (ok ? 0 : price[2]));
            }
        }
    }

    bool succeeds(int r, int d, int length, int gamma, bool low) {
        int sum = 0, cap = 0;
        for (int a = 0; a < r; ++a) {
            int t = a, u = 0, best = 0, free = 0;
            for (int k = 0; k < length; ++k) {
                auto v = step(u, allowed[t]);
                u = v.first;
                best += v.second;
                free += free_best[t];
                t += d;
                if (t >= r) t -= r;
            }
            assert(free >= best);
            sum += best;
            cap = std::max(cap, free - best);
        }
        // Add back the upper bounds on the six expected prices.
        if (low) assert(price[3] + price[4] + price[5] == 0);
        int add = price[0] * (low ? 201 : 492) + price[1] * 668 + price[2] * 34
                + (price[3] + price[4] + price[5]) * 1106;
        std::int64_t val = 1000LL * sum + 1LL * cap * gamma * r + 1LL * add * length * r;
        return val < 233200LL * length * r;
    }
};

int check(int j, bool low) {
    int length = low ? 10 : (j == 0 ? 48 : (j == 4 ? 16 : 10));
    int gamma = j == 0 ? 87 : 110;
    // In hundredths, round the two arc errors up separately.
    int extra = (350 + cutoff - 1) / cutoff + (175 * (length + 1) + large - 1) / large;
    std::vector<std::pair<int, int>> todo;
    for (int r : orders()) {
        for (int d = 0; d < r; ++d) {
            int at = (j * r + 7 * d) % (7 * r);
            if (4 * at < 7 * r || (r == large && 4 * at == 7 * r))
                todo.emplace_back(r, d);
        }
    }
    int count = int(todo.size());
    for (auto p : prices(j, low)) {
        Paths paths(j, p);
        int old = 0;
        std::vector<std::pair<int, int>> rest;
        for (auto [r, d] : todo) {
            if (r != old) {
                paths.grid(r, r == large ? extra : 0);
                old = r;
            }
            if (!paths.succeeds(r, d, length, gamma, low)) rest.emplace_back(r, d);
        }
        todo.swap(rest);
        if (todo.empty()) break;
    }
    assert(todo.empty());
    return count;
}
}  // namespace

int main() {
    make_rows();
    int tests = 0;
    for (int j = 0; j <= 6; ++j) {
        tests += check(j, false);
        tests += check(j, true);
    }
    std::cout << "All " << tests << " grid and marker cases passed.\n";
}
