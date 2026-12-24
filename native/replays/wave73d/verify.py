"""Wave 73D. Two half starts, quinary exchange and normalized phase boxes."""
from itertools import permutations
from os import environ
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory


def check(value, detail):
    if not value:
        raise ArithmeticError(detail)


def pairs():
    # On the line a*x=b*y, choose compatible phases clearing 1,...,7.
    def residues(h):
        good = [
            i for i in range(8400)
            if all(840 <= (i*n + 4200*h) % 8400 <= 7560 for n in range(1, 8))
        ]
        return [{(a*i) % 8400 for i in good} for a in range(35)]

    X = residues(0)
    for Y in (X, residues(1)):
        for a in range(1, 35):
            for b in range(1, 35):
                if a != b:
                    check(not X[a].isdisjoint(Y[b]), (a, b))


def five():
    # Each row removes five of the 25 coarse digits at multiplier one.
    rows = [
        (w, z, sum(1 << i for i in range(25) if (z + w*i + 2) % 25 < 5))
        for w in range(1, 13) if w % 5 for z in range(25)
    ]

    def disjoint(t, used):
        if len(t) == 5:
            yield t
            return
        for w, z, mask in rows:
            if (w, z) >= t[-1] and not mask & used:
                yield from disjoint(t + [(w, z)], used | mask)

    count = 0
    for t in disjoint([(1, 0)], rows[0][2]):
        count += 1
        for a in permutations(t[1:]):
            if [w for w, z in a] == sorted(w for w, z in a):
                yield [w for w, z in a] + [z for w, z in a]
    check(count == 46, count)


