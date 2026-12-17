// Exact paired-count verifier. Counts are encoded as the sum of the
// two six-level components p and q, with p always the larger one.
#include <memory>
#include <deque>
#include <fstream>
#include <map>
#include <tuple>
#include <unordered_map>
#include "single.hpp"
#include "runs.hpp"

namespace {
struct Projection {
    int u[5][11][11]{}, d[5][11][11]{};
    struct Values {
        int u, d;
        bool useful;
    };
    Values fold[2][121][11][11]{};
    struct Packed {
        Word u = 0, d = 0;
        void add(Packed y) {
            u |= y.u;
            d |= y.d;
        }
    };
    Packed mask[2][1331][5][11]{};
    // For a sum digit with omission word P,Q, load all local hit bounds.
    Projection(string name, string extra, int e) {
        std::ifstream in(name + ".txt");
        for (int i = 0; i < 5; i++)
            for (int a = 0; a <= 10; a++)
                for (int b = 0; b <= 10; b++) {
                    in >> u[i][a][b] >> d[i][a][b];
                    assert(in);
                    assert(0 <= u[i][a][b] && u[i][a][b] <= a && 0 <= d[i][a][b] && d[i][a][b] <= 10);
                }
        std::ifstream file(extra + ".txt");
        for (int p = 0; p <= 10; p++)
            for (int h = 0; h <= 10; h++)
                for (int right : {1, 0}) {
                    auto &tab = fold[right][p * 11 + h];
                    for (int a = 0; a <= 10; a++)
                        for (int b = 0; b <= 10; b++) {
                            int x = 0, y = 0;
                            {
                                file >> x >> y;
                                assert(file);
                            }
                            if (!a || !b)
                                continue;
                            // The complementary parent component is used in each term.
                            if (p >= 2) {
                                int c = half(a) + half(b) + h / 2 + p / 2 - 10;
                                y = std::max(y, 2 * std::min(5, c) - 1);
                                x = std::max(x, 2 * std::min(half(a), c - (!right)) - 1);
                            }
                            if (p && a >= 2 && b >= 2) {
                                int c = a / 2 + b / 2 + half(h) + half(p) - 11;
                                y = std::max(y, 2 * std::min(5, c));
                                x = std::max(x, 2 * std::min(a / 2, c));
                            }
                            assert(0 <= x && x <= a && 0 <= y && y <= 10);
                            bool useful = x > u[e][a][b] || y > d[e][a][b] || tab[a - 1][b].useful ||
                                          tab[a][b - 1].useful;
                            tab[a][b] = {x, y, useful};
                        }
                }
        for (int t = 0; t < 2; t++)
            for (int key = 0; key < (t ? 121 : 1331); key++)
                for (int i = 0; i < 5; i++)
                    for (int a = 0; a <= 10; a++) {
                        auto &v = mask[t][key][i][a];
                        int b = key;
                        for (int j = 3 * t; j < (t ? 5 : 3); j++, b /= 11)
                            if (i || j) {
                                int f = (i + j) % 5;
                                v.u |= ((Word(1) << u[f][a][b % 11]) - 1) << (10 * (2 * i % 5));
                                v.d |= ((Word(1) << d[f][a][b % 11]) - 1) << (10 * ((5 + j - i) % 5));
                            }
                    }
    }
    void apply(const Five &a, const Five &b, Five &doubles, Five &diff) const {
        Packed v;
        int left = b[0] + 11 * b[1] + 121 * b[2], right = b[3] + 11 * b[4];
        for (int i = 0; i < 5; i++) {
            v.add(mask[0][left][i][a[i]]);
            v.add(mask[1][right][i][a[i]]);
        }
        for (int i = 0; i < 5; i++) {
            doubles[i] = pc((v.u >> (10 * i)) & 1023);
            diff[i] = pc((v.d >> (10 * i)) & 1023);
        }
    }
};

// The retained two-row information and the optional marker state form
// the context of an assertion. The context is fixed under restriction.
struct Context {
    int group, tag = 0;
    bool right = false;
    int len = 0;
    Five index{}, pair{};
    std::unordered_map<long long, int> latest{};
};
struct Obligation {
    int context, p, q, n;
};
struct Node {
    int child[11]{};
    int n = -1, ns = -1;
};
struct Query {
    int digit[10], sum[11]{};
};

struct Check {
    const Prices &prices;
    const Decode &dec;
    const Five *W;
    Runs runs;
    Projection proj;
    std::deque<Context> contexts;
    std::map<__int128, int> ids;
    vector<Obligation> queue;
    vector<Node> trie;
    std::unordered_map<long long, int> roots;
    vector<int> neighbors[2][K];
    long long tested = 0;

