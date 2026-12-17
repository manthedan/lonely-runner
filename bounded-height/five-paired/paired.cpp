// Exact paired-count verifier. Counts are encoded as the sum of the
// two six-level components p and q, with p always the larger one.
#include <memory>
#include <deque>
#include <fstream>
#include <map>
#include <tuple>
#include <unordered_map>
#include "single.hpp"
#include "markers.hpp"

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
    Projection(string name, string extra, bool small) {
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
                            if (!extra.empty()) {
                                file >> x >> y;
                                assert(file);
                            }
                            if (!a || !b)
                                continue;
                            // The complementary parent component is used in each term.
                            if (p >= 2) {
                                int c = half(a) + half(b) + h / 2 + p / 2 - (small ? 10 : 11);
                                y = std::max(y, 2 * std::min(5, c) - 1);
                                x = std::max(x, 2 * std::min(half(a), c - (small && !right)) - 1);
                            }
                            if (p && a >= 2 && b >= 2) {
                                int c = a / 2 + b / 2 + half(h) + half(p) - 11;
                                y = std::max(y, 2 * std::min(5, c));
                                x = std::max(x, 2 * std::min(a / 2, c));
                            }
                            assert(0 <= x && x <= a && 0 <= y && y <= 10);
                            bool useful = x > u[4][a][b] || y > d[4][a][b] || tab[a - 1][b].useful ||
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
    const int rate;
    Projection proj;
    High high;
    Low low;
    std::deque<Context> contexts;
    std::map<__int128, int> ids;
    vector<Obligation> queue;
    vector<Node> trie;
    std::unordered_map<long long, int> roots;
    vector<int> neighbors[2][K];
    long long tested = 0;

    Check(const Prices &c, string name, string extra, int r = 0)
        : prices(c), dec(c.dec), W(dec.val), rate(r), proj(name, extra, extra.empty()) {
        if (rate > 0)
            low.init();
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
    void clip(int &p, int &q, int i, int upper) const {
        int k = i % 5, f = pow6[k] * (i < 5 ? 1 : K);
        p -= f * std::max(0, W[i < 5 ? p % K : p / K][k] - half(upper));
        q -= f * std::max(0, W[i < 5 ? q % K : q / K][k] - upper / 2);
    }
    int context(int g, int tag, bool right, const Five &parentB, const Five &u, int p, int q) {
        Context ctx{g, tag, right};
        __int128 id = __int128(tag) << 35;
        for (int i = 0; i < 5; i++) {
            int j = right ? 4 - i : i;
            int a = value(p / K, q / K, i), b = value(p % K, q % K, 4 - i);
            int pair = parentB[4 - 3 * j % 5] * 11 + u[j];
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
        if (rate > 0 && tag >= 100) {
            int i = low.role(tag);
            for (int j = 0; j < 5; j++)
                if (j != i) {
                    clip(p, q, 5 + j, 1);
                    if (value(p % K, q % K, 4 - j) < (g == 1 ? 7 : 9))
                        return;
                }
            if (prices.upper(g, p, q) <= -n)
                return;
        }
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
        if (r + std::max(rate, 0) <= 0)
            return;
        Five a, b;
        for (int i = 0; i < 5; i++) {
            a[i] = value(p / K, q / K, i);
            b[i] = value(p % K, q % K, i);
        }
        int score = 0, role = -1;
        if (rate < 0) {
            score = high.incoming(tag, a, b, r, rate);
            if (r <= 0)
                return;
        }
        bool pending = rate > 0 && tag >= 100;
        if (rate > 0 && tag && !pending && b[0] < tag)
            return;
        if (pending) {
            role = low.role(tag);
            score = low.advance(tag, a[role], b[4 - role]);
            if (score < 0)
                return;
        }
        tested++;
        Five u, d;
        proj.apply(a, b, u, d);
        for (int t = 0; t < ctx.len; t++) {
            int i = ctx.index[t], k = successor(i);
            auto h = proj.fold[ctx.right][ctx.pair[t]][a[i]][b[4 - i]];
            u[2 * i % 5] = std::max(u[2 * i % 5], h.u);
            d[k] = std::max(d[k], h.d);
        }
        bool endpoint = true;
        if (rate > 0 && g == 1) {
            endpoint = a[2] >= 5 && b[2] <= 6;
            for (int i = 0; i < 5; i++)
                if (i != 2 && (a[i] > 1 || b[i] < 7))
                    endpoint = false;
            if (pending && !endpoint)
                return;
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
            if (pending) {
                if (child == 2)
                    return;
                if (g == 3) {
                    if (child == 1 && role != 1)
                        return;
                    assert(child == 1 || child == 3);
                    for (int i = 0; i < 5; i++)
                        if (i != 4 - role && b[i] < 9)
                            return;
                    require(child, P, Q, r, right, b, hits, score);
                } else {
                    assert(g == 1 && role == 2 && child == 3);
                    int e = value(dp, dm, 0);
                    while (e >= 7 && !low.ending(score, e))
                        e--;
                    if (e < 7)
                        return;
                    clip(P, Q, 0, e);
                    require(child, P, Q, r, right, b, hits, 7);
                }
                return;
            }
            int next = rate < 0 ? high.outgoing(tag, score, g, child, a, b) : 0;
            require(child, P, Q, r, right, b, hits, next);
            if (rate <= 0 || !endpoint || child == 2 || (g != 1 && g != 3))
                return;
            // Prepay only on branches completing the designated block.
            for (int i : {0, 1, 2, 4}) {
                if ((g == 1 && i != 2) || (child == 1 && i != 1))
                    continue;
                int x = a[i], y = b[4 - i], k = successor(i), z = lower_start(x, y);
                if (!z)
                    continue;
                bool sparse = true;
                for (int j = 0; j < 5; j++)
                    if (j != i && (a[j] > 1 || b[4 - j] < 9))
                        sparse = false;
                if (!sparse)
                    continue;
                int lower = 2 * z - 1, upper = lower + (x & y & 1);
                if (value(dp, dm, k) < lower)
                    continue;
                int nextTag = g == 1 ? std::max(7, lower) : low.begin(i, x, y, child == 1);
                if (nextTag < 0)
                    continue;
                int X = P, Y = Q;
                clip(X, Y, k + (right ? 5 : 0), upper);
                require(child, X, Y, r + rate, right, b, hits, nextTag);
            }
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
        if (n + loss(p, q) + std::max(0, rate) <= 0 || n + prices.upper(contexts[id].group, p, q) <= 0)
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
        const auto &c = contexts[id];
        if (!rate || (c.group != 1 && c.group != 3))
            return 0;
        int j = -1;
        for (int i = 0; i < 5; i++)
            if (b[i] < 9)
                j = j < 0 ? i : 6;
        long long m = 0;
        if (rate < 0) {
            for (int x : a)
                m = m * 6 + (x <= 1 ? 0 : x < 7 ? 1 : x - 5);
            m = m * 48 + (j < 0 ? 0 : j == 6 ? 47 : 1 + 9 * j + b[j]);
            return 2 * m + (c.group == 1 && b[2] > 5);
        }
        if (j < 0) {
            m = 1;
            for (int x : a)
                m = m * 6 + half(x);
        } else if (j < 5)
            m = 1 + j * 36 + 6 * half(a[4 - j]) + half(b[j]);
        if (c.group == 3 && c.tag > 0 && c.tag < 100)
            m = m * 2 + (b[0] >= c.tag);
        if (c.group == 1) {
            m = m * 2 + (a[2] >= 5);
            for (int j = 0; j < 5; j++)
                if (j != 2)
                    m = m * 2 + (b[j] >= 7);
        }
        if (c.tag >= 100) {
            int i = low.role(c.tag);
            m = m * 121 + 11 * a[i] + b[4 - i];
        }
        return m;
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
    void sources(int g, int i, int a, int b, int p = 0, int q = 0, int j = 0) {
        if (j == 10) {
            test(g, p, q, -prices.upper(g, p, q));
            return;
        }
        int place = pow6[j % 5] * (j >= 5 ? K : 1);
        int first = j < 5 ? 9 : 0, last = j < 5 ? 10 : 1;
        if (j == 5 + i)
            first = last = a;
        if (j == 4 - i)
            first = last = b;
        for (int x = first; x <= last; x++)
            sources(g, i, a, b, p + place * half(x), q + place * (x / 2), j + 1);
    }
    void verify() {
        for (int g = 0; g < groups; g++)
            for (int t = 0; t < 2; t++) {
                for (int x : prices.issues[t % prices.phases][g]) {
                    for (int a : neighbors[t][x / K])
                        for (int b : neighbors[t][x % K]) {
                            int p = t ? a * K + b : x, q = t ? x : a * K + b;
                            test(g, p, q, -prices.upper(g, p, q));
                        }
                }
            }
        if (rate > 0)
            for (int g : {1, 3})
                for (int i : {0, 1, 2, 4}) {
                    if (g == 1 && i != 2)
                        continue;
                    for (int a = 1; a <= 10; a++)
                        for (int b = 1; b <= 10; b++)
                            if (lower_start(a, b))
                                sources(g, i, a, b);
                }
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

void run(const Prices &c, string name, string extra = "", int rate = 0) {
    std::cout << "Testing " << name << std::endl;
    auto test = std::make_unique<Check>(c, name, extra, rate);
    test->verify();
}
} // namespace

int main(int argc, char **argv) {
    assert(argc == 2);
    static const Decode dec(7, 5);
    string family = argv[1];
    if (family == "high") {
        Prices c(dec, "00054", "00054");
        run(c, "middle", "middlefold");
        run(c, "upper1", "upper1fold", -1);
        run(c, "upper2", "upper2fold", -6);
    } else if (family == "low") {
        Prices c(dec, "11154", "00054");
        run(c, "low", "zerofold", 4);
    } else if (family == "plain") {
        Prices c(dec, "11154", "11154");
        for (string prefix : {"001", "010", "100", "111"}) {
            string first = prefix + "54";
            string second = (prefix == "111" ? "000" : prefix) + string("53");
            run(c, first + second);
            if (prefix != "111")
                run(c, first + "00054", "tiltfold");
        }
    } else
        assert(false);
}
