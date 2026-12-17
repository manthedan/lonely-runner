"""Find the triangle certificates for the bounded boxes of section 9 and write them as Lean data.

Each test bounds a sum of rows on a polygon. A randomized search, run as a C++ program, cuts the
root triangles until the exact integer test of lean/Gain55/Arrange.lean holds on each piece. The
output is not trusted: the kernel evaluates every check. A full search takes about an hour of CPU
time and needs g++. The option --check only compares the statements and the layout of the Lean
files with a new rendering of the trees that they contain.
"""

import argparse
import math
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "lean" / "Gain55"

sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "gain55"))
import data  # noqa: E402

SEARCH = r"""
#include <bits/stdc++.h>
using namespace std;
using I = long long;
using Z = __int128;
using D = double;
const I LIMIT = 1 << 20;  // bound on the homogeneous coordinates of a vertex

// Line tables of a profile. A pair (P, R) stands for P*X + R*s.
struct Profile {
  int K;
  vector<I> a, e;
  vector<vector<pair<I, I>>> upper, lower;
};

pair<I, I> baseLine(const Profile& f, int i) {
  if (i == 0) return {0, 0};
  if (i == f.K + 1) return {2 * f.a[f.K], 0};
  return {2 * (f.a[i - 1] - (i - 1) * f.e[i]) - f.K * f.e[i], f.K * f.e[i]};
}

void build(Profile& f, int r, bool plus) {
  int K = f.K;
  f.upper.assign(K + 3, vector<pair<I, I>>(K + 3, {0, 0}));
  f.lower = f.upper;
  auto step = [&](int i) { return i == 0 || i == K + 1 ? 0 : f.e[i]; };
  for (int m = 0; m <= K + 1; m++)
    for (int up = 0; up < 2; up++) {
      auto& T = up ? f.upper : f.lower;
      T[m][m] = baseLine(f, m);
      for (int i = m; i <= K; i++) {
        I J = step(i + 1) - step(i);
        T[m][i + 1] = T[m][i];
        if (up ? J > 0 : J < 0) {
          T[m][i + 1].first -= J * (K + 2 * i);
          T[m][i + 1].second += J * K;
        }
      }
      for (int i = m; i >= 1; i--) {
        I J = step(i) - step(i - 1);
        T[m][i - 1] = T[m][i];
        if (up ? J > 0 : J < 0) {
          T[m][i - 1].first += J * (K + 2 * (i - 1));
          T[m][i - 1].second -= J * K;
        }
      }
    }
  for (int i = 0; i <= K + 1; i++) {
    f.upper[K + 1][i] = {2 * f.a[K], 0};
    f.lower[0][i] = plus ? make_pair(0LL, 0LL) : make_pair(2 * f.a[K] / r, -2 * f.a[K] / r);
    f.lower[K + 2][i] = {0, 0};
  }
}

struct Component { Profile f; I w; int step, skip; bool ordinary; };
struct Point { I x, y, q; };
struct Test {
  string name;
  int r;
  bool plus;
  I p, k, cap, C;
  vector<Component> f, g;
  vector<array<Point, 3>> roots;
};

int piece(I K, I X, I s) {
  if (s <= X) return 0;
  if (3 * X <= s) return K + 1;
  return (int)((K * (s - X)) / (2 * X) + 1);
}

// The vertex values of a row, as in arrRow.
void addRow(const Test& t, const Component& c, const I* X, const I* Y, const I* Q, bool zeroX,
            bool zeroY, Z* R, long& terms) {
  const Profile& f = c.f;
  I K = f.K, last = 0, a = LLONG_MAX, b = LLONG_MAX;
  for (int i = 0; i < 3; i++) {
    I d = 2 * c.step * Q[i];
    last = max(last, (3 * X[i] + Y[i]) / d);
    a = min(a, max(0LL, X[i] - Y[i]) / d);
    b = min(b, max(0LL, Y[i] - (t.r - 1) * X[i]) / d);
  }
  I first = c.ordinary ? max(a, b) : a;
  I sX = X[0] + X[1] + X[2], sY = Y[0] + Y[1] + Y[2];
  for (I u = first + 1; u <= last; u++) {
    I n = u * c.step;
    if (c.skip && n % c.skip == 0) continue;
    terms++;
    I z[3], sz = 0, T[3], sT = 0;
    int hi[3], lo[3];
    for (int i = 0; i < 3; i++) {
      z[i] = 2 * n * Q[i];
      sz += z[i];
      hi[i] = piece(K, X[i], z[i] + Y[i]);
      lo[i] = piece(K, X[i], max(0LL, z[i] - Y[i]));
    }
    int m = hi[0] == hi[1] && hi[1] == hi[2] ? hi[0] : zeroX ? K + 1 : piece(K, sX, sz + sY);
    int l = lo[0] == lo[1] && lo[1] == lo[2] ? lo[0]
            : zeroX                          ? K + 2
                                             : piece(K, sX, max(0LL, sz - sY));
    for (int i = 0; i < 3; i++) {
      auto& u1 = f.upper[m][hi[i]];
      auto& l1 = f.lower[l][lo[i]];
      I v = u1.first * X[i] + u1.second * (z[i] + Y[i]) -
            (l1.first * X[i] + l1.second * (z[i] - Y[i]));
      T[i] = max(0LL, v);
      sT += T[i];
    }
    if (zeroY) {
      I s = 0, S[3], sS = 0;
      int i0 = min({lo[0], lo[1], lo[2]}), i1 = max({hi[0], hi[1], hi[2]});
      for (int i = max(i0, 1); i <= min<int>(i1, K); i++) s = max(s, f.e[i]);
      bool ok = true;
      for (int i = 0; i < 3; i++) {
        S[i] = 2 * K * s * Y[i];
        sS += S[i];
        if (T[i] > 4 * S[i]) ok = false;
      }
      if (!ok || sT > sS) copy(S, S + 3, T);
    }
    for (int i = 0; i < 3; i++) R[i] += (Z)c.w * T[i];
  }
}

// Exact copy of arrLeaf. The result is -1 if the triangle passes, else the violation.
D evaluate(const Test& t, const Point* v, long& terms, D gamma) {
  I X[3], Y[3], Q[3];
  Z R[3] = {0, 0, 0};
  for (int i = 0; i < 3; i++) X[i] = v[i].x, Y[i] = v[i].y, Q[i] = v[i].q;
  bool zx = !X[0] || !X[1] || !X[2], zy = !Y[0] || !Y[1] || !Y[2];
  terms = 0;
  for (auto& c : t.f) addRow(t, c, X, Y, Q, zx, zy, R, terms);
  for (auto& c : t.g) addRow(t, c, Y, X, Q, zy, zx, R, terms);
  if (t.k) {
    I p = t.p, h[3], c[3], hs, cs;
    auto line = [&](I m, I& h, I& c) {
      I n = m / p;
      h = p * (m - n);
      c = m * (m + 1) - p * n * (n + 1);
    };
    for (int i = 0; i < 3; i++) line(p * (X[i] + Y[i]) / (2 * Q[i]), h[i], c[i]);
    I sx = X[0] + X[1] + X[2], sy = Y[0] + Y[1] + Y[2];
    line(p * max(0LL, sy - sx) / (2 * (Q[0] + Q[1] + Q[2])), hs, cs);
    for (int i = 0; i < 3; i++) {
      I S = max(0LL, h[i] * (X[i] + Y[i]) + cs * Q[i] + hs * X[i] - c[i] * Q[i] - hs * Y[i]);
      R[i] += (Z)2 * t.k * S;
    }
  }
  D worst = -1e300;
  bool ok = true;
  for (int i = 0; i < 3; i++)
    for (int j = i; j < 3; j++) {
      Z l = R[i] * Q[j] + R[j] * Q[i], r = (Z)t.C * ((Z)X[i] * Y[j] + (Z)X[j] * Y[i]);
      if (l > r) ok = false;
      worst = max(worst, (D)(l - r) / ((D)t.C * Q[i] * Q[j] * 2));
    }
  if (ok) return -1;
  if (gamma > 0) {
    D xc = 0, yc = 0;
    for (int i = 0; i < 3; i++) xc += (D)X[i] / Q[i] / 3, yc += (D)Y[i] / Q[i] / 3;
    worst /= pow(max(1e-12, xc * yc), gamma);
  }
  return max(worst, 1e-30);
}

Z det(Point a, Point b, Point c) {
  return (Z)a.x * ((Z)b.y * c.q - (Z)b.q * c.y) - (Z)a.y * ((Z)b.x * c.q - (Z)b.q * c.x) +
         (Z)a.q * ((Z)b.x * c.y - (Z)b.y * c.x);
}
Z absZ(Z x) { return x < 0 ? -x : x; }
Z gcdZ(Z a, Z b) {
  while (b) { Z r = a % b; a = b; b = r; }
  return a;
}
bool reduce(Z x, Z y, Z q, Point& o) {
  if (q <= 0 || x < 0 || y < 0) return false;
  Z g = gcdZ(gcdZ(x, y), q);
  x /= g, y /= g, q /= g;
  if (x >= LIMIT || y >= LIMIT || q >= LIMIT) return false;
  o = Point{(I)x, (I)y, (I)q};
  return true;
}
bool mix(I i, Point A, I j, Point B, Point& o) {
  return reduce((Z)i * A.x + (Z)j * B.x, (Z)i * A.y + (Z)j * B.y, (Z)i * A.q + (Z)j * B.q, o);
}

// The kink lines a*x + b*y = c that cross a triangle.
struct Line { I a, b, c; };
void kinkLines(const Test& t, const Point* v, vector<Line>& out) {
  out.clear();
  auto add = [&](const Component& c, bool reversed) {
    I K = c.f.K;
    D top = 0;
    for (int i = 0; i < 3; i++) {
      D X = reversed ? v[i].y : v[i].x, Y = reversed ? v[i].x : v[i].y;
      top = max(top, (3 * X + Y) / (2.0 * v[i].q));
    }
    for (int i = 0; i <= K; i++) {
      I s0 = i ? c.f.e[i] : 0, s1 = i < K ? c.f.e[i + 1] : 0;
      if (s1 == s0 && i) continue;
      I A = K + 2 * i, B = s1 < s0 ? -K : K;
      for (I j = c.step; j <= top + 1; j += c.step) {
        if (c.skip && j % c.skip == 0) continue;
        Line l = reversed ? Line{B, A, 2 * j * K} : Line{A, B, 2 * j * K};
        bool pos = false, neg = false;
        for (int k = 0; k < 3; k++) {
          Z s = (Z)l.a * v[k].x + (Z)l.b * v[k].y - (Z)l.c * v[k].q;
          if (s > 0) pos = true;
          if (s < 0) neg = true;
        }
        if (pos && neg) out.push_back(l);
      }
    }
  };
  for (auto& c : t.f) add(c, false);
  for (auto& c : t.g) add(c, true);
  if (t.k) {
    D lo = 1e18, hi = -1e18;
    for (int i = 0; i < 3; i++) {
      D b = t.p * (D)(v[i].y - v[i].x) / (2.0 * v[i].q);
      lo = min(lo, b), hi = max(hi, b);
    }
    for (I m = max(0LL, (I)ceil(lo)); m <= hi; m++)
      if (m % t.p) out.push_back(Line{-t.p, t.p, 2 * m});
  }
}

// Parameters of the greedy choice of a cut.
struct Strategy { D power, sizeCost, innerCost; int lines, inner; D gamma = 0; };
vector<Strategy> STRATEGIES = {
    {1, .01, 1, 40, 40},  {.5, .01, 1, 40, 40},     {.7, .02, 1, 30, 30},  {.35, .01, 1, 40, 40},
    {1, .03, 1.3, 40, 20}, {.5, .03, .8, 40, 40},    {1.5, .01, 1, 40, 40}, {1, .01, 1, 40, 40, 1},
    {.5, .01, 1, 40, 40, .5}, {.5, .01, 1, 40, 40, 1}};
struct Node { Point v[3]; int child[3]; int n; Point d; long cost, leaves; };
vector<Node> nodes;
mt19937_64 rng(7);
D power(D v, D e) { return v <= 0 ? 0 : pow(v, e); }
long leafCost(long terms) { return terms + 12; }

Strategy randomStrategy() {
  Strategy s = STRATEGIES[rng() % STRATEGIES.size()];
  s.power *= 0.8 + 0.4 * (rng() % 1000) / 1000.;
  s.sizeCost *= 0.5 + (rng() % 1000) / 700.;
  s.innerCost *= 0.8 + 0.4 * (rng() % 1000) / 1000.;
  s.lines = 20 + rng() % 50;
  int g = rng() % 4;
  s.gamma = g == 0 ? 0 : g == 1 ? 0.5 : g == 2 ? 1 : (rng() % 1000) / 1000.;
  return s;
}

// Choose the cut with the least total violation, on an edge or at a crossing of two kink lines.
bool chooseCut(const Test& t, const Point* v, const Strategy& s, Point& cut) {
  static vector<Line> L;
  kinkLines(t, v, L);
  D best = 1e300;
  bool found = false;
  long terms;
  Z area = det(v[0], v[1], v[2]);
  auto value = [&](const Point* w) { return power(evaluate(t, w, terms, s.gamma), s.power); };
  auto size = [&](Point m) { return 1 + s.sizeCost * log2((D)m.q + m.x + m.y + 1); };
  for (int e = 0; e < 3; e++) {
    Point A = v[e], B = v[(e + 1) % 3], C = v[(e + 2) % 3];
    D length = hypot((D)A.x / A.q - (D)B.x / B.q, (D)A.y / A.q - (D)B.y / B.q);
    set<pair<I, I>> seen;
    auto attempt = [&](I i, I j) {
      if (i <= 0 || j <= 0 || !seen.insert({i, j}).second) return;
      Point M;
      if (!mix(i, A, j, B, M)) return;
      Point l[3] = {A, M, C}, r[3] = {M, B, C};
      D left = value(l), right = value(r), score = (left + right) * size(M);
      D f = (D)j * B.q / ((D)i * A.q + (D)j * B.q);
      score -= 1e-9 * length * min(f, 1 - f);
      if (score < best) best = score, cut = M, found = true;
    };
    auto approximate = [&](D x) {  // the convergents of the ratio x
      I h0 = 1, h1 = 0, k0 = 0, k1 = 1;
      for (int i = 0; i < 9; i++) {
        D f = floor(x);
        if (f > 1e6) break;
        I h = (I)f * h0 + h1, k = (I)f * k0 + k1;
        h1 = h0, h0 = h, k1 = k0, k0 = k;
        if (h > 0 && k > 0) {
          if (h > LIMIT * 4 || k > LIMIT * 4) break;
          attempt(k, h);
        }
        D g = x - f;
        if (g < 1e-9) break;
        x = 1 / g;
      }
    };
    approximate((D)A.q / B.q);
    attempt((B.q + A.q - 1) / A.q, (A.q + B.q - 1) / B.q);
    size_t step = max<size_t>(1, L.size() / s.lines), offset = step > 1 ? rng() % step : 0;
    for (size_t i = offset; i < L.size(); i += step) {
      auto& l = L[i];
      D a = (D)((Z)l.a * A.x + (Z)l.b * A.y - (Z)l.c * A.q);
      D b = (D)((Z)l.a * B.x + (Z)l.b * B.y - (Z)l.c * B.q);
      if ((a > 0 && b < 0) || (a < 0 && b > 0)) approximate(fabs(a) / fabs(b));
    }
  }
  vector<pair<D, Point>> candidates;
  size_t n = L.size();
  D pairs = (D)n * (n - 1) / 2, keep = pairs > 1500 ? 1500.0 / pairs : 1;
  for (size_t i = 0; i < n; i++)
    for (size_t k = i + 1; k < n; k++) {
      if (keep < 1 && (rng() % 1000000) > keep * 1e6) continue;
      auto &l = L[i], &g = L[k];
      Z z = (Z)l.a * g.b - (Z)l.b * g.a;
      if (z == 0) continue;
      Z x = (Z)l.c * g.b - (Z)l.b * g.c, y = (Z)l.a * g.c - (Z)l.c * g.a;
      if (z < 0) z = -z, x = -x, y = -y;
      Point p;
      if (!reduce(x, y, z, p)) continue;
      Z s1 = det(v[0], v[1], p), s2 = det(p, v[1], v[2]), s3 = det(v[0], p, v[2]);
      if (area < 0) s1 = -s1, s2 = -s2, s3 = -s3;
      if (s1 <= 0 || s2 <= 0 || s3 <= 0) continue;
      I X[3] = {p.x, p.x, p.x}, Y[3] = {p.y, p.y, p.y}, Q[3] = {p.q, p.q, p.q};
      Z R[3] = {0, 0, 0};
      for (auto& c : t.f) addRow(t, c, X, Y, Q, false, false, R, terms);
      for (auto& c : t.g) addRow(t, c, Y, X, Q, false, false, R, terms);
      candidates.push_back({-(D)R[0] / p.q / ((D)p.x * p.y / ((D)p.q * p.q)), p});
    }
  sort(candidates.begin(), candidates.end(), [](auto& p, auto& q) { return p.first < q.first; });
  int count = 0;
  Point last{0, 0, 0};
  for (auto& c : candidates) {
    Point p = c.second;
    if (p.x == last.x && p.y == last.y && p.q == last.q) continue;
    last = p;
    if (++count > s.inner) break;
    Point a[3] = {v[0], v[1], p}, b[3] = {p, v[1], v[2]}, d[3] = {v[0], p, v[2]};
    D va = value(a), vb = value(b), vd = value(d);
    D score = (va + vb + vd) * size(p) * s.innerCost;
    if (score < best) best = score, cut = p, found = true;
  }
  return found;
}

int makeNode(const Point* v) {
  Node n;
  copy(v, v + 3, n.v);
  n.n = 0, n.cost = 0, n.leaves = 1;
  n.child[0] = n.child[1] = n.child[2] = -1;
  nodes.push_back(n);
  return nodes.size() - 1;
}
int join(const Point* v, Point d, int c, const int* child) {
  int n = makeNode(v);
  Node& N = nodes[n];
  N.n = c, N.d = d, N.cost = 2, N.leaves = 0;
  for (int i = 0; i < c; i++) {
    N.child[i] = child[i];
    N.cost += nodes[child[i]].cost;
    N.leaves += nodes[child[i]].leaves;
  }
  return n;
}
int children(const Point* v, Point d, Point (*o)[3]) {
  int c = 0;
  for (int i = 0; i < 3; i++) {
    copy(v, v + 3, o[c]);
    o[c][i] = d;
    if (det(o[c][0], o[c][1], o[c][2]) != 0) c++;
  }
  return c;
}

// Subdivide greedily within a budget.
int greedy(const Test& t, const Point* v, const Strategy& s, long& left, int depth) {
  long terms;
  D e = evaluate(t, v, terms, s.gamma);
  left -= leafCost(terms);
  if (left < 0) return -1;
  if (e < 0) {
    int n = makeNode(v);
    nodes[n].cost = leafCost(terms);
    return n;
  }
  if (depth > 45) return -1;
  left += leafCost(terms);
  Point cut, o[3][3];
  if (!chooseCut(t, v, s, cut)) return -1;
  int c = children(v, cut, o), child[3];
  for (int i = 0; i < c; i++)
    if ((child[i] = greedy(t, o[i], s, left, depth + 1)) < 0) return -1;
  return join(v, cut, c, child);
}

// The simplest cut of the longest edge in its middle fifth.
bool bisect(const Point* v, Point& cut) {
  int best = -1;
  D length = -1;
  for (int e = 0; e < 3; e++) {
    Point A = v[e], B = v[(e + 1) % 3];
    D l = hypot((D)A.x / A.q - (D)B.x / B.q, (D)A.y / A.q - (D)B.y / B.q);
    if (l > length) length = l, best = e;
  }
  Point A = v[best], B = v[(best + 1) % 3];
  for (I q = 1; q < 4000; q++)
    for (I p = 1; p <= q; p++)
      for (int swap = 0; swap < 2; swap++) {
        I i = swap ? p : q, j = swap ? q : p;
        D f = (D)j * B.q / ((D)i * A.q + (D)j * B.q);
        if (f > 0.4 && f < 0.6 && mix(i, A, j, B, cut)) return true;
      }
  return false;
}

// The best of several greedy subdivisions. If all fail, cut once and recurse.
int solve(const Test& t, const Point* v, long limit, int tries, int depth) {
  int best = -1;
  long cost = limit;
  for (int i = 0; i < tries; i++) {
    Strategy s = i < (int)STRATEGIES.size() ? STRATEGIES[i] : randomStrategy();
    long left = cost - 1;
    size_t size = nodes.size();
    int n = greedy(t, v, s, left, 0);
    if (n >= 0 && nodes[n].cost < cost) cost = nodes[n].cost, best = n;
    else nodes.resize(size);
  }
  if (best >= 0) return best;
  if (depth > 40) return -1;
  for (int a = 0; a < 4; a++) {
    Point cut, o[3][3];
    Strategy s = randomStrategy();
    if (a < 3 ? !bisect(v, cut) : !chooseCut(t, v, s, cut)) continue;
    int c = children(v, cut, o), child[3];
    for (int i = 0; i < c; i++)
      if ((child[i] = solve(t, o[i], limit, tries, depth + 1)) < 0) return -1;
    return join(v, cut, c, child);
  }
  return -1;
}

void refresh(int n) {
  Node& N = nodes[n];
  if (!N.n) return;
  N.cost = 2, N.leaves = 0;
  for (int i = 0; i < N.n; i++) {
    refresh(N.child[i]);
    N.cost += nodes[N.child[i]].cost;
    N.leaves += nodes[N.child[i]].leaves;
  }
}

// Replace random subtrees by cheaper ones.
void improve(const Test& t, int root, int rounds) {
  for (int r = 0; r < rounds; r++) {
    int cur = root, parent = -1, slot = 0, stop = rng() % 14;
    for (int i = 0; i < stop && nodes[cur].n; i++) {
      long total = 0;
      for (int j = 0; j < nodes[cur].n; j++) total += nodes[nodes[cur].child[j]].cost;
      long x = rng() % total;
      int j = 0;
      while (x >= nodes[nodes[cur].child[j]].cost) x -= nodes[nodes[cur].child[j++]].cost;
      parent = cur, slot = j, cur = nodes[cur].child[j];
    }
    if (!nodes[cur].n || parent < 0) continue;
    Point v[3];
    copy(nodes[cur].v, nodes[cur].v + 3, v);
    long old = nodes[cur].cost, left = old - 1;
    Strategy s = randomStrategy();
    size_t size = nodes.size();
    int n = greedy(t, v, s, left, 0);
    if (n >= 0 && nodes[n].cost < old) nodes[parent].child[slot] = n, refresh(root);
    else nodes.resize(size);
  }
}

bool verify(const Test& t, int n) {
  if (!nodes[n].n) {
    long terms;
    return evaluate(t, nodes[n].v, terms, 0) < 0;
  }
  for (int i = 0; i < nodes[n].n; i++)
    if (!verify(t, nodes[n].child[i])) return false;
  return true;
}

string text(Z x) {
  if (!x) return "0";
  string r;
  for (; x; x /= 10) r += char('0' + (int)(x % 10));
  reverse(r.begin(), r.end());
  return r;
}
void dump(int n, string& o) {  // in the notation of ArrTree
  const Node& N = nodes[n];
  if (!N.n) { o += "o"; return; }
  Z a = absZ(det(N.d, N.v[1], N.v[2])), b = absZ(det(N.v[0], N.d, N.v[2]));
  Z c = absZ(det(N.v[0], N.v[1], N.d)), g = gcdZ(a, gcdZ(b, c));
  a /= g, b /= g, c /= g;
  o += !c ? "(a " + text(a) + " " + text(b) : !a ? "(b " + text(b) + " " + text(c)
       : !b ? "(c " + text(c) + " " + text(a) : "(d " + text(a) + " " + text(b) + " " + text(c);
  for (int i = 0; i < N.n; i++) o += ' ', dump(N.child[i], o);
  o += ')';
}

I readInt() { I x; if (!(cin >> x)) exit(1); return x; }

int main() {  // one test on the standard input, one tree per line on the standard output
  Test t;
  cin >> t.name;
  t.r = readInt(), t.plus = readInt(), t.p = readInt(), t.k = readInt(), t.cap = readInt();
  I den = t.p * (t.p - 1);
  t.C = 2 * den * (t.cap + t.k);
  for (int side = 0; side < 2; side++)
    for (I count = readInt(); count--;) {
      Component c;
      I kind = readInt(), q = readInt(), size = readInt();
      for (I i = 0; i < size; i++) c.f.a.push_back(readInt());
      c.f.K = size - 1;
      c.f.e.assign(size + 1, 0);
      for (int i = 1; i < size; i++) c.f.e[i] = c.f.a[i] - c.f.a[i - 1];
      c.ordinary = !(side && t.plus);
      build(c.f, t.r, !c.ordinary);
      c.step = kind == 1 ? q : 1, c.skip = kind == 2 ? q : 0;
      c.w = kind == 0 ? den : kind == 1 ? den * q : den * q / (q - 1);
      (side ? t.g : t.f).push_back(c);
    }
  for (I count = readInt(); count--;) {
    Point v[3];
    for (auto& p : v) p.x = readInt(), p.y = readInt(), p.q = readInt();
    nodes.clear();
    int n = solve(t, v, 30000, 10, 0);
    if (n < 0) return 1;
    refresh(n);
    improve(t, n, 300);
    refresh(n);
    if (!verify(t, n)) return 1;
    string o;
    dump(n, o);
    cout << o << endl;
  }
}
"""

