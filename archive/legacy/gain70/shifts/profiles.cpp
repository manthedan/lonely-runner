// Exact three-test piecewise-quadratic checks. Moments and CDF ordinates in
// millionths. Input per block: zero placeholder, p, n, X Y X0 Y0, k, h, decreasing density[1]..density[h],
// cap[0]..cap[7], cutoff index, W B E W1 B1 E1 W2 B2 E2. Test 0 <= x <= y <= Y,
// with x <= X everywhere and x <= X0 above Y0. GNU C++17, optionally OpenMP.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <set>
#include <tuple>
#include <vector>
#ifdef NDEBUG
#error "assertions required"
#endif
using I = std::int64_t;
using Z = __int128_t;
using std::max;
using std::min;
constexpr I U = 1000000;
struct Point {
  I x, y, q;
  bool operator<(Point const &t) const {
    return x * t.q < t.x * q || (x * t.q == t.x * q && y * t.q < t.y * q);
  }
  bool operator==(Point const &t) const {
    return x == t.x && y == t.y && q == t.q;
  }
  Point operator+(Point const &t) const { return {x + t.x, y + t.y, q + t.q}; }
};
using Line = std::tuple<I, I, I>;
using Stat = std::array<Z, 8>;
struct Prof {
  I mode, p, n, X, Y, X0, Y0, k;
  I caps[8], cutoff, h, lambda[32];
  I W[32], B[32], E[32], W1[32], B1[32], E1[32],W2[32],B2[32],E2[32];
  Z coeff[8]{}, den[8]{};
  I read() {
    long long t;
    int r = std::scanf("%lld", &t);
    assert(r == 1);
    return t;
  }
  void data(I *f) {
    for (I i = 0; i <= n; ++i) {
      f[i] = read();
      assert(f[i] >= 0 && f[i] <= 5 * U);
      if (i > 0)
        assert(f[i] >= f[i - 1]);
    }
    assert(f[0] == 0);
  }
  bool init() {
    long long t;
    if (std::scanf("%lld", &t) != 1)
      return false;
    mode = t;
    p = read();
    n = read();
    X = read();
    Y = read();
    X0 = read();
    Y0 = read();
    k = read();
    h = read();
    assert(1 <= h && h <= 24 && 0 <= k && k <= 15 * U);
    I weighted = 0;
    for (I j = 1; j <= h; ++j) {
      lambda[j] = read();
      assert(0 <= lambda[j] && lambda[j] <= 12 * U);
      weighted += lambda[j];
      if (j >= 2) {
        lambda[j-1] -= lambda[j];
        assert(lambda[j-1] >= 0);
      }
    }
    lambda[h] += k;
    weighted += k * h;
    for (I &i : caps)
      i = read();
    assert(0 <= mode && mode <= 4 && 0 < n && n <= 30 && 2 <= p && p <= 7);
    assert(0 < X0 && X0 <= X && X <= Y && 0 < Y0 && Y0 <= Y && Y <= 100);
    cutoff = read();
    assert(1 <= cutoff && cutoff <= h);
    data(W);
    assert(mode == 0);
    data(B);
    data(E);
    data(W1);
    data(B1);
    data(E1);
    data(W2); data(B2); data(E2);
    assert(W[n] + W1[n] + W2[n] == U);
    for (int i = 0; i < 7; i++) {
      den[i] = 4 * (i == 1 && mode < 3 ? p * (p - 1)
                                       : (mode < 2 && i >= 2 ? p - 1 : 1));
      assert(0 <= caps[i] && caps[i] <= 15 * U);
      if (i == 1) den[i] *= 2*h*h;
      coeff[i] = den[i] * caps[i] + (i == 1 ? (den[i] / h) * weighted : 0);
    }
    assert(0 <= caps[7] && caps[7] <= caps[1]);
    den[7] = den[1];
    coeff[7] = coeff[1] - den[7] * (caps[1]-caps[7]);
    return true;
  }
  I scale(I x, I z, const I *f) const {
    if (z <= 0 || x == 0)
      return 0;
    if (z >= 2 * x)
      return 2 * x * f[n];
    I i = (n * z) / (2 * x);
    return 2 * x * f[i] + (n * z - 2 * x * i) * (f[i + 1] - f[i]);
  }
  struct Row {
    I w, o, h;
  };
  Row row(I x, I y, I q, bool plus) const {
    // Each field is in units 1/(2qU). o and h include a factor p-1.
    // o is the unconditioned combination. h uses B on multiples of p.
    I w = 0, b = 0, e = 0, h = 0;
    for (I a = 2 * q; a <= 3 * x + y; a += 2 * q) {
      I v = a - x - y;
      auto part = [&](const I *f,I flag) {
        I bot =
            (v >= 0 || (flag == 2 && plus)) ? scale(x, v, f) : -(flag == 1 ? 1 : 2) * v * f[n];
        return max<I>(0, scale(x, v + 2 * y, f) - bot);
      };
      w += part(W,0) + part(W1,1) + part(W2,2);
      if (mode < 2) {
        I b0 = part(B,0) + part(B1,1) + part(B2,2), e0 = part(E,0) + part(E1,1) + part(E2,2);
        b += b0;
        e += e0;
        h += (a % (2 * q * p) == 0 ? (p - 1) * b0 : e0);
      }
    }
    return {w, (p - 1) * (b + e), p * h};
  }
  // Before shifting we use the positive common denominator 4 U x y.
  // In the mixed and A-only tests include a further p-1; the shift
  // test has the additional denominator p(p-1).
  Stat eval(Point u) const {
    auto [x, y, q] = u;
    assert(q <= 250000);
    Z r = q;
    Row f = row(x, y, q, false), s = row(y, x, q, true);
    Stat a{};
    a[0] = r * (f.w + s.w);
    if (mode >= 3) {
      a[1] = r * 2 * f.w;
      a[2] = r * 2 * s.w;
      a[3] = a[0];
      a[4] = a[0];
      a[5] = a[1];
      a[6] = a[0];
    } else {
      auto D = [&](I v) -> Z {
        v = std::abs(v);
        I l = v % (2 * h * q), j = (v * p) % (2 * h * q);
        return Z(p) * l * (2 * h * q - l) - Z(j) * (2 * h * q - j);
      };
      a[1] = a[0] * p * (p - 1) * 2 * h * h;
      for (I j = 1; j <= h; ++j)
        if (lambda[j])
          a[1] += lambda[j] * (D(h*y - j*x) - D(h*y + j*x) +
                               D(h*x - j*y) - D(h*x + j*y));
      if (mode < 2) {
        a[2] = 2 * r * ((p - 1) * f.w + s.h);
        a[3] = 2 * r * ((p - 1) * s.w + f.h);
        a[4] = r * (f.o + s.o);
        a[5] = r * (f.o + s.h);
        a[6] = r * (s.o + f.h);
      }
    }
    a[7] = a[1];
    for (int j = 0; j < 8; ++j)
      a[j] -= den[j] * caps[j] * x * y;
    return a;
  }
  int mask(Point u) const {
    return (u.x+u.y)*cutoff >= 2*h*u.q ? 255 : 127;
  }
  std::vector<Line> lines() const {
    std::set<Line> s;
    auto add = [&](I a, I b, I c) {
      I g = std::gcd(std::gcd(a, b), c);
      if (a < 0 || (a == 0 && b < 0))
        g = -g;
      s.emplace(a / g, b / g, c / g);
    };
    add(cutoff,cutoff,2*h);
    add(1, 0, 0);
    add(1, -1, 0);
    add(0, 1, Y);
    add(1, 0, X);
    add(0, 1, Y0);
    add(1, 0, X0);
    for (I i = 0; i <= n; i++) {
      I d = n + 2 * i;
      for (auto [a, b] : {std::pair<I, I>(d, n), {n, d}, {d, -n}, {-n, d}}) {
        I hi = max({I(0), b * Y, (a + b) * X, a * X + b * Y});
        for (I j = 1; 2 * j * n <= hi; ++j)
          add(a, b, 2 * j * n);
      }
    }
    for (I i = 1; i <= h; ++i) {
      if (!lambda[i]) continue;
      for (auto [a,b] : {std::pair<I,I>(i,h),{h,i},{-i,h},{-h,i},{h,-i},{i,-h}}) {
        I hi = max({I(0), b * Y, (a + b) * X, a * X + b * Y});
        for (I j = 0; 2 * h * j <= p * hi; ++j)
          add(p * a, p * b, 2 * h * j);
      }
    }
    return {s.begin(), s.end()};
  }
  bool inside(Point t) const {
    return t.x <= X * t.q && t.y <= Y * t.q &&
           (t.x <= X0 * t.q || t.y <= Y0 * t.q);
  }
  std::vector<Point> nodes(Line l, const std::vector<Line> &ls) const {
    auto [a, b, c] = l;
    std::vector<Point> out;
    for (auto [d, e, f] : ls) {
      I z = a * e - b * d;
      if (!z)
        continue;
      I x = c * e - b * f, y = a * f - c * d;
      if (z < 0) {
        x = -x;
        y = -y;
        z = -z;
      }
      if (x < 0 || y < x || !inside({x, y, z}))
        continue;
      I g = std::gcd(std::gcd(x, y), z);
      out.push_back({x / g, y / g, z / g});
    }
    std::sort(out.begin(), out.end());
    out.erase(std::unique(out.begin(), out.end()), out.end());
    return out;
  }
  struct Work {
    I nodes = 0, edges = 0;

