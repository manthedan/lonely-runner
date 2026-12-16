// Independent finite check by maximum matching. No role in the proof.
#include <algorithm>
#include <bit>
#include <cmath>
#include <cstdlib>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>

class Test {
  int n;
  unsigned all;
  int p;
  int seen;
  unsigned neighbors[32]{};
  int mate[32]{};

  bool augment(int i) {
    for (unsigned b=neighbors[i]&~seen; b; b&=b-1) {
      int j=std::countr_zero(b);
      if ((seen>>j)&1) continue;
      seen |= 1u << j;
      if (mate[j]<0 || augment(mate[j])) {
        mate[j]=i;
        return true;
      }
    }
    return false;
  }

 public:
  explicit Test(int m):n(m),all((1u<<n)-1),p(2) {
    while (n%p) ++p;
    for(int i=0;i<n;++i)
      for(int j=0;j<n;++j)
        if(std::gcd(n,std::gcd(i,j))==1)neighbors[i]|=1u<<j;
  }
  void run() {
    unsigned prim[32]; std::copy(neighbors,neighbors+n,prim);
    unsigned obvious=0;
    for(int i=0;i<n;i+=p)obvious|=1u<<i;
    unsigned both=obvious;
    if (n%6==0) for(int i=0;i<n;i+=3)both|=1u<<i;
    long double exponent=logl(p)/logl((long double)p/(p-1));
    long double worst=0;
    int cases=0, ties=0;
    for (unsigned E=1;E<all;++E) {
      unsigned w=E;
      for (int i=0;i<n;++i) {
        neighbors[i]=w&prim[i];
        w=((w<<1)&all)|(w>>(n-1));
      }
      std::fill(mate,mate+n,-1);
      int deficit=0;
      for (int i=0;i<n;++i) {
        seen=0;
        deficit+=!augment(i);
      }
      if(!deficit)continue;
      ++cases;
      long double z=1-(long double)std::popcount(E)/n;
      long double ratio=(long double)deficit/n/powl(z,exponent);
      if (ratio>1+1e-13L) std::abort();
      if (fabsl(ratio-1)<1e-13L) {
        ++ties;
        if (E!=obvious && E!=both)std::abort();
      } else worst=std::max(worst,ratio);
    }
    if(ties!=1+(both!=obvious)) std::abort();
    std::cout<<"modulus "<<n<<" nontrivial translations "<<all-1
             <<" positive deficiencies "<<cases<<" equalities "<<ties
             <<" largest strict ratio "<<(double)worst<<std::endl;
  }
};

int main() {
  for (int n:{3,5,6,7,10,15,21,22}) Test(n).run();
}
