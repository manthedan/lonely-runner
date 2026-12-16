// Full subcell masks, compatibility and packing checks.
namespace masks {
using Word = uint64_t;
long long cases = 0, nodes = 0, ordinary = 0, transversals = 0;
long long direct = 0, permuted = 0, congestion = 0, branched = 0;
int positive[5], npos;
int shift(int w, int d) {
    d = mod(d);
    return ((w << d) | (w >> (5 - d))) & 31;
}

// Each bit in a cell mask represents one full subcell. A cover
// may have the basic row sizes t or one extra full subcell in row i.
array<vector<Five>, 6> options;
void covers(Five w = {}, int i = 0, int extra = 0) {
    if (i < 5) {
        for (w[i] = 0; w[i] < 32; w[i]++) {
            int d = bits(w[i]) - t[i];
            if (d == 0)
                covers(w, i + 1, extra);
            if (d == 1 && extra == 0)
                covers(w, i + 1, i + 1);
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
    options[extra].push_back(w);
}
struct Choice {
    Five cell;
    vector<Five> full;
};
Choice grid[5][5][6]; // [y][x][0 or 1 + extra row]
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
            Five cell;
            Five k;
            for (int i = 0; i < 5; i++) {
                int z = x + slope[i] * y;
                cell[i] = 5 * i + mod(z);
                k[i] = (z - mod(z)) / 5;
            }

            for (int h = 0; h <= 5; h++) {
                auto &g = grid[y][x][h];
                g = {};
                g.cell = cell;
                for (auto w : options[h]) {
                    for (int i = 0; i < 5; i++)
                        w[i] = shift(w[i], k[i]);
                    g.full.push_back(w);
                }
            }
        }
}
bool accepts(const Choice &g, const Five &p, const Cells &v) {
    for (int i = 0; i < 5; i++)
        if (v[g.cell[i]] >= 0 && v[g.cell[i]] != p[i])
            return false;
    return true;
}
Cells use(const Choice &g, const Five &p, Cells v) {
    for (int i = 0; i < 5; i++)
        v[g.cell[i]] = p[i];
    return v;
}

// At level 25 an uncovered grid point requires at least one additional
// unit of forbidden mass. We pack points with disjoint projected slots.
using Projections = array<unsigned, 5>;
Projections lines[625];
void make_lines() {
    for (int y = 0; y < 25; y++)
        for (int x = 0; x < 25; x++)
            for (int i = 0; i < 5; i++)
                lines[25 * y + x][i] = 1u << ((x + slope[i] * y + 50) % 25);
}
bool unpacked(const Projections &taken, const Projections &p) {
    unsigned overlap = 0;
    for (int i = 0; i < 5; i++)
        overlap |= taken[i] & p[i];
    return !overlap;
}

constexpr int target = 47;
// If there is a single collision at a known nonfull slot,
// delete that coordinate from this point before charging.
bool attempt(Projections &taken, const Projections &p, const Projections &known) {
    int mark = -1;
    for (int i = 0; i < 5; i++)
        if (taken[i] & p[i]) {
            if (mark >= 0 || !(known[i] & p[i]))
                return false;
            mark = i;
        }
    for (int i = 0; i < 5; i++)
        if (i != mark)
            taken[i] |= p[i];
    return true;
}
bool pack(const Cells &v, int att) {
    Projections full{}, known{};
    int need = target;
    for (int j = 0; j < 25; j++)
        if (v[j] >= 0) {
            need -= bits(v[j]);
            for (int k = 0; k < 5; k++) {
                unsigned s = 1u << (5 * k + j % 5);
                if (v[j] >> k & 1)
                    full[j / 5] |= s;
                else
                    known[j / 5] |= s;
            }
        }
    if (need <= 0)
        return true;
    Projections taken{};
    int n = 0, left = need;
    const Projections *slots[625];
    for (const auto &p : lines)
        if (unpacked(full, p)) {
            slots[n++] = &p;
            if (attempt(taken, p, known) && !--left) {
                direct++;
                return true;
            }
        }
    uint32_t seed = 1986;
    for (int j = 0; j < att; j++) {
        for (int k = n - 1; k > 0; k--) {
            seed ^= seed << 13;
            seed ^= seed >> 17;
            seed ^= seed << 5;
            swap(slots[k], slots[seed % (k + 1)]);
        }
        taken = {};
        left = need;
        for (int k = 0; k < n; k++)
            if (attempt(taken, *slots[k], known) && !--left) {
                permuted++;
                return true;
            }
    }
    return false;
}

// Repeated-point version. Pick a low-price inequality each time.
// The stopping test is the exact integer congestion inequality.

struct Edge {
    Five slots;
    int mask;
};
int dual(const Cells &v) {
    int need = target;
    for (int a : v)
        if (a >= 0)
            need -= bits(a);
    vector<Edge> arcs;
    for (int y = 0; y < 25; y++)
        for (int x = 0; x < 25; x++) {
            Edge e{};
            bool hit = false;
            for (int i = 0; i < 5; i++) {
                int p = (x + slope[i] * y + 50) % 25;
                e.slots[i] = 25 * i + p;
                int m = v[5 * i + (p % 5)];
                if (m >= 0) {
                    if (m >> (p / 5) & 1)
                        hit = true;
                    e.mask |= 1 << i;
                }
            }
            if (!hit)
                arcs.push_back(e);
        }
    int mx = 0;
    int count[125]{}, price[125];
    for (int iter = 1; iter <= 10000; iter++) {
        int inv = iter <= 512 ? 1 : iter <= 2048 ? 2 : 4;
        for (int i = 0; i < 125; i++)
            price[i] = 1 << max(0, 26 - (mx - count[i]) / inv);
        int best = 2000000000, skip = 0;
        const Edge *pick = nullptr;
        for (const Edge &e : arcs) {
            int score = 0, top = 0, arg = -1;
            for (int i = 0; i < 5; i++) {
                int a = price[e.slots[i]];
                score += a;
                if ((e.mask >> i & 1) && a > top) {
                    top = a;
                    arg = i;
                }
            }
            if (score - top < best) {
                best = score - top;
                skip = arg;
                pick = &e;
            }
        }
        if (!pick)
            return -1;
        for (int i = 0; i < 5; i++)
            if (i != skip)
                mx = max(mx, ++count[pick->slots[i]]);
        if (mx * need <= iter)
            return iter;
    }
    return -1;
}

// An unassigned cell can have any of 32 masks. If necessary,
// try one cell and prove the bound separately for every mask.
bool packed(const Cells &v) {
    if (pack(v, 40))
        return true;
    if (dual(v) > 0) {
        ++congestion;
        return true;
    }
    return false;
}
void verify(Cells v) {
    if (packed(v))
        return;
    ++branched;
    for (int j = 0; j < 25; j++)
        if (v[j] < 0) {
            bool ok = true;
            for (int m = 0; m < 32; m++) {
                v[j] = m;
                if (!packed(v)) {
                    ok = false;
                    break;
                }
            }
            v[j] = -1;
            if (ok)
                return;
        }
    throw runtime_error("packing failed");
}

// Compatibility of the required masks. Cache the possible
// covers as sets of indices packed into 64-bit blocks.
using Block = array<array<Word, 32>, 5>;
struct Domain {
    const Choice *g;
    vector<Block> allowed;
    void build(const Choice &c) {
        g = &c;
        allowed.assign((c.full.size() + 63) / 64, {});
        require(allowed.size() <= 2048);
        for (size_t j = 0; j < c.full.size(); j++)
            for (int i = 0; i < 5; i++)
                allowed[j / 64][i][c.full[j][i]] |= Word(1) << (j % 64);
    }
    int choices(const Cells &v, Word *out) const {
        size_t n = allowed.size();
        if (!n)
            return 0;
        fill_n(out, n, ~Word(0));
        out[n - 1] >>= 64 * n - g->full.size();
        for (int i = 0; i < 5; i++) {
            int p = v[g->cell[i]];
            if (p >= 0)
                for (size_t j = 0; j < n; j++)
                    out[j] &= allowed[j][i][p];
        }
        int count = 0;
        for (size_t j = 0; j < n; j++)
            count += int(bitset<64>(out[j]).count());
        return count;
    }
};
Domain dom[5][5][6];
const Domain *cur[25];
int nq;
Five basecell;

void solve(Cells v, int depth = 0) {
    ++nodes;
    int pick = -1, best = 200000;
    Word selected[2048];
    for (int a = 0; a < nq; a++) {
        auto &d = *cur[a];
        int known = 0;
        for (auto j : d.g->cell)
            known += v[j] >= 0;
        if (!known && int(d.g->full.size()) >= best)
            continue;
        Word b[2048];
        int count = d.choices(v, b);
        if (!count)
            return;
        if (known < 5 && count < best) {
            pick = a;
            best = count;
            copy_n(b, d.allowed.size(), selected);
        }
    }
    if (pick < 0) {
        verify(v);
        return;
    }
    auto &g = *cur[pick]->g;
    if (depth == 0)
        basecell = g.cell;
    for (size_t j = 0; j < cur[pick]->allowed.size(); j++) {
        for (Word b = selected[j]; b; b &= b - 1) {
            int offset = 0;
            while (!(b >> offset & 1))
                ++offset;
            const Five &p = g.full[64 * j + offset];
            if (depth == 0 && (centroid(p[positive[0]]) || centroid(p[positive[1]])))
                continue;
            if (depth == 1) {
                int k = 0;
                while (k < npos && g.cell[positive[k]] == basecell[positive[k]])
                    ++k;
                require(k < npos);
                if (centroid(p[positive[k]]))
                    continue;
            }
            solve(use(g, p, v), depth + 1);
        }
    }
}
void check(const Task &w, int u) {
    Cells v;
    v.fill(-1);
    int extra = w.high | w.doubled;
    for (int j = 0; j < 25; j++)
        if ((!t[j / 5] && !(extra >> j & 1)) || ((w.deficient >> j & 1) && t[j / 5] == 1))
            v[j] = 0;
    nq = 0;
    for (int b = 0; b < 5; b++)
        for (int x = 0; x < 5; x++) {
            if (!(w.points >> (5 * b + x) & 1))
                continue;
            int y = b * u % 5;
            auto &g = grid[y][x][0];
            int z = 0;
            for (int j : g.cell) {
                require(!(w.deficient >> j & 1));
                if (extra >> j & 1) {
                    require(!z && !((w.high & w.doubled) >> j & 1));
                    z = j / 5 + 1;
                }
            }
            cur[nq++] = &dom[y][x][z];
        }
    ++cases;
    solve(v);
}

// Weight-eight ordinary transversals.
Five f;
void primary(Cells v, int todo) {
    if (!todo) {
        ++ordinary;
        verify(v);
        return;
    }
    int pick = -1, best = -1;
    for (int y = 0; y < 5; y++)
        if (todo >> y & 1) {
            int overlap = 0;
            for (int i = 1; i < 5; i++)
                overlap += v[grid[y][f[y]][0].cell[i]] != -1;
            if (overlap > best) {
                pick = y;
                best = overlap;
            }
        }
    const auto &g = grid[pick][f[pick]][0];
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

// Enumerate primary transversals through (0,0) up to translations
// and a common nonzero scalar.
void generate(int y = 1) {
    if (y < 5) {
        for (f[y] = 0; f[y] < 5; f[y]++)
            generate(y + 1);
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
    ++transversals;
    Cells v;
    v.fill(-1);
    primary(v, 31);
}

void run(const vector<Task> &tasks, bool has_transversals) {
    npos = 0;
    for (int j = 0; j < 5; j++)
        if (t[j])
            positive[npos++] = j;
    for (auto &v : options)
        v.clear();
    covers();
    for (int e = 0; e < 5; e++)
        for (int u = 1; u <= 4; u++) {
            init(e, u);
            make_lines();
            for (int y = 0; y < 5; y++)
                for (int x = 0; x < 5; x++)
                    for (int z = 0; z <= 5; z++)
                        dom[y][x][z].build(grid[y][x][z]);
            for (const auto &task : tasks)
                check(task, u);
            if (has_transversals)
                generate();
        }
}
} // namespace masks
