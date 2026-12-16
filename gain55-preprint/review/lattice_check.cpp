// Alternative check of the two estimates in section 10.
// Enumerate actual gcds, count all permissible dilates of a primitive
// mixed pair together, and halve the mesh size in the integral tests.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <functional>
#include <numeric>
#include <vector>
#ifdef NDEBUG
#error Enable assertions
#endif
using I = std::int64_t;
using Wide = __int128_t;
#include <lattice_profiles.hpp>
using std::max;
using std::min;

constexpr I S = 1000000;
constexpr I R = 4200;
constexpr I main_prices[] = {550000, 600000, 650000, 700000, 580000};
constexpr I limits[] = {10000, 4500, 1600, 300, 7500};
using Totals = std::array<I, 5>;
using Vec = std::vector<I>;
static_assert(S % U == 0 && R == 2 * 2100);

I ceil_div(Wide x, Wide y) {
  assert(x >= 0 && y > 0);
  return I((x + y - 1) / y);
}

// Return S * den * F(num / den) exactly by linear interpolation.
template <std::size_t K> I cdf(const I (&f)[K], I num, I den) {
  static_assert(K % 2 == 1);
  if (num < 0)
    return 0;
  if (num >= 2 * den)
    return S * den;
  I t = num * ((K - 1) / 2), i = t / den;
  return (S / U) * (((i + 1) * den - t) * f[i] + (t - i * den) * f[i + 1]);
}

// A direct point evaluation for the finite checks. The answer is an
// upper bound in millionths, before taking positive parts over prices.
template <std::size_t K> I kernel(const I (&f)[K], I x, I y, I q, bool plus) {
  I sum = 0;
  for (I t = 2 * q; t < 3 * x + y; t += 2 * q) {
    I entering = cdf(f, t + y - x, x);
    I paid = cdf(f, t - y - x, x);
    if (!plus)
      paid = max(paid, S * (x + y - t));
    sum += max<I>(0, entering - paid);
  }
  return ceil_div(Wide(q) * sum, x * y);
}

struct Cell {
  I left, right;
};

// Rectangles for the continuous checks. The two profile values are
// enclosed at different corners. All cell coordinates have unit 1/q.
template <std::size_t K> I enclosure(const I (&f)[K], Cell x, Cell y, I q, bool plus) {
  assert(y.left > 0 && y.right <= 2 * q && x.right > 0);
  I sum = 0;
  for (I t = 2 * q; t < 3 * x.right + y.right; t += 2 * q) {
    I top = !x.left ? S : ceil_div(cdf(f, t + y.right - x.left, x.left), x.left);
    I sub = cdf(f, t - y.right - x.right, x.right) / x.right;
    if (!plus && x.left > 0 && x.left + y.left > t)
      sub = max(sub, S * (x.left + y.left - t) / x.left);
    sum += max<I>(0, top - sub);
  }
  return ceil_div(sum * q, y.left);
}

I aux(Cell x, Cell y, I q) {
  // Cells have the same width before clipping. Sorting the two
  // endpoints independently encloses every sorted point in the box.
  constexpr I cap = 1001000;
  Cell small{min(x.left, y.left), min(x.right, y.right)};
  Cell large{max(x.left, y.left), max(x.right, y.right)};
  if (small.left == 0)
    return cap;
  I r = enclosure(G, small, large, q, false);
  I s = enclosure(G, large, small, q, true);
  return min(cap, ceil_div(r + s, 2));
}

// Two linear programs over a mass constraint, using full sorts in both
// stages. If N=q/p and there are r copies of the grid, an element of a
// list costs p/(rq). A row total includes the denominator of 18rq/(25p).
I first_pass(Vec &list, I p, I q) {
  std::sort(list.begin(), list.end(), std::greater<I>());
  I spend = 18 * q, answer = 0;
  for (I h : list) {
    I part = min(spend, 25 * p);
    answer += h * part;
    spend -= part;
    if (!spend)
      break;
  }
  return answer;
}

I second_pass(Vec &list, I p, I q) {
  std::sort(list.begin(), list.end(), std::greater<I>());
  I spend = 18 * q;
  Wide answer = 0;
  for (I h : list) {
    I part = min(spend, 25 * p);
    answer += Wide(h) * part;
    spend -= part;
    if (!spend)
      break;
  }
  assert(spend == 0);
  return ceil_div(answer, Wide(25 * q) * (25 * q));
}

constexpr int max_a = 2800, max_b = 4200;
static unsigned short gcd_table[max_a + 1][max_b + 1];

