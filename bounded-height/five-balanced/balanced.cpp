// Exact paired-count verifier. Counts are encoded as the sum of the
// two six-level components p and q, with p always the larger one.
#include <memory>
#include <fstream>
#include <unordered_map>
#include "single.hpp"

namespace {
int half(int x) { return (x + 1) / 2; }
int zero_price, unit_price;
int weight(int i) { return i ? unit_price : zero_price; }

struct Projection {
    int u[5][11][11]{}, d[5][11][11]{};
    struct Packed {
        Word u = 0, d = 0;
        void add(Packed y) {
            u |= y.u;
            d |= y.d;
        }
    };
    Packed mask[2][1331][5][11]{};
    // For a sum digit with omission word P,Q, load all local hit bounds.
    explicit Projection(string name) {
        std::ifstream in(name + ".txt");
        for (int i = 0; i < 5; i++)
            for (int a = 0; a <= 10; a++)
                for (int b = 0; b <= 10; b++) {
                    in >> u[i][a][b] >> d[i][a][b];
                    assert(in);
                    assert(0 <= u[i][a][b] && u[i][a][b] <= a && 0 <= d[i][a][b] && d[i][a][b] <= 10);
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
    Projection proj;
    std::unordered_map<long long, int> latest[groups];
    int roots[groups]{};
    vector<Obligation> queue;
    int published = 0;
    vector<Node> trie;
    vector<int> neighbors[2][K];
    long long tested = 0;
    Check(const Prices &c, string name)
        : prices(c), dec(c.dec), W(dec.val), proj(name) {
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
    void require(int g, int p, int q, int n) {
        if (n <= 0 || prices.upper(g, p, q) <= -n)
            return;
        int id = g;
        auto &link = latest[id][static_cast<long long>(p) * N + q];
        if (link && queue[link - 1].n >= n)
            return;
        if (link > published) {
            queue[link - 1].n = n;
            return;
        }
        queue.push_back({id, p, q, n});
        assert(queue.size() < 200000000);
        link = queue.size();
    }
    void test(int id, int p, int q, int need) {
        int g = id;
        int r = loss(p, q) + need;
        if (r <= 0)
            return;
        Five a, b;
        for (int i = 0; i < 5; i++) {
            a[i] = value(p / K, q / K, i);
            b[i] = value(p % K, q % K, i);
        }
        tested++;
        Five u, d;
        proj.apply(a, b, u, d);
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
            require(child, P, Q, r);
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
            assert(r <= 2 * dec.total - dec.price[dp] - dec.price[dm]);
            step(0, true, true);
        }
    }
    int minimum[10]{};
    void start(Obligation o) {
        // Stop the search at a coordinate floor when a single prior
        // obligation covers the entire slab below that floor.
        for (int i = 0; i < 10; i++) {
            int j = i % 5, k = pow6[j] * (i >= 5 ? K : 1);
            int a = W[i >= 5 ? o.p / K : o.p % K][j];
            int b = W[i >= 5 ? o.q / K : o.q % K][j];
            minimum[i] = 0;
            Obligation h = o;
            for (int v = a + b - 1; v >= 0; v--) {
                (v % 2 ? h.q : h.p) -= k;
                if (!keep(h, false)) {
                    minimum[i] = v + 1;
                    break;
                }
            }
        }
        bool inserted = keep(o, true);
        assert(inserted);
        scan(o.context, o.p, o.q, o.n);
    }
    void scan(int id, int p, int q, int n, int first = 0) {
        if (n + loss(p, q) <= 0 || n + prices.upper(id, p, q) <= 0)
            return;
        test(id, p, q, n);
        for (int i = first; i < 10; i++) {
            int j = i % 5, k = pow6[j] * (i >= 5 ? K : 1);
            int a = W[i >= 5 ? p / K : p % K][j], b = W[i >= 5 ? q / K : q % K][j];
            if (a + b <= minimum[i])
                continue;
            if (a == b)
                scan(id, p, q - k, n, i);
            else
                scan(id, p - k, q, n, i);
        }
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
    bool keep(Obligation o, bool insert) {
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
        int &root = roots[o.context];
        if (!root) {
            root = trie.size();
            trie.emplace_back();
        }
        if (dominated(root, 0, o.n, h))
            return false;
        if (!insert)
            return true;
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

        trie.emplace_back();
        for (int begin = 0; begin < (int)queue.size();) {
            int end = published = queue.size();
            vector<std::pair<int, int>> ordered;
            for (int i = begin; i < end; i++) {
                auto h = queue[i];
                if (latest[h.context].at(static_cast<long long>(h.p) * N + h.q) != i + 1)
                    continue;
                ordered.emplace_back(2 * h.n + loss(h.p, h.q), i);
            }
            std::sort(ordered.rbegin(), ordered.rend());
            for (auto [priority, i] : ordered) {
                auto h = queue[i];
                if (keep(h, false))
                    start(h);
            }
            begin = end;
        }
        std::cout << "Verified " << tested << " rows, " << queue.size() << " obligations" << std::endl;
    }
};

} // namespace

int main(int argc, char **argv) {
    assert(argc == 5);
    string first = argv[1], second = argv[2];
    zero_price = std::stoi(argv[3]);
    unit_price = std::stoi(argv[4]);
    assert(0 < unit_price && unit_price <= zero_price && zero_price <= 16);
    static const Decode dec(zero_price, unit_price);
    Prices prices(dec, first, second);
    auto test = std::make_unique<Check>(prices, first);
    test->verify();
}