KERNEL = r"""
#include <numeric>
#include <cstdlib>
#include <algorithm>
#include <array>
#include <atomic>
#include <climits>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <stdexcept>
#include <thread>
#include <vector>
using namespace std;
using L=unsigned long long;atomic<int> job{};
namespace tree{
using W=array<int,9>;
L moveRow[63],row[63],lose[64];
vector<W> out[63];
void rec(int k, W& x,L m,int u){
    if(k==7){
        if(u<3||u==7)return;
        for(int a=0;a<=62;a++){
            L r=m&moveRow[a],t=(~0ULL>>1)&(~0ULL<<a);
            while(r&&t){int i=__builtin_ctzll(r);r&=r-1;t&=lose[i];}
            for(;t;t&=t-1){
                x[7]=a;x[8]=__builtin_ctzll(t);
                if(u+(a%5!=0)+(x[8]%5!=0)>=5)out[x[1]].push_back(x);
            }
        }
        return;
    }
    for(int v=x[k-1];v<=62;v++){
        x[k]=v;rec(k+1,x,m&row[v],u+(v%5!=0));
    }
}
int cen(int a,int d){return min(a%d,d-a%d);}
W canon(W x,int d,int h){
    W z=x;
    for(int i=0;i<9-h;i++)if(x[i]%5){
        int r=1;while(r*x[i]%d!=1)r++;
        W y;for(int j=0;j<9;j++)y[j]=cen(x[j]*r,d);sort(y.begin(),y.begin()+9-h);sort(y.begin()+9-h,y.end());
        z=min(z,y);
    }
    return z;
}
using Mask=array<L,25>;
using Wide=__uint128_t;
Mask grid[2][1563];
struct Lift{
    W x;
    int d;
    vector<W> keep;
    int m[9][5];
    Wide bad[1600];
    void search(int p,L r){
        if(p==6){
            // A set bit denotes a remaining final three-digit choice.
            Wide mask=(Wide(1)<<125)-1;
            for(int i=0;i<(5*d/2)/64+1;i++){
                if(i){
                    r=grid[0][1][i];
                    for(int j=1;j<6;j++)r&=grid[0][x[j]][i];
                }
                while(r){
                    mask&=bad[i*64+__builtin_ctzll(r)];if(!mask)return;
                    r&=r-1;
                }
            }
            for(int a=0;a<125;a++)if((mask>>a)&1){
                x[6]=m[6][a%5];x[7]=m[7][a/5%5];x[8]=m[8][a/25];
                keep.push_back(x);
            }
            return;
        }
        for(int j=0;j<5;j++){
            x[p]=m[p][j];search(p+1,r&grid[0][x[p]][0]);
        }
    }
    void go(W w,int D){
        d=D;x[0]=1;
        for(int i=1;i<9;i++)for(int j=0;j<5;j++)m[i][j]=cen(w[i]+j*d,5*d);
        for(int i=1;i<=5*d/2;i++){
            Wide mask=0;
            for(int j=0;j<5;j++){
                if(!(grid[0][m[6][j]][i/64]>>(i%64)&1))mask|=(((Wide(1)<<125)-1)/31)<<j;
                if(!(grid[1][m[7][j]][i/64]>>(i%64)&1))mask|=((((Wide(1)<<125)-1)/((1u<<25)-1))*31)<<(5*j);
                if(!(grid[1][m[8][j]][i/64]>>(i%64)&1))mask|=Wide((1u<<25)-1)<<(25*j);
            }
            bad[i]=mask;
        }
        search(1,grid[0][1][0]);
    }
};
bool core(W x,int D){
 for(int i=1;i<=D/2;i++)if(i%5){
    W y;for(int j=0;j<9;j++)y[j]=cen(x[j]*i,D);
    sort(y.begin(),y.begin()+7);sort(y.begin()+7,y.end());
    if(y[7]!=3||y[8]!=12)continue;
    int k=0;for(int v:{1,3,4,5,7,9}){
       while(k<7&&y[k]!=v)k++;
       if(k==7)break;
    }
    if(k!=7)return true;
 }
 return false;
}
constexpr int B=625;
using Mask2=array<L,10>;
Mask2 tab[2][151][5];
void make(){
 for(int h:{0,1})for(int v=1;v<151;v++)for(int z=0;z<5;z++)for(int j=0;j<B;j++)
 if(5*cen(2*j*v+2*(B/5)*z+B*h,2*B)>=B+5*v)tab[h][v][z][j/64]|=1ULL<<(j%64);
}
int changes=0;
void exchange(){
 W x{1,3,4,5,7,9,3,12,0};
 int N=8;
 int a=0;while(x[a]%5==0)a++;
 swap(x[0],x[a]);
 int codes=1;
 for(int i=1;i<N;i++)codes*=5;
 for(int code=1;code<codes;code++){
   int z=code;
   Mask2 m=tab[0][x[0]][0],n=m;
   for(int i=1;i<N;i++){
      auto& t=tab[i>=6][x[i]];
      for(int j=0;j<10;j++){
        m[j]&=t[z%5][j];n[j]&=t[2*z%5][j];
      }
      z/=5;
   }
   int best=0;
   for(auto p:{&m,&n}){
     int r=0;
     for(int j=0;j<B;j++)if((*p)[j/64]>>(j%64)&1)best=max(best,++r);else r=0;
   }
   if(best<8)throw logic_error("short run");
   for(int u=1;u*(best-2)*5<=B;u++)for(int b=0;b<5;b++){
     bool pass=false;
     for(int i=0;i<10;i++)if((m[i]&tab[0][u][b][i])||(n[i]&tab[0][u][2*b%5][i])){pass=true;break;}
     if(!pass){
       // Recover the same core at the next modulus after rescaling by 1+t*d.
       bool found=false;
       for(int t=0;t<5;t++){
          int c=code,missing=0;
          for(int k=0;k<8;k++){
             int j=k?c%5:0;if(k)c/=5;
             if((j+t*x[k])%5==0)continue;
             if(k<6&&x[k]==u&&(b+t*u)%5==0)continue;
             missing++;
          }
          if(!missing)found=true;
       }
       if(!found)throw logic_error("exchange");
       changes++;
     }
   }
 }
}
using Full=array<L,49>;
Full mark[2][151][5];
void fixed(W x){
    if(*min_element(x.begin(),x.end())<1||*max_element(x.begin(),x.end())>150)throw logic_error("height");
    int a=0;while(a<7&&x[a]%5==0)a++;
    if(a==7)throw logic_error("anchor");
    swap(x[0],x[a]);
    bool ok=set<int>(x.begin(),x.end()).size()!=9;
    for(int j=1;j<=5&&!ok;j++){
       ok=true;for(int i=0;i<9;i++)if((j*x[i]+5*(i>=7))%10==0)ok=false;
    }
    if(!ok)throw logic_error("persistent");
    for(int code=1;code<390625;code++){
       const Full *p[9],*q[9];
       p[0]=q[0]=&mark[0][x[0]][0];
       int z=code;
       for(int i=1;i<9;i++){
         p[i]=&mark[i>=7][x[i]][z%5];q[i]=&mark[i>=7][x[i]][2*z%5];z/=5;
       }
       bool good=false;
       for(int j=0;j<49;j++){
          L m=(*p[0])[j],n=m;
          for(int i=1;i<9;i++)m&=(*p[i])[j],n&=(*q[i])[j];
          if(m|n){good=true;break;}
       }
       if(!good)throw logic_error("fixed departure");
    }
}
void run(){
    make();exchange();if(changes!=24)throw logic_error("exchange count");
    for(int h:{0,1})for(int v=1;v<=150;v++)for(int z=0;z<5;z++)for(int j=0;j<3125;j++)
        if(5*cen(2*j*v+1250*z+3125*h,6250)>=3125+5*v)mark[h][v][z][j/64]|=1ULL<<(j%64);
    vector<W> todo;
    for(int v=0;v<=62;v++)for(int i=1;i<=62;i++){
        int j=i*v%125;
        if(j>=13&&j<=112)row[v]|=1ULL<<i;

        if(j>50&&j<75)lose[i]|=1ULL<<v;else moveRow[v]|=1ULL<<i;
    }
    vector<thread> pool;job=1;
    for(int i=0;i<16;i++)pool.emplace_back([](){
        while(true){
            int a=job++;if(a>62)return;
            W x{1,a};rec(2,x,row[1]&row[a],1+(a%5!=0));
        }
    });
    for(auto& t:pool)t.join();
    {constexpr int h=2;
        long long c=0;for(auto& l:out)c+=l.size();
        set<W> init;
        for(auto& l:out)for(auto x:l)init.insert(canon(x,125,h));
        cout<<"tree "<<h<<" "<<c<<" "<<init.size();
        cout<<endl;if(c!=820413||init.size()!=144232)throw logic_error("initial count");
        for(int d:{125,625}){int D=5*d;
        vector<W> work(init.begin(),init.end());
        for(auto& a:grid)for(auto& b:a)b={};for(int k:{0,1})for(int v=0;v<=D/2;v++)for(int i=1;i<=D/2;i++){
            if(5*cen(2*v*i+k*D,2*D)>=D)grid[k][v][i/64]|=1ULL<<(i%64);
        }
        Lift workers[16];job=0;pool.clear();
        for(auto& w:workers)pool.emplace_back([&,ptr=&w](){
            while(true){int i=job++;if(i>=int(work.size()))break;ptr->go(work[i],d);}
        });
        for(auto& t:pool)t.join();
        set<W> leaves;
        for(auto& w:workers)for(auto x:w.keep)leaves.insert(canon(x,D,h));
        cout<<" "<<leaves.size();
        cout<<endl;
        if(leaves.size()!=(d==125?578u:1647u))throw logic_error("lift count");
        init=leaves;
        for(auto x:leaves)if(d==625){
            W best=x,pat=x;sort(best.begin(),best.end(),greater<int>());
            for(int i=1;i<=D/2;i++)if(i%5){
                W y;for(int j=0;j<9;j++)y[j]=cen(x[j]*i,D);
                W z=y;sort(z.begin(),z.end(),greater<int>());if(z<best){best=z;pat=y;}
            }
            if(!core(x,625))todo.push_back(pat);
        }}
    }
    if(todo.size()!=97)throw logic_error("fixed count");
    cout<<"fixed "<<todo.size()<<endl;
    vector<thread> work;job=0;
    for(int i=0;i<20;i++)work.emplace_back([&](){for(;;){
        int j=job++;if(j>=int(todo.size()))return;fixed(todo[j]);
    }});
    for(auto& w:work)w.join();
}
}
namespace triple{
using List=vector<array<int,2>>;
bool good(const List& list,int x,int d,int margin=0){
    for(auto [n,h]:list)if(5*tree::cen(2*n*(x%d)+h*d,2*d)<d+10*n*margin)return false;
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
                    int d=10*r[l]*n;
                    for(int j=1+g*5;j<d;j+=10)
                        if(good(A,i*j,d)&&good(A,y*j,d)&&good(B,z*j,d)){found=true;break;}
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
        if(count(hit,hit+600,false)>165 || (!hit[0]&&!(twin&&a==1&&b==1))){
            cerr<<"bad "<<a<<" "<<b<<" "<<count(hit,hit+600,false)<<endl;exit(2);
        }
    }
}
void run(){
    List s{{1,0},{2,0},{3,0},{5,0}},m{{1,1},{2,1},{3,1},{5,1}};
    for(const auto& list:{s,m}){
        int mass=0;
        for(int x=0;x<600;x++)mass+=good(list,x,600)&&good(list,x+1,600);
        if(mass<=165)exit(2);
    }
    lines(s,s,8,8,false);lines(m,m,8,8,false);lines(s,m,8,8,true);
    small(s,s);small(s,m);small(m,s);
}
}
namespace five{
using A=array<int,5>;
using B=__uint128_t;
B lost[125][125];
void run(){
 for(int w=1;w<125;w++)for(int y=0;y<125;y++)for(int i=0;i<125;i++)
 if((y+w*i+12)%125<25)lost[w][y]|=B(1)<<i;
 A v{1},z{};vector<pair<A,A>> inputs;
 while(cin>>v[1]>>v[2]>>v[3]>>v[4]>>z[1]>>z[2]>>z[3]>>z[4])inputs.push_back({v,z});
 if(!cin.eof()||inputs.empty())throw logic_error("covers");
 vector<thread> workers;
 for(int worker=0;worker<20;worker++)workers.emplace_back([&,worker](){
 map<A,B[4][5][5]> sets;
 for(auto [v,z]:inputs)for(int d=worker;d<625;d+=20){
    A w=v;
    int j=d;for(int i=1;i<5;i++)w[i]+=25*(j%5),j/=5;
    auto& a=sets[w];
    for(int f=0;f<3125;f++){
       A y;B m=0;int r=f;
       for(int i=0;i<5;i++){
        y[i]=(125+5*z[i]+r%5-2)%125;r/=5;
        m|=lost[w[i]][y[i]];
       }
       B mask=((B(1)<<125)-1)/31;
       int s=0;for(int i=1;i<5;i++)s+=((mask<<i)&~m)!=0;
       if(s==4)continue;
       for(int i=0;i<5;i++)for(int k=i+1;k<5;k++)if(v[i]==v[k]){
          for(int t=0;t<5;t++){
            int b=(1000+y[k]-y[i]+t*(w[k]-w[i]))%125;
            a[s][i][k]|=(B(1)<<b)|(B(1)<<((124+b)%125));
          }
       }
    }
 }
 constexpr int cap[]={13,23,45,55};
 for(auto& [w,a]:sets)for(int s=0;s<4;s++){
    int best=126;
    for(int i=0;i<5;i++)for(int j=i+1;j<5;j++)if(w[i]%25==w[j]%25){
      if(s)a[s][i][j]|=a[s-1][i][j];
      best=min(best,__builtin_popcountll(a[s][i][j])+__builtin_popcountll(a[s][i][j]>>64));
    }
    if(best>cap[s])throw logic_error("projection");
 }
 });
 for(auto& t:workers)t.join();
 cout<<"Five-light projections passed"<<endl;
}
}
namespace middle{
using U=unsigned;
constexpr int N=7, S=300, K=7;
// H counts moving lights. Mode 0 uses T, modes 3 and 4 repeat one row for P and S.
int H=1,mode=0;
using Bits=array<U,N>;
using Box=array<int,K>;
// Closed X interval [z,z+span]/(25d), including the start.
Bits cell(int w,int z,int h,int d,int span=1){
    Bits r{};
    for(int n=1;n<=N;n++)
    for(int i=0;i<25;i++){
        int a=(2*n*z+d*(2*i*w+25*(20+h*(1-n))))%(50*d);
        if(5*d<=a && a+2*n*span<=45*d)r[n-1]|=1u<<i;
    }
    return r;
}
int slope[S],label[S];
Bits b[2][S],fine[2][13][1600];
vector<array<int,2>> P[1<<20];
atomic<int> job{};
using Counts=array<long long,12>;
Counts total[S];

using L=unsigned long long;
set<Box> pat[S],wanted;
bool pass(const Bits& a,const Bits& b,const Bits& c,const Bits& d,const Bits& e,const Bits& f,const Bits& g){
    for(int n=1;n<N;n++){
        if(mode==3 && n>2 && n!=4)continue;
        if(mode==4 && n!=4)continue;
        if(a[n]&b[n]&c[n]&d[n]&e[n]&f[n]&g[n])return true;
    }
    return false;
}

void split(int id,Box w,Box x,int h,int D){
    auto& C=total[id];
    if(D==4){
        if(mode==4){
            for(int i=0;i<7;i++)if(w[i]%5==0){
                int z=(x[i]+20)%20;if(z<2||z>=18)return;
            }
        }
        pat[id].insert(w);return;
    }
    // Initial labels are centers. Later labels are left endpoints.
    for(int p=0;p<(D==1?64:128);p++){
        Box y;
        for(int i=0;i<7;i++) y[i]=2*x[i]-(D==1)+((p>>(6-i))&1);
        if(D==1)y[0]=0;
        int t=100*D;
        if(pass(fine[0][1][t+y[0]],fine[0][w[1]][t+y[1]],fine[0][w[2]][t+y[2]],fine[0][w[3]][t+y[3]],fine[0][w[4]][t+y[4]],fine[h==2][w[5]][t+y[5]],fine[h>0][w[6]][t+y[6]]))continue;
        C[D]++;
        split(id,w,y,h,D*2);
    }
}

using B125=array<U,28>;

B125 shifted(int w,int z,int h,int anchor){
    B125 b{};
    for(int n=1;n<=7;n++)for(int k=1;k<=4;k++)for(int i=0;i<25;i++){
        int a=(n*(10*z-5*(1-anchor))+125*(20+h*(1-n))+2*(k+5*i)*w)%250;
        if(25<=a&&a+n*(10-5*anchor)<=225)b[4*(n-1)+k-1]|=1u<<i;
    }
    return b;
}
using Mask=__uint128_t;
Mask mm[2][113][100][8];
constexpr Mask first=((Mask(1)<<125)-1)/31;
void init(){
    for(int h:{0,1})for(int v=1;v<=112;v++)for(int x=0;x<100;x++)for(int n=1;n<=7;n++)for(int i=0;i<125;i++){
       int a=(5000+250*h*(1-n)+5*n*x+4*v*i)%500;
       if(50<=a&&a+5*n<=450)mm[h][v][x][n]|=Mask(1)<<i;
    }
}
void refine7(int id,Box w,Box x,int d){
    Mask rows[7][2][8]{};
    for(int k=0;k<7;k++)for(int a:{0,1})for(int n=1;n<=7;n++){
        int y=(2*x[k]+(d==1?2:1)*a+100)%100;
        rows[k][a][n]=mm[k>=7-H][w[k]][y][n];
        if(d==1)rows[k][a][n]&=mm[k>=7-H][w[k]][(y+1)%100][n];
    }
    for(int s=0;s<(d==1?64:128);s++){
      for(int n=1;n<=7;n++){
        Mask m=rows[0][s>>6][n];for(int i=1;i<7;i++)m&=rows[i][(s>>(6-i))&1][n];
        if(!m)continue;
        if(m&first)goto good;
        int a=uint64_t(m)?__builtin_ctzll(m):64+__builtin_ctzll(m>>64);
        if(m&~(first<<(a%5)))goto good;
      }
      total[id][d]++;
      if(d==2)pat[id].insert(w);
      else {
        Box y;
        for(int i=0;i<7;i++)y[i]=x[i]+((s>>(6-i))&1);
        refine7(id,w,y,2);
      }
      good:;
    }
}
void lift25(int id,Box w,Box x){
    B125 r[7][5];
    for(int j=0;j<7;j++)for(int z=0;z<5;z++)r[j][z]=shifted(w[j]+25*z,x[j],j>=7-H,j==0);
    for(int a=0;a<15625;a++){
        auto &b=r[1][a%5],&c=r[2][a/5%5],&d=r[3][a/25%5],&e=r[4][a/125%5],&f=r[5][a/625%5],&g=r[6][a/3125];
        bool pass=false;
        for(int n=0;n<28;n+=4){
            U m=0;
            for(int j=n;j<n+4;j++)if(r[0][0][j]&b[j]&c[j]&d[j]&e[j]&f[j]&g[j])m|=1u<<j;
            if(m&(m-1)){pass=true;break;}

        }
        if(!pass){total[id][9]++;Box v=w,y{};int t=a;for(int k=1;k<7;k++)v[k]+=25*(t%5),t/=5,y[k]=2*x[k]-1;refine7(id,v,y,1);}
    }
    total[id][8]++;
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
    for(int c=a;c<((mode==3||mode==4)?a+1:S);c++)for(int d=c;d<S;d++)for(int e=d;e<S;e++){
        if(!mode&&!least[slope[a]][slope[c]][slope[d]][slope[e]])continue;
        if((a>=250)+(c>=250)+(d>=250)+(e>=250)>2)continue;
        U Z=(b[0][a][0]&b[0][c][0]&b[0][d][0]&b[0][e][0])>>3&1048575;
        for(auto [f,g]:P[Z]){
            if(H<2&&f<e)break;
            if(H!=1&&g<f)continue;
            int shallow=(d>=250)+(e>=250)+(f>=250)+(g>=250);
            if(shallow>(mode?1:2))continue;
            if(pass(fine[0][1][100],b[0][a],b[0][c],b[0][d],b[0][e],b[H==2][f],b[H>0][g]))continue;
            C[0]++;
            Box x{0,label[a],label[c],label[d],label[e],label[f],label[g]};
            Box w{1,slope[a],slope[c],slope[d],slope[e],slope[f],slope[g]};
            int count5=(w[4]%5==0)+(w[5]%5==0)+(w[6]%5==0);
            if((mode==3||mode==4)&&count5>1)continue;
            if(!mode)lift25(a,w,x);
            else if(mode==3||wanted.count(w))split(a,w,x,H,1);
        }
    }
}

void run(){init();prefixes();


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
    for(H=0;H<=2;H++)for(int choice:{0,3,4}){
        mode=choice;if(!mode&&!H)continue;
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
        for(auto& v:pat)all.insert(v.begin(),v.end());
        cout<<"mover "<<H<<" mode "<<mode<<" counts "<<c[0]<<" "<<c[1]<<" "<<c[2]<<" "<<c[8]<<" "<<c[9]<<" lists "<<all.size()<<endl;
        if(mode==3)wanted=all;
        else if(!all.empty())throw logic_error("light cases");
    }
}
}
namespace eight{
using U=unsigned;
using L=long long;
using B=array<U,10>;
B b[2][300];
int w[300],z[300];
using Word=uint64_t;
vector<Word> P[1<<20];
Word two(U m,U n){
    return ((m>>3)&1048575)|(Word((n>>3)&1048575)<<20);
}
// Phase cell [z,z+span]/d. One mask per multiplier, digit i adds iw/25.
B cell(int w,int z,int h,int span=2,int d=50){
    B r{};
    for(int n=1;n<=9;n++)
    for(int i=0;i<25;i++){
        int a=(n*z+20*d+i*w*(d/25)+(d/2)*(1-n)*h)%d;
        if(d<=10*a && 10*(a+span*n)<=9*d)r[n]|=1u<<i;
    }
    return r;
}
using A=array<int,8>;
using T=array<int,5>;
using Q=array<int,2>;
int cen(int a){return min(a%25,25-a%25);}
// The mover mask is assigned after normalization. Any unit can be the anchor.
set<A> orbit(A v){
    set<A> out;
    for(int i:v)if(i%5){
        int r=1;while(r*i%25!=1)r++;
        A a;
        for(int j=0;j<8;j++)a[j]=cen(v[j]*r);
        sort(a.begin(),a.end());out.insert(a);
    }
    return out;
}
set<A> universe;
void gen(A a={},int k=1){
    a[0]=1;
    if(k==8){
        if(count_if(a.begin(),a.end(),[](int i){return i%5!=0;})>=5 && *orbit(a).begin()==a)universe.insert(a);
        return;
    }
    for(int i=a[k-1];i<=12;i++){a[k]=i;gen(a,k+1);}
}
map<T,vector<Q>> groups;
void greedy(){
    gen();
    if(universe.size()!=7035)throw logic_error("orbit count");
    // Choose one representative split per orbit. The ratio only orders the work.
    const auto original=universe;
    map<T,map<A,Q>> options;
    for(auto a:universe)for(auto r:orbit(a))for(int i=1;i<8;i++)for(int j=i+1;j<8;j++){
        T t;int s=0;
        for(int h=1;h<8;h++)if(h!=i&&h!=j)t[s++]=r[h];
        options[t][a]={r[i],r[j]};
    }
    map<T,L> cost;
    for(auto &p:options){
        L c=1;int l=0,d=0;
        for(int a:p.first){
            if(a!=l)l=a,d=0;
            c=c*(25+d)/(d+1);d++;
        }
        cost[p.first]=c;
    }
    L total=0;
    while(!universe.empty()){
        T best{}; L n=0,c=1;
        for(auto& [t,m]:options){
            L u=m.size();
            if(u*c>n*cost[t])n=u,c=cost[t],best=t;
        }
        for(auto [a,q]:options.at(best))groups[best].push_back(q),universe.erase(a);
        for(auto& [t,m]:options)for(auto [a,q]:options.at(best))if(t!=best)m.erase(a);
        options.erase(best);
        total+=c;
    }
    set<A> covered;
    for(auto& [t,list]:groups)for(auto q:list){
        A v{1,t[0],t[1],t[2],t[3],t[4],q[0],q[1]};
        covered.insert(*orbit(v).begin());
    }
    if(covered!=original || groups.size()!=249 || total!=613866285)
        throw logic_error("incomplete slope table");
    cout<<covered.size()<<" orbits, "<<groups.size()<<" groups, "<<total<<" prefixes"<<endl;
}
B anchor[2],fine[2][300][2];
using W=__uint128_t;
using Counts=array<W,10>;
// At 125, row 300 always denotes the anchor [0,1/250] with slope 1.
// At multiplier one consider the 100 digits outside the 25-grid.
// pref marks good digits and suf marks losing triples of lift choices per digit.
W pref[301][5],suf[301][3][100];
void coarseLifts(){
    for(int l=0;l<=300;l++)for(int j=0;j<5;j++){
        int r=0;
        for(int i=1;i<125;i++)if(i%5){
            int a=(250+(l==300?0:10*z[l]-5)+2*i*((l==300?1:w[l])+25*j))%250;
            if(25<=a&&a+(l==300?1:10)<=225)pref[l][j]|=W(1)<<r;
            else for(int k=0;k<125;k++){
                if(k%5==j)suf[l][0][r]|=W(1)<<k;
                if(k/5%5==j)suf[l][1][r]|=W(1)<<k;
                if(k/25==j)suf[l][2][r]|=W(1)<<k;
            }
            r++;
        }
    }
}
W masks[2][301][5][2][10];
void halfCells(){
    for(int h:{0,1})for(int l=0;l<=300;l++)for(int j=0;j<5;j++)for(int f:{0,1})for(int n=1;n<=9;n++)
    for(int i=0;i<125;i++){
        int a=(2500+(l==300?0:n*(10*z[l]-5+5*f))+2*i*((l==300?1:w[l])+25*j)+125*h*(1-n))%250;
        if(25<=a&&a+(l==300?1:5)*n<=225)masks[h][l][j][f][n]|=W(1)<<i;
    }
}
vector<A> lift(A l, Counts&cnt){
    vector<A> out;
    cnt[5]++;
    W lose[100];
    for(int i=0;i<100;i++)lose[i]=suf[l[5]][0][i]|suf[l[6]][1][i]|suf[l[7]][2][i];
    bool ret=false;
    // The first four choices are the base-five digits of id, low first.
    // Intersect the remaining codes over every digit passing those four and the anchor.
    int id=0;
    for(W d:pref[l[4]])for(W c:pref[l[3]])for(W b:pref[l[2]])for(W a:pref[l[1]]){
        int r=id++;
        W m=pref[300][0]&a&b&c&d, x=(W(1)<<125)-1;
        for(unsigned long long k=m;k&&x;k&=k-1)x&=lose[__builtin_ctzll(k)];
        for(unsigned long long k=m>>64;k&&x;k&=k-1)x&=lose[64+__builtin_ctzll(k)];
        if(x){
            ret=true;
            for(;x;x&=x-1){
                int j=(uint64_t)x?__builtin_ctzll(x):64+__builtin_ctzll(x>>64);
                out.push_back({0,r%5,r/5%5,r/25%5,r/125,j%5,j/5%5,j/25});cnt[7]++;
            }
        }
    }
    cnt[6]+=ret;
    return out;
}
W sub[2][113][100][30],root[2][30];
void hundredths(){
    for(int h:{0,1})for(int v=1;v<=112;v++)for(int x=0;x<100;x++)for(int n=1;n<30;n++)if(n%10)for(int i=0;i<125;i++){
        if(v==1&&!x){int t=(10000+250*h*(1-n)+4*i)%500;if(50<=t&&t+n*2<=450)root[h][n]|=W(1)<<i;}
        int a=(10000+250*h*(1-n)+5*n*x+4*v*i)%500;
        if(50<=a&&a+n*5<=450)sub[h][v][x][n]|=W(1)<<i;
    }
}
using Table=map<A,vector<A>>;
thread_local Table* output;
void record(A v,A y,int h){
    array<Q,7> tmp;
    for(int j=1;j<8;j++)tmp[j-1]={v[j]+125*(h>>j&1),y[j]};
    sort(tmp.begin(),tmp.end());
    v[0]+=125*(h&1);
    for(int j=1;j<8;j++)v[j]=tmp[j-1][0],y[j]=tmp[j-1][1];
    (*output)[v].push_back(y);
}
void split(A v,A x,int h,Counts&cnt){
    cnt[8]++;
    W* m[8][2];
    for(int i=1;i<8;i++)for(int a:{0,1})m[i][a]=sub[(h>>i)&1][v[i]][(100+x[i]*2+a)%100];
    for(int a=0;a<128;a++){
        for(int n=1;n<30;n++)if(n%10){
            W r=root[h&1][n];
            for(int i=1;i<8;i++)r&=m[i][a>>(7-i)&1][n];
            if(r)goto ok;
        }
        cnt[9]++;
        {
            A y{};
            for(int i=1;i<8;i++)y[i]=2*x[i]+(a>>(7-i)&1);
            record(v,y,h);
        }
        ok:;
    }
}
constexpr int movers[]={3,5,6,9,10,12,17,18,20,24,33,34,36,40,48,65,66,68,72,80,96,129,130,132,136,144,160,192};
using Vec=U __attribute__((vector_size(32)));
Vec packed[3][2][300][6];
void pack(){
  for(int k=0;k<3;k++)for(int h:{0,1})for(int l=0;l<300;l++)for(int n:{2,3,5})
  for(int i=0;i<8;i++)packed[k][h][l][n][i]=fine[h][l][(i>>k)&1][n];
}
void test(A l,Counts& cnt){
    bool done=false;
    vector<A> choices;
    // h is a two-bit mover mask. Seven independent half choices.
    for(int h:movers){
        for(int n:{2,4,6,8}){
            U m=anchor[h&1][n];
            for(int j=1;j<8;j++)m&=b[(h>>j)&1][l[j]][n];
            if(m)goto fail;
        }
        cnt[3]++;
        Vec tail[6];
        for(int n:{2,3,5})tail[n]=packed[0][(h>>1)&1][l[1]][n]&packed[1][(h>>2)&1][l[2]][n]&packed[2][(h>>3)&1][l[3]][n]&anchor[h&1][n];
        for(int g=0;g<128;g+=8){
            Vec live{};
            for(int n:{2,3,5}){
                U m=~0u;
                for(int j=4;j<8;j++)m&=fine[(h>>j)&1][l[j]][(g>>(j-1))&1][n];
                live|=tail[n]&m;
            }
            for(int i=g;i<g+8;i++){
            if(live[i-g])continue;
            for(int n:{4,7,6,9,8}){
                U m=anchor[h&1][n];
                for(int j=1;j<8;j++)m&=fine[(h>>j)&1][l[j]][(i>>(j-1))&1][n];
                if(m)goto bad;
            }
            cnt[4]++;
            if(!done){
                choices=lift(l,cnt);if(choices.empty())return;
                done=true;
            }
            for(auto& a:choices){
                for(int n:{1,2,3,5,4,7,6,9,8}){
                    W m=masks[h&1][300][0][0][n];
                    for(int j=1;j<8;j++)m&=masks[(h>>j)&1][l[j]][a[j]][(i>>(j-1))&1][n];
                    if(m)goto next;
                }
                {
                    A x{},v{1};
                    for(int j=1;j<8;j++){
                        x[j]=2*z[l[j]]-1+((i>>(j-1))&1);v[j]=w[l[j]]+25*a[j];
                    }
                    split(v,x,h,cnt);
                }
                next:;
            }
            bad:;
            }
        }
        fail:;
    }
}
// In each equal-slope block enumerate labels in nondecreasing order.
void solve(T t,const vector<Q>& q,int a,Counts& cnt){
    bool ok[13][13]={};
    for(auto [i,j]:q)ok[i][j]=true;
    for(int c=25*(t[1]-1)+(t[1]==t[0]?a%25:0);c<25*t[1];c++)
    for(int d=25*(t[2]-1)+(t[2]==t[1]?c%25:0);d<25*t[2];d++)
    for(int e=25*(t[3]-1)+(t[3]==t[2]?d%25:0);e<25*t[3];e++)
    for(int f=25*(t[4]-1)+(t[4]==t[3]?e%25:0);f<25*t[4];f++){
        B x;for(int n:{1,3,5,7,9})x[n]=anchor[0][n]&b[0][a][n]&b[0][c][n]&b[0][d][n]&b[0][e][n]&b[0][f][n];
        cnt[0]++;
        Word mask=two(x[3],x[5]);
        for(Word u:P[x[1]>>3&1048575]){
            if(mask&u)continue;
            int g=(u>>40)&511,h=u>>49;
            if(!ok[w[g]][w[h]])continue;
            cnt[1]++;
            if((x[7]&b[0][g][7]&b[0][h][7])||(x[9]&b[0][g][9]&b[0][h][9]))continue;
            cnt[2]++;
            test({0,a,c,d,e,f,g,h},cnt);
        }
    }
}
const A special{1,27,55,56,83,111,207,208};
const A core625{1,277,555,556,208,486,207,208};
void extend(A key,const vector<A>& rows){
    int h=0;A v=key;
    for(int i=0;i<8;i++)h|=(v[i]/125)<<i,v[i]%=125;
    // If H has exact valuation three, use a unit numerator over 625.

  for(int t=0;t<78125;t++){
     int z=t; A r=v;
     for(int j=1;j<8;j++)r[j]+=125*(z%5),z/=5;
     for(int i=1;i<=312;i++)if(i%5){
       int k=0;
       for(;k<8;k++){
          int a=(2*i*r[k]+625*(h>>k&1))%1250;
          if(a<125||a>1125)break;
       }
       if(k==8)goto pass;
     }
     if(key!=special||r!=core625)throw logic_error("order five");
     pass:;
  }

    // Otherwise H ignores all 625 digits. In the special case also test
    // first departure of the signed small slopes while 5d divides H.
    atomic<int> job{};
    vector<thread> pool;
    for(int a=0;a<20;a++)pool.emplace_back([&](){
      while(true){
        int j=job++;
        if(j>=int(rows.size()))return;
        auto x=rows[j];
        using M=array<uint64_t,49>;
        for(int stage=0;stage<=int(key==special);stage++){
           A w=stage?A{9,-7,-5,4,-3,-1,-12,-3}:v;
           M m[8][5][10]{};
           for(int k=0;k<8;k++)for(int z=0;z<(k?5:1);z++)for(int i=0;i<(stage?3125:625);i++)for(int p=1;p<10;p++){
              int shift=stage?4*(i%625)*w[k]+500*(i/625)*z:4*i*(w[k]+125*z);
              int a=(250000+1250*(1-p)*(h>>k&1)+25*p*x[k]+shift)%2500;
              int margin=stage?2*abs(w[k]):0;
              if(250+margin<=a&&a+p*(k?25:2)+margin<=2250)m[k][z][p][i/64]|=1ULL<<(i%64);
           }
           for(int t=stage;t<78125;t++){
              int z=t; A r{};
              for(int k=1;k<8;k++)r[k]=z%5,z/=5;
              for(int p=1;p<10;p++)for(int i=0;i<(stage?49:10);i++){
                 uint64_t a=m[0][0][p][i];for(int k=1;k<8;k++)a&=m[k][r[k]][p][i];
                 if(a)goto ok;
              }
              for(int k=0;k<8;k++)r[k]=v[k]+125*r[k];
              if(stage||key!=special||r!=core625)throw logic_error("unresolved extension");
              ok:;
           }
        }
      }
    });
    for(auto& t:pool)t.join();
}
void check(Table& table){
 if(table.size()!=59)throw logic_error("key count");
 int keys=0;
 for(auto& [v,rows]:table){
   bool dup=adjacent_find(v.begin()+1,v.end())!=v.end();
   int c=0;
   for(auto x:rows){
    for(int n:{3,7,9,11,13}){
        bool ok=false;
        for(int j=(n+2)/4;j<=(4*n+5)/10&&!ok;j++)for(int s:{-1,1}){
           for(auto y:rows){
             bool match=true;
             for(int i=1;i<8;i++){
                bool hit=false;
                for(int k=1;k<8;k++)if(v[i]==v[k]){
                    int a=(30500+n*(2*x[i]+1)*5-8*j*v[i]-s*(2*y[k]+1)*5)%1000;
                    if(abs(a-500)<=5*(n+1))hit=true;
                }
                if(!hit){match=false;break;}
             }
             if(match){ok=true;break;}
           }
        }
        if(!ok)goto reject;
    }
    {
        if(dup)throw logic_error("ties");
        c++;
    }
    reject:;
   }
   if(c){
      if(v!=special && v!=A{1,27,28,55,83,112,126,209} && v!=A{126,30,31,61,62,77,79,187})
         throw logic_error("unexpected key");
      keys++;extend(v,rows);
   }
 }
 if(keys!=3)throw logic_error("extensions");
}
void run(){
    int k=0;
    for(int h=0;h<256;h++)if(__builtin_popcount(h)==2){
        if(k>=28||movers[k++]!=h)throw logic_error("mover masks");
    }
    int s=0;
    for(int v=1;v<=12;v++)for(int j=0;j<25;j++){
        for(int h:{0,1})b[h][s]=cell(v,2*j-1,h);
        w[s]=v;z[s++]=j;
    }
    // Suffix pairs indexed by all subsets spoiled at 1 inside digits 3..22.
    // The low 40 bits encode common passes there at 3 and 5. Higher bits hold row IDs.
    for(int i=299;i>=0;i--)for(int j=i;j<300;j++){
        U M=(~(b[0][i][1]&b[0][j][1])>>3)&1048575;
        Word pairMask=two(b[0][i][3]&b[0][j][3],b[0][i][5]&b[0][j][5]);
        for(U m=M;;m=(m-1)&M){
            P[m].push_back(pairMask|(Word(i)<<40)|(Word(j)<<49));
            if(!m)break;
        }
    }
    for(int h:{0,1})anchor[h]=cell(1,0,h,1,250);
    for(int h:{0,1})for(int i=0;i<300;i++)for(int j:{0,1})fine[h][i][j]=cell(w[i],2*z[i]-1+j,h,1);

    pack();greedy();coarseLifts();halfCells();hundredths();
    vector<pair<T,int>> jobs;
    for(auto& [t,q]:groups)for(int i=0;i<25;i++)jobs.push_back({t,25*(t[0]-1)+i});

    atomic<int> next{};
    vector<thread> workers;
    Table tables[24];Counts result[24]{},all{};
    for(auto& r:result)workers.emplace_back([&,out=&r](){
        output=&tables[out-result];while(true){
            int j=next++;
            if(j>=int(jobs.size()))break;
            auto [t,a]=jobs[j];
            solve(t,groups.at(t),a,*out);
        }
    });
    for(auto& thr:workers)thr.join();
    for(auto& r:result)for(size_t i=0;i<all.size();i++)all[i]+=r[i];
    Table table;
    for(auto& t:tables)for(auto& [v,r]:t)table[v].insert(table[v].end(),r.begin(),r.end());
    check(table);
    const Counts expected{
        613866285,408326187,293537045,129680642,27404719,3659244,1502428,66417292,
        2329817,17352
    };

    if(all!=expected)throw logic_error("eight counts");
    cout<<"Counts";
    for(W c:all)cout<<" "<<Word(c);
    cout<<endl<<"Wave 73D passed"<<endl;
}
}
int main(){
    if(CHAR_BIT!=8 || sizeof(int)!=4 || sizeof(L)!=8 || sizeof(__uint128_t)!=16)
        throw logic_error("unsupported word sizes");
    triple::run();tree::run();five::run();middle::run();eight::run();
}
"""
if __name__ == "__main__":
    pairs()
    with TemporaryDirectory(dir=Path(__file__).parent) as tmp:
        exe = Path(tmp) / "run"
        run(
            ["g++", "-O3", "-std=c++17", "-march=native", "-pthread",
             "-x", "c++", "-", "-o", str(exe)],
            input=KERNEL, text=True, check=True, env=dict(environ, TMPDIR=tmp),
        )
        run([str(exe)], input="\n".join(" ".join(map(str,a)) for a in five()), text=True, check=True)
