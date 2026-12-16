// Exact tests on two nested grids for profile 01223.
#include <algorithm>
#include <array>
#include <bitset>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using namespace std;
using Five = array<int, 5>;
using Cells = array<int, 25>;
constexpr Five t = {0, 1, 2, 2, 3};
void require(bool ok) {
    if (!ok)
        throw runtime_error("check failed");
}
int mod(int x) { return (x % 5 + 5) % 5; }
int bits(int x) { return static_cast<int>(bitset<32>(x).count()); }
int shift(int w, int d) {
    d = mod(d);
    return ((w << d) | (w >> (5 - d))) & 31;
}

// A five-bit mask encodes a set of residues. Generate all masks
// of the required sizes that cover the 5 by 5 child grid.
vector<Five> basic, extended;
void covers(Five w = {}, int i = 0, int extra = 0) {
    if (i < 5) {
        for (w[i] = 0; w[i] < 32; w[i]++) {
            int added = bits(w[i]) - t[i];
            if (added >= 0 && extra + added <= 1)
                covers(w, i + 1, extra + added);
        }
        return;
    }
    for (int y = 0; y < 5; y++) {
        int covered = 0;
        for (int j = 0; j < 5; j++)
            covered |= shift(w[j], -j * y);
        if (covered != 31)
            return;
    }
    if (!extra)
        basic.push_back(w);
    extended.push_back(w);
}
struct Choice {
    Five cell;
    vector<Five> full;
    vector<Five> all;
};
Choice grid[5][5]; // [y][x]
Five slope;
int centroid(int w) {
    require(bits(w) > 0 && bits(w) < 5);
    int s = 0;
    for (int j = 0; j < 5; j++)
        if (w >> j & 1)
            s += j;
    for (int b = 0; b < 5; b++)
        if (mod(bits(w) * b - s) == 0)
            return b;
    throw runtime_error("no centroid");
}
// Translate each child cover back into the original cells by its
// carries. Masks equal exactly when they encode the same full subcells.
void init(int e, int u) {
    for (int j = e - 2; j <= e + 2; j++)
        slope[mod(j * u)] = j;
    for (int y = 0; y < 5; y++)
        for (int x = 0; x < 5; x++) {
            auto &g = grid[y][x];
            g = {};
            Five k;
            for (int i = 0; i < 5; i++) {
                int z = x + slope[i] * y;
                g.cell[i] = 5 * i + mod(z);
                k[i] = (z - mod(z)) / 5;
            }
            for (auto w : basic) {
                for (int i = 0; i < 5; i++)
                    w[i] = shift(w[i], k[i]);
                g.full.push_back(w);
            }
            for (auto w : extended) {
                for (int i = 0; i < 5; i++)
                    w[i] = shift(w[i], k[i]);
                g.all.push_back(w);
            }
        }
}