FULL, MULT, NON = 0, 1, 2
# The bounded boxes X, Y, X0, Y0: 0 <= x <= y, x <= X, y <= Y, and x <= X0 or y <= Y0.
BOX = {2: (12, 36, 6, 12), 3: (14, 68, 8, 20), 5: (20, 88, 12, 30), 7: (22, 102, 14, 32)}
LARGE_BOX = (14, 16, 14, 16)
# The tests are spread over modules so that each stays below 6 GB and about a minute.
LARGE_GROUPS = {"A": (11, 13, 17), "B": (19, 23), "C": (29, 31), "D": (37,), "E": (41,),
                "F": (43,), "G": (47,)}  # fmt: skip
PART = 400  # triangles in one theorem
JOINT_TESTS = ("u", "d", "wz", "zw", "oo", "oz", "zo")
JOINT_GROUPS = {
    "2": (((2, 0), (2, 1)), JOINT_TESTS),
    "3a": (((3, 0),), JOINT_TESTS),
    "3b": (((3, 1),), JOINT_TESTS),
    "5A": (((5, 1),), JOINT_TESTS[:2]),
    "5B": (((5, 1),), JOINT_TESTS[2:]),
    "7A": (((7, 1),), JOINT_TESTS[:2]),
    "7B": (((7, 1),), JOINT_TESTS[2:]),
}


