// Compile as C++17 without NDEBUG. Read fixed.txt on standard input.
#ifdef NDEBUG
#error Assertions required
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <numeric>
#include <set>
#include <vector>
using namespace std;
using L = long long;
using W = __int128;
static inline L up(W n, W d) {
  assert(d > 0);
  W z = n > 0 ? (n + d - 1) / d : n / d;
  assert(z >= -9000000000000000000LL && z <= 9000000000000000000LL);
  return (L)z;
}
constexpr L Q = (40LL << 19), B = 10000000;
constexpr int EMP = 12288;
int S, NH;
L l[12], cap[2], bounds[7];
static inline L roundup(L a, L d) { return a > 0 ? (a + d - 1) / d : a / d; }
struct Phi {
  L w[32] = {}, s[33] = {}, maxes[32][33] = {};
  int n, start, den;
  void read(int a, int b) {
    n = S;
    start = a;
    den = b;
    for (int i = 0; i < n; i++) {
      assert(scanf("%lld", w + i) == 1 && w[i] >= 0 && w[i] <= B);
      s[i + 1] = s[i] + w[i];
    }
    for (int i = 0; i < n; i++)
      for (int j = i + 1; j <= n; j++)
        maxes[i][j] = max(maxes[i][j - 1], w[j - 1]);
  }
  // integral multiplied by d*den
  L exact(L x, L d) const {
    if (x <= start * d)
      return 0;
    if (x >= (start + den) * d)
      return s[n] * den * d;
    L u = (x - start * d) * n;
    L i = u / (den * d);
    return s[i] * den * d + w[i] * (u - i * den * d);
  }
  L odd(L x, L d) const { return x >= 0 ? exact(x, d) : -exact(-x, d); }
  // upper bound on average over [v-r,v+r], normalized by radius
  L avg(L v, L V, L r, L R, L Q = ::Q) const {
    if (!s[n] || V + R <= start * Q || v - R >= (start + den) * Q)
      return 0;
    L t0 = max(0LL, v - R - start * Q), t1 = min(den * Q, V + R - start * Q);
    int i = t0 * n / (den * Q), j = (t1 * n + den * Q - 1) / (den * Q);
    L z = 2 * maxes[i][j] * n / den;
    if (r == 0 ||
        (i + 1 == j && v - R >= start * Q && V + R <= (start + den) * Q))
      return z;
    return min(z, roundup(odd(V + R, Q) - odd(v - R, Q), r * den));
  }
  // lower bound on integral at x/d when d varies from r to R
  L low(L x, L r, L R) const {
    if (!s[n])
      return 0;
    L d = x < 0 ? r : R;
    if (!d)
      return -s[n];
    return -roundup(-odd(x, d), d * den);
  }
};
struct Row {
  Phi f[12];
  void read(int k) {
    for (int i = 0; i < 2; i++)
      f[i].read(1, 2);
    for (int i = 2; i < 2 + (k % 2 ? NH : 0); i++)
      f[i].read(1, 1);
  }
  // Upper bound at a rational vertex, before dividing by s.
  L vertex(L v, L p, L q, int k) const {
    if (!p || !q)
      return 0;
    L z = 0;
    for (int j = 0; j < 2; j++) {
      L d = min(0LL, v - p - q);
      L a = f[j].exact(v + p, q) - f[j].exact(v - p, q);
      z += max(0LL, roundup(a + d * cap[j] * (2 - j), 2));
    }
    if (k & 1)
      for (int j = 0; j < NH; j++)
        if (f[j + 2].s[S]) {
          auto &F = f[j + 2];
          L a = l[j];
          z += roundup(
              F.odd(v * 40 + a * p, 40 * q) - F.odd(v * 40 - a * p, 40 * q), a);
        }
    return z;
  }
  // Upper bound on B * P/s over the entire rectangle.
  L cost(L v, L V, L r, L R, int flip, int k) const {
    L z = 0;
    for (int j = 0; j < 2; j++) {
      L term = 0;
      if (!flip) {
        term = f[j].avg(v, V, r, R);
      } else {
        term = -f[j].low(-(V + Q), r, R) - max(0LL, f[j].low(v - Q, r, R));
      }
      if (V < Q + r)
        term += roundup((V < Q ? (V - Q - R) * cap[j] : (V - Q - r) * cap[j]),
                        (V < Q ? R : r) * (j + 1));
      z += max(term, 0LL);
    }
    if (k & 1)
      for (int j = 0; j < NH; j++)
        if (f[j + 2].s[S]) {
          auto &F = f[j + 2];
          L a = l[j];
          if (!flip)
            z += F.avg(40 * v, 40 * V, a * r, a * R, 40 * Q);
          else
            z += roundup((-F.low(-(V + a * Q / 40), r, R) -
                          F.low(v - a * Q / 40, r, R)) *
                             40,
                         a);
        }
    return z;
  }
} row[5];
// rest[j] removes every 2,3,5 from j. maskp[j] records 3 and 5.
int rest[EMP], maskp[EMP];
// Columns 0..3 are the forbidden-prime subsets of {3,5}. Column 4
// turns off the primitive row. Each sum has a factor of two.
struct Side {
  L val[4][5] = {};
  L maximum[4] = {};
  void build(L t, L T, L r, L R, int flip, L H = 0) {
    L by[EMP][3][4];
    L m = H ? 5 * H
            : (flip ? max(3 * R + Q, 2 * R + 3 * Q)
                    : max(3 * Q + R, 2 * Q + 3 * R));
    m = min<L>(m / t, EMP);

    assert(m < EMP);
    __builtin_memset(by, 0, (m + 1) * sizeof(by[0]));
    for (int j = 1; j <= m; j++) {
      L a[5];
      for (int k = 0; k < 5; k++)
        a[k] = H ? row[k].vertex(t * j, flip ? H : r, flip ? r : H, k)
                 : row[k].cost(t * j, T * j, r, R, flip, k);
      val[0][4] += 2 * a[0];
      val[1][4] += 2 * a[2];
      val[2][4] += 2 * a[2];
      val[3][4] += 2 * a[4];
      auto &u = by[rest[j]];
      int i = maskp[j];
      u[0][i] += 2 * (a[1] - a[0]);
      if (j & 1)
        u[1][i] += 2 * (a[3] - a[2]);
      u[2][i] += a[3] - a[2];
    }
    for (int k = 0; k < 3; k++) {
      fill(val[k], val[k] + 4, val[k][4]);
      for (int j = 1; j <= m; j++)
        if (rest[j] == j) {
          auto &b = by[j][k];
          L u[] = {b[0] + b[1] + b[2] + b[3], b[0] + b[2], b[0] + b[1], b[0]};
          for (int i = 0; i < 4; i++)
            if (j == 1 || u[i] > 0)
              val[k][i] += u[i];
        }
    }
    for (int k = 0; k < 4; k++)
      maximum[k] = *max_element(val[k], val[k] + 5);
  }
};
// Six bounds in the order of line 4 of the input, except for the
// final far bound. H=0 means rectangle estimates on P/s, followed by
// multiplication by T/8. Otherwise return twice the sum of P * H * B.
struct Values {
  L v[6] = {};
  void compute(L t, L T, L r, L R, L H = 0) {
    Side A, B;
    A.build(t, T, r, R, 0, H);
    B.build(t, T, r, R, 1, H);
    int cases[6][2] = {{0, 0}, {1, 0}, {0, 1}, {1, 2}, {2, 1}, {2, 2}};
    for (auto &ij : cases) {
      int i = ij[0], j = ij[1], b = (i != 0) + (j != 0);
      v[3] = max(v[3], A.maximum[i] + B.maximum[j]);
      for (int a = 0; a < 4; a++)
        for (int c = 0; c < 4; c++)
          if (!(a & c))
            v[b] = max(v[b], A.val[i][a] + B.val[j][c]);
    }

    for (int i = 0; i < 3; i++)
      v[4] =
          max({v[4], A.maximum[i] + B.maximum[3], A.maximum[3] + B.maximum[i]});
    v[5] = A.maximum[3] + B.maximum[3];
    if (!H)
      for (int i = 0; i < 6; i++)
        v[i] = up((W)v[i] * T, 8 * Q);
  }
};
L checks, stop;
struct Line {
  L j, a, b; // t j = a+b r
};
struct Point {
  L t, r, h;
  void normalize() {
    if (h < 0)
      t = -t, r = -r, h = -h;
    L d = gcd(h, gcd(t, r));
    t /= d;
    r /= d;
    h /= d;
  }
  bool operator<(const Point &o) const {
    return t * o.h < o.t * h || (t * o.h == o.t * h && r * o.h < o.r * h);
  }
  bool operator==(const Point &o) const {
    return h == o.h && t == o.t && r == o.r;
  }
};
long long vertices = 0, segments = 0, rectangles = 0;
struct Node {
  Point p;
  Values val;
  void set(Point x) {
    p = x;
    assert(x.h > 0 && x.h <= 100000000);
    ++vertices;
    val = Values{};
    val.compute(x.t, 0, x.r, 0, x.h);
    for (int i = 0; i < 6; i++)
      assert((W)x.t * val.v[i] <= 8 * (W)x.r * x.h * bounds[i]);
  }
};
// Node::set checks both endpoints. The remaining coefficient is the
// cross term of the quadratic product t times the interpolating chord.
void segment(const Node &x, const Node &y, int level = 0) {
  ++segments;
  for (int i = 0; i < 6; i++) {
    W a = (W)x.p.t * y.val.v[i] + (W)y.p.t * x.val.v[i];
    W d = 8 * ((W)x.p.h * y.p.r + (W)y.p.h * x.p.r);
    if (a <= d * bounds[i])
      continue;
    assert(level < 10);
    Point p{x.p.t + y.p.t, x.p.r + y.p.r, x.p.h + y.p.h};
    p.normalize();

    Node z;
    z.set(p);
    segment(x, z, level + 1);
    segment(z, y, level + 1);
    return;
  }
}
vector<pair<L, L>> directions;
// All possible affine break lines 240 m t = a + b s.
void lines() {
  set<pair<L, L>> lin;
  auto leg = [&](L i, L j) {
    for (auto [a, b] : {pair{i, j}, pair{j, i}}) {
      lin.insert({a, b});
      lin.insert({a, -b});
      lin.insert({-a, b});
    }
  };
  assert(240 % S == 0);
  for (int h = 0; h <= S; h++) {
    leg(240 + h * 480 / S, 240);
    for (int j = 0; j < NH; j++) {
      bool used = false;
      for (int k : {1, 3}) {
        auto *w = row[k].f[j + 2].w;
        if ((h > 0 && w[h - 1]) || (h < S && w[h]))
          used = true;
      }
      if (used)
        leg(240 + h * 240 / S, 6 * l[j]);
    }
  }
  for (auto [a, b] : lin)
    if (a + max(0LL, b) > 0)
      directions.emplace_back(a, b);
}
void poly(L t, L T, L r, L R) {
  ++rectangles;
  vector<Line> list;
  auto add = [&](L j, L a, L b) {
    L d = gcd(j, gcd(a, b));
    list.push_back({j / d, a / d, b / d});
  };
  add(Q, t, 0);
  add(Q, T, 0);
  add(0, -r, Q);
  add(0, -R, Q);
  for (auto [a, b] : directions) {
    L hi = (a * Q + max(r * b, R * b)) / (240 * t);
    L lo = max(1LL, roundup(a * Q + min(r * b, R * b), 240 * T));
    for (L j = lo; j <= hi; j++)
      add(240 * j, a, b);
  }
  for (auto x : list)
    if (x.b) {
      vector<Point> pts;
      for (auto y : list) {
        L h = x.j * y.b - y.j * x.b;
        if (!h)
          continue;
        Point p{x.a * y.b - y.a * x.b, x.a * y.j - y.a * x.j, h};
        p.normalize();
        if ((W)p.t * Q < (W)t * p.h || (W)p.t * Q > (W)T * p.h ||
            (W)p.r * Q < (W)r * p.h || (W)p.r * Q > (W)R * p.h)
          continue;
        assert(p.h <= 100000000);
        pts.push_back(p);
      }
      sort(pts.begin(), pts.end());
      pts.erase(unique(pts.begin(), pts.end()), pts.end());
      Node prev;
      bool first = true;
      for (auto p : pts) {
        Node u;
        u.set(p);
        if (!first)
          segment(prev, u);
        prev = u;
        first = false;
      }
    }
}
void rec(L t, L T, L r, L R) {
  ++checks;
  Values v;
  v.compute(t, T, r, R);
  int i = 0;
  while (i < 6 && v.v[i] <= bounds[i])
    i++;
  if (i == 6)
    return;
  if (R - r <= stop && (T - t == 1 || (T - t) * Q <= t * stop)) {
    poly(t, T, r, R);
    return;
  }
  if ((T - t > 1 && (T - t) * Q >= (R - r) * t) || R - r <= 1) {
    L m = (t + T) / 2;
    rec(t, m, r, R);
    rec(m, T, r, R);
  } else {
    L m = (r + R) / 2;
    rec(t, T, r, m);
    rec(t, T, m, R);
  }
}