// At level 25 an uncovered grid point requires at least one additional
// unit of forbidden mass. We pack points with disjoint projected slots.
using Projections = array<unsigned, 5>;
Projections lines[625];
void make_lines() {
    for (int y = 0; y < 25; y++)
        for (int x = 0; x < 25; x++)
            for (int i = 0; i < 5; i++)
                lines[25 * y + x][i] = 1u << ((x + slope[i] * y + 25) % 25);
}
bool unpacked(const Projections &taken, const Projections &p) {
    unsigned overlap = 0;
    for (int i = 0; i < 5; i++)
        overlap |= taken[i] & p[i];
    return !overlap;
}
void take(Projections &taken, const Projections &p) {
    for (int i = 0; i < 5; i++)
        taken[i] |= p[i];
}
long long tries[5]{};
bool pack(const Cells &v, int attempts) {
    Projections full{};
    int need = 45;
    for (int j = 0; j < 25; j++)
        if (v[j] > 0) {
            need -= bits(v[j]);
            for (int k = 0; k < 5; k++)
                if (v[j] >> k & 1)
                    full[j / 5] |= 1u << (5 * k + j % 5);
        }
    if (need <= 0)
        return true;
    Projections taken = full;
    int n = 0, left = need;
    const Projections *slots[625];
    for (const auto &p : lines)
        if (unpacked(full, p)) {
            slots[n++] = &p;
            if (unpacked(taken, p)) {
                take(taken, p);
                if (!--left) {
                    tries[0]++;
                    return true;
                }
            }
        }
    if (attempts == 0 || n < need)
        return false;
    // Shuffling affects only the order in which a witness is sought.
    uint32_t seed = 1986;
    for (int j = 0; j < attempts; j++) {
        for (int k = n - 1; k > 0; k--) {
            seed ^= seed << 13;
            seed ^= seed >> 17;
            seed ^= seed << 5;
            swap(slots[k], slots[seed % (k + 1)]);
        }
        taken = full;
        left = need;
        for (int k = 0; k < n; k++)
            if (unpacked(taken, *slots[k])) {
                take(taken, *slots[k]);
                if (!--left) {
                    tries[j == 0 ? 1 : j < 10 ? 2 : 3]++;
                    return true;
                }
            }
    }
    tries[4]++;
    return false;
}

