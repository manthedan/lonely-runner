// Subdivide the six faces of the price cube. Every corner value is a
// rigorous lower bound for use in one common convex interpolation.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <utility>
#include <vector>
#ifdef NDEBUG
#error Run with assertions enabled
#endif
using namespace std;
using ll=long long;
using P=array<ll,3>;
constexpr ll SCALE=10000000,SPAN=1<<21,BIG=1ll<<59;
struct Values{
 ll f[4];
 ll sum()const{return f[0]+f[1]+f[2]+f[3];}
 // At a minimum every branch must work. At a maximum choose ONE
 // branch for the entire square. The sum comparison only chooses it.
 void mn(Values v){for(int i=0;i<4;i++)f[i]=min(f[i],v.f[i]);}
 void mx(Values v){if(v.sum()>sum())*this=v;}
 void add(Values v){for(int i=0;i<4;i++)f[i]+=v.f[i];}
 ll minval(){return *min_element(f,f+4);}
};
constexpr Values large{{BIG,BIG,BIG,BIG}},small{{-BIG,-BIG,-BIG,-BIG}},zero{};
struct F{
 ll a,b,c,d;
 void read(){cin>>a>>b>>c>>d;assert(d>0&&d<1000000000&&abs(a)+abs(b)+abs(c)<20*d);}
 Values calc(P*corners)const{
   Values v;
   for(int i=0;i<4;i++){
    auto [x,y,z]=corners[i];__int128 t=(a*x+b*y+c*z)*(__int128)SCALE;
    v.f[i]=(t-(t<0?d-1:0))/d;
   }
   return v;
 }
};
struct Extra{int k;F f;};
int n,m,k;
vector<vector<vector<F>>> costs;
vector<pair<int,int>> patterns;
vector<Extra> more;
long long countq=0,leaf=0,mind=BIG;
ll depth[24];
int maxdep=0;

void work(int face,int sign,ll x,ll y,ll step,int dep){
 P corner[4];countq++;
 for(int i=0;i<4;i++){
  corner[i][face]=SPAN*sign;corner[i][(face+1)%3]=x+(i%2)*step;corner[i][(face+2)%3]=y+(i/2)*step;
 }
 Values Z[32],A[36];fill(A,A+36,large);
 for(int i=0;i<n;i++){
  Z[i]=large;
  for(auto& branches:costs[i]){
   Values b=small;
   for(auto& f:branches)b.mx(f.calc(corner));
   Z[i].mn(b);
  }
 }
 for(auto [mask,t]:patterns){
  Values b=small;
  while(mask){b.mx(Z[__builtin_ctz(mask)]);mask&=mask-1;}
  A[t].mn(b);
 }
 for(int t=34;t>=1;t--)A[t].mn(A[t+1]);
 for(auto &q:more){
   auto v=q.f.calc(corner);
   for(int t=q.k;t<=35;t++)A[t].mx(v);
 }
 Values sum=zero;
 for(int t=1;t<=35;t++)sum.add(A[t]);
 if(sum.minval()>0){
  mind=min(mind,sum.minval());leaf++;depth[dep]++;maxdep=max(maxdep,dep);return;
 }
 if(step==1){
   auto [a,b,c]=corner[0];cerr<<"failure "<<dep<<" "<<a*1./SPAN<<" "<<b*1./SPAN<<" "<<c*1./SPAN<<" minimum "<<double(sum.minval())/SPAN/SCALE<<endl;exit(1);
 }
 for(int i=0;i<4;i++)work(face,sign,x+i%2*step/2,y+i/2*step/2,step/2,dep+1);
}
int main(){
 cin>>n>>m>>k;assert(n>0&&n<31&&m>0&&k>=0);
 costs.resize(n);
 for(auto &v:costs){
  int t;cin>>t;assert(t>0);v.resize(t);
  for(auto &u:v){
   int r;cin>>r;assert(r>0);u.resize(r);for(auto &a:u)a.read();
  }
 }
 patterns.resize(m);for(auto &[a,b]:patterns){cin>>a>>b;assert(a>0&&a<(1<<n)&&b>=1&&b<=35);}
 assert(any_of(patterns.begin(),patterns.end(),[](auto p){return p.second==35;}));
 more.resize(k);for(auto& q:more){cin>>q.k;assert(q.k>0&&q.k<=35);q.f.read();}
 assert(cin);
 for(int i=0;i<3;i++)for(int s:{1,-1})work(i,s,-SPAN,-SPAN,2*SPAN,0);
 cout<<"success "<<countq<<" nodes "<<leaf<<" leaves depth "<<maxdep<<" min "<<mind<<" / "<<SCALE*SPAN<<endl;
 for(int i=0;i<=maxdep;i++)cout<<i<<" "<<depth[i]<<endl;
}
