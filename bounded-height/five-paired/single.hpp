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
struct Prices {
    const Decode &dec;
    int phases;
    vector<Cost> price[2][groups];
    vector<int> issues[2][groups];

    Prices(const Decode &table, string plus, string minus) : dec(table), phases(1 + (plus != minus)) {
        const Local local(false);
        Five word[2] = {digits(plus), digits(minus)};
        vector<int> cap[2];
        vector<Cost> loss(N);
        for (int t = 0; t < phases; t++) {
            cap[t].resize(N);
            vector<Cost> terminal(N);
            for (int a = 0; a < K; a++) {
                Word grid[5][6]{};
                for (int i = 0; i < 5; i++)
                    for (int j = 0; j < 5; j++)
                        if (i || j) {
                            int f = word[t][(i + j) % 5], x = dec.val[a][i];
                            for (int y = 0; y < 6; y++) {
                                int u = local.u[f][x][y], d = local.d[f][x][y];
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
            for (int t = 0; t < phases; t++)
                for (auto &p : price[t])
                    close(p);
            bool changed = false;
            for (int t = 0; t < phases; t++) {
                auto &here = price[t];
                auto &next = price[phases - 1 - t];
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
                    test(2, std::max(next[4][left], next[4][right]));
                    test(3, std::max({next[2][right], next[3][right], next[1][pureR]}));
                    test(4, next[0][pureR]);
                }
            }
            if (!changed) {
                std::cout << "Clipped " << plus << "/" << minus << " in " << pass << " passes" << std::endl;
                break;
            }
        }
    }
    int upper(int g, int p, int q) const { return price[0][g][p] + price[phases - 1][g][q]; }
};
} // namespace
