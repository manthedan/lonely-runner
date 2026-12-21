// Exact verification of (13), (15), (16) in price.md.
// C++17 with signed 128-bit integers. No floating point or assertions.
#include <algorithm>
#include <array>
#include <charconv>
#include <cstdlib>
#include <limits>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <set>
#include <stdexcept>
#include <string>
#include <vector>

namespace {

using Z = __int128_t;
using Price = std::int64_t;
using std::array;
using std::string;
using std::vector;
using std::to_string;
using std::max;
using std::min;
using std::runtime_error;
using Index = array<int, 6>;
using Pulse = array<int, 38>;
using Score = array<int, 21>;
using Local = array<int, 19>;
using Witness = array<Price, 19>;
constexpr array<int, 13> numerators{5, 8, 11, 14, 17, 20, 24, 30, 40, 50, 60, 80, 100};
constexpr int G = 200;                      // gamma denominators
constexpr int Jscale = 2 * G * G;
constexpr int cap = 256;
constexpr Price scale = 100000000;

struct Global {
    Price a, c, penalty;
    array<Price, 38> pulse;
    array<Price, 21> score;
    array<Price, 13> beta;
    array<Price, 2> w;
};

string decimal(Z z) {
    if (z < 0) return "-" + decimal(-z);
    if (z < 10) return to_string(int(z));
    return decimal(z / 10) + to_string(int(z % 10));
}

template<class V>
string show(const V& v) {
    string s;
    for (int i : v) s += " " + to_string(i);
    return s;
}

template<std::size_t n>
Z dot(const array<int, n>& x, const array<Price, n>& y) {
    Z s = 0;
    for (std::size_t i = 0; i < n; ++i) s += Z(x[i]) * y[i];
    return s;
}

template<std::size_t n>
void add(array<int, n>& dest, const array<int, n>& values, int sign) {
    for (std::size_t i = 0; i < n; ++i) dest[i] += sign * values[i];
}

int two(int a) { return a * (a - 1); }
int three(int a) { return two(a) * (a - 2); }

Score scores(int x, int y) {
    // The first score is integral since x and x-3 have opposite parity.
    const int s = (x != 1 && x != 2 ? std::abs(y - 1) : 0)
                + x * max(0, x - 3) / 2 * y;
    return {
        s,
        x == 0 && y == 1, x == 0 && y == 2,
        x == 1 && y == 0, x == 1 && y == 1, x == 1 && y == 2,
        x == 2 && y == 0, x == 2 && y == 1, x == 2 && y == 2,
        (x == 0) * y, (y == 0) * x, (y == 0) * two(x),
        (x == 1) * y, (x == 2) * y, (y == 1) * x, (y == 2) * x,
        (y == 1) * two(x), (y == 2) * two(x),
        (x == 0) * two(y), (x == 1) * two(y), (x == 2) * two(y)
    };
}

// An order-k forward difference has 2^k signed summands.
template<std::size_t n, class Emit>
void terms(array<int, n> r, array<int, n> orders, int sign, Emit& emit) {
    for (std::size_t j = 0; j < n; ++j) {
        if (orders[j] == 0) continue;
        --orders[j];
        terms(r, orders, -sign, emit);
        ++r[j];
        terms(r, orders, sign, emit);
        return;
    }
    emit(r, sign);
}

// Generate both copies of each symmetrized falling factorial monomial.
using Word = vector<int>;
using Orbit = std::pair<Word, Word>;
void words(int degree, Word r, vector<Orbit>& out) {
    if (int(r.size()) == degree) {
        if (degree == 3 && (r.front() >= 3 || r.back() < 3)) return;
        Word image = r;
        for (int& i : image) i = Index{0,2,1,3,5,4}[i];
        std::sort(image.begin(), image.end());
        if (r <= image) out.emplace_back(r, image);
        return;
    }
    for (int i = r.empty() ? 0 : r.back(); i < 6; ++i) {
        r.push_back(i);
        words(degree, r, out);
        r.pop_back();
    }
}

int monomial(const Word& word, Index r) {
    int result = 1;
    for (int j : word) result *= r[j]--;
    return result;
}

struct Endpoint {
    Index base, orders;
    Pulse pulse{};
    Score score{};
    int empty = 0;
};

void endpoints(const vector<Orbit>& orbits, vector<Endpoint>& rows,
               Index r, Index orders, int start, int degree) {
    Endpoint row{r, orders};
    auto emit = [&](Index u, int sign) {
        const auto [h, b, c, d, e, f] = u;
        add(row.score, scores(h + b, d + e), sign);
        add(row.score, scores(h + c, d + f), sign);
        row.empty += 2 * sign * (h + d == 0);
        for (std::size_t j = 0; j < orbits.size(); ++j) {
            const auto& [a1, a2] = orbits[j];
            row.pulse[j] += sign * (monomial(a1, u) + monomial(a2, u));
        }
    };
    terms(r, orders, 1, emit);
    rows.push_back(row);
    if (degree == 3) return;
    for (int i = start; i < 6; ++i) {
        if (r[i] != 3) continue;
        ++orders[i];
        endpoints(orbits, rows, r, orders, i, degree + 1);
        --orders[i];
    }
}

vector<Endpoint> all_endpoints() {
    vector<Orbit> orbits;
    for (int k = 0; k <= 3; ++k) words(k, {}, orbits);
    if (orbits.size() != 38) throw runtime_error("wrong orbit count");

    vector<Endpoint> rows;
    for (int mask = 0; mask < 4096; ++mask) {
        Index r{};
        for (int i = 0; i < 6; ++i) r[i] = (mask >> (2 * i)) & 3;
        const auto [h, b, c, d, e, f] = r;
        if (h + b + d + e && h + c + d + f)
            endpoints(orbits, rows, r, {}, 0, 0);
    }
    return rows;
}

void check_endpoints(const Global& g, const vector<Endpoint>& rows) {
    for (const auto& r : rows) {
        // Subtracting the nonpositive price on the left gives a positive credit.
        const Z slack = dot(r.score, g.score) - dot(r.pulse, g.pulse)
                        + Z(r.empty) * g.penalty;
        if (slack < 0)
            throw runtime_error("(13) at" + show(r.base) + ", differences" +
                show(r.orders) + ", slack times 2D = " + decimal(slack));
    }
}

// Plane prices in units of 1 / (Jscale * scale).
vector<Z> planes(const Global& g, int ycap) {
    Z quad = 0, linear = 0;
    for (std::size_t i = 0; i < g.beta.size(); ++i) {
        const int a = numerators[i];
        quad += Z(g.beta[i]) * a * a;
        linear += Z(g.beta[i]) * a * G;
    }
    // Clear 6Y * G^2 in (15).
    const Z margin = Z(6) * ycap * G * G * (ycap - 1) * g.c
                    - (4 * ycap + 3) * quad;
    if (margin < 0) throw runtime_error("(15) scaled margin " + decimal(margin));

    vector<Z> angle(ycap + 1);
    for (int s = 2; s <= ycap; ++s) {
        for (std::size_t i = 0; i < g.beta.size(); ++i) {
            const int num = numerators[i] * s;
            for (int j = G; j < num; j += G)
                angle[s] += Z(g.beta[i]) * (num - j) * (Jscale / G);
        }
    }
    vector<Z> prices(ycap + 4);
    for (int n = 0; n < ycap; ++n) {
        for (int s = 2; s <= max(n, 2); ++s) {
            const int independent = (n - 1) * max(n - s, 0) * max(n, 3 * (s - 1));
            const Z v = Z(g.c) * independent * Jscale + angle[s];
            if (s == 2 || v < prices[n]) prices[n] = v;
        }
    }
    for (int n = ycap; n <= ycap + 3; ++n)
        prices[n] = quad * n * n - linear * n;
    return prices;
}

// L and the two sets of impulse terms, multiplied by five.
Local locals(int x, int y, int i) {
    const int j = y - i;
    const int v = (y == 0) * max(0, x - 1);
    return {
        5, 5*x, 5*two(x), 5*j, 5*two(j), 5*three(j), 5*x*j, 5*x*two(j),
        5*i, 5*i*j, 5*i*two(j), 5*x*i, 5*x*i*j,
        7*min(1,v), 7*min(2,v), 7*v, 11*min(1,v), 11*min(2,v), 11*v
    };
}

struct Constraint {
    int x, y, i, dx, dy;
    Local lhs{};
    Z rhs = 0;
};

vector<Constraint> constraints(const Global& g, int xcap, int ycap,
                               const vector<Z>& plane) {
    vector<Constraint> out;
    for (int i : {0,1})
    for (int x = 0; x <= xcap; ++x)
    for (int y = i; y <= ycap; ++y) {
        if (!x && !y) continue;
        for (int dx = 0; dx <= (x == xcap ? 3 : 0); ++dx)
        for (int dy = 0; dy <= (y == ycap ? 3 - dx : 0); ++dy) {
            Constraint r{x, y, i, dx, dy};
            using Pair = array<int, 2>;
            auto emit = [&](Pair point, int sign) {
                const auto [u, v] = point;
                add(r.lhs, locals(u, v, i), sign);
                Z value = Z(scale) * three(u) - Z(g.a) * two(u) * v
                          - dot(scores(u, v), g.score);
                r.rhs += sign * (Jscale * value + plane[v]);
            };
            terms(Pair{x,y}, Pair{dx,dy}, 1, emit);
            out.push_back(r);
        }
    }
    return out;
}

void verify_local(const Witness& v, const Global& g, const vector<Constraint>& rows) {
    for (int h = 0; h < 2; ++h) {
        Z sum = 0;
        for (int k = 0; k < 3; ++k) {
            const auto a = v[13 + 3*h + k];
            if (a < 0) throw runtime_error("(16) negative impulse coefficient");
            sum += a;
        }
        if (sum > g.w[h]) throw runtime_error("(16) impulse budget exceeded");
    }
    for (const auto& r : rows) {
        const Z slack = r.rhs - (Jscale / 5) * dot(r.lhs, v);
        if (slack < 0)
            throw runtime_error("(16) at x y i dx dy " +
                show(array<int,5>{r.x,r.y,r.i,r.dx,r.dy}) +
                ", slack times 80000D = " + decimal(slack));
    }
}

// Input conventions of schema.md. Reject partial tokens and trailing data.
Price read(std::istream& in) {
    string word;
    if (!(in >> word)) throw runtime_error("missing integer");
    const char* first = word.data();
    const char* end = first + word.size();
    if (*first == '+') {
        ++first;
        if (first == end || *first == '-') throw runtime_error("bad sign");
    }
    Price value;
    auto r = std::from_chars(first, end, value);
    if (r.ec != std::errc{} || r.ptr != end)
        throw runtime_error("invalid signed 64-bit integer " + word);
    return value;
}

int count(std::istream& in, int lower = 1, int upper = 100000000) {
    Price x = read(in);
    if (x < lower || x > upper) throw runtime_error("count or cap out of range");
    return int(x);
}

template<class V>
void read_values(std::istream& in, V& v, bool negated = false) {
    for (Price& x : v) {
        x = read(in);
        if (negated) {
            if (x > 0 || x == std::numeric_limits<Price>::min())
                throw runtime_error("invalid negated price");
            x = -x;
        }
    }
}

vector<Price> read_knots(std::istream& in) {
    const int n = count(in, 2);
    vector<Price> knots;
    for (int i = 0; i < n; ++i) {
        Price b = read(in), s = read(in);
        if ((i ? b <= knots.back() : b != 0) || s <= 0 || s >= scale
            || s < b || (i == n - 1 && s != b))
            throw runtime_error("invalid knots");
        knots.push_back(b);
    }
    return knots;
}

Global read_global(std::istream& in, const vector<Price>& knots) {
    array<Price, 9> box{};
    read_values(in, box);
    for (int i = 0; i < 8; i += 2)
        if (box[i] > box[i + 1]) throw runtime_error("reversed interval");
    const auto it = std::upper_bound(knots.begin(), knots.end(), box[2]);
    if (box[2] < 0 || box[3] > knots.back() || (it != knots.end() && box[3] > *it))
        throw runtime_error("b interval outside one knot interval");
    array<Price, 36> controls{};
    read_values(in, controls);
    Global g{};
    g.a = read(in);
    read_values(in, g.pulse);
    read_values(in, g.score);
    array<Price,1> c{};
    read_values(in, c, true);
    g.c = c[0];
    read_values(in, g.beta, true);
    read_values(in, g.w, true);
    array<Price, 1> penalty{};
    read_values(in, penalty, true);
    g.penalty = penalty[0];
    return g;
}

// Caps <= 256 keep scaled basis differences below 8 * 5 * 259^3 < 2^30.
// For signed 64-bit prices all scaled sums use fewer than 125 bits, even
// including 80,000, the finite-difference stencil and the sum over scores.
void verify(std::istream& in) {
    const auto knots = read_knots(in);
    const int boxes = count(in);
    const auto endpoint = all_endpoints();
    Z selectors = 0, local_tests = 0;
    for (int box = 0; box < boxes; ++box) {
        int selector = -1;
        try {
            const int xcap = count(in, 3, cap);
            const int ycap = count(in, 4, cap);
            const int n = count(in);
            const auto prices = read_global(in, knots);
            check_endpoints(prices, endpoint);
            const auto plane = planes(prices, ycap);
            const auto rows = constraints(prices, xcap, ycap, plane);
            for (selector = 0; selector < n; ++selector) {
                Witness local{};
                read_values(in, local);
                verify_local(local, prices, rows);
            }
            selectors += n;
            local_tests += Z(n) * rows.size();
        } catch (const std::exception& err) {
            string loc = "box " + to_string(box);
            if (selector >= 0) loc += " selector " + to_string(selector);
            throw runtime_error(loc + " " + err.what());
        }
    }
    string excess;
    if ((in >> excess) || !in.eof() || in.bad())
        throw runtime_error("trailing data or read error");
    std::cout << "boxes " << boxes << '\n'
              << "selectors " << decimal(selectors) << '\n'
              << "endpoint differences " << decimal(Z(boxes) * endpoint.size()) << '\n'
              << "local differences " << decimal(local_tests) << '\n';
}

}  // namespace

int main(int argc, char** argv) {
    try {
        if (argc > 2) throw runtime_error("usage: check_integer [certificate.txt]");
        std::ifstream file(argc > 1 ? argv[1] : "certificate.txt");
        if (!file) throw runtime_error("cannot open input");
        verify(file);
        return 0;
    } catch (const std::exception& err) {
        std::cerr << "check_integer failed: " << err.what() << '\n';
        return 1;
    }
}
