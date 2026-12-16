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
  for(int j=1;j<=K;++j)for(int i=j;i;--i){
   int v=c[i]+c[i-1];
   c[i]=v>=p?v-p:v;
  }
  vector<int> first(m),shifted(m);
  for(int i=0;i<m;++i){
   first[i]=i*h/q+1;
   shifted[i]=((i+1)*h+q-1)/q;
  }
  for(int d=0;d<m;++d){
   // first[i] <= shifted[i] <= first[i+1]. Every nonzero child
   // has a nonzero parent, so after box closure only shifted terms
   // where the rounded value increases can improve the bound.
   int value=(d+1)*h/q;
   if(value>d*h/q){
    for(int i=max(0,d+K-m+1);i<=min(d+K,m-1);++i)if(c[i]){
     int j=d+K-i;
     poly[idx(shifted[i],first[j])]=value;
     poly[idx(first[i],shifted[j])]=value;
    }
   }
   for(int j=d+K+1;j;--j){
    int v=c[j]-c[j-1];
    c[j]=v<0?v+p:v;
   }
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
  prepare(t);
  fill(table.begin(),table.end(),0);
  fill(temp.begin(),temp.end(),0);
  // Two countdown rows. All transitions are monotone, so retain the
  // previous closure and scatter both orientations of untagged modes.
  assert(L==2);
  for(int round=0;round<70;++round){
   for(int a=0;a<=n;++a)for(int b=0;b<=n;++b){
    int i=idx(a,b),it=idx(b,a);
    auto [x,y,d,force,full]=edges[i];
    int j=idx(x,y),l=idx(y,x);
    auto put=[&](int r,int k,int v){
     int &z=temp[r*R+k];
     z=max(v,z);
    };
    put(1,j,table[i]);
    put(!force,j,table[R+i]);
    put(!full,l,table[2*R+i]);
    auto both=[&](int r,int v){
     put(r,j,v);
     put(r,l,v);
    };
    both(4,max(table[it],table[R+it]));
    both(3,table[4*R+i]);
    both(2,max(table[2*R+i],table[3*R+i]));
   }
   for(int r=M-1;r>=0;--r)for(int a=n;a>=0;--a){
    int *row=&temp[r*R+idx(a,0)];
    if(a<n)for(int b=0;b<=n;++b)row[b]=max(row[b],row[b+s]);
    if(!r)for(int b=0;b<=n;++b)row[b]=max(row[b],row[b+R]);
    for(int b=n-1;b>=0;--b)row[b]=max(row[b],row[b+1]);
   }
   bool done=true;
   for(int i=0;i<M*R;++i){
    int value=max(0,temp[i]+loss[i]);
    if(value>cap[i])return false;
    done&=table[i]==value;
    table[i]=value;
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
