// Second check of the bounded profile inequalities of section 9.
// Each rising edge is bounded by its endpoint residuals and a quadratic.
// Check the three Bernstein coefficients for sign. Subdivide if needed.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <set>
#include <string>
#include <tuple>
#include <vector>
#ifdef NDEBUG
#error Enable assertions
#endif
using I = std::int64_t;
using Z = __int128_t;
using Vec = std::vector<I>;
using std::max;
using std::min;
constexpr I U = 1000000;

struct Point {
  I x, y, q;
  // A positive linear combination of homogeneous coordinates
  // represents a point between the two rational endpoints.
  Point between(Point b) const {
    // Keep the ratio of the two new weights between 1/2 and 2.
    // Repeatedly taking an unbalanced mediant can converge very slowly.
    I s = 1, t = 1;
    while (2 * s * q < t * b.q)
      s *= 2;
    while (2 * t * b.q < s * q)
      t *= 2;
    I X = s * x + t * b.x, Y = s * y + t * b.y, Q = s * q + t * b.q;
    I g = std::gcd(std::gcd(X, Y), Q);
    return {X / g, Y / g, Q / g};
  }
  bool operator<(Point b) const {
    return x * b.q != b.x * q ? x * b.q < b.x * q : y * b.q < b.y * q;
  }
};

struct Entry {
  Z value = 0, curvature = 0;
};
using Entries = std::array<Entry, 7>;
using Line = std::tuple<I, I, I>;

struct Test {
  I kind, p, X, Y, x0, y0, n;
  Vec W, B, E;
  I k = 0, u = 0, d = 0, m = 0, l = 0;

  void read() {
    std::cin >> kind >> p >> X >> Y >> x0 >> y0 >> n;
    assert(std::cin && 0 <= kind && kind <= 4 && p >= 2 && p <= 47);
    assert(0 < x0 && x0 <= X && X <= Y && 0 < y0 && y0 <= Y && Y <= 102);
    assert(n == 8 || n == 16 || n == 18);
    auto table = [&](Vec &f) {
      f.resize(n + 1);
      for (I &h : f)
        std::cin >> h;
      assert(f[0] == 0 && std::is_sorted(f.begin(), f.end()) && f[n] > 0);
    };
    table(W);
    if (kind < 2) {
      table(B);
      table(E);
    }
    if (kind < 3)
      std::cin >> k >> u >> d;
    if (kind < 2)
      std::cin >> m >> l;
    if (kind < 3)
      assert(k > 0 && u > 0 && d > 0);
    if (kind < 2)
      assert(m > 0 && l > 0);
    assert(W[n] == U && std::cin);
  }

  // Return 2*t*U*F(s/t), including the endpoint extensions.
  I interpolate(const Vec &f, I t, I s) const {
    if (s <= 0 || !t)
      return 0;
    if (s >= 2 * t)
      return 2 * t * f.back();
    I j = n * s / (2 * t);
    return (2 * t * (j + 1) - n * s) * f[j] + (n * s - 2 * t * j) * f[j + 1];
  }

  // 2*U*q^2*x*y times the ordinary R, where x=X/q, y=Y/q.
  // For a normalized multiple grid pass p*q instead of q. The
  // normalization q^2*x*y is unchanged by this simultaneous rescaling.
  Z price(const Vec &f, I X, I Y, I q, bool plus = false) const {
    I total = 0;
    for (I j = 1; 2 * j * q < 3 * X + Y; ++j) {
      I right = interpolate(f, X, 2 * j * q + Y - X);
      I left = interpolate(f, X, 2 * j * q - Y - X);
      if (!plus)
        left = max(left, (X + Y - 2 * j * q) * f.back() * (kind == 1 ? 1 : 2));
      total += max<I>(right - left, 0);
    }
    return Z(q) * total;
  }

