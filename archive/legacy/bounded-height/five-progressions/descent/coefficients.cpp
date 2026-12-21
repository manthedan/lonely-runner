// Exact tests for the 01223 profile. Compile as C++17.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;

using Five = array<int, 5>;
using Board = array<Five, 5>;
constexpr Five t = {0, 1, 2, 2, 3};
int mod(int a) { return (a % 5 + 5) % 5; }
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
    ~Node() {
        for (Node *node : child)
            delete node;
    }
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
    int p[25][15] = {};
    p[0][0] = 1;
    int degree = 0;
    for (int i = 0; i < 5; i++)
        for (int s = 0; s < 5; s++)
            for (int v = 0; v < b[i][s]; v++) {
                ++degree;
                for (int j = min(14, degree); j >= 0; j--)
                    for (int k = min(24, degree - j); k >= 0; k--)
                        p[k][j] =
                            (p[k][j] + (k ? i * p[k - 1][j] : 0) + (j ? s * p[k][j - 1] : 0)) %
                            5;
            }
    for (int j = 0; j < 15; j++)
        for (int k = max(0, degree - j - 24); k < 25; k++)
            if (p[k][j])
                return false;
    return true;
}

using Ptr = array<Node *, 5>;
int survivors = 0, countF = 0, countU = 0;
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
    bool U = true, F = true;
    Five n{};
    for (int j = 0; j < 5; j++) {
        for (int s = 0; s < 5; s++) {
            U &= b[j][s] >= t[j];
            n[j] += b[j][s] == 5;
        }
        F &= n[j] >= t[j];
    }
    if (F)
        for (int x = 0; x < 5; x++)
            for (int y = 0; y < 5; y++) {
                bool yes = false;
                for (int i = 0; i < 5; i++)
                    yes |= b[i][(x + i * y) % 5] == 5;
                F &= yes;
            }
    require(U != F);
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
void profiles() {
    make_rows();
    for (auto &r : c)
        r[0] = 1;
    int cases = 0;
    tuples(7, [&](Five r) {
        if (sum(r) > 6)
            return;
        ++cases;
        Five a;
        Ptr start;
        for (int i = 0; i < 5; i++) {
            a[i] = 5 * t[i] + r[i];
            start[i] = &rows[i == 1 || i == 2][a[i]];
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
    cout << cases << " degree profiles, prefix counts";
    for (int d = 1; d <= 5; d++)
        cout << " " << passed[d];
    cout << "\n" << survivors << " row arrays, F " << countF << ", U " << countU << endl;
}

// Any choice of the complete omitted cells allows the unit motif
// modulo 25 outside them. The repeated class uses two distinct cells.
int patterns = 0;
void motif(int i = 1, int omitted = 0) {
    if (i <= 4) {
        for (int w = 0; w < 32; w++) {
            int n = 0, m = omitted;
            for (int s = 0; s < 5; s++)
                if (w >> s & 1) {
                    n++;
                    m |= 1 << (5 * s + i);
                }
            if (n == t[i])
                motif(i + 1, m);
        }
        return;
    }
    patterns++;
    for (int z = 0; z < 25; z += 5)
        for (int u = 1; u < 25; u++)
            if (u % 5) {
                bool ok = true;
                for (int j : {-1, 1, 2, 3, 4})
                    ok &= !(omitted >> ((z + j * u + 25) % 25) & 1);
                if (ok)
                    return;
            }
    require(false);
}
// At T = 0 a floor total cannot have dropped below 5*t_i.
// The loss from rounding five cells is strictly less than five.
int reduced = 0;
void binary(Five a = {}, int i = 0) {
    if (i < 5) {
        for (a[i] = max(0, 5 * t[i] - 4); a[i] <= 5 * t[i] + 6; a[i]++)
            binary(a, i + 1);
        return;
    }
    bool dropped = false;
    for (int j = 0; j < 5; j++)
        dropped |= a[j] < 5 * t[j];
    int added = 0;
    for (int j = 0; j < 5; j++)
        added += max(0, a[j] - 5 * t[j]);
    if (!dropped || added > 6)
        return;
    ++reduced;
    Vec p{1};
    for (int j = 0; j < 5; j++)
        for (int k = 0; k < a[j]; k++)
            for (int l = 24; l > 0; l--)
                p[l] = (p[l] + j * p[l - 1]) % 5;
    bool nonzero = false;
    for (int j = max(0, sum(a) - 24); j <= 24; j++)
        nonzero |= p[j] != 0;
    require(nonzero);
}
int main() {
    binary();
    cout << reduced << " binary reductions" << endl;
    motif();
    cout << patterns << " omitted-cell patterns" << endl;
    profiles();
    cout << "PASS" << endl;
}