void read_input() {
  assert(scanf("%d%d", &S, &NH) == 2 && S == 16 && NH == 8);
  for (int i = 0; i < NH; i++)
    assert(scanf("%lld", l + i) == 1 && l[i] >= 20 && l[i] <= 100);
  assert(scanf("%lld%lld", cap, cap + 1) == 2 && cap[0] == 6510711 &&
         cap[1] == 3489289);
  L target[] = {8100000, 8100000, 9003000, 10008000, 6981000, 3493000, 7785000};
  for (int i = 0; i < 7; i++)
    assert(scanf("%lld", bounds + i) == 1 && bounds[i] == target[i]);
  for (int k = 0; k < 5; k++) {
    row[k].read(k);
    auto f = row[k].f;
    L total = 0, same = 0;
    for (int i = 0; i < NH + 2; i++) {
      total += f[i].s[S];
      if (i < 2)
        assert(f[i].s[S] <= cap[i]);
      else
        same += roundup(40 * f[i].s[S], l[i - 2]);
    }
    assert(total == (k == 4 ? cap[1] : B));
    if (k == 4)
      assert(f[0].s[S] == 0);
    assert(same <= 2496800);
  }
  L extra;
  assert(scanf("%lld", &extra) == EOF);
  lines();
}
void compact() {
  for (int j = 1; j < EMP; j++) {
    int n = j;
    while (n % 2 == 0)
      n /= 2;
    maskp[j] = (n % 3 == 0) + 2 * (n % 5 == 0);
    while (n % 3 == 0)
      n /= 3;
    while (n % 5 == 0)
      n /= 5;
    rest[j] = n;
  }
  for (int i = 0; i < 12; i++) {
    L t = Q >> i, T = i == 0 ? 5 * Q : 2 * t;
    checks = 0;
    stop = i <= 5 ? 40000 : 5000;
    rec(t, T, 0, Q);
    printf("level %d, boxes %lld\n", i, checks);
    fflush(stdout);
  }
  printf("rectangles %lld points %lld segments %lld\n", rectangles, vertices,
         segments);
}

