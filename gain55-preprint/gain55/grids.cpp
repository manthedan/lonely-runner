// Finite and continuous mixed lattice checks.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <numeric>
#include "sizes.hpp"
#ifdef NDEBUG
#error "assertions required"
#endif
using I = std::int64_t;
using std::max;
using std::min;
#include <lattice_profiles.hpp>
// R is a multiple of 105 so all upper grid corners lie on this mesh.
constexpr I R = 2100, Q = 6 * R;
constexpr int C = 5;
constexpr I floorval[] = {55000, 60000, 65000, 70000, 58000};
constexpr I goal[] = {1000, 450, 160, 30, 750};
constexpr I diag[] = {5000, 5000, 5000, 5000, 5000};
using Row = std::array<I, C>;
I up(I n, I d) {
  assert(n >= 0 && d > 0);
  return (n + d - 1) / d;
}
I pos(I n) { return max<I>(n, 0); }
template <I n> I val(const I (&f)[n], I x, I v) {
  if (v <= 0)
    return 0;
  if (v >= 2 * x)
    return U * x;
  I y = v * ((n - 1) / 2);
  I j = y / x;
  return f[j] * x + (y - j * x) * (f[j + 1] - f[j]);
}
template <I n> I height(const I (&f)[n], I x, I y, I q) {
  I a = 0;
  for (I d = 2 * q; d <= 3 * x + y; d += 2 * q) {
    I b = d - x - y;
    a += pos(val(f, x, b + 2 * y) - (b >= 0 ? val(f, x, b) : -U * b));
  }
  return a;
}
bool use(I a, I b) {
  return !((a % 2 == 0 && b % 2 == 0) || (a % 3 == 0 && b % 3 == 0) ||
           (a % 5 == 0 && b % 5 == 0));
}
Row finite(I n) {
  constexpr I p = 211;
  I q = 200 * n;
  Row s{};
  for (I g = 1; g <= 7; g++) {
    I k = 4 * q / (3 * p * g);
    for (I a = 1; a <= k; ++a) {
      I x = a * p;
      for (I b = max(k + 1, 2 * q / p - 3 * a); b * p < 2 * q; ++b)
        if (use(a, b)) {
          I y = b * p;
          I w = up(height(F, x, y, q) * q, x * y);
          for (int i = 0; i < 4; ++i)
            s[i] += pos(w - floorval[i]);
          if (g <= 4)
            s[4] += pos(up(height(G, x, y, q) * q, x * y) - floorval[4]);
        }
    }
  }
  for (int i = 0; i < C; ++i)
    assert(p * p * s[i] <= goal[i] * q * q + diag[i] * p * q);
  return s;
}
template <I n> I row(const I (&f)[n], I x, I X, I y, I Y) {
  I a = 0;
  for (I d = 2 * Q; d <= 3 * X + Y; d += 2 * Q) {
    I top = (x > 0 ? up(val(f, x, d + Y - x), x) : U);
    I sub = val(f, X, d - X - Y) / X;
    if (x > 0)
      sub = max(sub, pos(x + y - d) * U / x);
    a += pos(top - sub);
  }
  return up(a * Q, y);
}
Row continuous() {
  Row s{};
  for (I g = 1; g <= 7; g++) {
    assert((8 * R) % g == 0);
    I cut = 8 * R / g;
    for (I i = 0; i < cut + 9; i += 6) {
      I x = i - 9, X = min(cut, i + 15);
      for (I j = cut - 9; j < 2 * Q + 9; j += 6) {
        I y = max(cut, j - 9), Y = min(2 * Q, j + 15);
        I k = row(F, x, X, y, Y);
        for (int a = 0; a < 4; ++a)
          s[a] += pos(k - floorval[a]);
        if (g <= 4)
          s[4] += pos(row(G, x, X, y, Y) - floorval[4]);
      }
    }
  }
  return s;
}
// Each of the 36 unit cells gives two half cells, each of the 24
// possible lattice points receives three. The displacement is at most
// one in both coordinates before including the cell radius.
void transport() {
  int from[24][3] = {{22, 11, 12}, {22, 23, 21}, {12, 23, 13}, {25, 13, 24}, {14, 24, 15},
                     {26, 16, 16}, {32, 21, 11}, {34, 32, 34}, {15, 36, 14}, {42, 31, 41},
                     {33, 33, 43}, {45, 44, 35}, {44, 25, 26}, {31, 41, 51}, {42, 52, 54},
                     {54, 36, 35}, {52, 62, 61}, {53, 63, 63}, {53, 43, 64}, {65, 65, 64},
                     {66, 66, 55}, {45, 46, 46}, {61, 62, 51}, {55, 56, 56}};
  int counts[7][7]{}, r = 0;
  for (int i = 1; i <= 6; ++i)
    for (int j = 1; j <= 6; ++j) {
      if (std::gcd(std::gcd(i, j), 6) > 1)
        continue;
      assert(r < 24);
      for (int x : from[r]) {
        int a = x / 10, b = x % 10;
        assert(1 <= a && a <= 6 && 1 <= b && b <= 6);
        assert(-1 <= a - i && a - i <= 1 && -1 <= b - j && b - j <= 1);
        counts[a][b]++;
      }
      r++;
    }
  assert(r == 24);
  for (int i = 1; i <= 6; ++i)
    for (int j = 1; j <= 6; ++j)
      assert(counts[i][j] == 2);
}
using Stats = std::array<I, 2 * C>;
Stats checked(I n) {
  auto s = finite(n);
  I p = 211, q = 200 * n;
  Stats row{};
  for (int i = 0; i < C; ++i) {
    row[i] = up(pos(p * p * s[i] - goal[i] * q * q), p * q);
    row[i + C] = up(s[i] * p * p, q * q);
  }
  return row;
}

int main(int argc, char **argv) {
  if (emit_rows(argc, argv, R * 211 / 200, finite))
    return 0;
  transport();
  Row v = continuous();
  for (int j = 0; j < C; j++) {
    assert(2 * v[j] <= 3 * R * R * goal[j]);
    std::printf("%i continuous %lld/%lld, goal %lld\n", j,
                (long long)up(20 * v[j], 3 * R * R), (long long)(10 * U),
                (long long)(10 * goal[j]));
  }
  std::fflush(stdout);
  if (argc == 2)
    return 0;
  Stats worst{}, arg{};
#pragma omp parallel for schedule(dynamic, 4)
  for (I n = 9; n <= R * 211 / 200; ++n) {
    auto row = checked(n);
#pragma omp critical
    {
      for (int i = 0; i < 2 * C; ++i)
        if (row[i] > worst[i] || (row[i] == worst[i] && n < arg[i])) {
          worst[i] = row[i];
          arg[i] = n;
        }
    }
  }
  for (int i = 0; i < C; ++i)
    std::printf("factor /N %d: %lld n=%lld; peak %lld n=%lld\n", i, (long long)worst[i],
                (long long)arg[i], (long long)worst[i + C], (long long)arg[i + C]);
}
