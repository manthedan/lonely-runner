#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <numeric>
#include <vector>
#include "sizes.hpp"
#ifdef NDEBUG
#error "assertions required"
#endif
using I = std::int64_t;
using std::max;
using std::min;
using std::vector;
#include <lattice_profiles.hpp>
constexpr I P = 100100;
constexpr I num = 18, den = 25;
constexpr I R = 2100;
constexpr I limit = 40300;
I up(I n, I d) {
  assert(n >= 0 && d > 0);
  return (n + d - 1) / d;
}
I pos(I x) { return max<I>(x, 0); }
I val(I x, I v) {
  if (v <= 0)
    return 0;
  if (v >= 2 * x)
    return U * x;
  I y = 4 * v, i = y / x;
  return G[i] * x + (y - i * x) * (G[i + 1] - G[i]);
}
I ht(I x, I y, I q, bool pl) {
  I a = 0;
  for (I d = 2 * q; d <= 3 * x + y; d += 2 * q) {
    I b = d - x - y;
    a += pos(val(x, b + 2 * y) - (b >= 0 || pl ? val(x, b) : -U * b));
  }
  return a;
}
// sum of first qnum/qden entries in non-increasing order, times qden
I best(vector<I> &v, I qnum, I qden) {
  I j = qnum / qden;
  if (j >= (I)v.size())
    return std::accumulate(v.begin(), v.end(), I(0)) * qden;
  std::nth_element(v.begin(), v.begin() + j, v.end(), [](I a, I b) { return a > b; });
  return std::accumulate(v.begin(), v.begin() + j, I(0)) * qden + (qnum % qden) * v[j];
}
std::array<I, 1> finite(I n) {
  constexpr I p = 211;
  I q = 200 * n, cut = 4 * q / (3 * p);
  vector<I> rows(cut), col(cut);
  for (I a = 1; a <= cut; a++) {
    for (I b = 1; b <= cut; b++) {
      I v = 0;
      if ((a % 3 || b % 3) && (a % 5 || b % 5) && (a % 4 || b % 4)) {
        I g = (a % 2 || b % 2) ? 1 : 2;
        I x = min(a, b) * p, y = max(a, b) * p;
        if (3 * y + x > 2 * q * g) {
          v = up((ht(x, y, g * q, false) + ht(y, x, g * q, true)) * g * q, 2 * x * y);
        }
      }
      col[b - 1] = v;
    }
    rows[a - 1] = best(col, q * num, p * den);
  }
  I w = best(rows, q * num, p * den);
  assert(w <= limit * q * q * den * den);
  return {w};
}
I bound(I x, I X, I y, I Y, I q, bool plus) {
  I a = 0;
  for (I d = 2 * q; d <= 3 * X + Y; d += 2 * q) {
    I top = up(val(x, d + Y - x), x);
    I bot = val(X, d - X - Y) / X;
    if (!plus)
      bot = max(bot, U * pos(x + y - d) / x);
    a += pos(top - bot);
  }
  return up(a * q, y);
}
I kplus(I x, I X, I y, I Y, I q) {
  if (3 * max(X, Y) + min(X, Y) <= 2 * q)
    return 0;
  if (x <= 0 || y <= 0)
    return P;
  I a = min(x, y), A = min(X, Y), b = max(x, y), B = max(X, Y);
  return min(P, up(bound(a, A, b, B, q, false) + bound(b, B, a, A, q, true), 2));
}
I continuous(I r, I subdivisions) {
  I q = r * subdivisions;
  I d = 3 * subdivisions, cut = 4 * q / 3;
  vector<I> rows;
  for (I i = -d; i < cut + d; i++) {
    vector<I> c1, c2;
    for (I j = -d; j < cut + d; j++) {
      I x = i - d, X = min(i + 1 + d, cut), y = j - d, Y = min(j + 1 + d, cut);
      c1.push_back(kplus(x, X, y, Y, q));
      c2.push_back(kplus(x, X, y, Y, 2 * q));
    }
    vector<I> col = c1;
    col.insert(col.end(), c2.begin(), c2.end());
    I a = best(c1, num * q * 6, den * 6), b = best(c1, num * q * 6, den * 4);
    I c = best(col, num * q * 6, den * 3), e = best(col, num * q * 6, den * 2);
    for (I z : {a, a, c, c, b, e})
      rows.push_back(z);
  }
  I w = best(rows, num * q * 6, den);
  return up(w, den * den * 36 * q * q);
}
int main(int argc, char **argv) {
  if (emit_rows(argc, argv, R * 211 / 200, finite))
    return 0;
  const auto a = continuous(R, 1);
  std::printf("AUX low sum, N >= %lld: %lld/%lld\n", (long long)R, (long long)a,
              (long long)U);
  assert(a <= limit);
  std::fflush(stdout);
  if (argc == 2)
    return 0;
  I mm = 0, crit = 0;
#pragma omp parallel for schedule(dynamic, 4)
  for (I n = 9; n <= R * 211 / 200; ++n) {
    I q = 200 * n;
    auto w = up(finite(n)[0], q * q * den * den);
#pragma omp critical
    if (w > mm || (w == mm && n < crit)) {
      mm = w;
      crit = n;
    }
  }
  std::printf("AUX low sum, n >= 9, N < %lld: peak %lld/%lld at n=%lld\n", (long long)R,
              (long long)mm, (long long)U, (long long)crit);
}