    void check(Point t, int j, Z val) {
      if (val > 0) {
        std::fprintf(stderr, "Failed condition %d at (%lld,%lld)/%lld\n", j,
                     (long long)t.x, (long long)t.y, (long long)t.q);
        std::abort();
      }
    }
    void merge(Work r) {
      nodes += r.nodes;
      edges += r.edges;
    }
  };
  void edge(Point a, Point b, int j, Z v, Z w, Work &r, int depth = 0) const {
    if (v > 0 || w > 0) {
      r.check(a, j, v);
      r.check(b, j, w);
      return;
    }
    Z x = b.x * a.q - a.x * b.q, y = b.y * a.q - a.y * b.q;
    Z gap = coeff[j] * x * y + v * b.q * b.q + w * a.q * a.q;
    if (gap <= 0)
      return;
    // Compare gap^2 <= 4 v w a.q^2 b.q^2 as a fraction comparison.
    // Continued fractions avoid computing the squares. The common
    // integer parts cancel, then reciprocation reverses the inequality.
    auto le = [](Z w, Z x, Z y, Z z) {
      for (;;) {
        if (w / x != y / z)
          return w / x < y / z;
        Z r = w % x, t = y % z;
        if (!r || !t)
          return !r;
        w = z;
        y = x;
        x = t;
        z = r;
      }
    };
    if (v < 0 && le(gap, (-2 * v) * b.q * b.q, (-2 * w) * a.q * a.q, gap))
      return;
    if (depth >= 20 || a.q + b.q >= 1000000) {
      std::fprintf(
          stderr, "deep j=%d cap=%lld a=%lld,%lld,%lld b=%lld,%lld,%lld\n", j,
          (long long)caps[j], (long long)a.x, (long long)a.y, (long long)a.q,
          (long long)b.x, (long long)b.y, (long long)b.q);
      std::abort();
    }
    // A balanced rational subdivision away from either endpoint.
    I t = (b.q + a.q - 1) / a.q, vv = (a.q + b.q - 1) / b.q;
    Point m = {t * a.x + vv * b.x, t * a.y + vv * b.y, t * a.q + vv * b.q};
    Z k = eval(m)[j];
    edge(a, m, j, v, k, r, depth + 1);
    edge(m, b, j, k, w, r, depth + 1);
  }
  void check() {
    auto ls = lines();
    Work result;
#pragma omp parallel
    {
      Work local;
#pragma omp for schedule(dynamic, 4)
      for (I i = 0; i < (I)ls.size(); i++) {
        auto points = nodes(ls[i], ls);
        local.nodes += points.size();
        Point last{};
        Stat prev{};
        for (auto t : points) {
          auto f = eval(t);
          int m = mask(t);
          for (int j = 0; j < 8; j++)
            if (m >> j & 1)
              local.check(t, j, f[j]);
          if (last.q && t.y * last.q > last.y * t.q &&
              t.x * last.q > last.x * t.q && inside(t + last)) {
            m = mask(t + last);
            for (int j = 0; j < 8; j++)
              if (m >> j & 1)
                edge(last, t, j, prev[j], f[j], local);
            local.edges++;
          }
          prev = f;
          last = t;
        }
      }
#pragma omp critical
      result.merge(local);
    }
    std::printf("weighted distinct %lld p %lld knots %lld: %zu lines, %lld points, %lld "
                "rising edges\n",
                (long long)mode, (long long)p, (long long)n, ls.size(),
                (long long)result.nodes, (long long)result.edges);
    std::fflush(stdout);
  }
};
int main() {
  Prof h{};
  I count = 0;
  while (h.init()) {
    h.check();
    ++count;
  }
  assert(count > 0);
}