  Entries evaluate(Point t) const {
    Entries out{};
    const I X = t.x, Y = t.y, q = t.q;
    auto put = [&](int i, Z raw, I cap, I denom = 1, I shift = 0) {
      assert(cap > 0 && denom > 0 && shift >= 0);
      out[i] = {raw - Z(4) * denom * cap * X * Y, Z(4) * denom * (cap + shift)};
      assert(out[i].value <= 0);
    };
    Z f = price(W, X, Y, q), r = price(W, Y, X, q, kind == 2 || kind == 4);
    if (kind >= 3) {
      bool aux = kind == 4;
      put(0, f + r, aux ? 1001000 : 1000400);
      put(1, 2 * f, aux ? 1001000 : 1000400);
      put(2, 2 * r, aux ? 1380000 : 1475000);
      if (3 * X <= 4 * q && Y >= 2 * q)
        put(3, 2 * f, aux ? 580000 : 400000);
      if (!aux) {
        if (3 * X >= 4 * q || Y >= 4 * q)
          put(4, f + r, 627000);
        if (10 * Y >= 19 * q)
          put(5, f + r, 900000);
        if (3 * Y <= 2 * q)
          put(6, f + r, 550000);
      }
      return out;
    }
    auto phi = [&](I a) -> Z {
      I rem = a % (2 * q);
      return Z(rem) * (2 * q - rem);
    };
    Z correction = p * (phi(Y - X) - phi(X + Y)) + phi(p * (X + Y)) - phi(p * (Y - X));
    put(0, f + r, u);
    put(1, p * (p - 1) * (f + r) + k * correction, d, p * (p - 1), k);
    if (kind == 2)
      return out;
    auto conditioned = [&](I a, I b) {
      return (p - 1) * price(B, a, b, p * q) + p * price(E, a, b, q) -
             price(E, a, b, p * q);
    };
    Z z = conditioned(X, Y), w = conditioned(Y, X);
    Z a = price(B, X, Y, q) + price(E, X, Y, q);
    Z b = price(B, Y, X, q) + price(E, Y, X, q);
    put(2, 2 * ((p - 1) * f + w), m, p - 1);
    put(3, 2 * ((p - 1) * r + z), m, p - 1);
    put(4, a + b, l);
    put(5, (p - 1) * a + w, l, p - 1);
    put(6, z + (p - 1) * b, l, p - 1);
    return out;
  }

  void verify(Point a, Point b, const Entries &A, const Entries &B, int depth = 0) const {
    Z dx = Z(a.q) * b.x - Z(b.q) * a.x, dy = Z(a.q) * b.y - Z(b.q) * a.y;
    if (dx <= 0 || dy <= 0)
      return;
    for (int i = 0; i < 7; ++i) {
      if (!A[i].curvature || !B[i].curvature)
        continue;
      assert(A[i].curvature == B[i].curvature);
      Z twice_middle =
          A[i].value * b.q * b.q + B[i].value * a.q * a.q + A[i].curvature * dx * dy;
      if (twice_middle > 0) {
        Point c = a.between(b);
        if (depth >= 30 || c.q >= 1000000) {
          std::fprintf(stderr, "Unresolved edge at entry %d, depth %d\n", i, depth);
          std::abort();
        }
        auto C = evaluate(c);
        verify(a, c, A, C, depth + 1);
        verify(c, b, C, B, depth + 1);
        return;
      }
    }
  }

  bool contains(Point t) const {
    return t.x >= 0 && t.x <= t.y &&
           ((t.x <= X * t.q && t.y <= y0 * t.q) || (t.x <= x0 * t.q && t.y <= Y * t.q));
  }

  void verify_rectangle() const {
    std::set<Line> cuts;
    auto add = [&](I a, I b, I c) {
      I g = std::gcd(std::gcd(a, b), c);
      cuts.insert({a / g, b / g, c / g});
    };
    for (I x : {I(0), X, x0})
      add(1, 0, x);
    for (I y : {Y, y0})
      add(0, 1, y);
    add(1, -1, 0);
    // Generate a superset. Discarding intersections outside the two
    // rectangles afterwards keeps this independent of line clipping.
    for (I i = 0; i <= n; ++i)
      for (I s : {-n, n})
        for (I j = 1; 2 * j <= 4 * Y; ++j) {
          add(n + 2 * i, s, 2 * j * n);
          add(s, n + 2 * i, 2 * j * n);
        }
    if (kind < 3) {
      for (I j = 1; j <= p * Y; ++j) {
        add(p, p, 2 * j);
        add(-p, p, 2 * j);
      }
    } else {
      add(3, 0, 4);
      for (auto c : {std::pair<int, int>{4, 1}, {2, 1}, {19, 10}, {2, 3}})
        add(0, c.second, c.first);
    }
    std::vector<Line> lines(cuts.begin(), cuts.end());
    I vertices = 0;
#pragma omp parallel for schedule(dynamic) reduction(+ : vertices)
    for (I i = 0; i < I(lines.size()); ++i) {
      auto [a, b, c] = lines[i];
      std::set<Point> points;
      for (auto [d, e, f] : lines) {
        I q = a * e - d * b;
        if (!q)
          continue;
        I x = c * e - f * b, y = a * f - d * c;
        if (q < 0) {
          q = -q;
          x = -x;
          y = -y;
        }
        if (!contains({x, y, q}))
          continue;
        I g = std::gcd(std::gcd(x, y), q);
        points.insert({x / g, y / g, q / g});
      }
      vertices += I(points.size());
      Point last{};
      Entries prev{};
      for (auto t : points) {
        auto value = evaluate(t);
        if (last.q && a * b < 0)
          verify(last, t, prev, value);
        last = t;
        prev = value;
      }
    }
    assert(vertices > 0);
    std::printf("mode %lld p %lld passed at %lld point-line incidences\n", (long long)kind,
                (long long)p, (long long)vertices);
    std::fflush(stdout);
  }
};

int main() {
  for (int i = 0; i < 19; ++i) {
    Test test{};
    test.read();
    test.verify_rectangle();
  }
  std::string extra;
  assert(!(std::cin >> extra) && std::cin.eof());
}
