// Exact estimates on the low grid. All residual costs use units of 1/25.
namespace low {
int projection[25], cell[25][5], through[25][5];
void initialize() {
    for (int y = 0; y < 5; y++)
        for (int x = 0; x < 5; x++) {
            int q = 5 * y + x;
            for (int i = 0; i < 5; i++) {
                int j = 5 * i + (x + i * y) % 5;
                projection[q] |= 1 << j;
                cell[q][i] = j;
                through[j][y] = q;
            }
        }
}

// At every low point q, d[q] is a demand on its five projections.
// At single-deficit points single[q], 25 units are also required
// outside the deficient projection. Each horizontal line projects
// bijectively to every row. Points on a line through a fixed cell j
// have pairwise disjoint projections outside j.
bool possible(int L, const int d[25], const bool single[25], int budget) {
    int lower = 0;
    for (int j = 0; j < 25; j++) {
        int z = 0, other = 0, n = 0;
        for (int q : through[j]) {
            if (single[q] && (L >> j & 1))
                other += 25;
            else if (d[q]) {
                z += d[q];
                n++;
            }
        }
        if (other >= budget)
            return false;
        z += other;
        if (z >= budget) {
            if (n < 2)
                return false;
            lower += 12 * (z - budget) / (n - 1);
            if (lower >= 12 * budget)
                return false;
        }
    }
    return true;
}

// Weight nine. First allow deficits in any row. If there is one
// extra subcell, move its cell to row zero and residue zero on this
// low grid only. The two difficult profiles are checked without
// this permutation in the case where no excess occurs.
void nine() {
    int final_count = 0;
    for (int H = 0; H <= 1; H++) {
        int budget = 50 - 25 * H;
        for (int L = 1; L <= all; L++)
            if (!(L & H)) {
                int d[25]{};
                bool single[25]{};
                bool good = true;
                for (int y = 0; y < 5 && good; y++) {
                    int total = 0;
                    for (int q = 5 * y; q < 5 * y + 5; q++)
                        if (!(projection[q] & H)) {
                            int a = bits(projection[q] & L);
                            single[q] = (a == 1);
                            d[q] = a == 1 ? 25 : a ? 10 : 0;
                            total += d[q];
                        }
                    good = total < budget;
                }
                if (!good || !possible(L, d, single, budget))
                    continue;
                ++final_count;
                require(!H);
                for (int i = 0; i < 5; i++)
                    require(bits((L >> (5 * i)) & 31) == 2);
                for (Five w : {Five{1, 1, 2, 3, 2}, Five{1, 2, 2, 2, 2}}) {
                    int largest = 0;
                    for (int y = 0; y < 5; y++) {
                        int total = 0;
                        for (int q = 5 * y; q < 5 * y + 5; q++)
                            if (projection[q] & L) {
                                int known = 0;
                                for (int i = 0; i < 5; i++)
                                    if (!(L >> cell[q][i] & 1))
                                        known += w[i];
                                if (known >= 2)
                                    total += 9 + min(4, known);
                                else
                                    total += 10;
                            }
                        largest = max(largest, total);
                    }
                    require(largest >= budget);
                }
            }
    }
    cout << final_count << " final nonempty deficit patterns at weight nine, all excluded" << endl;
}

struct Demand {
    int mask, cost;
};
using Demands = vector<Demand>;
// The search proposes a nonnegative combination of inequalities,
// with total coefficient on any cell at most D. It uses an
// integer simplex tableau with determinant scaling. The candidate
// is rechecked against the original demands before pruning.
long long simplex = 0;
bool enough(const Demands &A, int B) {
    ++simplex;
    int n = A.size(), rhs = n + 25;
    if (rhs >= 224)
        throw runtime_error("table");
    long long T[25][224], D = 1;
    int base[25], cost[224];
    for (int j = 0; j < rhs; j++)
        cost[j] = j < n ? A[j].cost : 0;
    for (int i = 0; i < 25; i++) {
        for (int j = 0; j < n; j++)
            T[i][j] = (A[j].mask >> i) & 1;
        for (int j = 0; j < 25; j++)
            T[i][n + j] = i == j;
        T[i][rhs] = 1;
        base[i] = n + i;
    }
    while (true) {
        long long obj = 0;
        for (int i = 0; i < 25; i++)
            obj += cost[base[i]] * T[i][rhs];
        if (obj >= D * B) {
            require(D > 0);
            long long load[25]{}, value = 0;
            for (int i = 0; i < 25; i++)
                if (base[i] < n) {
                    auto a = A[base[i]];
                    long long mult = T[i][rhs];
                    require(0 <= mult && mult <= D);
                    value += mult * a.cost;
                    for (int j = 0; j < 25; j++)
                        if (a.mask >> j & 1)
                            load[j] += mult;
                }
            for (auto v : load)
                require(v <= D);
            require(value >= D * B);
            return true;
        }
        int enter = -1;
        for (int j = 0; j < rhs; j++) {
            long long z = cost[j] * D;
            for (int i = 0; i < 25; i++)
                z -= cost[base[i]] * T[i][j];
            if (z > 0) {
                enter = j;
                break;
            }
        }
        if (enter < 0)
            return false;
        int r = -1;
        for (int i = 0; i < 25; i++)
            if (T[i][enter] > 0) {
                if (r < 0)
                    r = i;
                else {
                    long long x = T[i][rhs] * T[r][enter], y = T[r][rhs] * T[i][enter];
                    if (x < y || (x == y && base[i] < base[r]))
                        r = i;
                }
            }
        if (r < 0)
            throw runtime_error("no bound");
        long long pivot = T[r][enter];
        for (int i = 0; i < 25; i++)
            if (i != r) {
                long long a = T[i][enter];
                if (a == 0 && D == pivot)
                    continue;
                for (int j = 0; j <= rhs; j++) {
                    long long q = T[i][j] * pivot - a * T[r][j];
                    if (q % D)
                        throw runtime_error("not integral");
                    T[i][j] = q / D;
                }
            }
        D = pivot;
        base[r] = enter;
    }
}

// A gap in a point with no deficient projection gives 40 units
// in total, and 25 even after deleting any one coordinate.
void gap(Demands &A, int q) {
    A.push_back({projection[q], 40});
    for (int j : cell[q])
        A.push_back({projection[q] ^ (1 << j), 25});
}

long long tests = 0;
vector<Task> tasks;
int H, G, k, budget, h[25];

// Each feasible pattern must contain at least one required point
// on every horizontal line. Branch on putting each candidate point
// into the set of gaps, or keeping it as required.
void expand(Demands &A, int points, int todo, set<int> &choices) {
    if (!todo) {
        choices.insert(points);
        return;
    }
    int q = 0;
    while (!(todo >> q & 1))
        ++q;
    int next = todo ^ (1 << q);
    int left = points ^ (1 << q);
    if (left & (31 << (5 * (q / 5)))) {
        size_t n = A.size();
        gap(A, q);
        if (!enough(A, budget))
            expand(A, left, next, choices);
        A.resize(n);
    }
    expand(A, points, next, choices);
}

void classify(int L) {
    ++tests;
    int d[25], base[25];
    bool single[25];
    int points = 0;
    for (int y = 0; y < 5; y++) {
        int total = 0;
        for (int q = 5 * y; q < 5 * y + 5; q++) {
            int a = bits(projection[q] & L);
            single[q] = (a == 1 && h[q] <= 1);
            int w = 0;
            if (a > 0) {
                w = max(0, 35 - 25 * h[q]);
                if (h[q] <= 1 && 4 - a + h[q] >= 2) {
                    int known = h[q];
                    for (int i = 1; i < 5; i++)
                        if (!(L >> cell[q][i] & 1))
                            known += t[i];
                    w = max(w, 34 + min(4, known) - 25 * h[q]);
                }
            } else if (y == 0 && !h[q])
                w = 40;
            else if (h[q] <= 1)
                points |= 1 << q;
            base[q] = w;
            d[q] = single[q] ? max(w, 25) : w;
            total += d[q];
            if (total >= budget)
                return;
        }
        if (!(points & (31 << (5 * y))))
            return;
    }
    if (!possible(L, d, single, budget))
        return;

    if (!L && k >= 4) {
        // Fewer than 7-k gaps are possible. Those already forced
        // on y=0 consume one position each.
        int required = 0;
        for (int q = 0; q < 5; q++)
            required += h[q] == 0;
        int left = 6 - k - required;
        require(left <= 1);
        if (left == 1) {
            for (int q = 0; q < 25; q++)
                if (points >> q & 1)
                    tasks.push_back({H, G, L, points ^ (1 << q)});
        } else if (left == 0)
            tasks.push_back({H, G, L, points});
        return;
    }

    Demands A;
    for (int q = 0; q < 25; q++) {
        if (q < 5 && !h[q] && !(projection[q] & L))
            gap(A, q);
        else if (base[q])
            A.push_back({projection[q], base[q]});
        if (single[q])
            A.push_back({projection[q] & ~L, 25});
    }
    if (enough(A, budget))
        return;
    set<int> choices;
    expand(A, points, points, choices);
    for (int p : choices) {
        // Ruling out a subset also rules out all its supersets.
        bool smaller = false;
        for (int q = 0; q < 25; q++)
            if ((p >> q & 1) && choices.count(p ^ (1 << q)))
                smaller = true;
        if (!smaller)
            tasks.push_back({H, G, L, p});
    }
}

// Encode one excess in row i by i, none by 5, and two by
// digits 6,...,20 indexing an unordered pair with repetition.
void words(Five f = {}, int x = 0, bool used_pair = false) {
    if (x < 5) {
        for (int i = 0; i <= (used_pair ? 5 : 20); i++) {
            f[x] = i;
            words(f, x + 1, used_pair || i > 5);
        }
        return;
    }
    for (int a = 1; a < 5; a++)
        for (int b = 0; b < 5; b++) {
            Five g;
            for (int j = 0; j < 5; j++)
                g[(a * j + b) % 5] = f[j];
            if (g < f)
                return;
        }
    H = G = 0;
    for (int j = 0; j < 5; j++) {
        if (f[j] < 5)
            H |= 1 << (f[j] * 5 + j);
        else if (f[j] > 5) {
            int z = 6;
            for (int a = 0; a < 5; a++)
                for (int b = a; b < 5; b++)
                    if (z++ == f[j]) {
                        H |= 1 << (5 * a + j);
                        G |= 1 << (5 * b + j);
                    }
        }
    }
    k = bits(H) + bits(G);
    if (!k)
        return;
    budget = 175 - 25 * k;
    for (int q = 0; q < 25; q++)
        h[q] = bits(H & projection[q]) + bits(G & projection[q]);
    int s = all & ~(31 | H | G); // only positive rows can be deficient
    for (int L = s;; L = (L - 1) & s) {
        classify(L);
        if (!L)
            break;
    }
}

vector<Task> eight() {
    // Moving one entry from a deficient row to the row with
    // an excess cannot produce another minimum profile.
    for (int i = 1; i < 5; i++)
        for (int j = 0; j < 5; j++)
            if (i != j) {
                Five p = t;
                p[i]--;
                p[j]++;
                for (int a = 1; a < 5; a++)
                    for (int b = 0; b < 5; b++) {
                        Five q;
                        for (int r = 0; r < 5; r++)
                            q[r] = p[(a * r + b) % 5];
                        require(q != Five{0, 1, 2, 2, 3} && q != Five{0, 1, 3, 3, 1});
                    }
            }
    tasks.clear();
    words();
    return tasks;
}
} // namespace low