I finite(int n, Totals &extra) {
  const I p = 211, q = 200 * n, cut = 4 * q / (3 * p);
  assert(cut <= max_a && 2 * q <= (max_b + 1) * p);
  std::vector<Vec> matrix(cut, Vec(cut));
  Totals totals{};
  for (I a = 1; a <= cut; ++a) {
    const I x = p * a;
    for (I b = a; b * p < 2 * q; ++b) {
      const I g = gcd_table[a][b], y = p * b;
      if (b <= cut && g < 3) {
        I first = kernel(G, x, y, g * q, false);
        I other = kernel(G, y, x, g * q, true);
        matrix[a - 1][b - 1] = matrix[b - 1][a - 1] = ceil_div(first + other, 2);
      }
      if (g != 1 || 3 * x + y <= 2 * q)
        continue;
      // For coprime a,b count the integer dilates l with la <= cut < lb.
      I excluded = cut / b;
      I count = min<I>(7, cut / a) - excluded;
      if (count <= 0)
        continue;
      I val = kernel(F, x, y, q, false);
      for (int i = 0; i < 4; ++i)
        totals[i] += count * max<I>(0, val - main_prices[i]);
      count = min<I>(4, cut / a) - excluded;
      if (count > 0)
        totals[4] += count * max<I>(0, kernel(G, x, y, q, false) - main_prices[4]);
    }
  }
  for (int i = 0; i < 5; ++i) {
    Wide diff = Wide(totals[i]) * p * p - Wide(limits[i]) * q * q;
    extra[i] = diff > 0 ? ceil_div(diff, p * q) : 0;
    assert(extra[i] <= 50000);
  }
  Vec rows;
  for (auto &line : matrix)
    rows.push_back(first_pass(line, p, q));
  return second_pass(rows, p, q);
}

I low_integral() {
  constexpr I radius = 6, upper = 4 * R / 3;
  constexpr I width = upper + 2 * radius;
  auto cell = [](I k) { return Cell{max<I>(0, k - 6), min<I>(4 * R / 3, k + 7)}; };
  Vec rows(6 * width);
#pragma omp parallel for schedule(dynamic, 4)
  for (I a = -radius; a < upper + radius; ++a) {
    Vec list[2], merged;
    for (I b = -radius; b < upper + radius; ++b) {
      list[0].push_back(aux(cell(a), cell(b), R));
      list[1].push_back(aux(cell(a), cell(b), 2 * R));
    }
    // Form the actual six residue lists, padding unused mass with zero.
    for (int i = 0; i < 6; ++i) {
      merged.clear();
      for (int j = 0; j < 6; ++j) {
        if (i % 3 == 0 && j % 3 == 0)
          continue;
        const auto &v = list[i % 2 == 0 && j % 2 == 0];
        merged.insert(merged.end(), v.begin(), v.end());
      }
      rows[6 * (a + radius) + i] = first_pass(merged, 1, 6 * R);
    }
  }
  return second_pass(rows, 1, 6 * R);
}

Totals mixed_integrals() {
  constexpr I q = 3 * R;
  Totals partial[7]{}, answer{};
#pragma omp parallel for schedule(dynamic)
  for (int g = 1; g <= 7; ++g) {
    // The 1.5/2100 neighbourhood has radius 9/q. The limits
    // 4/(3g) are exact on this mesh after clipping.
    assert((4 * R) % g == 0);
    I cut = 4 * R / g;
    Totals t{};
    for (I i = 0; i < cut + 9; i += 3) {
      Cell x{max<I>(0, i - 9), min(i + 12, cut)};
      for (I j = (cut - 9) / 3 * 3; j < 2 * q + 9; j += 3) {
        Cell y{max(j - 9, cut), min(j + 12, 2 * q)};
        I val = enclosure(F, x, y, q, false);
        for (int k = 0; k < 4; ++k)
          t[k] += max<I>(0, val - main_prices[k]);
        if (g <= 4)
          t[4] += max<I>(0, enclosure(G, x, y, q, false) - main_prices[4]);
      }
    }
    partial[g - 1] = t;
  }
  for (int k = 0; k < 5; ++k) {
    I sum = 0;
    for (const auto &t : partial)
      sum += t[k];
    answer[k] = ceil_div(2 * sum, 3 * R * R);
    assert(answer[k] <= limits[k]);
  }
  return answer;
}

void show(const char *label, const Totals &v) {
  std::printf("%s", label);
  for (I x : v)
    std::printf(" %lld", (long long)x);
  std::puts("");
  std::fflush(stdout);
}

int main() {
  show("Mixed integral bounds in millionths", mixed_integrals());
  I a = low_integral();
  assert(a <= 403000);
  std::printf("Low integral bound in millionths %lld\n", (long long)a);
  std::fflush(stdout);
  for (int i = 1; i <= max_a; ++i)
    for (int j = i; j <= max_b; ++j)
      gcd_table[i][j] = std::gcd(i, j);
  constexpr int last = 2215;
  static Totals correction[last + 1];
  static I low[last + 1];
#pragma omp parallel for schedule(dynamic, 4)
  for (int n = 9; n <= last; ++n) {
    low[n] = finite(n, correction[n]);
    assert(low[n] <= 403000);
  }
  Totals largest{};
  for (int n = 9; n <= last; ++n)
    for (int k = 0; k < 5; ++k)
      largest[k] = max(largest[k], correction[n][k]);
  show("Largest finite 1/N corrections in millionths", largest);
  std::printf("Largest finite low bound in millionths %lld\n",
              (long long)*std::max_element(low + 9, low + last + 1));
}
