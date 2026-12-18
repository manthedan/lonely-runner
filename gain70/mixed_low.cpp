// The low-partner estimate in force.md, at a cost of 0.45.
// All profile ordinates, costs and outputs are in millionths.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <numeric>
#include <vector>
#ifdef NDEBUG
#error "assertions required"
#endif
using I = std::int64_t;
using std::max;
using std::min;
constexpr I AUX[] = {0, 122860, 329830, 513850, 684960, 837060, 941790, 983710, 1000000};
constexpr I MAIN[] = {0, 68790, 181820, 300580, 419380, 532770, 638060, 703300,
    747840, 798910, 880020, 922150, 951920, 972400, 987630, 995970, 1000000};
constexpr I M = 1000000, Q = 1536, N = 4 * Q / 3;
constexpr I R = 210, P = R * 60, G = 20, cost = 450000, tilt = 30000;
static_assert(Q % 3 == 0);
I up(I x, I y) { assert(x >= 0 && y > 0); return (x + y - 1) / y; }
template<std::size_t n>
I profile(const I (&f)[n], I num, I den) {
  if (num <= 0) return 0;
  if (num >= den * 2) return den * M;
  I a = num * ((n - 1) / 2);
  I j = a / den;
  return den * f[j] + (a - j * den) * (f[j + 1] - f[j]);
}
template<std::size_t n>
I row(const I (&f)[n], I x, I X, I y, I Y, I D) {
  assert(0 <= x && x < X && 0 < y && y <= Y);
  I sum = 0;
  for (I k = (y / (2*D) + 1) * (2*D); k <= 3*X + Y; k += 2*D) {
    I top = x ? up(profile(f, k + Y - x, x), x) : M;
    I bot = profile(f, k - Y - X, X) / X;
    if (x) bot = max(bot, max<I>(0, x + y - k) * M / x);
    sum += max<I>(0, top - bot);
  }
  return up(sum * D, y);
}
template<std::size_t n>
I visit(const I (&f)[n], I x, I y, I Y, I D) {
  I z = row(f, x, x + 1, y, Y, D);
  if (z <= cost) return 0;
  if (Y - y == 1) return z - cost;
  I mid = (y + Y) / 2;
  return visit(f, x, y, mid, D) + visit(f, x, mid, Y, D);
}
struct Class { I count; std::array<I, 6> coeff; };
template<std::size_t n>
void run(const I (&f)[n], I first, I second) {
  std::vector<Class> classes;
  for (I d = 1; d <= P; ++d) if (P % d == 0) {
    Class r{};
    for (I v = 1; v <= P; v++) r.count += (std::gcd(v, P) == d);
    for (I g = 1; g <= 6; ++g) if (d % g == 0) {
      I psi = R;
      for (I p : {2, 3, 5, 7}) if ((d / g) % p == 0) psi = psi / p * (p - 1);
      r.coeff[g - 1] = psi;
    }
    classes.push_back(r);
  }
  std::array<I, G> costs{};
  std::vector<std::array<I, 6>> low(N);
  #pragma omp parallel for schedule(dynamic,1)
  for (I x = 0; x < N; ++x) {
    for (I g = 1; g <= 6; ++g)
      low[x][g - 1] = up(visit(f, x, N, 5*g*Q, g*Q), g*Q);
  }
  #pragma omp parallel for schedule(dynamic,1)
  for (I g = 7; g <= G; ++g) {
    I val = 0;
    for (I x = 0; x < N; ++x)
      val += visit(f, x, (2*g - 4)*Q, 2*g*Q, g*Q);
    costs[g - 1] = up(val * 608, 1000*g*g*Q*Q);
  }
  I upper = 0;
  for (auto& a : low) for (auto [count, coeff] : classes) {
    I z = -R * tilt;
    for (I g = 1; g <= 6; ++g) z += a[g - 1] * coeff[g - 1];
    upper += count * max<I>(0, z);
  }
  I middle = std::accumulate(costs.begin(), costs.end(), I(0));
  assert(up(upper, R*P*Q) == first && middle == second);
  std::printf("%lld knots, %lld classes, %lld + %lld before tail\n",
              (long long)n - 1, (long long)classes.size(),
              (long long)first, (long long)second);
}
int main() {
  run(AUX, 10555, 959);
  run(MAIN, 6041, 818);
}