constexpr int G = 640;
constexpr L H = 240LL * G * G, SCALE = 10000000000LL;
using Triple = array<L, 3>;
using Raw = array<L, 5>;

// Angular total variation estimates, in units of B. The second
// estimate bounds the other orientation (p=1,q=s).
void variation() {
  L capA[] = {9, 9, 8, 11, 1};
  for (int i = 0; i < 5; i++) {
    L n = 0, z = 0;
    for (int j = 0; j < NH + 2; j++) {
      auto &f = row[i].f[j];
      for (int k = 0; k < S; k++)
        n += max(0LL, f.w[k] - f.w[k + 1]) * S * (1 + (j >= 2));
      z += j < 2 ? f.s[S] : roundup(80 * f.s[S], l[j - 2]);
    }
    assert(n <= B * capA[i] && 4 * z <= 5 * B);
  }
}
// Knot positions are scaled by H. Each value is an upward rounding of
// P/(4s) times SCALE. Equal knots count with their trapezoid weights.
struct Frame {
  vector<L> v;
  vector<Raw> val;
  void form(int r, bool flip) {
    v = {0, 5 * H};
    for (auto [a, b] : directions) {
      L n = a * G * G + b * r * r;
      if (n > 0 && n < 5 * H)
        v.push_back(n);
    }
    for (int i = 1; i < 40; i++)
      v.push_back(i * H / 8);
    sort(v.begin(), v.end());
    v.erase(unique(v.begin(), v.end()), v.end());
    val.resize(v.size());
    L h = L(r) * r * 240;
    for (int i = 0; i < (int)v.size(); i++)
      for (int k = 0; k < 5; k++) {
        L a = row[k].vertex(v[i], flip ? H : h, flip ? h : H, k);
        val[i][k] = up((W)a * SCALE, 4 * B * h);
      }
    for (L a : val.back())
      assert(a == 0);
  }
  // Full trapezoids for single-site maxima of odd, even, exceptional.
  Triple single() const {
    Triple s{};
    for (int i = 0; i < (int)v.size(); i++) {
      L w = v[min(i + 1, (int)v.size() - 1)] - v[max(i - 1, 0)];
      auto &a = val[i];
      s[0] += up((W)w * max(a[0], a[1]), 2 * H);
      s[1] += up((W)w * (max(a[2], a[3]) + a[2]), 4 * H);
      s[2] += up((W)w * a[4], 2 * H);
    }
    return s;
  }
  struct Rat {
    L a, b;
    bool operator<(const Rat &o) const { return a * o.b < b * o.a; }
  };
  // Trapezoids in the base coordinate on the common refinement
  // of the a-dilates. Eligible bases have density 1/d.
  L grouped(const vector<L> &A, L d, L singlemax) const {
    vector<Rat> cuts;
    for (L a : A)
      for (L t : v)
        cuts.push_back({t, a});
    sort(cuts.begin(), cuts.end());
    L sums[2] = {};
    vector<int> at(A.size(), 0);
    L multiple = 512 * 243, rem = multiple * d;
    for (L a : A) {
      assert(multiple % a == 0);
      rem -= multiple / a;
    }
    assert(rem >= 0);
    for (int i = 0; i < (int)cuts.size(); i++) {
      Rat x = cuts[i];
      L m = 0, u = 0, w = 0;
      for (int j = 0; j < (int)A.size(); j++) {
        L t = x.a * A[j];
        auto &k = at[j];
        while (k + 1 < (int)v.size() && v[k + 1] * x.b <= t)
          ++k;
        if (k + 1 == (int)v.size())
          continue;
        auto chord = [&](int h) {
          return val[k][h] +
                 up((W)(t - v[k] * x.b) * (val[k + 1][h] - val[k][h]),
                    x.b * (v[k + 1] - v[k]));
        };
        L a = chord(0), b = chord(1);
        m += a;
        u += b;
        w += (A[j] % 3 ? b : a);
      }
      Rat y = cuts[max(0, i - 1)], z = cuts[min(i + 1, (int)cuts.size() - 1)];
      W num = z.a * y.b - y.a * z.b, den = 2 * H * z.b * y.b;
      sums[0] += up(num * max(m, u), den);
      sums[1] += up(num * max(m, w), den);
    }
    return up((W)max(sums[0], sums[1]) * multiple + (W)rem * singlemax,
              d * multiple);
  }
};
void tail() {
  variation();
  vector<L> tiny = {1, 2, 4, 8}, large;
  for (L i = 1; i <= 512; i *= 2)
    for (L j = i; j <= 512; j *= 3)
      large.push_back(j);
  assert(large.size() <= 40);
  L best[7] = {};
  for (int r = 1; r <= G; r++) {
    L views[2][4];
    for (int flip = 0; flip < 2; flip++) {
      Frame f;
      f.form(r, flip);
      auto u = f.single();
      views[flip][0] = f.grouped(tiny, 2, u[0]);
      views[flip][1] = f.grouped(large, 3, u[0]);
      views[flip][2] = u[1];
      views[flip][3] = u[2];
    }
    auto a = views[0], b = views[1];
    L z[7] = {a[0] + b[0],
              a[1] + b[1],
              max(a[2] + b[0], a[0] + b[2]),
              max(a[2] + b[1], a[1] + b[2]),
              a[2] + b[2],
              max(max(a[0], a[2]) + b[3], a[3] + max(b[0], b[2])),
              a[3] + b[3]};
    for (int i = 0; i < 7; i++)
      best[i] = max(best[i], z[i]);
  }
  L hinge = up(700 * (W)SCALE, 8 * G * G);
  // Right, midpoint, and class-sum discrepancy estimates from the text.
  L mid = up(103 * (W)SCALE, 8192), far = up(3400 * (W)SCALE, 20000000000LL);
  printf("mesh %d, orbit sizes %zu and %zu, units 1/%lld\n", G, tiny.size(),
         large.size(), SCALE);
  printf("interpolation %lld, discrete %lld and %lld\n", hinge, mid, far);
  for (L x : best)
    printf(" %lld", x);
  printf("\n");
  fflush(stdout);
  for (int i : {0, 2, 4})
    assert(best[i] + hinge + mid <= bounds[0] * (SCALE / B));
  for (int i : {1, 3, 4})
    assert(best[i] + hinge + far <= bounds[6] * (SCALE / B));
  for (int i : {5, 6})
    assert(best[i] + hinge + mid <= bounds[i - 1] * (SCALE / B));
}

int main() {
  read_input();
  tail();
  compact();
}
