// Additional interval bounds for the main profile in gain55.md.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>
#ifdef NDEBUG
#error "assertions required"
#endif
using I=std::int64_t;
using std::max;
using std::min;
constexpr I F[]={0,68790,181820,300580,419380,532770,638060,703300,747840,798910,880020,922150,951920,972400,987630,995970,1000000};
constexpr I M=1000000;
constexpr I Q=3072;
constexpr std::array<I,7> base={570000,575000,580000,585000,590000,600000,610000};
using Row=std::array<I,base.size()>;
I up(I x,I y){assert(x>=0&&y>0);return (x+y-1)/y;}
I profile(I num, I den){
 if(num<=0)return 0;
 if(num>=den*2)return den*M;
 I j=(num*8)/den;
 return den*F[j]+(num*8-j*den)*(F[j+1]-F[j]);
}
I row(I x,I X,I y,I Y){
 assert(0<x&&x<=X&&0<y&&y<=Y);
 I sum=0;
 for(I k=(y/(2*Q)+1)*(2*Q);k<=3*X+Y;k+=2*Q){
   I top=up(profile(k+Y-x,x),x);
   I bot=std::max(profile(k-Y-X,X)/X, (x+y-k)*M/x);
   sum+=max<I>(0,top-bot);
 }
 return up(sum*Q,y);
}
void visit(I x, I y,I Y,Row& out){
 I z=min<I>(627000,up(row(x,x+1,y,Y)+row(y,Y,x,x+1),2));
 if(z<=base[0])return;
 if(Y-y>1){
  I mid=(y+Y)/2;
  visit(x,y,mid,out);visit(x,mid,Y,out);
  return;
 }
 for (std::size_t i=0;i<base.size();++i)out[i]+=max<I>(0,z-base[i]);
}
I mix(I x,I X,I y,I Y){
 I w=row(x,X,y,Y);
 if(w<=230000)return w;
 if(max(X-x,Y-y)<=1)return w;
 if(X-x>=Y-y){
  I m=(x+X)/2;
  return max(mix(x,m,y,Y),mix(m,X,y,Y));
 }
 I m=(y+Y)/2;
 return max(mix(x,X,y,m),mix(x,X,m,Y));
}
int main(){
 static_assert(Q%24==0);
 const I r=mix(Q/3,4*Q/3,4*Q,8*Q);
 std::printf("mixed main upper %lld\n",(long long)r);
 assert(r<=230000);
 std::vector<Row> out(16*24);
 #pragma omp parallel for schedule(dynamic,1)
 for(I b=32; b<16*24;++b){
   Row best{};
   for(I x=b*Q/24;x<(b+1)*Q/24;++x){
    Row rr{};
    visit(x,4*Q/3,16*Q,rr);
    for (std::size_t j=0;j<base.size();++j)best[j]=max(best[j],up(rr[j],Q));
   }
   out[b]=best;
 }
 for(I b=32;b<16*24;++b){
    std::printf("%lld",(long long)b);
    for (auto v:out[b])std::printf(" %lld",(long long)v);
    std::printf("\n");
 }
}
