// Exact tests for five-direction covers below size 9.4 M under the descent hypothesis. Compile as
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;

using Five = array<int, 5>;
using Board = array<Five, 5>;
Five t = {};
int pl, pr;

void require(bool ok) {
    if (!ok)
        throw runtime_error("check failed");
}

template <class F> void tuples(int base, F use, Five a = {}, int i = 0) {
    if (i == 5) {
        use(a);
        return;
    }
    for (a[i] = 0; a[i] < base; ++a[i])
        tuples(base, use, a, i + 1);
}
int sum(Five a) { return a[0] + a[1] + a[2] + a[3] + a[4]; }

// All rows of cell counts grouped in a trie by the coefficients of
// Z,...,Z^5 in the polynomial product_s (1+sZ)^b[s].
struct Node {
    Node *child[5]{};
    vector<Five> rows;
};
Node rows[2][26]; // [1] is restricted to least cyclic rotations.
void make_rows() {
    tuples(6, [](Five b) {
        int c[6] = {1};
        bool least = true;
        for (int s = 0; s < 5; s++) {
            for (int k = 0; k < b[s]; k++)
                for (int j = 5; j > 0; j--)
                    c[j] = (c[j] + s * c[j - 1]) % 5;
            Five r = b;
            rotate(r.begin(), r.begin() + s, r.end());
            least &= b <= r;
        }
        for (int canonical = 0; canonical <= least; canonical++) {
            Node *v = &rows[canonical][sum(b)];
            for (int d = 1; d <= 5; d++) {
                Node *&z = v->child[c[d]];
                if (!z)
                    z = new Node;
                v = z;
            }
            v->rows.push_back(b);
        }
    });
}

// Test all coefficients in the ternary box at once.
bool vanishes(const Board &b) {
    // A term of T-degree j and Y-degree k uses indices j+1 and k+1, leaving a zero
    // sentinel row and column in each buffer for the shifts.
    alignas(64) unsigned char p[2][16][32]{};
    p[0][1][1] = 1;
    int d = 0;
    for (int i = 0; i < 5; i++)
        for (int s = 0; s < 5; s++)
            for (int v = 0; v < b[i][s]; v++) {
                auto &in = p[d % 2];
                auto &out = p[1 - d % 2];
                d++;
                for (int j = 1; j <= min(15, d + 1); j++)
                    for (int k = 1; k <= 25; k++)
                        out[j][k] = (in[j][k] + i * in[j][k - 1] + s * in[j - 1][k]) % 5;
            }
    for (int j = 0; j < 15; j++)
        for (int k = max(0, d - j - 24); k < 25; k++)
            if (p[d % 2][j + 1][k + 1])
                return false;
    return true;
}

using Ptr = array<Node *, 5>;
int survivors = 0, countF = 0, countU = 0;

Five canonical(Five p) {
    Five ans = p;
    for (int u = 1; u < 5; u++)
        for (int b = 0; b < 5; b++) {
            Five q{};
            for (int i = 0; i < 5; i++)
                q[i] = p[(i * u + b) % 5];
            ans = min(ans, q);
        }
    return ans;
}
bool minimal(Five w) {
    auto p = canonical(w);
    return p == Five{0, 1, 2, 2, 3} || p == Five{0, 1, 3, 3, 1};
}
int noncover = 0, excluded = 0;
void check_rows(Ptr nodes, Board &b, int i = 0) {
    if (i < 5) {
        for (auto r : nodes[i]->rows) {
            b[i] = r;
            check_rows(nodes, b, i + 1);
        }
        return;
    }
    ++survivors;
    if (!vanishes(b))
        return;
    Five m{}, n{};
    m.fill(5);
    for (int j = 0; j < 5; j++)
        for (int s = 0; s < 5; s++) {
            m[j] = min(m[j], b[j][s]);
            n[j] += b[j][s] == 5;
        }
    // Weight-nine cases of total degree 47 are needed only
    // when at least two full cells have already been specified.
    if (sum(t) == 9 && sum(m) < 9 && sum(n) < 2) {
        int degree = 0;
        for (auto r : b)
            degree += sum(r);
        require(degree == 47);
        ++excluded;
        return;
    }
    bool F = sum(n) == 9 || (sum(n) == 8 && minimal(n));
    bool U = sum(m) == 9 || (sum(m) == 8 && minimal(m));
    require(F != U);
    if (F) {
        bool cover = true;
        for (int x = 0; x < 5; x++)
            for (int y = 0; y < 5; y++) {
                bool yes = false;
                for (int i = 0; i < 5; i++)
                    yes |= b[i][(x + i * y) % 5] == 5;
                cover &= yes;
            }
        if (!cover) {
            ++noncover;
            require(sum(n) == 9);
        }
    }
    for (int i = 0; i < 5; i++)
        if (t[i]) {
            int h = F ? n[i] : m[i];
            require(h >= t[i]);
        }
    countF += F;
    countU += U;
}