    Check(const Prices &c, int e, bool low, string name, string extra)
        : prices(c), dec(c.dec), W(dec.val), runs(e, low), proj(name, extra, e) {
        for (int g = 0; g < 5; g++)
            contexts.push_back(Context{g});
        for (int k = 0; k < K; k++)
            for (int t = 0; t < 2; t++) {
                auto &v = neighbors[t][k];
                v.push_back(k);
                for (int i = 0; i < 5; i++)
                    if (W[k][i] != (t ? 5 : 0)) {
                        int m = v.size();
                        for (int j = 0; j < m; j++)
                            v.push_back(v[j] + (t ? 1 : -1) * pow6[i]);
                    }
            }
    }
    int loss(int p, int q) const {
        return dec.price[p / K] + dec.price[p % K] + dec.price[q / K] + dec.price[q % K] - 2 * dec.total;
    }
    int value(int p, int q, int i) const { return W[p][i] + W[q][i]; }
    int context(int g, int tag, bool right, const Five &parentB, const Five &u, int p, int q) {
        Context ctx{g, tag, right};
        __int128 id = __int128(tag) << 35;
        for (int i = 0; i < 5; i++) {
            int j = right ? runs.partner(i) : i;
            int a = value(p / K, q / K, i), b = value(p % K, q % K, runs.partner(i));
            int pair = parentB[runs.partner(3 * j % 5)] * 11 + u[j];
            if (proj.fold[right][pair][a][b].useful) {
                assert(pair > 0);
                ctx.index[ctx.len] = i;
                ctx.pair[ctx.len++] = pair;
                id |= __int128(pair) << (7 * i);
            }
        }
        if (!id)
            return g;
        int &number = ids[id * 10 + 2 * g + right];
        if (!number) {
            number = contexts.size();
            contexts.push_back(std::move(ctx));
        }
        return number;
    }
    void require(int g, int p, int q, int n, bool right, const Five &parentB, const Five &u, int tag = 0) {
        if (n <= 0 || prices.upper(g, p, q) <= -n)
            return;
        int id = context(g, tag, right, parentB, u, p, q);
        auto &latest = contexts[id].latest[static_cast<long long>(p) * N + q];
        if (latest && queue[latest - 1].n >= n)
            return;
        queue.push_back({id, p, q, n});
        assert(queue.size() < 50000000);
        latest = queue.size();
    }
    void test(int id, int p, int q, int need) {
        auto &ctx = contexts[id];
        int g = ctx.group, tag = ctx.tag;
        int r = loss(p, q) + need;
        if (r <= 0)
            return;
        Five a, b;
        for (int i = 0; i < 5; i++) {
            a[i] = value(p / K, q / K, i);
            b[i] = value(p % K, q % K, i);
        }
        // We need only paths with no complete marked run at this offset.
        if (g == 3 && (tag & 32) && runs.marked(a, b))
            return;
        int next = runs.advance(g, tag, a, b);
        tested++;
        Five u, d;
        proj.apply(a, b, u, d);
        for (int t = 0; t < ctx.len; t++) {
            int i = ctx.index[t], k = runs.next(i);
            auto h = proj.fold[ctx.right][ctx.pair[t]][a[i]][b[runs.partner(i)]];
            u[2 * i % 5] = std::max(u[2 * i % 5], h.u);
            d[k] = std::max(d[k], h.d);
        }
        int up = K - 1, um = K - 1, dp = K - 1, dm = K - 1;
        for (int i = 0; i < 5; i++) {
            up -= pow6[i] * (u[i] / 2);
            um -= pow6[i] * half(u[i]);
            dp -= pow6[i] * (d[i] / 2);
            dm -= pow6[i] * half(d[i]);
        }
        auto step = [&](int child, bool right = false, bool pure = false) {
            int h = pure ? K - 1 - dec.twice[q / K] : up;
            int l = pure ? K - 1 - dec.twice[p / K] : um;
            int P = right ? dp * K + h : h * K + dp, Q = right ? dm * K + l : l * K + dm;
            Five hits = u;
            if (pure)
                for (int i = 0; i < 5; i++)
                    hits[2 * i % 5] = a[i];
            // The block only permits a right edge from group 2.
            int label = (g == 2 && !right) ? 0 : next;
            require(child, P, Q, r, right, b, hits, label);
        };
        if (g == 0) {
            step(0, false, true);
            step(1, false, true);
            step(2, false, true);
        }
        if (g == 1)
            step(3);
        if (g == 2) {
            step(4);
            step(4, true);
        }
        if (g == 3) {
            step(2, true);
            step(3, true);
            step(1, true, true);
        }
        if (g == 4) {
            assert(r + dec.price[dp] + dec.price[dm] <= 2 * dec.total);
            step(0, true, true);
        }
    }
    void scan(int id, int p, int q, int n, int first = 0) {
        if (n + loss(p, q) <= 0 || n + prices.upper(contexts[id].group, p, q) <= 0)
            return;
        test(id, p, q, n);
        for (int i = first; i < 10; i++) {
            int j = i % 5, k = pow6[j] * (i >= 5 ? K : 1);
            int a = W[i >= 5 ? p / K : p % K][j], b = W[i >= 5 ? q / K : q % K][j];
            if (!a)
                continue;
            if (a == b)
                scan(id, p, q - k, n, i);
            else
                scan(id, p - k, q, n, i);
        }
    }
    // Buckets preserve charge conditions under source restriction.
    long long bucket(int id, const Five &a, const Five &b) const {
        int g = contexts[id].group;
        if (!runs.low || g == 4 || g == 2)
            return 0;
        // Under restriction a run cannot acquire any new positive lower
        // test. Keep zero entries fixed so the same holds for zero tests.
        long long code = 0;
        for (int j = 0; j < 5; j++)
            code = 4 * code + 2 * (a[j] == 0) + (b[j] == 0);
        return code;
    }
    static constexpr int order[10] = {5, 0, 1, 6, 3, 8, 2, 7, 4, 9};
    bool dominated(int node, int j, int need, const Query &h) const {
        const Node &v = trie[node];
        if (v.n < need || v.ns < need + h.sum[j])
            return false;
        if (j == 10)
            return true;
        int x = h.digit[j];
        for (int i = x; i <= 10; i++)
            if (v.child[i] && dominated(v.child[i], j + 1, need, h))
                return true;
        for (int i = x - 1; i >= 0; i--) {
            need += weight(order[j] % 5);
            if (need > v.n)
                break;
            if (v.child[i] && dominated(v.child[i], j + 1, need, h))
                return true;
        }
        return false;
    }
    bool keep(Obligation o) {
        Five a, b;
        for (int i = 0; i < 5; i++) {
            a[i] = value(o.p / K, o.q / K, i);
            b[i] = value(o.p % K, o.q % K, i);
        }
        Query h;
        for (int j = 9; j >= 0; j--) {
            int i = order[j], k = i % 5;
            h.digit[j] = (i >= 5 ? a : b)[k];
            h.sum[j] = h.sum[j + 1] + h.digit[j] * weight(k);
        }
        long long m = bucket(o.context, a, b);
        assert(0 <= m && m < 100000000);
        int &root = roots[o.context * 100000000LL + m];
        if (!root) {
            root = trie.size();
            trie.emplace_back();
        }
        if (dominated(root, 0, o.n, h))
            return false;
        int node = root;
        for (int j = 0; j <= 10; j++) {
            trie[node].n = std::max(trie[node].n, o.n);
            trie[node].ns = std::max(trie[node].ns, o.n + h.sum[j]);
            if (j == 10)
                break;
            int d = h.digit[j], child = trie[node].child[d];
            if (!child) {
                child = trie.size();
                trie[node].child[d] = child;
                trie.emplace_back();
            }
            node = child;
        }
        return true;
    }
    // Every near marker receives a stronger bound, including the
    // unrestricted slots of the last signature.
    void initial(int i = 0, int p = 0, int q = 0) {
        if (i == 10) {
            if (prices.upper(3, p, q) > -runs.demand)
                test(3, p, q, runs.demand);
            return;
        }
        char c = runs.marker[i];
        int low = c == 'K' ? 9 : 0, high = c == 'A' ? 1 : 10;
        int place = pow6[i % 5] * (i < 5 ? K : 1);
        for (int x = low; x <= high; x++)
            initial(i + 1, p + place * half(x), q + place * (x / 2));
    }
    void verify() {
        for (int g = 0; g < groups; g++)
            for (const auto &part : prices.table)
                for (int t = 0; t < 2; t++)
                    for (int x : part.issues[t][g]) {
                        int s = t ^ part.opposite;
                        for (int a : neighbors[t][x / K])
                            for (int b : neighbors[s][x % K]) {
                                int p = (t ? a : x / K) * K + (s ? b : x % K);
                                int q = (t ? x / K : a) * K + (s ? x % K : b);
                                int v = prices.upper(g, p, q);
                                if (v == part.upper(g, p, q))
                                    test(g, p, q, -v);
                            }
                    }
        initial();
        trie.emplace_back();
        for (int begin = 0; begin < (int)queue.size();) {
            int end = queue.size();
            vector<std::pair<int, int>> ordered;
            for (int i = begin; i < end; i++) {
                auto h = queue[i];
                if (contexts[h.context].latest.at(static_cast<long long>(h.p) * N + h.q) != i + 1)
                    continue;
                ordered.emplace_back(2 * h.n + loss(h.p, h.q), i);
            }
            std::sort(ordered.rbegin(), ordered.rend());
            for (auto [priority, i] : ordered) {
                auto h = queue[i];
                if (keep(h))
                    scan(h.context, h.p, h.q, h.n);
            }
            begin = end;
        }
        std::cout << "Verified " << tested << " rows, " << queue.size() << " obligations" << std::endl;
    }
};

} // namespace

int main(int argc, char **argv) {
    assert(argc == 2);
    int e = std::stoi(argv[1]);
    assert(2 <= e && e <= 4);
    static const Decode dec(16, 11);
    string first = e == 2 ? "11451" : e == 3 ? "11145" : "11154";
    string second = e == 2 ? "00350" : e == 3 ? "00035" : "00053";
    Prices prices(dec, first, second);
    for (string phase : {"0", "1"}) {
        std::cout << "Checking " << first << " phase " << phase << std::endl;
        auto test = std::make_unique<Check>(prices, e, phase == "0", first + "-" + phase, "fold-" + phase);
        test->verify();
    }
}
