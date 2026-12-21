// Exact polynomial checks extending the global return-pair inequalities.
// Requires C++17 and signed 128-bit integers. No floating point.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <map>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

namespace {
using std::array;
using std::max;
using std::min;
using std::runtime_error;
using std::string;
using std::vector;
using Z = __int128_t;
using I = std::int64_t;
constexpr I D = 100000000;     // Certificate scale
constexpr I S = 1000000000000; // Directed fixed point
constexpr I cap = 1000000;
constexpr int axes = 6;
using Index = array<int, axes>;
// Axis order q,g,b,d,Delta,m with k=qg. First coordinate fastest.
constexpr Index deg = {3, 3, 3, 2, 3, 4};
constexpr Index stride = {1, 4, 16, 64, 192, 768};
constexpr int size = 3840, small = 64;

I narrow(Z x) {
    if (x > std::numeric_limits<I>::max() || x < std::numeric_limits<I>::min())
        throw runtime_error("overflow");
    return static_cast<I>(x);
}
I lower(Z x, I d) {
    return narrow(x / d - (x % d < 0));
}
struct Range {
    I a, b;
};
Range operator+(Range x, Range y) {
    return {narrow(Z(x.a) + y.a), narrow(Z(x.b) + y.b)};
}
Range operator-(Range x) {
    return {narrow(-Z(x.b)), narrow(-Z(x.a))};
}

Range operator*(Range x, Range y) {
    array<Z, 4> a{Z(x.a) * y.a, Z(x.a) * y.b, Z(x.b) * y.a, Z(x.b) * y.b};
    return {lower(*std::min_element(a.begin(), a.end()), S),
            narrow(-Z(lower(-*std::max_element(a.begin(), a.end()), S)))};
}
struct Poly {
    std::map<Index, Range> terms;
    Poly() = default;
    Poly(I n) {
        if (n) {
            I a = narrow(Z(n) * S);
            terms[{}] = {a, a};
        }
    }
};

Poly rat(I n, I d) {
    Poly p;
    p.terms[{}] = {lower(Z(n) * S, d), narrow(-Z(lower(-Z(n) * S, d)))};
    return p;
}
Poly variable(int axis) {
    Index i{};
    i[axis] = 1;
    Poly p;
    p.terms[i] = {S, S};
    return p;
}
Poly operator+(Poly p, const Poly &q) {
    for (const auto &[i, x] : q.terms) p.terms[i] = p.terms[i] + x;
    return p;
}
Poly operator-(Poly p) {
    for (auto &[i, x] : p.terms) x = -x;
    return p;
}
Poly operator-(Poly p, const Poly &q) {
    return p + (-q);
}
Poly operator*(const Poly &p, const Poly &q) {
    Poly r;
    for (const auto &[i, x] : p.terms) {
        for (const auto &[j, y] : q.terms) {
            Index k{};
            for (int a = 0; a < axes; ++a) k[a] = i[a] + j[a];
            r.terms[k] = r.terms[k] + x * y;
        }
    }
    return r;
}
Poly sq(const Poly &a) { return a * a; }
Poly cube(const Poly &a) { return sq(a) * a; }

constexpr int choose[5][5] = {
    {1}, {1, 1}, {1, 2, 1}, {1, 3, 3, 1}, {1, 4, 6, 4, 1}
};
using Tensor = vector<I>;

// Powers on [0,1] are nonnegative, so from here on only lower
// controls are required. Every change of basis uses positive weights.
Tensor controls(const Poly &p, int length) {
    Tensor c(length);
    for (const auto &[i, x] : p.terms) {
        int j = 0;
        for (int a = 0; a < axes; ++a) {
            if (i[a] > deg[a]) throw runtime_error("degree");
            j += i[a] * stride[a];
        }
        if (j >= length) throw runtime_error("unwanted variable");
        c[j] = x.a;
    }
    for (int a = 0; a < axes && stride[a] < length; ++a) {
        int n = deg[a], step = stride[a], block = step * (n + 1);
        for (int start = 0; start < length; start += block) {
            for (int j = start; j < start + step; ++j) {
                for (int i = n; i > 0; --i) {
                    Z u = 0;
                    for (int k = 0; k <= i; ++k) {
                        u += Z(c[j + step * k]) * choose[i][k] * (12 / choose[n][k]);
                    }
                    c[j + step * i] = lower(u, 12);
                }
            }
        }
    }
    return c;
}
struct Input {
    array<I, 9> box;
    array<array<I, 6>, 6> z;
    array<I, 77> prices;
    vector<array<I, 7>> active;
};
struct Data {
    vector<Tensor> global;
    array<Tensor, 2> mesh;
    array<array<Tensor, 2>, 2> impulse;
};

using Word = vector<int>;
void words(vector<Word> &out, Word w, int n) {
    if (int(w.size()) == n) {
        if (n == 3 && (w.front() >= 3 || w.back() < 3)) return;
        Word image = w;
        for (int &i : image) i = Index{0, 2, 1, 3, 5, 4}[i];
        std::sort(image.begin(), image.end());
        if (w <= image) out.push_back(w);
        return;
    }
    for (int i = w.empty() ? 0 : w.back(); i < 6; ++i) {
        w.push_back(i);
        words(out, w, n);
        w.pop_back();
    }
}

template<size_t n>
array<Poly, n> scale(const array<I, n> &v) {
    array<Poly, n> out;
    for (size_t i = 0; i < n; ++i) out[i] = rat(v[i], D);
    return out;
}
template<size_t n>
Poly dot(const array<Poly, n> &v, const array<Poly, n> &w) {
    Poly p;
    for (size_t j = 0; j < n; ++j) p = p + v[j] * w[j];
    return p;
}

Data generate(const Input &in) {
    auto a = scale(in.box);
    auto R = scale(in.prices);
    Poly x = variable(5), y = variable(2);
    Poly m = a[0] + x * (a[1] - a[0]);
    Poly b = a[2] + y * (a[3] - a[2]);
    Poly d = a[4] + variable(3) * (a[5] - a[4]);
    Poly gap = a[6] + variable(4) * (a[7] - a[6]);
    Poly ref = a[8];

    Poly q = variable(0), g = rat(3, 5) * variable(1), k = q * g;
    Poly t = 2 - m - gap, r = t - g, f = d - g;
    Poly s = rat(1, 5) - b, u = s - b, u0 = u - k, s0 = s - k;
    Poly A = 1 - g - k;
    auto half = rat(1, 2);
    if (in.box[0] == in.box[1]) x = Poly{};
    if (in.box[2] == in.box[3]) y = Poly{};
    array<Poly, 6> wt{}, z{};
    int i = 0;
    for (auto h : {sq(1 - x), 2 * x * (1 - x), sq(x)}) {
        wt[i++] = h * (1 - y);
        wt[i++] = h * y;
    }
    for (int j = 0; j < 6; ++j) {
        for (int v = 0; v < 6; ++v) {
            z[j] = z[j] + wt[v] * rat(in.z[v][j], D);
        }
    }
    Poly base = dot<6>(z, {1, t, sq(t) - sq(g), d,
                         (t - ref) * d - sq(g), sq(d) - sq(g)});
    base = base + R[0] * sq(m) * t - cube(2 - t) + 6 * (m - 1) * gap;
    vector<Word> terms;
    for (int n = 0; n <= 3; ++n) words(terms, {}, n);
    if (terms.size() != 38) throw runtime_error("terms");
    array<Poly, 6> mu{m - b, b, b, t - u, u, u};
    array<Poly, 6> loss{m - b, b, b, g - k, k, k};

    for (int j = 0; j < 38; ++j) {
        int structural = 0;
        Poly product = 1, subtract = 1;
        for (int l : terms[j]) {
            structural += (l >= 3);
            product = product * mu[l];
            subtract = subtract * loss[l];
        }
        if (structural == 2) product = product - subtract;
        base = base + R[1 + j] * product;
    }
    if (in.prices[60] < -D) throw runtime_error("c > 1");
    for (int j = 60; j < 77; ++j)
        if (in.prices[j] > 0) throw runtime_error("price sign");
    base = base + R[60] * (cube(r) + 3 * g * sq(r));
    // Pi squared upper bound proved by return-pairs/check_global.py.
    constexpr int gamma[] = {5, 8, 11, 14, 17, 20, 24, 30, 40, 50, 60, 80, 100};
    for (int j = 0; j < 13; ++j) {
        base = base + R[61 + j] * cube(rat(gamma[j], 200))
                       * rat(9869605, 12000000) * sq(r);
    }
    Data out;
    auto L = 1 - half * r + rat(1, 12) * (f + sq(r - half));
    for (int j = 0; j < 2; ++j) {
        auto h = rat(j == 0 ? 7 : 11, 5);
        auto mult = R[74 + j] * b;
        base = base + mult * (k * L * (1 - half * b) + g * (half * h * b + u0));
        out.impulse[j][0] = controls(mult * half * A * u0, small);
        out.impulse[j][1] = controls(mult * (2 * h - 1) * (b + A * u0) * u0, small);
    }

    auto mm = half * sq(s0) * (1 + 2 * k);
    out.mesh[0] = controls(R[76] * (mm + g * sq(s0)), small);
    out.mesh[1] = controls(R[76] * (half * sq(s0) * (1 - k) + 2 * k * s0), small);
    out.global.push_back(controls(base, size));
    auto old = dot<6>(z, {1, 1 + r, 2 * r + sq(r), 1 + f,
                        r - ref + (1 + r - ref) * f, 2 * f + sq(f)});
    for (const auto &row : in.active) {
        Poly fresh = dot<7>(scale(row), {1, m, sq(m), r, sq(r), m * r, m * sq(r)});
        out.global.push_back(controls(base + g * (fresh - old), size));
    }
    return out;
}

I get(std::istream &src) {
    I n;
    if (!(src >> n) || n < -cap * D || n > cap * D) throw runtime_error("input");
    return n;
}
template<size_t n>
void readrow(std::istream &src, array<I, n> &a) {
    for (auto &x : a) x = get(src);
}
Input read(std::istream &src, std::istream &supp) {
    Input in;
    if (get(src) != 16 || get(src) != 48) throw runtime_error("caps");
    I selectors = get(src);
    if (selectors < 1 || selectors > 1000) throw runtime_error("selectors");
    readrow(src, in.box);
    for (auto &z : in.z) readrow(src, z);
    readrow(src, in.prices);
    for (int i = 0; i < 19 * selectors; ++i) (void)get(src);
    I n = get(supp);
    if (n < 0 || n > 32) throw runtime_error("supplement");
    in.active.resize(n);
    for (auto &v : in.active) readrow(supp, v);
    return in;
}

using Domain = array<Range, axes>;
Domain domain(const Input &in) {
    const auto &v = in.box;
    auto arc = [&](int j) {
        auto lo = narrow(Z(v[j]) * (S / D));
        auto hi = narrow(Z(v[j + 1]) * (S / D));
        if (lo < 0 || hi > 2 * S || lo > hi) throw runtime_error("box");
        return Range{lo, hi};
    };
    return {Range{0, S}, Range{0, 3 * S / 5}, arc(2), arc(4), arc(6), arc(0)};
}
bool empty(const Domain &box) {
    auto [q, g, b, d, gap, m] = box;
    auto k = q * g;
    I tmax = 2 * S - m.a - gap.a;
    I umin = S / 5 - 2 * b.b, umax = S / 5 - 2 * b.a;
    return 9 * tmax < 5 * S || tmax < d.a || d.b < g.a ||
           g.a + k.a > S || k.a > umax || tmax - g.a < umin - k.b;
}

void halve(Tensor &c, int axis, bool right) {
    const int n = deg[axis], step = stride[axis], block = step * (n + 1);
    if (step >= int(c.size())) return;
    for (int start = 0; start < int(c.size()); start += block) {
        for (int j = start; j < start + step; ++j) {
            I r[5];
            int s = right ? -step : step;
            int base = right ? j + n * step : j;
            for (int k = 0; k <= n; ++k) r[k] = c[base + k * s];
            for (int i = 1; i <= n; ++i) {
                for (int k = n; k >= i; --k)
                    r[k] = lower(Z(r[k]) + r[k - 1], 2);

                c[base + i * s] = r[i];
            }
        }
    }
}
void halve(Data &data, Domain &box, int axis, bool right) {
    auto &r = box[axis];
    I mid = r.a + r.b;
    if (right) r.a = mid / 2;
    else r.b = (mid + 1) / 2;
    for (auto &g : data.global) halve(g, axis, right);
    for (auto &g : data.mesh) halve(g, axis, right);
    for (auto &h : data.impulse)
        for (auto &g : h) halve(g, axis, right);
}

struct Trial {
    I margin;
    int at, v, w;
};
I imp(const Data &p, int j) {
    auto at = [&](int k) { return min(p.impulse[k][0][j], p.impulse[k][1][j]); };
    return narrow(Z(at(0)) + at(1));
}
Trial test(const Data &p) {
    I a[2][small];
    for (int w = 0; w < 2; ++w)
        for (int j = 0; j < small; ++j)
            a[w][j] = narrow(Z(p.mesh[w][j]) + imp(p, j));
    Trial best{std::numeric_limits<I>::min(), -1, -1, -1};
    for (int v = 0; v < int(p.global.size()); ++v) {
        I val[small];
        int idx[small];
        const auto &g = p.global[v];
        for (int j = 0; j < small; ++j) {
            val[j] = g[j];
            idx[j] = j;
        }
        for (int i = small; i < size; i += small) {
            for (int j = 0; j < small; ++j) {
                if (g[i + j] < val[j]) {
                    val[j] = g[i + j];
                    idx[j] = i + j;
                }
            }
        }

        for (int w = 0; w < 2; ++w) {
            Trial row{std::numeric_limits<I>::max(), -1, v, w};
            for (int j = 0; j < small; ++j) {
                I bound = narrow(Z(val[j]) + a[w][j]);
                if (bound < row.margin) row = {bound, idx[j], v, w};
            }
            if (row.margin > 0) return row;
            if (row.margin > best.margin) best = row;
        }
    }
    if (best.at < 0) throw runtime_error("trial");
    return best;
}

int direction(const Data &p, const Domain &box, Trial tr, const Index &cuts) {
    auto [q, g, b, d, gap, m] = box;
    auto width = [](Range z) { return z.b - z.a; };
    array<I, axes> step{};
    for (int j = 0; j < axes; ++j)
        step[j] = (tr.at / stride[j]) % (deg[j] + 1);
    auto value = [&](int j) {
        return box[j].a + width(box[j]) * step[j] / deg[j];
    };
    I k = lower(Z(value(0)) * value(1), S);
    I t = 2 * S - value(4) - value(5);
    I u = S / 5 - 2 * value(2);
    array<I, axes> gain{};
    auto mark = [&](int j, I w) { gain[j] = max(gain[j], w); };
    if (9 * t < 5 * S || t < value(3)) {
        mark(4, width(gap));
        mark(5, width(m));
        if (t < value(3)) mark(3, width(d));
    }

    if (value(3) < value(1)) {
        mark(3, width(d));
        mark(1, width(g));
    }
    if (value(1) + k > S || k > u || t - value(1) < u - k) {
        mark(0, lower(Z(width(q)) * g.b, S));
        mark(1, lower(Z(width(g)) * (k > u ? q.b : S), S));
        if (k > u || t - value(1) < u - k) mark(2, 2 * width(b));
        if (t - value(1) < u - k) {
            mark(4, width(gap));
            mark(5, width(m));
        }
    }
    auto pos = [&]() { return int(std::max_element(gain.begin(), gain.end()) - gain.begin()); };
    I widest = 0;
    for (auto w : box) widest = max(widest, width(w));
    I violation = max({S * 5 / 9 - t, value(3) - t, value(1) - value(3), value(1) + k - S, k - u, u - k - t + value(1)});
    if (20 * gain[pos()] > widest || (violation > widest / 100 && gain[pos()] > 0)) return pos();
    auto eval = [&](int j) {
        int l = j % small;
        return Z(p.global[tr.v][j]) + p.mesh[tr.w][l] + imp(p, l);
    };
    for (int j = 0; j < axes; ++j) {
        int a = tr.at - step[j] * stride[j], z = a + deg[j] * stride[j];
        if (step[j] > 0 && step[j] < deg[j]) {
            mark(j, narrow(eval(a) + eval(z) - 2 * Z(tr.margin)));
        }
        int aa = a % small, zz = z % small;
        for (const auto &v : p.global) {
            Z w = Z(v[z]) - v[a] - p.global[tr.v][z] + p.global[tr.v][a];
            mark(j, lower(max(w, -w), 4));
        }
        Z w = Z(p.mesh[0][zz]) - p.mesh[0][aa] - p.mesh[1][zz] + p.mesh[1][aa];
        mark(j, lower(max(w, -w), 4));
    }

    if (gain[pos()] == 0)
        return int(std::min_element(cuts.begin(), cuts.end()) - cuts.begin());
    return pos();
}
struct Stats {
    I good = 0, empty = 0, nodes = 0, minimum = S;
    int depth = 0;
};
void verify(const Data &data, const Domain &box, Index cuts, int depth, Stats &s) {
    if (++s.nodes > 250000) throw runtime_error("too many subdivisions");
    if (empty(box)) {
        ++s.empty;
        return;
    }
    auto result = test(data);
    if (result.margin > 0) {
        ++s.good;
        s.minimum = min(s.minimum, result.margin);
        s.depth = max(s.depth, depth);
        return;
    }
    int dir = direction(data, box, result, cuts);
    if (depth > 20 && cuts[dir] > 7) dir = std::min_element(cuts.begin(), cuts.end()) - cuts.begin();
    if (++cuts[dir] > 26 || depth > 125) {
        std::cerr << "Depth " << depth << " direction " << dir << " at " << result.at
                  << " tuple " << result.v << " " << result.w << " lower " << result.margin << '\n';
        for (auto r : box) std::cerr << r.a << ' ' << r.b << '\n';
        throw runtime_error("unproved");
    }
    for (bool right : {false, true}) {
        Domain cell = box;
        Data half = data;
        halve(half, cell, dir, right);
        verify(half, cell, cuts, depth + 1, s);
    }
}
} // namespace