def fan(*points):
    """Cut a convex polygon into triangles. A point is (x, y, q) for (x/q, y/q)."""
    points = [p if len(p) == 3 else (*p, 1) for p in points]
    return [(points[0], points[i], points[i + 1]) for i in range(1, len(points) - 1)]


def box_roots(box):
    X, Y, X0, Y0 = box
    roots = fan((0, 0), (X, X), *([(X, Y0)] if X < Y0 else []), (0, Y0))
    if Y0 < Y:
        roots += fan((0, Y0), (X0, Y0), (X0, Y), (0, Y))
    return roots


class Test:
    """A test: its name, its Lean expression, the input of the search and the root triangles."""

    def __init__(self, name, lean, r, plus, p, k, cap, fwd, rev, roots, box=None):
        self.name, self.lean, self.roots, self.box = "arr_" + name, lean, roots, box
        row = [self.name, r, int(plus), p, k, cap]
        for side in (fwd, rev):
            row.append(len(side))
            for table, kind in side:
                row += [kind, p, len(table), *table]
        row.append(len(roots))
        self.input = " ".join(map(str, row + [c for root in roots for v in root for c in v]))


def main_tests():
    F, A = [(data.MAIN, FULL)], [(data.AUX, FULL)]
    triangle = fan((0, 0), (14, 14), (0, 14))
    mixed = fan((0, 2), (4, 6, 3), (4, 42, 3), (0, 14))
    kernel = fan((0, 2, 3), (2, 2, 3), (4, 4, 3), (40, 57, 30), (0, 19, 10))
    middle = fan((0, 19, 10), (40, 57, 30), (4, 12, 3), (0, 4))
    far = fan((4, 4, 3), (4, 4), (4, 12, 3)) + fan((0, 4), (4, 4), (14, 14), (0, 14))
    far += fan((0, 14), (4, 14), (4, 30), (0, 30))
    rows = [
        ("main_near", "arrMainK", 1100000, F, F, fan((0, 0), (2, 2, 3), (0, 2, 3))),
        ("main_kernel", "arrMainK", 2000800, F, F, kernel),
        ("main_middle", "arrMainK", 1800000, F, F, middle),
        ("main_far", "arrMainK", 1254000, F, F, far),
        ("main_row", "arrMainR", 1000400, F, [], triangle),
        ("main_rev", "arrMainS", 1475000, [], F, triangle),
        ("main_mixed", "arrMainR", 400000, F, [], mixed),
        ("aux_kernel", "arrAuxK", 2002000, A, A, fan((0, 0), (14, 14), (14, 18), (0, 18))),
        ("aux_row", "arrAuxR", 1001000, A, [], triangle),
        ("aux_rev", "arrAuxS", 1380000, [], A, triangle),
        ("aux_mixed", "arrAuxR", 580000, A, [], mixed),
    ]
    return [Test(n, f"{lean} {cap}", 1, n.startswith("aux"), 2, 0, cap, f, g, roots)
            for n, lean, cap, f, g, roots in rows]  # fmt: skip