// Prefix pruning. A contribution using d_i powers of T from row i
// multiplies the chosen five scalar coefficients by the binary vector
// product_i (X+iY)^(a_i-d_i) inside X,Y degrees below 25.
using Vec = array<int, 25>;
struct Part {
    Five d;
    Vec v;
};
vector<Part> parts[6];
int c[5][6];
int total;
int64_t passed[6]{};
void prefixes(Ptr nodes, int d) {
    if (d == 6) {
        Board b;
        check_rows(nodes, b);
        return;
    }
    Vec fixed{};
    Vec single[5]{};
    for (const auto &p : parts[d]) {
        int i = 0;
        while (i < 5 && p.d[i] != d)
            ++i;
        if (i < 5)
            single[i] = p.v;
        else {
            int q = 1;
            for (int j = 0; j < 5; j++)
                q *= c[j][p.d[j]];
            for (int j = total - d - 24; j < 25; j++)
                fixed[j] += q * p.v[j];
        }
    }
    Ptr next;
    auto extend = [&](auto &self, int i) -> void {
        if (i < 5) {
            for (int s = 0; s < 5; s++)
                if (nodes[i]->child[s]) {
                    c[i][d] = s;
                    next[i] = nodes[i]->child[s];
                    self(self, i + 1);
                }
        } else {
            for (int j = total - d - 24; j < 25; j++) {
                int z = fixed[j];
                for (int k = 0; k < 5; k++)
                    z += single[k][j] * c[k][d];
                if (z % 5)
                    return;
            }
            passed[d]++;
            prefixes(next, d + 1);
        }
    };
    extend(extend, 0);
}
int cases = 0;
void profiles() {
    for (auto &r : c)
        r[0] = 1;

    tuples(8, [&](Five r) {
        int limit = (sum(t) == 8 || t == Five{1, 1, 2, 3, 2} || t == Five{1, 2, 2, 2, 2}) ? 47 : 46;
        if (sum(r) + 5 * sum(t) > limit)
            return;
        for (int i = 0; i < 5; i++)
            if (5 * t[i] + r[i] >= 25)
                return;
        ++cases;
        Five a;
        Ptr start;
        for (int i = 0; i < 5; i++) {
            a[i] = 5 * t[i] + r[i];
            start[i] = &rows[i == pl || i == pr][a[i]];
        }
        total = sum(a);
        for (auto &v : parts)
            v.clear();
        tuples(6, [&](Five d) {
            if (sum(d) > 5)
                return;
            Vec v{1};
            for (int i = 0; i < 5; i++) {
                if (d[i] > a[i])
                    return;
                for (int k = 0; k < a[i] - d[i]; k++)
                    for (int j = 24; j > 0; j--)
                        v[j] = (v[j] + i * v[j - 1]) % 5;
            }
            parts[sum(d)].push_back({d, v});
        });
        prefixes(start, 1);
    });
}

int main() {
    make_rows();
    // Every admissible degree vector dominates a minimum profile
    // or is of sum nine after division by five and rounding down.
    vector<Five> bases;
    tuples(5, [&](Five p) {
        if (sum(p) == 8 && minimal(p))
            bases.push_back(p);
    });
    int binary = 0;
    // At total degree 47 a deficit relative to a prescribed
    // baseline automatically costs too much excess in other rows.
    tuples(25, [&](Five a) {
        if (sum(a) > 46)
            return;
        ++binary;
        Vec v{1};
        for (int i = 0; i < 5; i++)
            for (int d = 0; d < a[i]; d++)
                for (int j = 24; j > 0; j--)
                    v[j] = (v[j] + i * v[j - 1]) % 5;
        for (int j = max(0, sum(a) - 24); j < 25; j++)
            if (v[j])
                return;
        Five q{};
        for (int i = 0; i < 5; i++)
            q[i] = a[i] / 5;
        require(sum(q) == 9 || minimal(q));
        for (auto p : bases) {
            int excess = 0;
            bool deficit = false;
            for (int i = 0; i < 5; i++) {
                excess += max(0, a[i] - 5 * p[i]);
                deficit |= q[i] < p[i];
            }
            require(!deficit || excess > 7);
        }
    });
    cout << binary << " binary profiles, " << bases.size() << " minimum profiles" << endl;
    // Check the ternary polynomial for both minimum orbits, then
    // every new orbit of sum nine except 11124 (handled separately).
    int runs = 0;
    tuples(5, [&](Five p) {
        if (p == Five{1, 1, 1, 2, 4} || canonical(p) != p)
            return;
        if (sum(p) != 9 && !minimal(p))
            return;
        for (auto w : bases)
            if (sum(p) == 9) {
                bool contains = true;
                for (int i = 0; i < 5; i++)
                    contains &= p[i] >= w[i];
                if (contains)
                    return;
            }
        vector<pair<int, int>> order;
        for (int j = 0; j < 5; j++)
            order.push_back({min(p[j], 5 - p[j]), j});
        sort(order.rbegin(), order.rend());
        pl = order[0].second;
        pr = order[1].second;
        t = p;
        profiles();
        ++runs;
    });
    cout << runs << " row orbits, " << cases << " degree profiles, prefix counts";
    for (int d = 1; d <= 5; d++)
        cout << " " << passed[d];
    cout << endl << survivors << " row arrays, F " << countF << ", U " << countU;
    cout << ", noncovering F " << noncover << ", outside conditional range " << excluded << endl
         << "PASS" << endl;
}
