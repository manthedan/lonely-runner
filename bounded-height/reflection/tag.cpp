// Check the prime-divisor tag potentials with two forced untagged rows.
// Assertions are part of the certificate.
#ifdef NDEBUG
#error Assertions are required
#endif
#include <fstream>
#include <sstream>
#include <string>
#include <algorithm>
#include <array>
#include <cassert>
#include <cstring>
#include <iostream>
#include <vector>
using namespace std;
constexpr int S=10000;
struct Step {
 int p,h,n,s,R,L,M;
 int k;
 bool uniform;
 vector<int> poly,table,temp,cap,loss;
 struct Edges{int a,b,d;bool forced,full;};
 vector<Edges> edges;
 Step(int pp,int hh,int cooldown,bool un):p(pp),h(hh),n(p*h),s(n+1),R(s*s),L(cooldown),M(3+L),uniform(un),
 poly(R),table(M*R),temp(M*R),cap(M*R),loss(M*R),edges(R){}
 int idx(int a,int b){return a*s+b;}
 int sw(int i){return (i%s)*s+i/s;}
 void buildpoly(){
  int q=p<19?p*p:p,m=p*q,K=(k*q+h-1)/h;
  vector<int> c(K+m+1);c[0]=1;
  fill(poly.begin(),poly.end(),0);
  for(int j=1;j<=K;++j)for(int i=j;i;--i)c[i]=(c[i]+c[i-1])%p;
  for(int d=0;d<m;++d){
   for(int i=max(0,d+K-m+1);i<=min(d+K,m-1);++i){
    if(!c[i])continue;
    int j=d+K-i;
    auto put=[&](int x,int y,int v){poly[idx(x,y)]=max(poly[idx(x,y)],v);};
    int a=i*h/q+1,b=j*h/q+1,a1=((i+1)*h+q-1)/q,b1=((j+1)*h+q-1)/q;
    put(a,b,d*h/q);put(a1,b,(d+1)*h/q);put(a,b1,(d+1)*h/q);
   }
   for(int j=d+K+1;j;--j)c[j]=(c[j]+p-c[j-1])%p;
  }
  for(int a=1;a<=n;++a)for(int b=1;b<=n;++b){
   int i=idx(a,b);poly[i]=max({poly[i],poly[i-1],poly[i-s]});
  }
 }
 void init(int kk){
  k=kk;
  if(!uniform)buildpoly();
  for(int a=0;a<=n;++a)for(int b=0;b<=n;++b){
   int u=a;
   if(b<=k){
    int l=min(k,max(k+(h+p-1)/p-max(0,b-1),((k-1)/h-max(0,b-1)/h)*h));
    u=max(0,uniform?a+b-k-h-1:a-l);
   }
   int d=max({0,a-k-1,b-k-1,a+b-k-2*h-1});
   if(a&&b&&!uniform)d=max({d,poly[idx(a-1,b-1)],((a-1)/h+(b-1)/h)*h-k});
   if(a+b>n+k)d=n;
   edges[idx(a,b)]={n-u,n-d,d,b>k,a+b>n+k};
  }
 }
 void prepare(int t){
  for(int i=0;i<R;++i){
   int a=i/s,b=i%s;
   auto [x,y,d,f,g]=edges[i];
   for(int r=0;r<M;++r){
    int q=r*R+i;
    int v=r<2?((S-t)*a+t*n*r):S*a;
    loss[q]=v+S*(b-n);
    cap[q]=min({v,S*b,S*d, r==2?(S-t)*d+t*n*g:S*d});
   }
  }
 }
 bool test(int t){
  prepare(t);fill(table.begin(),table.end(),0);
  for(int round=0;round<70;++round){
   fill(temp.begin(),temp.end(),0);
   for(int i=0;i<R;++i){
    auto [x,y,d,force,full]=edges[i];
    int j=idx(x,y),l=idx(y,x),v;
    auto put=[&](int r,int k,int v){int &z=temp[r*R+k];z=max(v,z);};
    // first tag, first hole a and second b
    if((v=table[i]))put(1,j,v);
    if((v=table[R+i]))put(!force,j,v);
    // second tag
    v=max(table[sw(i)],table[R+sw(i)]);
    if(v)put(2+L,j,v);
    // free
    v=table[2*R+i];
    if(v)put(2,j,v),put(!full,l,v);
    // countdown
    for(int r=3;r<M;++r)if((v=table[r*R+i]))put(r-1,j,v);
   }
   // symmetrize untagged modes; downward closure
   for(int r=2;r<M;++r)for(int a=1;a<=n;++a)for(int b=0;b<a;++b){
    int i=r*R+idx(a,b),j=r*R+idx(b,a);
    temp[i]=temp[j]=max(temp[i],temp[j]);
   }
   bool done=true;
   for(int r=M-1;r>=0;--r)for(int a=n;a>=0;--a)for(int b=n;b>=0;--b){
    int i=r*R+idx(a,b),&z=temp[i];
    if(a<n)z=max(z,temp[i+s]);
    if(b<n)z=max(z,temp[i+1]);
    if(!r)z=max(z,temp[i+R]);
    int value=max(0,z+loss[i]);
    if(value>cap[i])return false;
    done&=table[i]==value;table[i]=value;
   }
   if(done)return true;
  }
  return false;
 }