int main(int argc, char **argv) try {
    if (argc > 3) throw runtime_error("usage: check_transfer [master [active]]");
    std::ifstream src(argc > 1 ? argv[1] : "../return-pairs/certificate.txt");
    std::ifstream supp(argc > 2 ? argv[2] : "active.txt");
    for (I v : {2, 0, 20000000, 10000000, 10000000, 319})
        if (get(src) != v) throw runtime_error("unexpected knots or count");

    Stats total;
    for (int j = 0; j < 319; ++j) {
        auto in = read(src, supp);
        Stats st;
        try {
            verify(generate(in), domain(in), {}, 0, st);
        } catch (...) {
            std::cerr << "Box index " << j << '\n';
            throw;
        }
        total.good += st.good;
        total.empty += st.empty;
        total.minimum = min(total.minimum, st.minimum);
        total.depth = max(total.depth, st.depth);
        if (st.nodes > 5000) std::cout << "Box " << j << " nodes " << st.nodes << '\n';
    }
    string tmp;
    if ((src >> tmp) || (supp >> tmp)) throw runtime_error("extra data");
    std::cout << "319 boxes, " << total.good << " verified leaves, " << total.empty
              << " empty leaves, depth " << total.depth << ", lower margin "
              << total.minimum << "/" << S << '\n';
    return 0;
} catch (const std::exception &e) {
    std::cerr << e.what() << '\n';
    return 1;
}