def large_tests(p):
    table, k, u, d = data.LARGE[p]
    t, f, roots = f"large{p}", [(table, FULL)], box_roots(LARGE_BOX)
    return [Test(f"L{p}_{n}", f"{t}.arrTest {lean}", 1, True, p, kk, cap, f, f, roots, LARGE_BOX)
            for n, lean, kk, cap in (("u", f"0 (2*{t}.u)", 0, 2 * u),
                                     ("d", f"(2*{t}.k) (2*{t}.d)", 2 * k, 2 * d))]  # fmt: skip


def joint_tests(p, i, names):
    W, B, E, k, u, d, m, l = data.JOINT[p, i]
    name = f"{p}{'ab'[i]}"
    t, box = "joint" + name, BOX[p]
    rows = {"w": [(W, FULL)], "o": [(B, FULL), (E, FULL)], "z": [(B, MULT), (E, NON)]}
    tests = [("u", "ww", "0", "2*u"), ("d", "ww", "2*k", "2*d"), ("wz", "wz", "0", "m"),
             ("zw", "zw", "0", "m"), ("oo", "oo", "0", "2*l"), ("oz", "oz", "0", "2*l"),
             ("zo", "zo", "0", "2*l")]  # fmt: skip
    value = {"0": 0, "m": m, "2*u": 2 * u, "2*k": 2 * k, "2*d": 2 * d, "2*l": 2 * l}
    lean = {"0": "0", "m": f"{t}.m", **{f"2*{c}": f"(2*{t}.{c})" for c in "ukdl"}}
    return [Test(f"J{name}_{n}", f"{t}.arrTest {t}.ext{s[0].upper()} {t}.ext{s[1].upper()} "
                 f"{lean[kk]} {lean[cap]}", i + 1, False, p, value[kk], value[cap], rows[s[0]],
                 rows[s[1]], box_roots(box), box)
            for n, s, kk, cap in tests if n in names]  # fmt: skip