Five f;
long long primaries = 0, terminal = 0, inconsistent = 0, errors = 0;
bool accepts(const Choice &g, const Five &row, const Cells &v) {
    for (int i = 0; i < 5; i++)
        if (v[g.cell[i]] >= 0 && v[g.cell[i]] != row[i])
            return false;
    return true;
}
Cells use(const Choice &g, const Five &row, Cells v) {
    for (int i = 0; i < 5; i++)
        v[g.cell[i]] = row[i];
    return v;
}
// Additional contradiction. Ten incidences at cost >= 5/4 and congestion
// at most three consume >4 units outside one already known extra cell.
bool ten(const vector<Five> &points, Cells &used, int count = 0, int start = 0) {
    if (count == 10)
        return true;
    for (size_t j = start; j < points.size(); j++) {
        bool ok = true;
        for (int b : points[j])
            if (used[b] == 3)
                ok = false;
        if (ok) {
            for (int b : points[j])
                ++used[b];
            if (ten(points, used, count + 1, j))
                return true;
            for (int b : points[j])
                --used[b];
        }
    }
    return false;
}
bool congested(const Cells &v) {
    Cells primary{};
    for (int y = 0; y < 5; y++)
        for (int b : grid[y][f[y]].cell)
            primary[b] = 1;
    for (int extra = 0; extra < 25; extra++)
        if (v[extra] >= 0 && bits(v[extra]) > t[extra / 5]) {
            vector<Five> points;
            for (int y = 0; y < 5; y++)
                for (int x = 0; x < 5; x++) {
                    const auto &g = grid[y][x];
                    if (g.cell[extra / 5] == extra)
                        continue;
                    bool shared = false;
                    for (int i = 2; i < 5; i++)
                        shared |= primary[g.cell[i]] != 0;
                    if (!shared)
                        continue;
                    bool possible = false;
                    for (const auto &row : g.all)
                        if (accepts(g, row, v)) {
                            possible = true;
                            break;
                        }
                    if (!possible)
                        points.push_back(g.cell);
                }
            Cells used{};
            if (ten(points, used))
                return true;
        }
    return false;
}
// For each required line choose one secondary point with its extended
// cover. Skip a line whose condition is already witnessed. A coordinate
// value of -1 denotes an unassigned cell.
void secondary(Cells v, int todo) {
    if (!todo) {
        terminal++;
        if (!pack(v, 2048) && !congested(v)) {
            errors++;
            if (errors <= 10) {
                cerr << "fail ";
                for (int q : f)
                    cerr << q;
                cerr << " ";
                for (int s : v)
                    cerr << s << ",";
                cerr << "\n";
            }
        }
        return;
    }
    int pick = -1, best = 5000;
    for (int y = 0; y < 5; y++)
        if (todo >> y & 1) {
            int count = 0;
            for (int x = 0; x < 5; x++)
                if (x != f[y]) {
                    const auto &g = grid[y][x];
                    bool fixed = true;
                    for (int j : g.cell)
                        if (v[j] == -1)
                            fixed = false;
                    for (const auto &p : g.all)
                        if (accepts(g, p, v)) {
                            if (fixed) {
                                secondary(v, todo ^ (1 << y));
                                return;
                            }
                            ++count;
                        }
                }
            if (!count) {
                inconsistent++;
                return;
            }
            if (count < best) {
                pick = y;
                best = count;
            }
        }
    require(pick >= 0);
    for (int x = 0; x < 5; x++)
        if (x != f[pick]) {
            const auto &g = grid[pick][x];
            for (const auto &p : g.all)
                if (accepts(g, p, v))
                    secondary(use(g, p, v), todo ^ (1 << pick));
        }
}
// Choose an ordinary cover at each primary point. If direct packing
// fails, retain only lines on which every nonprimary point shares a
// coordinate of index 2, 3 or 4 with at least one primary point.
void primary(Cells v, int todo) {
    if (!todo) {
        ++primaries;
        if (pack(v, 0))
            return;
        int need = 31;
        for (int y = 0; y < 5; y++)
            for (int x = 0; x < 5; x++)
                if (x != f[y]) {
                    bool shares = false;
                    for (int i = 2; i < 5; i++)
                        shares |= v[grid[y][x].cell[i]] != -1;
                    if (!shares)
                        need &= ~(1 << y);
                }
        secondary(v, need);
        return;
    }
    int pick = -1, best = -1;
    for (int y = 0; y < 5; y++)
        if (todo >> y & 1) {
            int overlap = 0;
            for (int i = 1; i < 5; i++)
                overlap += v[grid[y][f[y]].cell[i]] != -1;
            if (overlap > best) {
                pick = y;
                best = overlap;
            }
        }
    const auto &g = grid[pick][f[pick]];
    for (const auto &p : g.full)
        if (accepts(g, p, v)) {
            // Normalize by translations and then a common dilation.
            if (todo == 31 && (centroid(p[1]) || centroid(p[2])))
                continue;
            if (todo == 30) {
                int j = 1;
                while (j < 5 && g.cell[j] % 5 == 0)
                    j++;
                require(j < 5);
                if (centroid(p[j]))
                    continue;
            }
            primary(use(g, p, v), todo ^ (1 << pick));
        }
}
int ntrans = 0;
// Enumerate primary transversals through (0,0) up to translations
// and a common nonzero scalar.
void transversals(int y = 1) {
    if (y < 5) {
        for (f[y] = 0; f[y] < 5; f[y]++)
            transversals(y + 1);
        return;
    }
    for (int a = 1; a < 5; a++)
        for (int b = 0; b < 5; b++) {
            Five g;
            for (int i = 0; i < 5; i++)
                g[mod(a * (i - b))] = mod(a * (f[i] - f[b]));
            if (g < f)
                return;
        }
    ++ntrans;
    Cells v;
    v.fill(-1);
    primary(v, 31);
}
int main() {
    covers();
    cout << basic.size() << " ordinary covers, " << extended.size() << " extended\n";
    require(basic.size() == 50 && extended.size() == 1200);
    for (int e = 1; e <= 2; e++)
        for (int u = 1; u <= 4; u++) {
            init(e, u);
            make_lines();
            transversals();
        }
    cout << ntrans << " normalized transversals, " << primaries << " primary assignments\n";
    cout << terminal << " terminal branches, " << inconsistent << " inconsistent branches\n";
    cout << tries[0] << " direct packings, " << tries[1] + tries[2] + tries[3]
         << " reordered packings, " << tries[4] << " congestion tests\n";
    require(!errors);
    cout << "PASS" << endl;
}
