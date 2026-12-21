// The continuous mixed lattice calculation from gain55/grids.cpp.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <numeric>
#ifdef NDEBUG
#error "assertions required"
#endif
using I = std::int64_t;
using std::max;
using std::min;
constexpr I U = 100000;
// R is a multiple of 105 so all upper grid corners lie on this mesh.
constexpr I R = 2100, Q = 6 * R;
constexpr I F[] = {0,     6879,  18182, 30058, 41938, 53277,
                   63806, 70330, 74784, 79891, 88002, 92215,
                   95192, 97240, 98763, 99597, 100000};
constexpr I G[] = {0, 12286, 32983, 51385, 68496, 83706, 94179, 98371, 100000};
constexpr int C = 5;
constexpr I floorval[] = {55000, 60000, 65000, 70000, 58000};
constexpr I goal[] = {1000, 450, 160, 30, 750};
constexpr I diag[] = {5000, 5000, 5000, 5000, 5000};
using Row = std::array<I, C>;
I up(I n, I d) { return (n + d - 1) / d; }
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
int main(){
    constexpr I old[] = {9247,4085,1387,239,7435};
    auto v=continuous();
    for(int j=0;j<C;++j){
        const I answer=up(20*v[j],3*R*R);
        assert(answer==old[j]);
        std::printf("mixed %i %lld/1000000\n",j,(long long)answer);
    }
}