def wrap(text):
    """Break a tree at blanks."""
    lines, line = [], " "
    for word in text.split(" "):
        if len(line) + len(word) + 1 > 98:
            lines.append(line)
            line = " "
        line += " " + word
    return "\n".join([*lines, line])


def point(v):
    return "⟨{}, {}, {}⟩".format(*v)


def parse(words):
    """Read a tree as nested tuples (kind, weights, children) or "o"."""
    word = next(words)
    if word == "o":
        return word
    weights = [int(next(words)) for _ in range(3 if word == "(d" else 2)]
    children = [parse(words) for _ in weights]
    if next(words) != ")":
        raise ValueError("Malformed tree")
    return word[1], weights, children


def leaves(tree):
    return 1 if tree == "o" else sum(map(leaves, tree[2]))


def unparse(tree):
    if tree == "o":
        return tree
    return f"({tree[0]} {' '.join(map(str, tree[1]))} {' '.join(map(unparse, tree[2]))})"


def cut(kind, weights, triangle):
    """The point of a cut and the triangles of the children."""
    A, B, C = triangle
    i, j, k = {"a": (*weights, 0), "b": (0, *weights), "c": (weights[-1], 0, weights[0]),
               "d": weights}[kind]  # fmt: skip
    D = [i * x + j * y + k * z for x, y, z in zip(A, B, C, strict=True)]
    D = tuple(c // math.gcd(*D) for c in D)
    parts = {"A": (D, B, C), "B": (A, D, C), "C": (A, B, D)}
    return D, [parts[c] for c in {"a": "AB", "b": "BC", "c": "AC", "d": "ABC"}[kind]]


def render_check(test, name, triangle, text):
    """A tree and the theorem that it passes. Large trees are split into several theorems."""

    def statement(name, triangle, tree):
        return (f"theorem {name} :\n    ({test.lean}).check\n"
                f"      {' '.join(map(point, triangle))} {tree} = true :=")  # fmt: skip

    def definition(name, text):
        return f"private def {name} : ArrTree :=\n{wrap(text)}\n\n"

    tree_name = name.replace(test.name + "_", test.name + "_t")
    tree = parse(iter(text.replace(")", " )").split()))
    if leaves(tree) <= PART:
        return definition(tree_name, text) + statement(name, triangle, tree_name) + (
            " by decide +kernel\n\n")  # fmt: skip
    out = []

    def split(tree, triangle):
        """The skeleton above the parts and its proof."""
        if leaves(tree) <= PART:
            part = f"_{len(out) + 1}"
            out.append(render_check(test, name + part, triangle, unparse(tree)))
            return tree_name + part, name + part
        kind, weights, children = tree
        D, triangles = cut(kind, weights, triangle)
        trees, proofs = zip(*map(split, children, triangles), strict=True)
        return (f"({kind} {' '.join(map(str, weights))} {' '.join(trees)})",
                f"(arrCut_{kind} {point(D)} rfl (fun _ => rfl) {' '.join(proofs)})")  # fmt: skip

    skeleton, proof = split(tree, triangle)
    out.append(definition(tree_name, skeleton))
    out.append(f"{statement(name, triangle, tree_name)}\n{wrap(proof[1:-1])}\n\n")
    return "".join(out)


def render_test(test, trees):
    n = test.name
    out = [render_check(test, f"{n}_{i}", root, tree)
           for i, (root, tree) in enumerate(zip(test.roots, trees, strict=True), 1)]  # fmt: skip
    if test.box:
        X, Y, X0, Y0 = test.box
        names = iter(f"⟨_, {n}_{i}⟩" for i in range(1, len(trees) + 1))
        parts = [".inl rfl" if X == Y0 else ".inr " + next(names), next(names)]
        parts += [".inl rfl" if Y == Y0 else ".inr " + next(names) for _ in range(2)]
        out.append(f"theorem {n} :\n    ({test.lean}).Box\n      ({X}, {Y}, {X0}, {Y0}) :=\n"
                   f"  ⟨{', '.join(parts)}⟩\n\n")  # fmt: skip
    return "".join(out)


MAIN_DEFS = """/-- The test R(x,y) + R(y,x) ≤ cap for the main profile. -/
def arrMainK (cap : ℕ) : ArrTest :=
  ⟨1, 2, 0, cap, false, [(mainTable, .full)], [(mainTable, .full)]⟩

/-- The test R(x,y) ≤ cap for the main profile. -/
def arrMainR (cap : ℕ) : ArrTest := ⟨1, 2, 0, cap, false, [(mainTable, .full)], []⟩

/-- The test R(y,x) ≤ cap for the main profile. -/
def arrMainS (cap : ℕ) : ArrTest := ⟨1, 2, 0, cap, false, [], [(mainTable, .full)]⟩

/-- The test R(x,y) + R⁺(y,x) ≤ cap for the auxiliary profile. -/
def arrAuxK (cap : ℕ) : ArrTest :=
  ⟨1, 2, 0, cap, true, [(auxTable, .full)], [(auxTable, .full)]⟩

/-- The test R(x,y) ≤ cap for the auxiliary profile. -/
def arrAuxR (cap : ℕ) : ArrTest := ⟨1, 2, 0, cap, true, [(auxTable, .full)], []⟩

/-- The test R⁺(y,x) ≤ cap for the auxiliary profile. -/
def arrAuxS (cap : ℕ) : ArrTest := ⟨1, 2, 0, cap, true, [], [(auxTable, .full)]⟩

"""


def render(imports, doc, definitions, tests, trees):
    """A Lean module with the certificates of some tests."""
    return (
        "".join(f"import Gain55.{m}\n" for m in imports)
        + f"""
/-!
Generated by scripts/generate_arrange.py. Subdivisions for {doc}.
The kernel evaluates each check.
-/

namespace LonelyRunner.Gain55
open ArrTree

{definitions}set_option maxRecDepth 100000

"""
        + "".join(render_test(t, trees[t.name]) for t in tests)
        + "end LonelyRunner.Gain55\n"
    )


def modules():
    """The generated modules as arguments of render."""
    out = {"ArrangeCertMain": (("ArrangeSound", "ProfileData"),
                               "the bounds (6) and (7)", MAIN_DEFS,
                               main_tests())}  # fmt: skip
    for group, primes in LARGE_GROUPS.items():
        doc = "the bounds (18) at p = " + ", ".join(map(str, primes))
        tests = [t for p in primes for t in large_tests(p)]
        out["ArrangeCertLarge" + group] = (("ArrangeCover",), doc, "", tests)
    for group, (keys, names) in JOINT_GROUPS.items():
        doc = "the bounds (16) of " + ", ".join(f"joint{p}{'ab'[i]}" for p, i in keys)
        tests = [t for key in keys for t in joint_tests(*key, names)]
        out["ArrangeCertJoint" + group] = (("ArrangeCover",), doc, "", tests)
    return out


def search(tests, jobs):
    """Run the search for each test."""
    with tempfile.TemporaryDirectory() as folder:
        source, program = Path(folder) / "search.cpp", Path(folder) / "search"
        source.write_text(SEARCH, encoding="utf-8")
        subprocess.run(["g++", "-O2", "-ffp-contract=off", "-o", program, source], check=True)

        def run(test):
            done = subprocess.run([program], input=test.input, capture_output=True, text=True)
            trees = done.stdout.split("\n")[:-1]
            if done.returncode or len(trees) != len(test.roots):
                raise RuntimeError(f"No subdivision found for {test.name}")
            print(test.name, sum(t.count("o") for t in trees), "triangles", flush=True)
            return test.name, trees

        with ThreadPoolExecutor(jobs) as pool:
            return dict(pool.map(run, tests))


def stored():
    """Read the trees from the Lean files."""
    trees = {}
    for module in modules():
        text = (OUTPUT / f"{module}.lean").read_text(encoding="utf-8")
        parts = {}
        for name, tree in re.findall(r"private def (\w+) : ArrTree :=\n((?:  .*\n)+)", text):
            tree = " ".join(tree.split())
            parts[name] = re.sub(r"arr_\w+", lambda m: parts[m[0]], tree)
            if root := re.fullmatch(r"(\w+)_t\d+", name):
                trees.setdefault(root[1], []).append(parts[name])
    return trees


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail on stale Lean data")
    parser.add_argument("--jobs", type=int, default=os.cpu_count(), help="Parallel searches")
    args = parser.parse_args()
    if args.check:
        trees = stored()
    else:
        tests = [t for module in modules().values() for t in module[3]]
        trees = search(tests, args.jobs)
    for module, arguments in modules().items():
        path, text = OUTPUT / f"{module}.lean", render(*arguments, trees).encode("utf-8")
        if not args.check:
            path.write_bytes(text)
        elif path.read_bytes() != text:
            raise SystemExit(f"{path.name} is stale. Run scripts/generate_arrange.py.")
    if args.check:
        print(f"The {len(modules())} certificate modules match their rendering.")


if __name__ == "__main__":
    main()
