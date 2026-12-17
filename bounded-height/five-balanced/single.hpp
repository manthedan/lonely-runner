// Reuse the six-level count verifier for the local minima and base-six encoding.
#define main original_count_driver
#include "count5.cpp"
#undef main

namespace {
using Cost = std::int16_t;
constexpr int groups = 5;

// No putative upper bound from this stage is trusted without all the
// exceptional states. The final pass clips each update at zero and
// records every state at which clipping is necessary.
struct Component {
    const Decode &dec;
    bool opposite;
    vector<Cost> price[2][groups];
    vector<int> issues[2][groups];

    Component(const Decode &table, string plus, string minus, bool mode) : dec(table), opposite(mode) {
        const Local local(false);
        Five word[2] = {digits(plus), digits(minus)};
        vector<int> cap[2];
        vector<Cost> loss(N);
        for (int t = 0; t < 2; t++) {
            cap[t].resize(N);
            vector<Cost> terminal(N);
            for (int a = 0; a < K; a++) {
                Word grid[5][6]{};
                for (int i = 0; i < 5; i++)
                    for (int j = 0; j < 5; j++)
                        if (i || j) {
                            int q = (i + j) % 5, x = dec.val[a][i];
                            for (int y = 0; y < 6; y++) {
                                int u = local.u[word[t ^ opposite][q]][x][y], d = local.d[word[t][q]][x][y];
                                if (t == 0 && word[0][q] > word[1][q])
                                    d = local.strict[word[0][q]][x][y];
                                grid[j][y] |= ((Word(1) << u) - 1) << (5 * (2 * i % 5));
                                grid[j][y] |= ((Word(1) << d) - 1) << (25 + 5 * ((j + 5 - i) % 5));
                            }
                        }
                auto row = [&](int b, Word value) {
                    int u = dec.encode(value), d = dec.encode(value >> 25), z = a * K + b;
                    cap[t][z] = N - 1 - u * K - d;
                    loss[z] = dec.price[a] + dec.price[b] - dec.total;
                    terminal[z] = std::max(-dec.total, loss[z] - dec.price[d]);
                    assert(terminal[z] <= 0);
                };
                loop<4>(grid, 0, 0, row);
            }
            for (auto &p : price[t])
                p = terminal;
        }
        for (int pass = 1;; pass++) {
            assert(pass <= 500);
            for (int t = 0; t < 2; t++)
                for (auto &p : price[t])
                    close(p);
            bool changed = false;
            for (int t = 0; t < 2; t++) {
                auto &here = price[t];
                auto &next = price[1 - t];
                auto &rev = price[opposite ? t : 1 - t];
                for (auto &v : issues[t])
                    v.clear();
                for (int z = 0; z < N; z++) {
                    int left = cap[t][z], right = (left % K) * K + left / K;
                    int p = K - 1 - dec.twice[z / K], pureL = p * K + left % K, pureR = (left % K) * K + p;
                    auto test = [&](int g, int upper) {
                        int value = loss[z] + upper;
                        if (value > 0) {
                            issues[t][g].push_back(z);
                            value = 0;
                        }
                        if (value > here[g][z]) {
                            here[g][z] = value;
                            changed = true;
                        }
                    };
                    test(0, std::max({next[0][pureL], next[1][pureL], next[2][pureL]}));
                    test(1, next[3][left]);
                    test(2, std::max(next[4][left], rev[4][right]));
                    test(3, std::max({rev[2][right], rev[3][right], rev[1][pureR]}));
                    test(4, rev[0][pureR]);
                }
            }
            if (!changed) {
                std::cout << (opposite ? "Opposite " : "Alternating ") << plus << "/" << minus << " in " << pass << " passes" << std::endl;
                break;
            }
        }
    }
    int upper(int g, int p, int q) const {
        if (opposite) {
            int d = p % K - q % K;
            p -= d;
            q += d;
        }
        return price[0][g][p] + price[1][g][q];
    }
};

struct Prices {
    const Decode &dec;
    Component table[2];
    Prices(const Decode &d, string first, string second)
        : dec(d), table{{d, first, second, false}, {d, first, second, true}} {}
    int upper(int g, int p, int q) const {
        return std::min(table[0].upper(g, p, q), table[1].upper(g, p, q));
    }
};
} // namespace
