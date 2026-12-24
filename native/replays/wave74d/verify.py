"""Exact integer replay for ten speeds."""
from os import environ
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

KERNEL = r"""
#include <algorithm>
#include <array>
#include <atomic>
#include <cstdint>
#include <climits>
#include <iostream>
#include <numeric>
#include <thread>
#include <vector>
#include <set>
#include <map>
#include <stdexcept>
using namespace std;
using L=uint64_t;
using W=array<int,10>;
constexpr int threads=22;
template<class F> void jobs(int n,F f){
    atomic<int> next{};
    vector<thread> pool;
    for(int i=0;i<threads;i++)pool.emplace_back([&,i](){
        for(;;){int j=next++;if(j>=n)return;f(i,j);}
    });
    for(auto& t:pool)t.join();
}
int cen(int a,int d){return min(a%d,d-a%d);}
namespace tree{
using Wide=__uint128_t;
using M=array<L,25>;
M grid[2][1563];
Wide bad[2][3][313][1563];
constexpr Wide full=(Wide(1)<<125)-1;
struct Search{
    W x,m[5];
    int d;
    Wide mask[1563];
    vector<W> keep;
    // With six free digits chosen, intersect the 125 suffix choices
    // over all numerator bits left by the first seven rows.
    template<int k> void rec(L f){
        if constexpr(k==7){
            Wide r=full;
            for(int j=0;j<=(5*d/2)/64;j++){
                if(j){f=grid[0][1][j];for(int i=1;i<=6;i++)f&=grid[0][x[i]][j];}
                while(f){
                    r&=mask[64*j+__builtin_ctzll(f)];if(!r)return;
                    f&=f-1;
                }
            }
            while(r){
                int j=L(r)?__builtin_ctzll(r):64+__builtin_ctzll(r>>64);
                x[7]=m[j%5][7];x[8]=m[j/5%5][8];x[9]=m[j/25][9];
                keep.push_back(x);r&=r-1;
            }
        }else{
            for(int i=0;i<5;i++){
                x[k]=m[i][k];rec<k+1>(f&grid[0][x[k]][0]);
            }
        }
    }
    void go(W w,int h,int D){
        d=D;x[0]=1;
        for(int k=1;k<10;k++)for(int i=0;i<5;i++)m[i][k]=cen(w[k]+d*i,5*d);
        for(int j=1;j<=5*d/2;j++)mask[j]=bad[0][0][w[7]][j]|bad[0][1][w[8]][j]|bad[h][2][w[9]][j];
        rec<1>(grid[0][1][0]);
    }
};
using Mark=array<L,49>;
// Keep the first unit fixed. Every nonzero digit vector must admit
// a common center with margin for rounding to the indicated coset.
void departure(W x,int h){
    constexpr int B=3125;
    W w=x;
    for(int a=1;a<=B/2;a++)if(a%5){
        W y;for(int i=0;i<10;i++)y[i]=cen(a*x[i],B);
        if(*max_element(y.begin(),y.end())<*max_element(w.begin(),w.end()))w=y;
    }
    if(*min_element(w.begin(),w.end())<1||*max_element(w.begin(),w.end())>100)throw logic_error("template");
    if(set<int>(w.begin(),w.end()).size()==10){
        bool ok=false;
        for(int i=1;i<=5;i++){
            bool all=true;
            for(int k=0;k<10;k++)all&=cen(2*i*w[k]+11*h*(k==9),22)>=2;
            ok|=all;
        }
        if(!ok)throw logic_error("persistent");
    }
    Mark p[10][5]{};
    for(int k=0;k<10;k++)for(int z=0;z<5;z++)for(int i=0;i<B;i++)
    if(11*cen(2*i*w[k]+2*(B/5)*z+B*h*(k==9),2*B)>=2*B+11*w[k])p[k][z][i/64]|=L(1)<<(i%64);
    jobs(3125,[&](int,int batch){
      for(int code=batch*625;code<(batch+1)*625;code++){
        if(!code)continue;
        for(int a:{1,2}){
            int t=code;const Mark *q[10];q[0]=&p[0][0];
            for(int k=1;k<10;k++)q[k]=&p[k][a*(t%5)%5],t/=5;
            for(int i=0;i<49;i++){
                L r=(*q[0])[i];for(int k=1;k<10;k++)r&=(*q[k])[i];if(r)goto marked;
            }
        }
        throw logic_error("departure");
        marked:;
      }
    });
}
void lift(vector<W> v,int h,int base){
 for(int d:{base,5*base}){
   int D=5*d;
   for(int g:{0,1}){
    for(int j=0;j<=D/2;j++){
        grid[g][j]={};
        for(int i=1;i<=D/2;i++)if(11*cen(2*i*j+g*D,2*D)>=2*D)grid[g][j][i/64]|=L(1)<<(i%64);
    }
    for(int k=0;k<=d/2;k++)for(int i=1;i<=D/2;i++){
        Wide a=0,b=0,c=0;
        for(int j=0;j<5;j++)if(11*cen(2*i*(k+j*d)+g*D,2*D)<2*D){
            a|=(full/31)<<j;b|=(full/33554431*31)<<(5*j);c|=Wide(33554431)<<(25*j);
        }
        bad[g][0][k][i]=a;bad[g][1][k][i]=b;bad[g][2][k][i]=c;
    }
   }
   Search part[threads];
   jobs(v.size(),[&](int t,int j){part[t].go(v[j],h,d);});
   v.clear();for(auto& a:part)v.insert(v.end(),a.keep.begin(),a.keep.end());
   cout<<"five "<<D<<" "<<v.size()<<endl;
   unsigned count=base==125?(h?(d==125?14:11):1):(d==55?(h?146:8):0);
   if(v.size()!=count)throw logic_error("tree");
 }
 for(auto w:v)departure(w,h);
}
void last(W w,int h){
    using Grid=array<L,5>;
    Grid pass[10][5]{};
    for(int k=0;k<10;k++)for(int a=0;a<5;a++)for(int i=1;i<=302;i++)
        if(11*cen(2*(w[k]+121*a)*i+605*h*(k==9),1210)>=1210)pass[k][a][i/64]|=L(1)<<(i%64);
    int n=0;
    for(int j=0;j<9765625;j++){
        int z=j,u=0;Grid m=pass[0][z%5];
        for(int k=0;k<10;k++,z/=5){
            for(int a=0;a<5;a++)m[a]&=pass[k][z%5][a];
            u+=(w[k]+121*(z%5))%5!=0;
        }
        if(u<5||m!=Grid{})continue;
        n++;
    }
    if(n)throw logic_error("605");
}

// All inversions and canonicalizations are over the same base Q.
// The CRT tests at 2Q and 3Q only discard tuples with no possible lift.
template<int Q> struct Sieve{
static constexpr int R=Q/2, P=Q==125?5:11, minimum=P==5?5:6;
L row[63],lose[64],zero[64],mult;
vector<W> out[63][2];
int inv[63];
bool least[63][63][63];
inline static thread_local int worker;
void rec(int k,W& x,L m,int u){
    if(k==4&&!least[x[1]][x[2]][x[3]])return;
    if(k==6){
        for(int j=1;j<6;j++)if(inv[x[j]]){
            array<int,6> y;
            for(int i=0;i<6;i++)y[i]=cen(x[i]*inv[x[j]],Q);
            sort(y.begin(),y.end());if(lexicographical_compare(y.begin(),y.end(),x.begin(),x.begin()+6))return;
        }
    }
    // At 121 every stationary nonzero multiple of 11 has the same mask.
    if(Q==121&&k==8){
        x[8]=11;rec(9,x,m&row[11],u);return;
    }
    if(k==9){
        if(u<minimum-1)return;
        int units=0;
        if constexpr(Q==55){
            for(int i=0;i<9;i++)units+=x[i]%5!=0;
            if(units<4)return;
        }
        L f=u<9?~L(0)>>(63-R):0,g=mult;
        if(Q==121)g=(~L(0)>>(63-R))&~L(1);
        while(m&&(f||g)){int i=__builtin_ctzll(m);m&=m-1;f&=lose[i];g&=zero[i];}
        for(int h:{0,1})for(L t=h?f:g;t;t&=t-1){
            x[9]=__builtin_ctzll(t);
            if((Q!=55||units+(x[9]%5!=0)>=5)&&u+(x[9]%P!=0)>=minimum){
                if constexpr(Q==121){
                    for(int v=11;v<=55;v+=11){x[8]=v;out[worker][h].push_back(x);}
                }else out[worker][h].push_back(x);
            }
        }
        return;
    }
    for(int v=x[k-1];v<=R;v++){
        x[k]=v;rec(k+1,x,m&row[v],u+(v%P!=0));
    }
}

W canon(W x,int h){
    W z=x;
    for(int i=0;i<10-h;i++)if(inv[x[i]]){
        int r=inv[x[i]];
        W y;for(int j=0;j<10;j++)y[j]=cen(x[j]*r,Q);sort(y.begin(),y.begin()+10-h);
        z=min(z,y);
    }
    return z;
}

L par[2][63][2];
bool binary(W x,int h){
    L m[10][2];
    for(int k=0;k<10;k++)for(int a:{0,1})m[k][a]=par[h&&k==9][x[k]][a];
    for(int a=1;a<1024;a++)if(a&(a-1)){
        L r=m[0][a&1];
        for(int i=1;i<10;i++)r&=m[i][(a>>i)&1];
        if(!r)return true;
    }
    return false;
}
Wide t[2][63][3],tail[2][4][63][Q],enough[4];
void prepare(){
 for(int code=0;code<81;code++){
    int u=0,j=code;
    for(int k=0;k<4;k++,j/=3)u+=j%3!=0;
    for(int need=0;need<=min(3,u);need++)enough[need]|=Wide(1)<<code;
 }
 for(int h:{0,1})for(int v=0;v<=R;v++)for(int a=0;a<3;a++){
    int w=v;while(w%3!=a)w+=Q;
    // Bit r indexes the nonmultiples of three in the positive half.
    int r=0;
    for(int i=1;i<=3*Q/2;i++)if(i%3){
        if(11*cen(2*w*i+(3*Q)*h,(6*Q))>=(6*Q))t[h][v][a]|=Wide(1)<<r;
        else for(int k=0;k<4;k++)for(int j=0,p=1;j<81;j++){
            if(!j){p=1;for(int z=0;z<k;z++)p*=3;}
            if(j/p%3==a)tail[h][k][v][r]|=Wide(1)<<j;
        }
        r++;
    }
 }
}
bool third(W x,int h){
    Wide mask[Q];
    for(int i=0;i<Q;i++)mask[i]=tail[0][0][x[6]][i]|tail[0][1][x[7]][i]|tail[0][2][x[8]][i]|tail[h][3][x[9]][i];
    for(int u=0;u<=1;u++)for(int a=0;a<3;a++)for(int b=0;b<3;b++)for(int c=0;c<3;c++)for(int d=0;d<3;d++)for(int e=0;e<3;e++){
        Wide m=t[0][1][u]&t[0][x[1]][a]&t[0][x[2]][b]&t[0][x[3]][c]&t[0][x[4]][d]&t[0][x[5]][e];
        Wide z=enough[max(0,3-u-(a!=0)-(b!=0)-(c!=0)-(d!=0)-(e!=0))];
        for(L l=m;l&&z;l&=l-1)z&=mask[__builtin_ctzll(l)];
        for(L l=m>>64;l&&z;l&=l-1)z&=mask[64+__builtin_ctzll(l)];
        if(z)return true;
    }
    return false;
}
void go(){
 prepare();
 for(int h:{0,1})for(int v=0;v<=R;v++)for(int a:{0,1})for(int i=0;i<=R;i++){
     int w=(v%2==a?v:Q-v);
     if(11*cen(w*(2*i+1)+Q*h,(2*Q))>=(2*Q))par[h][v][a]|=L(1)<<i;
 }
 for(int v=0;v<=R;v++){
    if(gcd(v,Q)==1)while(inv[v]*v%Q!=1)inv[v]++;
    if(v&&! (v%P))mult|=L(1)<<v;
    for(int i=1;i<=R;i++){
        if(11*cen(i*v,Q)>=Q)row[v]|=L(1)<<i;else zero[i]|=L(1)<<v;
        if(11*cen(2*i*v+Q,(2*Q))<(2*Q))lose[i]|=L(1)<<v;
    }
 }
 for(int a=1;a<=R;a++)for(int b=a;b<=R;b++)for(int c=b;c<=R;c++){

    bool ok=true;
    for(int v:{a,b,c})if(inv[v]){
        array<int,4> y{1,a,b,c},z=y;for(int& i:z)i=cen(i*inv[v],Q);
        sort(z.begin(),z.end());if(z<y)ok=false;
    }
    least[a][b][c]=ok;
 }
 jobs(R*R,[&](int t,int i){
    worker=t;int a=i/R+1,b=i%R+1;if(a>b)return;W x{1,a,b};rec(3,x,row[1]&row[a]&row[b],1+(a%P!=0)+(b%P!=0));
 });
 for(int h:{0,1}){
    vector<W> init;
    jobs(63,[&](int,int i){for(auto& x:out[i][h])x=canon(x,h);});
    for(auto& l:out)init.insert(init.end(),l[h].begin(),l[h].end());
    cout<<"grid "<<Q<<" raw "<<h<<" "<<init.size()<<flush;
    sort(init.begin(),init.end());init.erase(unique(init.begin(),init.end()),init.end());
    cout<<" canon "<<init.size()<<endl;
    size_t count=Q==55?(h?66110:10320):Q==121?(h?18045:2500):(h?481763:78156);
    if(init.size()!=count)throw logic_error("normalization");
    vector<W> kept[threads];jobs(init.size(),[&](int t,int i){if(binary(init[i],h)&&third(init[i],h))kept[t].push_back(init[i]);});
    init.clear();for(auto& a:kept)init.insert(init.end(),a.begin(),a.end());
    cout<<"binary ternary "<<init.size()<<endl;
    count=Q==55?(h?20022:3256):Q==121?h:(h?137140:32734);
    if(init.size()!=count)throw logic_error("CRT");
    if constexpr(Q==121){

        for(auto v:init)last(v,h);
    }else lift(init,h,Q);
 }
}
};
void run(){
    static Sieve<55> a;
    static Sieve<121> b;
    static Sieve<125> c;
    a.go();b.go();c.go();
}
}
namespace middle{
using U=unsigned;
constexpr int N=7, S=300, K=7;
// H counts moving lights. Mode 0 uses 1,2,3,5. Modes 3 and 4 duplicate one row for 1,2 and 1,5.
int H=1,mode=0;
using Bits=array<U,N>;
using Box=array<int,K>;
// Closed X interval [z,z+span]/(25d), including the start.
Bits cell(int w,int z,int h,int d,int span=1){
    Bits r{};
    for(int n=1;n<=N;n++)
    for(int i=0;i<25;i++){
        int a=(2*n*z+d*(2*i*w+25*(20+h*(1-n))))%(50*d);
        if(50*d<=11*a && 11*(a+2*n*span)<=500*d)r[n-1]|=1u<<i;
    }
    return r;
}
int slope[S],label[S];
Bits b[2][S],fine[2][13][1600];
vector<array<int,2>> P[1<<20];
atomic<int> job{};
using Counts=array<__uint128_t,12>;
Counts total[S];

using L=unsigned long long;
set<Box> pat[S],wanted;
bool pass(const Bits& a,const Bits& b,const Bits& c,const Bits& d,const Bits& e,const Bits& f,const Bits& g){
    for(int n=1;n<N;n++){
        if(mode==3 && n>1)continue;
        if(mode==0 && n>2 && n!=4)continue;
        if(mode==4 && n!=4)continue;

        if(a[n]&b[n]&c[n]&d[n]&e[n]&f[n]&g[n])return true;
    }
    return false;
}

using Mask=__uint128_t;
constexpr Mask digit=((Mask(1)<<125)-1)/31;
Mask halfgrid[2][113][50][11],quarter[2][113][100][11];
void init(){
    for(int h:{0,1})for(int v=1;v<=112;v++)for(int x=0;x<100;x++)for(int n=1;n<=10;n++)for(int i=0;i<125;i++){
        int a=(5000+250*h*(1-n)+5*n*x+4*v*i)%500;
        if(500<=11*a&&11*(a+5*n)<=5000)quarter[h][v][x][n]|=Mask(1)<<i;
        if(x%2==0&&500<=11*a&&11*(a+10*n)<=5000)halfgrid[h][v][x/2][n]|=Mask(1)<<i;
    }
}
inline bool pass125(Mask m){
    if(m&digit)return true;
    if(!m)return false;
    if(mode)return (m&(digit<<1))&&(m&(digit<<2))&&(m&(digit<<3))&&(m&(digit<<4));
    return ((!!(m&(digit<<1)))+(!!(m&(digit<<2)))+(!!(m&(digit<<3)))+(!!(m&(digit<<4))))>=3;
}
Mask deepgrid[2][2][113][400][11];
void deep(int id,Box w,Box x,int d){
    if(d==(mode==3?100:mode?200:400)){pat[id].insert(w);return;}
    auto& g=deepgrid[d==200];
    for(int p=0;p<128;p++){
        Box y;
        if(mode && ((p>>1^p>>2)&1))continue;
        for(int i=0;i<7;i++)y[i]=2*x[i]+(p>>i&1);
        for(int n:{1,2,3,5}){
            if((mode==3&&n!=1&&n!=2)||(mode==4&&n!=1&&n!=5))continue;
            Mask m=g[0][1][y[0]][n];for(int i=1;i<7;i++)m&=g[i==6&&H][w[i]][y[i]][n];
            if(pass125(m))goto ok;
        }
        total[id][3+(d==200)]++;
        deep(id,w,y,d*2);if(pat[id].count(w))return;
        ok:;
    }
}
void split(int id,Box w,Box x){
    auto& C=total[id];
    for(int p=0;p<128;p++){
        if(mode && ((p>>1^p>>2)&1))continue;
        Box y;
        for(int i=0;i<7;i++)y[i]=(100+2*x[i]+(p>>i&1))%100;
        for(int n:{1,2,3,5}){
            if((mode==3&&n!=1&&n!=2)||(mode==4&&n!=1&&n!=5))continue;
            Mask m=quarter[0][1][y[0]][n];for(int i=1;i<7;i++)m&=quarter[i==6&&H][w[i]][y[i]][n];
            if(pass125(m))goto ok;
        }
        C[2]++;deep(id,w,y,100);if(pat[id].count(w))return;
        ok:;
    }
}
Box key(Box w){

    Box best;best.fill(130);
    for(int i=0;i<7-H;i++)if(w[i]%5){
        int r=1;while(r*w[i]%125!=1)r++;
        Box v=w;for(int& a:v)a=cen(a*r,125);
        if(mode)v[1]=0;
        sort(v.begin(),v.begin()+7-H);best=min(best,v);
    }
    return best;
}
// In the six-light searches slots 1 and 2 are copies. Their labels,
// lift digits and subdivision bits always agree.
void lift(int id,Box w,Box x){
  auto& C=total[id];
  vector<int> halves;
  for(int p=0;p<64;p++){
    if(mode && ((p^p>>1)&1))continue;
    Box y;for(int i=1;i<7;i++)y[i]=99+2*x[i]+(p>>(i-1)&1);
    if(pass(fine[0][1][100],fine[0][w[1]][y[1]],fine[0][w[2]][y[2]],fine[0][w[3]][y[3]],fine[0][w[4]][y[4]],fine[0][w[5]][y[5]],fine[H][w[6]][y[6]]))continue;
    halves.push_back(p);
  }
  if(halves.empty())return;
  C[8]++;
  Mask grid[7][5][2][6]{};
  for(int i=0;i<7;i++)for(int a=0;a<5;a++)for(int b:{0,1})for(int n:{1,2,3,5})
   grid[i][a][b][n]=halfgrid[i==6&&H][w[i]+25*a][i?(49+2*x[i]+b)%50:0][n];
  for(int code=0;code<(mode?3125:15625);code++){
    int j=code;Box a{};
    for(int i=mode?2:1;i<7;i++)a[i]=j%5,j/=5;
    if(mode)a[1]=a[2];
    Mask m=grid[0][0][0][1];for(int i=1;i<7;i++)m&=grid[i][a[i]][0][1]&grid[i][a[i]][1][1];
    if(pass125(m))continue;
    C[9]++;
    Box v=w;for(int i=1;i<7;i++)v[i]+=25*a[i];
    if(pat[id].count(v)||(mode>3&&!wanted.count(key(v))))continue;
    for(int p:halves){
        for(int n:{1,2,3,5}){
            if((mode==3&&n!=1&&n!=2)||(mode==4&&n!=1&&n!=5))continue;
            Mask r=grid[0][0][0][n];for(int i=1;i<7;i++)r&=grid[i][a[i]][p>>(i-1)&1][n];
            if(pass125(r))goto next;
        }
        {
            C[1]++;
            Box y{};for(int i=1;i<7;i++)y[i]=(49+2*x[i]+(p>>(i-1)&1))%50;
            split(id,v,y);
        }
        next:;
    }
  }
}

bool least[13][13][13][13];
void prefixes(){
    auto rank=[](int a){return a+25*(a%5==0);};
    for(int a=1;a<=12;a++)for(int b=1;b<=12;b++)for(int c=1;c<=12;c++)for(int d=1;d<=12;d++){
        array<int,5> x{1,a,b,c,d},orig{1,rank(a),rank(b),rank(c),rank(d)};
        bool ok=true;
        for(int v:x)if(v%5){
            int r=1;while(r*v%25!=1)r++;
            auto y=x;for(int& k:y)k=rank(min(k*r%25,25-k*r%25));
            sort(y.begin(),y.end());if(y<orig)ok=false;
        }
        least[a][b][c][d]=ok;
    }
}
void solve(int a){
    auto& C=total[a];
    for(int c=a;c<((mode)?a+1:S);c++)for(int d=c;d<S;d++)for(int e=d;e<S;e++){
        if(!mode&&!least[slope[a]][slope[c]][slope[d]][slope[e]])continue;
        if((a>=250)+(c>=250)+(d>=250)+(e>=250)>2)continue;
        U Z=(b[0][a][0]&b[0][c][0]&b[0][d][0]&b[0][e][0])>>3&1048575;
        for(auto [f,g]:P[Z]){
            if(f<e)break;
            if(H!=1&&g<f)continue;
            int shallow=(d>=250)+(e>=250)+(f>=250)+(g>=250);
            if(shallow>(mode?1:2))continue;
            if(pass(fine[0][1][100],b[0][a],b[0][c],b[0][d],b[0][e],b[0][f],b[H>0][g]))continue;
            C[0]++;
            Box x{0,label[a],label[c],label[d],label[e],label[f],label[g]};
            Box w{1,slope[a],slope[c],slope[d],slope[e],slope[f],slope[g]};
            int count5=(w[4]%5==0)+(w[5]%5==0)+(w[6]%5==0);
            if((mode)&&count5>1)continue;
            lift(a,w,x);
        }
    }
}

// After rechoosing the time, only n=1 is guaranteed in class zero.
// The seven-light mixed case has a second guarantee from the pair lemma.
bool hit(Mask m,int n,int s){
    if(n==1 && (m&digit))return true;
    int c=0;for(int j=0;j<5;j++)c+=!!(m&(digit<<j));
    return c>s-(!mode&&H&&s==2&&n==1);
}
int first,list;
bool refine(Box w,Box x,int d,int s){
    if(d==400)return true;
    for(int p=0;p<((1<<(7-first))>>(d==25));p++){
        Box y{};
        for(int i=first;i<=6;i++)y[i]=(2*d+2*x[i]+(p>>(6-i)&1)-(d==25))%(2*d);
        for(int n=1;n<=10;n++){
            if(!(list>>n&1))continue;

            Mask m=~Mask(0);
            for(int i=first;i<=6;i++){
                m&=d==25?halfgrid[H&&i==6][w[i]][y[i]][n]:d==50?quarter[H&&i==6][w[i]][y[i]][n]:deepgrid[d==200][H&&i==6][w[i]][y[i]][n];
            }
            if(hit(m,n,s))goto ok;
        }
        if(refine(w,y,d*2,s))return true;
        ok:;
    }
    return false;
}
U small[63][25];
bool scan(Box w,Box x,int k,U m,int s){
    if(k==7)return !m&&refine(w,x,25,s);
    if(__builtin_popcount(m)>5*(7-k))return false;
    for(int j=(k>first+1&&w[k]==w[k-1]&&k<7-H?x[k-1]:0);j<25;j++){
        x[k]=j;
        if(scan(w,x,k+1,m&small[w[k]][j],s))return true;
    }
    return false;
}
void again(){
  for(int w=1;w<=62;w++)for(int j=0;j<25;j++)small[w][j]=cell(w,2*j-1,0,2,2)[0];
  vector<Box> v(wanted.begin(),wanted.end());
  first=!!mode;
  // Lists are bit sets of multipliers. 6,46,254,2046 encode
  // (1,2), (1,2,3,5), (1,...,7), (1,...,10).
  for(int s=0;s<=2+first;s++){
    if(!s)list=mode?6:46;
    else if(s==1&&mode)list=46;
    else if(s==1+first||(!mode&&H))list=254;
    else list=2046;
    set<Box> part[threads];
    jobs(v.size(),[&](int id,int k){
        auto w=v[k];
        if(!scan(w,{},first+1,small[1][0],s))return;
        part[id].insert(w);
    });
    set<Box> all;for(auto& a:part)all.insert(a.begin(),a.end());
    cout<<"s "<<s<<" initial "<<all.size()<<endl;
    if(!all.empty()){
        if(s||(!H&&mode)||(H&&!mode))throw logic_error("unexpected stratum");
        list=mode?10:142;
        for(auto w:all)if(scan(w,{},first+1,small[1][0],s))throw logic_error("retry");
    }
  }
}
void five(Box w,Box x,int k,U m){
    if(k<7){
        for(int v=1;v<=12;v++)if(v%5)for(int j=0;j<25;j++){
            if(k>3&&k<7-H&&pair<int,int>(v,j)<pair<int,int>(w[k-1],x[k-1]))continue;
            U a=m&small[v][j];if(__builtin_popcount(a)!=5*(6-k))continue;
            w[k]=v;x[k]=j;five(w,x,k+1,a);
        }
        return;
    }
    for(int l=0;l<625;l++){
        auto v=w;int r=l;for(int i=3;i<=6;i++)v[i]+=25*(r%5),r/=5;
        for(int s=1;s<=4;s++){
            list=s==1?6:s==2?46:254;
            if(s>=2 && all_of(w.begin()+2,w.end(),[](int a){return a==1;}))continue;
            if(refine(v,x,25,s))throw logic_error("five");
        }
    }
}
void run(){init();prefixes();
    for(int d:{200,400})for(int h:{0,1})for(int v=1;v<=112;v++)for(int x=0;x<d;x++)for(int n=1;n<=10;n++)for(int i=0;i<125;i++){
        int a=(d*(20+h*(1-n))/2*125+125*n*x+d*v*i)% (125*d);
        if(125*d<=11*a&&11*(a+125*n)<=1250*d)deepgrid[d==400][h][v][x][n]|=Mask(1)<<i;
    }


    int s=0;
    for(int h:{0,1})for(int w=1;w<=12;w++)for(int d=2;d<=8;d*=2)for(int z=-d/2;z<25*d-d/2;z++)
        fine[h][w][50*d+z]=cell(w,z,h,d);
    for(int u:{1,0})for(int w=1;w<=12;w++)if((w%5!=0)==u)for(int z=0;z<25;z++){
        for(int h:{0,1})b[h][s]=cell(w,2*z-1,h,2,2);
        slope[s]=w;label[s++]=z;
    }
    for(int i=S-1;i>=0;i--)for(int j=0;j<S;j++){
        U M=(~(b[0][i][0]&b[1][j][0])>>3)&((1u<<20)-1);
        for(U u=M;;u=(u-1)&M){
            P[u].push_back({i,j});if(!u)break;
        }
    }
    for(H=0;H<=1;H++)for(int choice:{3,4,0}){
        mode=choice;
        if(mode==3){
            first=2;
            for(int w=1;w<=62;w++)for(int j=0;j<25;j++)small[w][j]=cell(w,2*j-1,0,2,2)[0];
            five({0,0,1},{},3,small[1][0]);
            cout<<"five passed"<<endl;
        }
        job=0;
        for(auto& t:pat)t.clear();
        for(auto& c:total)c={};
        vector<thread> workers;
        for(int i=0;i<24;i++)workers.emplace_back([](){for(;;){
            int a=job++;
            if(a>=250)return; // first nonanchor stationary is a unit
            solve(a);
        }});
        for(auto& t:workers)t.join();
        Counts c{};
        for(auto& a:total)for(int i=0;i<12;i++)c[i]+=a[i];
        set<Box> all;
        for(auto& v:pat)for(auto w:v)all.insert(key(w));
        cout<<"mover "<<H<<" mode "<<mode<<" counts "<<L(c[0])<<" "<<L(c[1])<<" "<<L(c[2])<<" "<<L(c[8])<<" "<<L(c[9])<<" lists "<<all.size()<<endl;
        if(all.size()!=(mode==3?(H?463u:359u):mode==4?(H?55u:18u):(H?10u:4u)))
            throw logic_error("quinary orbit count");
        wanted=all;if(mode!=3)again();
    }
}
}
namespace triple{
using List=vector<array<int,2>>;
bool good(const List& list,int x,int d,int margin=0){
    for(auto [n,h]:list)if(11*cen(2*n*(x%d)+h*d,2*d)<2*d+22*n*margin)return false;
    return true;
}
using Vec=array<int,3>;
void small(const List& A,const List& B){
    // Normalize by the first speed mod q. A missed residue pair
    // needs both signs checked on both remaining coordinates.
    constexpr int q=2203;
    for(int j=2;j*j<=q;j++)if(q%j==0)exit(1);
    using M=array<L,18>;
    M u[q]{},v[q]{};
    for(int j=1;j<=q/2;j++)if(good(A,j,q))for(int a=1;a<q;a++){
        if(good(A,a*j,q))u[a][j/64]|=1ULL<<(j%64);
        if(good(B,a*j,q))v[a][j/64]|=1ULL<<(j%64);
    }
    int missed=0;
    for(int a=1;a<=q/2;a++)for(int b=1;b<=q/2;b++){
        bool ok=false;
        for(int i=0;i<18;i++)if(u[a][i]&v[b][i]){ok=true;break;}
        if(ok)continue;
        missed++;
        for(int i=1;i<=2160;i++){
            Vec w{i,a*i%q,b*i%q};
            for(int h:{0,1})for(int k:{0,1}){
                int y=h?q-w[1]:w[1],z=k?q-w[2]:w[2];
                if(y<=i||y>2160||z>2160||z==i||z==y)continue;
                Vec r{i,y,z};
                bool found=false;
                for(int l=0;l<3&&!found;l++)for(auto [n,g]:l==2?B:A){
                    int d=22*r[l]*n;
                    for(int j=2+g*11;j<d;j+=22)
                        if(good(A,int(1LL*i*j%d),d)&&good(A,int(1LL*y*j%d),d)&&good(B,int(1LL*z*j%d),d)){found=true;break;}
                }
                if(!found){cerr<<"FAIL "<<i<<" "<<y<<" "<<z<<endl;exit(1);}
            }
        }
    }
    cout<<"triple grid misses "<<missed<<endl;
}
vector<int> centers(const List& t,int r){
    vector<int> a;
    for(int i=0;i<600;i++)if(good(t,i,600,r))a.push_back(i);
    return a;
}
int limit(const vector<int>& a){
    int k=1,m=0;
    for(int i=1;i<int(a.size());i++){
        k=a[i]==a[i-1]+1?k+1:1;m=max(m,k);
    }
    if(m<=1)exit(2);
    return (600+m-2)/(m-1);
}
void lines(const List& A,const List& B,int r,int s,bool twin){
    auto X=centers(A,r),Y=centers(B,s);
    int a0=limit(X),b0=limit(Y);
    if(max(a0,b0)>50)exit(2);
    for(int a=1;a<a0;a++)for(int b=1;b<b0;b++)if(gcd(a,b)==1){
        bool hit[600]={};
        for(int x:X)for(int y:Y)hit[(a*x+b*y)%600]=true;
        if(count(hit,hit+600,false)>130 || (!hit[0]&&!(twin&&a==1&&b==1))){
            cerr<<"bad "<<a<<" "<<b<<" "<<count(hit,hit+600,false)<<endl;exit(2);
        }
    }
}
void run(){
    for(int p:{0,1,2,5})for(int h:{0,1}){
        List a{{1,0},{2,0},{3,0},{7,0}},b{{1,h},{2,h},{3,h},{7,h}};
        if(p==1){a[3][0]=b[3][0]=5;}
        if(p>=2){a={{1,0},{p,0}};b={{1,h},{p,0},{p,1},{p*p,1-h}};}
        int r=p==5?18:8,s=p==5?3:8;
        for(const auto& list:{a,b}){
            int mass=0;
            for(int x=0;x<600;x++)mass+=good(list,x,600)&&good(list,x+1,600);
            if(mass<=130)exit(2);
        }
        lines(a,a,r,r,false);lines(a,b,r,s,p<=1&&h);
        small(a,b);
    }
}
}
namespace eleven{
using Mask=__uint128_t;
using Box=array<int,6>;
using U=unsigned;

Mask g[2][116][44][2][3];
U m[55],sub[2][55][4];
void init(){
 for(int h:{0,1})for(int w=1;w<=115;w++)for(int a=0;a<44;a++)for(int width:{1,2})for(int n:{1,2})for(int i=0;i<121;i++){
    int z=(a*n*11+4*w*i+484*2+(1-n)*h*242)%484;
    if(z>=44&&z+11*n*width<=440)g[h][w][a][width-1][n]|=Mask(1)<<i;
 }
 for(int i=0;i<55;i++)for(int j=0;j<11;j++){
    int w=1+i/11,x=i%11;
    if((x+j*w)%11>0&&(x+j*w)%11<10)m[i]|=1u<<j;
    for(int h:{0,1})for(int b=0;b<(h?3:2);b++){
        int l=h?(b?2*b-1:0):2*b;
        if(g[h][w][4*x+l][h&&b!=1?0:1][2]>>(11*j)&1)sub[h][i][b]|=1u<<j;
    }
 }
}
Mask cls=((Mask(1)<<121)-1)/2047;
inline bool hit(Mask m,int cap=6){
    m|=m>>11;m|=m>>22;m|=m>>44;m|=m>>88;
    return __builtin_popcount(unsigned(m)&2047)>cap;
}
vector<Mask> blocks[2];
void prepare(){
 for(int h:{0,1}){
    set<Mask> all;
    constexpr int d=11*2520;
    for(int w=1;w<=5;w++)for(int a=0;a<d;a++){
        Mask m=0;
        for(int n=1;n<=10;n++)for(int i=0;i<11;i++){
            int l=(n*a+(d/11)*w*i+h*(d/2))%d;
            if(l<d/11||l+n>d-d/11)m|=Mask(1)<<(11*(n-1)+i);
        }
        all.insert(m);
    }
    blocks[h]={all.begin(),all.end()};
 }
}
int weight(Mask m){return __builtin_popcountll(m)+__builtin_popcountll(m>>64);}
// Bit 11(n-1)+i requests a heavy loss in class i at n.
// Any cover by three stationary masks can be ordered greedily.
bool impossible(Mask m,int h){
    int high=0;
    for(Mask v:blocks[0])high=max(high,weight(v&m));
    int best=high;
    if(!h)for(Mask v:blocks[1])best=max(best,weight(v&m));
    if(2*high+best<weight(m))return true;
    if(!h)return false;
    for(Mask v:blocks[0])if(3*weight(v&m)>=weight(m)){
        Mask b=m&~v;
        for(Mask t:blocks[0])if(2*weight(t&b)>=weight(b)){
            Mask c=b&~t;
            for(Mask u:blocks[0])if(!(c&~u))return false;
        }
    }
    return true;
}
struct Solver{
    long long c[7]{};
    int h;
    Box v,a,b,l;
    // Each interval is [x,x+b]/d. Negative s means a retry on 1 and -s
    // with all four heavies fixed. m is folded to its eleven classes.
    bool check(Box x,Box b,int d,int s){
        Mask p[6][2][11]{};
        for(int k=0;k<6;k++)for(int i=0;i<121;i++)for(int n=1;n<=10;n++)for(int j:{0,1}){
            int t=(121*n*(2*x[k]+j*b[k])+2*d*i*v[k]+121*d*(40+(1-n)*h*(k==5)))%(242*d);
            if(t>=22*d&&t+121*n*b[k]<=220*d)p[k][j][n]|=Mask(1)<<i;
        }
        for(int r=0;r<64;r++){
            Mask need=0;
            for(int n=1;n<=10;n++){
                Mask m=~Mask(0);
                for(int k=0;k<6;k++)m&=p[k][r>>k&1][n];
                if(s==0&&n>2)continue;
                if(s<0&&n!=1&&n!=-s)continue;
                if(s==1&&(n==4||n>5))continue;
                if(s==2&&n>7)continue;
                if((n<=2&&(m&cls))||hit(m,max(0,2*s)))goto skip;
                if(s==3){
                    m|=m>>11;m|=m>>22;m|=m>>44;m|=m>>88;
                    need|=(m&2047)<<(11*(n-1));
                }
            }
            if(s==3&&d>=88&&impossible(need,h))goto skip;
            if(d==(s==3?352:176))return true;
            {
                Box y;for(int k=0;k<6;k++)y[k]=2*x[k]+(r>>k&1)*b[k];
                if(check(y,b,d*2,s))return true;
            }
            skip:;
        }
        return false;
    }
    bool retry(int k,Box x,U r,int q){
        if(__builtin_popcount(r)>2*(6-k))return false;
        if(k==6)return check(x,Box{2,4,4,4,4,4},44,-q);
        for(int j=0;j<(k?11:1);j++){
            x[k]=4*j;
            if(retry(k+1,x,r&m[(v[k]%11-1)*11+j],q))return true;
        }
        return false;
    }
    void lift(){
        Mask m[6][11][3]{};
        for(int k=0;k<6;k++)for(int j=0;j<11;j++)for(int n:{1,2})m[k][j][n]=g[h&&k==5][1+l[k]/11+11*j][a[k]][b[k]-1][n];
        for(int j=0;j<161051;j++){
            Mask x=m[0][0][1],y=m[0][0][2];
            for(int k=1,r=j;k<6;k++,r/=11){
                x&=m[k][r%11][1];y&=m[k][r%11][2];
            }
            if(hit(x)||hit(y))continue;
            c[2]++;
            for(int k=0,r=j;k<6;k++){v[k]=1+l[k]/11;if(k)v[k]+=11*(r%11),r/=11;}
            for(int s=0;s<=3;s++)if(!hit(x,2*s)&&!hit(y,2*s)&&check(a,b,44,s)){
                if(s==0&&(!retry(0,{},2047,5)||(h&&!retry(0,{},2047,3))))continue;
                c[3+s]++;
            }
        }
    }
    void half(int k,U r){
        if(__builtin_popcount(r)>2*(6-k))return;
        if(k==6){c[1]++;lift();return;}
        int e=h&&k==5;
        for(int i=0;i<(k?2+e:1);i++){
            a[k]=4*(l[k]%11)+(e&&i?2*i-1:2*i);b[k]=e&&i!=1?1:2;
            half(k+1,r&sub[e][l[k]][i]);
        }
    }
    void rec(int k,U r){
        if(__builtin_popcount(r)>2*(6-k))return;
        if(k==6){c[0]++;half(0,2047);return;}
        for(int i=k==6-h?0:l[k-1];i<55;i++){
            l[k]=i;rec(k+1,r&m[i]);
        }
    }
};
void go(){
    init();prepare();
    for(int h:{0,1}){
        Solver u[55]{};
        jobs(55,[&](int,int i){u[i].h=h;u[i].l[1]=i;u[i].rec(2,m[0]&m[i]);});
        for(int j=0;j<7;j++){
            long long c=0;for(auto& w:u)c+=w.c[j];cout<<c<<" ";
            if(c!=(j==0?(h?28350:5670):j==1?(h?2150:462):j==2?(h?26160:6051):0))
                throw logic_error("eleven classes");
        }
        cout<<endl;
    }
}
}
void pairs(){
    constexpr int D=27720;
    using B=array<bool,D>;
    for(int h:{0,1}){
        vector<B> a(26),b(26);
        for(int k=0;k<D;k++)for(int bit:{0,1}){
            bool ok=true;for(int n=1;n<=7;n++)if(11*cen(k*n+bit*D/2,D)<D)ok=false;
            if(ok)for(int j=1;j<=25;j++)(bit?a:b)[j][j*k%D]=true;
        }
        for(int i=1;i<=25;i++)for(int j=1;j<=25;j++)if(i!=j){
            bool ok=false;
            for(int k=0;k<D;k++)if(b[i][k]&&(h?a:b)[j][k]){ok=true;break;}
            if(!ok)throw logic_error("pair");
        }
    }
    for(int b=1;b<=10;b++)for(int g:{11,22})if(gcd(b,g)==1){
        bool ok=false;
        for(int i=0;i<D;i++)if(11*cen(g*i,D)>=5*D){
            bool pass=true;
            for(int n=1;n<=7;n++)if(11*cen(n*b*i,D)<D)pass=false;
            if(pass){ok=true;break;}
        }
        if(!ok)throw logic_error("all classes");
    }
}
int main(){
    if(sizeof(int)!=4||sizeof(L)!=8||sizeof(__uint128_t)!=16||CHAR_BIT!=8)throw logic_error("word sizes");
    pairs();triple::run();tree::run();middle::run();eleven::go();
    cout<<"Wave 74D passed"<<endl;
}
"""


if __name__ == "__main__":
    with TemporaryDirectory(dir=Path(__file__).parent) as tmp:
        exe = Path(tmp) / "run"
        run(["g++", "-O3", "-std=c++17", "-march=native", "-pthread", "-x", "c++", "-", "-o", str(exe)],
            input=KERNEL, text=True, check=True, env=dict(environ, TMPDIR=tmp))
        run([str(exe)], check=True)
