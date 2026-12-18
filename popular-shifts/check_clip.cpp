// Exact leading-exponent bounds with a prescribed vanishing order.
// Requires C++17 and assertions. All table entries are integer counts.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <limits>
#include <vector>

#ifdef NDEBUG
#error Enable assertions.
#endif

using Count = std::uint64_t;
using Table = std::vector<Count>;

struct Parameters {
    int j, d, e, m, h;
};

class Clipping {
    int j, d, e, m, h, width;
    Table totals;
    // In a prefix of ordinary coordinates, dp[r,s] counts the choices
    // giving minimum distance r and sum s (including the scalar).
    std::vector<Table> dp, suffix, prefix;

    int offset(int r, int s = 0) const { return r * width + s; }

    void extend(int i, int word, int threshold) {
        const int previous = word & 1;
        const int len = e + i * d;
        const int budget = m - h + len;
        const int s_max = std::min(len, m);
        const auto &old = dp[i];
        auto &suf = suffix[i];
        auto &pre = prefix[i];
        for (int r = d; r >= 0; --r) {
            Count cumulative = 0;
            for (int s = 0; s <= s_max; ++s) {
                const auto value = old[offset(r, s)];
                suf[offset(r, s)] = suf[offset(r + 1, s)] + value;
                cumulative += value;
                pre[offset(r, s)] = cumulative;
            }
        }
        // At the last slot the bit used for future pairs is irrelevant.
        // Use the preceding bit so that the last exponent is counted once.
        const bool last = i == j - 1;
        for (int bit = 0; bit <= 1; ++bit) {
            if (last && bit != previous) continue;
            auto &next = dp[i + 1];
            const int u_max = std::min(len + d, m);
            Count accepted = 0;
            for (int r = 0; r <= d; ++r) {
                // A strict drop to r fixes the new exponent. The old
                // minimum must also allow the new pair inequalities.
                const int old_distance = bit == previous ? r : d - r;
                const int least = std::max(r + 1, threshold - old_distance);
                const int exponent = bit ? d - r : r;
                auto *out = next.data() + offset(r);
                if (!last) std::fill_n(out, u_max + 1, Count{0});
                if (least <= d) {
                    const auto *start = suf.data() + offset(least);
                    if (last) {
                        const int s = m - exponent;
                        if (0 <= s && s <= s_max && s + m <= budget)
                            accepted += start[s];
                    } else {
                        const int end = std::min({s_max, u_max - exponent,
                                                   (budget - exponent) / 2});
                        if (budget >= exponent && end >= 0)
                            std::copy_n(start, end + 1, out + exponent);
                    }
                }
                // Otherwise the previous minimum was r. Compute the
                // allowed interval of new distances and then exponents.
                int lo, hi;
                if (bit == previous) {
                    lo = std::max(r, threshold - r);
                    hi = d;
                } else {
                    lo = r;
                    hi = std::min(d, d - threshold + r);
                }
                if (lo > hi) continue;
                int low = bit ? d - hi : lo, high = bit ? d - lo : hi;
                // At any new total u the old total s must satisfy
                // u-high <= s <= u-low and s+u <= m-h+len.
                const auto *sums = pre.data() + offset(r);
                for (int u = last ? m : low; u <= u_max; ++u) {
                    const int from = std::max(0, u - high);
                    const int to = std::min({s_max, u - low, budget - u});
                    if (to < from) break;
                    const Count value = sums[to] - (from ? sums[from - 1] : 0);
                    if (last) accepted += value;
                    else out[u] += value;
                }
            }
            if (last) totals[word] += accepted;
            else extend(i + 1, 2 * word + bit, threshold);
        }
    }

  public:
    explicit Clipping(Parameters p)
        : j(p.j), d(p.d), e(p.e), m(p.m), h(p.h), width(m + 1),
          totals(1 << (j - 1)), dp(j + 1, Table((d + 2) * width)),
          suffix(dp), prefix(dp) {
        assert(2 <= j && j <= 10 && 0 < d && d <= 256 && 0 <= e && e <= 1024);
        assert(0 < h && h <= m && m <= j * d + e);
        // Every prefix total is <= (E+1)(D+1)^j. In a full layer
        // the scalar is determined by the ordinary exponents, so even
        // summing the positive thresholds costs at most 2D(D+1)^j.
        Count bound = std::max(2 * d, e + 1);
        for (int i = 0; i < j; ++i) {
            assert(bound <= std::numeric_limits<Count>::max() / (d + 1));
            bound *= d + 1;
        }
    }

    Table run(Count &dimension) {
        // t=0 checks the number of permitted leading exponents.
        // Positive thresholds give the sum of the clipped orders.
        for (int t = 0; t <= 2 * d; ++t) {
            for (int bit = 0; bit <= 1; ++bit) {
                std::fill(dp[1].begin(), dp[1].end(), 0);
                for (int a = 0; a <= std::min(e, m - h); ++a) {
                    for (int x = 0; x <= d && a + x <= m &&
                                    2 * a + x <= m - h + e; ++x)
                        ++dp[1][offset(bit ? d - x : x, a + x)];
                }
                extend(1, bit, t);
            }
            if (!t) {
                dimension = totals[0];
                for (Count n : totals) assert(n == dimension);
                std::fill(totals.begin(), totals.end(), 0);
            }
        }
        return totals;
    }
};

void brute(Parameters p) {
    const int j = p.j, d = p.d;
    Count dimension = 0;
    const auto clipped = Clipping(p).run(dimension);
    Count expected = 0;
    Table direct(clipped.size());
    int choices = 1;
    for (int i = 0; i < j; ++i) choices *= d + 1;
    for (int code = 0; code < choices; ++code) {
        int v = code, a = p.m;
        std::vector<int> x(j);
        for (auto &z : x) {
            z = v % (d + 1);
            a -= z;
            v /= d + 1;
        }
        if (a < 0 || a > p.e) continue;
        bool ok = a <= p.m - p.h;
        int lead = 2 * a - p.e;
        for (int z : x) {
            ok &= lead + z <= p.m - p.h;
            lead += 2 * z - d;
        }
        if (!ok) continue;
        ++expected;
        for (int w = 0; w < (1 << (j - 1)); ++w) {
            auto bit = [&](int i) { return (w >> (j - 2 - i)) & 1; };
            int best = 2 * d;
            for (int r = 0; r < j; ++r) {
                for (int s = r + 1; s < j; ++s) {
                    const int cost = (bit(r) ? d - x[r] : x[r])
                                   + (bit(s - 1) ? d - x[s] : x[s]);
                    best = std::min(best, cost);
                }
            }
            direct[w] += best;
        }
    }
    assert(expected == dimension && direct == clipped);
}

void check(Parameters p, Count expected) {
    Count n = 0;
    const auto result = Clipping(p).run(n);
    auto it = std::max_element(result.begin(), result.end());
    std::cout << "j " << p.j << " D " << p.d << " E " << p.e
              << " M " << p.m << " h " << p.h << " count " << n
              << " max " << *it << " word " << (it - result.begin()) << '\n';
    assert(*it == expected);
}

int main() {
    brute({3, 3, 4, 5, 2});
    brute({4, 4, 2, 9, 4});
    brute({5, 4, 7, 11, 6});
    brute({6, 2, 4, 7, 5});
    brute({7, 2, 4, 10, 7});
    std::cout << "Direct word comparisons 124\n";
    check({5, 220, 462, 692, 372}, 43328403042169);
    check({6, 180, 348, 640, 378}, 1885980939762957);
    check({7, 60, 114, 242, 150}, 46482925895431);
    check({8, 20, 38, 89, 57}, 148351071231);
}