 void verify(int kk,int t){
  init(kk);
  assert(test(t));
  // Compute the minimum of the potential less the loss on each lower box.
  for(int r=0;r<M;++r)for(int a=0;a<=n;++a)for(int b=0;b<=n;++b){
   int i=r*R+idx(a,b);
   if(r>=2)assert(table[i]==table[r*R+idx(b,a)]);
   assert(table[i]>=max(0,loss[i])&&table[i]<=cap[i]);
   int &z=temp[i];z=table[i]-loss[i];
   if(a)z=min(z,temp[i-s]);
   if(b)z=min(z,temp[i-1]);
   if(r==1)z=min(z,temp[i-R]);
  }
  for(int a=0;a<=n;++a)for(int b=0;b<=n;++b){
   int i=idx(a,b),it=idx(b,a);
   auto [x,y,d,force,full]=edges[i];
   int j=idx(x,y),jt=idx(y,x);
   // The tag persists under doubling of the first position.
   assert(table[i]<=temp[R+j]);
   assert(table[R+i]<=temp[(!force)*R+j]);
   // A second tag is followed by two rows without tags.
   assert(table[it]<=temp[4*R+j]);
   assert(table[R+it]<=temp[4*R+j]);
   assert(table[4*R+i]<=temp[3*R+j]);
   assert(table[3*R+i]<=temp[2*R+j]);
   // Free mode. The difference direction can introduce a tag.
   assert(table[2*R+i]<=temp[2*R+j]);
   assert(table[2*R+i]<=temp[(!full)*R+jt]);
  }
 }
};
int main(int argc,char**argv){
 ifstream input(argc>1?argv[1]:"tag-rates.txt");
 assert(input);
 string line;
 int count=0;
 while(getline(input,line)){
  istringstream row(line);
  int p=0,h=0,step=0;
  row>>p>>h>>step;
  assert(13<=p && p<=263 && h>0 && h<=24 && p*h<=300 && step>0 && step<=300);
  for(int a=2;a*a<=p;a++)assert(p%a);
  Step cert(p,h,2,p>=67);
  int k=h,prev=S,number=0;
  for(int t;row>>t;){
   k+=step;
   assert(k<p*h&&0<t&&t<=prev);
   cert.verify(k,t);
   prev=t;
   ++number;
  }
  assert(number>0&&row.eof());
  cout<<"p = "<<p<<"  thresholds checked "<<number<<endl;
  count+=number;
 }
 cout<<"Total thresholds checked "<<count<<endl;
}
