// Low-partner estimate with an additional cost on pairs of even integers.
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
constexpr I M = 1000000, Q = 1536, N = 4 * Q / 3;
constexpr I R = 30030, P = R * 232792560LL, G=20;
constexpr I base=375000, extra=160000, tilt=45000;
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
  I cost=base+extra*((D/Q)%2==0); I z = row(f, x, x + 1, y, Y, D);
  if (z <= cost) return 0;
  if (Y - y == 1) return z - cost;
  I mid = (y + Y) / 2;
  return visit(f, x, y, mid, D) + visit(f, x, mid, Y, D);
}

using Z=__int128_t;
constexpr I primes[]={2,3,5,7,11,13,17,19};
struct Class { I count; std::array<I, G> coeff; };
template<std::size_t n>
void run(const I (&f)[n]) {
  std::vector<Class> classes;
  std::vector<I> divs={1};
  for (I p: primes) {
    I a=P; auto s=divs.size();
    while (a%p==0) {
      auto stop=divs.size();
      for(auto l=stop-s;l<stop;++l)divs.push_back(divs[l]*p);
      a/=p;
    }
  }
  I cnt=0;
  for(I d:divs) {
    Class r{};
    r.count=P/d;
    for (I p:primes) if((P/d)%p==0)r.count=r.count/p*(p-1);
    cnt+=r.count;
    for(I g=1;g<=G;++g)if(d%g==0) {
      I psi=R;
      for(I p:primes)if((d/g)%p==0&&R%p==0)psi=psi/p*(p-1);
      r.coeff[g-1]=psi;
    }
    classes.push_back(r);
  }
  assert(cnt==P);
  std::vector<std::array<I,G>> low(N);
  #pragma omp parallel for schedule(dynamic,1)
  for(I x=0;x<N;++x) {
    for(I g=1;g<=6;++g)
      low[x][g-1]=up(visit(f,x,N,5*g*Q,g*Q),g*Q);
    for(I g=7;g<=G;++g)
      low[x][g-1]=up(visit(f,x,(2*g-4)*Q,2*g*Q,g*Q),g*Q);
  }
  Z upper=0;
  for(auto& a:low)for(auto& cl:classes) {
    I z=0;
    for(I g=0;g<G;++g)z+=a[g]*cl.coeff[g];
    upper+=Z(cl.count)*max<I>(0,z-R*tilt);
  }
  Z denom=Z(R)*P*Q;
  I ceil_upper=(upper+denom-1)/denom;
  assert(ceil_upper<=6315);
  std::printf("Even cost. %zu divisor classes, %ld bins, excess at most %ld millionths.\n",
              classes.size(),long(N),long(ceil_upper));
}
int main(){ run(AUX); }
