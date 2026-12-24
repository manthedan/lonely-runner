"""Wave 71D. Exact quinary masks, three prime-power trees and projection tests."""
from os import environ
from subprocess import run
from pathlib import Path
from tempfile import TemporaryDirectory
from math import gcd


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
                if a != b and gcd(a, b) == 1:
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
        for j in range(5):  # zero means all stationary
            n = 5 if not j and all(w == 1 for w, z in t) else 2
            check(any(all(
                5+n <= (2*n*z + 2*w*i + 25*(j != 0 and j == k)*(1-n)) % 50 <= 45-n
                for k, (w, z) in enumerate(t)
            ) for i in range(25)), (t, j))
    check(count == 46, count)
    print("Five-light covers", count, flush=True)


KERNEL = r"""
#include <algorithm>
#include <array>
#include <atomic>
#include <cstdlib>
#include <iostream>
#include <thread>
#include <vector>
#include <set>
#include <numeric>
using namespace std;
using U=unsigned;
constexpr int N=7, S=300, K=7;
// H is the number of moving lights. Mode lists are T,P,R,P,S,T.
// Modes 3,4 repeat one row, mode 5 handles the omitted light at even n.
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
static_assert(sizeof(U)==4 && sizeof(int)==4 && sizeof(L)==8);
static_assert(2LL*25*540000+540000 < (1LL<<30));
static_assert(2160LL*540000 < (1LL<<31));
set<Box> pat[S],wanted;
bool pass(const Bits& a,const Bits& b,const Bits& c,const Bits& d,const Bits& e,const Bits& f,const Bits& g){
    for(int n=1;n<N;n++){
        if(mode==5){
            U m=a[n]&b[n]&c[n]&d[n]&e[n]&f[n]&g[n];
            if(m && (!(n%2)||(m&~(0x108421u<<(__builtin_ctz(m)%5)))))return true;
            continue;
        }
        if(mode!=0 && n!=4 && !(n==1 && mode!=4) && !(n==2&&(mode==1||mode==3)))continue;
        if(a[n]&b[n]&c[n]&d[n]&e[n]&f[n]&g[n])return true;
    }
    return false;
}
void refine(int id,Box w,Box x,int d);
void split(int id,Box w,Box x,int h,int D){
    auto& C=total[id];
    if(D==4){
        if(mode==1&&H&&w==Box{1,1,1,1,1,9,3}){refine(id,w,x,4);return;}
        if(mode&&mode!=3&&mode!=5){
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
        if(pass(fine[0][1][t+y[0]],fine[0][w[1]][t+y[1]],fine[0][w[2]][t+y[2]],fine[0][w[3]][t+y[3]],fine[0][w[4]][t+y[4]],fine[0][w[5]][t+y[5]],fine[h][w[6]][t+y[6]]))continue;
        C[D]++;
        split(id,w,y,h,D*2);
    }
}

using B125=array<U,28>;

using Wide=__uint128_t;
Wide slice(int w,int z,int h,int d,int n){
    Wide m=0;
    for(int i=0;i<125;i++){
        int a=(10*n*z+d*(125*(20+h*(1-n))+2*i*w))%(250*d);
        if(25*d<=a&&a+10*n<=225*d)m|=Wide(1)<<i;
    }
    return m;
}
// At t=125, common digits must clear all seven lights at the same n.
// G is already good in class zero and can lose at most one other class.
void refine(int id,Box w,Box x,int d){
    static constexpr Wide M=((Wide(1)<<125)-1)/31;

    Wide grid[7][5][6]{};
    for(int i=0;i<7;i++)for(int j=0;j<5;j++)for(int n:{1,2,3,5})grid[i][j][n]=slice(w[i]+25*j,x[i],i==6,d,n);
    for(int a=0;a<15625;a++){
        int b=a;Box r=w;
        for(int j=1;j<7;j++){r[j]+=25*(b%5);b/=5;}
        bool good=false;
        for(int n:{1,2,3,5}){
            Wide z=~Wide(0);
            for(int i=0;i<7;i++)z&=grid[i][r[i]/25][n];
            if(!z)continue;
            if((z&M)||((!!(z&(2*M))+!!(z&(4*M))+!!(z&(8*M))+!!(z&(16*M)))>1)){good=true;break;}
        }
        if(!good)exit(5);
    }
    total[id][9]++;
}
B125 shifted(int w,int z,int h,int anchor){
    B125 b{};
    for(int n=1;n<=7;n++)for(int k=1;k<=4;k++)for(int i=0;i<25;i++){
        int a=(n*(10*z-5*(1-anchor))+125*(20+h*(1-n))+2*(k+5*i)*w)%250;
        if(25<=a&&a+n*(10-5*anchor)<=225)b[4*(n-1)+k-1]|=1u<<i;
    }
    return b;
}
void lift25(int id,Box w,Box x){
    B125 r[7][5];
    for(int j=0;j<7;j++)for(int z=0;z<5;z++)r[j][z]=shifted(w[j]+25*z,x[j],H&&j==6,j==0);
    for(int a=0;a<15625;a++){
        auto &b=r[1][a%5],&c=r[2][a/5%5],&d=r[3][a/25%5],&e=r[4][a/125%5],&f=r[5][a/625%5],&g=r[6][a/3125];
        bool pass=false;
        for(int n=0;n<28;n+=4){
            U m=0;
            for(int j=n;j<n+4;j++)if(r[0][0][j]&b[j]&c[j]&d[j]&e[j]&f[j]&g[j])m|=1u<<j;
            if(m&(m-1)){pass=true;break;}

        }
        if(!pass)exit(6);
    }
    total[id][8]++;
}
void solve(int a){
    auto& C=total[a];
    for(int c=a;c<((mode==3||mode==4)?a+1:S);c++)for(int d=c;d<S;d++)for(int e=d;e<S;e++){
        if((a>=250)+(c>=250)+(d>=250)+(e>=250)>2)continue;
        U Z=(b[0][a][0]&b[0][c][0]&b[0][d][0]&b[0][e][0])>>3&1048575;
        for(auto [f,g]:P[Z]){
            if(f<e)break;
            if(!H&&g<f)continue;
            int shallow=(d>=250)+(e>=250)+(f>=250)+(g>=250);
            if(shallow>2||(mode==2&&shallow!=2)||(mode==1&&shallow>1))continue;
            if(pass(fine[0][1][100],b[0][a],b[0][c],b[0][d],b[0][e],b[0][f],b[H][g]))continue;
            C[0]++;
            Box x{0,label[a],label[c],label[d],label[e],label[f],label[g]};
            Box w{1,slope[a],slope[c],slope[d],slope[e],slope[f],slope[g]};
            int count5=(w[4]%5==0)+(w[5]%5==0)+(w[6]%5==0);
            if((mode==3||mode==4)&&count5>1)continue;
            if(!mode&&!H&&(w==Box{1,2,6,7,8,11,5}||w==Box{1,1,3,4,7,7,5}
                    ||w==Box{1,2,6,7,8,11,10}||w==Box{1,1,3,4,7,7,10})){
                lift25(a,w,x);continue;
            }
            if(!mode||mode==5||mode==3||(wanted.count(w)&&(mode==4||((mode==2)==(count5==2)))))
                split(a,w,x,H,1);
        }
    }
}
namespace tree{
using W=array<int,9>;
L row[63],lose[64],zero[64];
vector<W> out[63][2];
void rec(int k, W& x,L m,int u){
    if(k==8){
        L f=u<8?~0ULL>>1:0,g=0;
        for(int i=1;i<13;i++)g|=1ULL<<(5*i);
        while(m&&(f||g)){int i=__builtin_ctzll(m);m&=m-1;f&=lose[i];g&=zero[i];}
        for(int h:{0,1})for(L t=h?f:g;t;t&=t-1){
            x[8]=__builtin_ctzll(t);
            if(u+(x[8]%5!=0)>=5)out[x[1]][h].push_back(x);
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
        W y;for(int j=0;j<9;j++)y[j]=cen(x[j]*r,d);sort(y.begin(),y.begin()+9-h);
        z=min(z,y);
    }
    return z;
}
using Mask=array<L,25>;
using Wide=__uint128_t;
Mask grid[2][1563];
struct Lift{
    W x;
    int h,d;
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
    void go(W w,int H,int D){
        h=H;d=D;x[0]=1;
        for(int i=1;i<9;i++)for(int j=0;j<5;j++)m[i][j]=cen(w[i]+j*d,5*d);
        for(int i=1;i<=5*d/2;i++){
            Wide mask=0;
            for(int j=0;j<5;j++){
                if(!(grid[0][m[6][j]][i/64]>>(i%64)&1))mask|=(((Wide(1)<<125)-1)/31)<<j;
                if(!(grid[0][m[7][j]][i/64]>>(i%64)&1))mask|=((((Wide(1)<<125)-1)/((1u<<25)-1))*31)<<(5*j);
                if(!(grid[h][m[8][j]][i/64]>>(i%64)&1))mask|=Wide((1u<<25)-1)<<(25*j);
            }
            bad[i]=mask;
        }
        search(1,grid[0][1][0]);
    }
};
using Robust=array<L,49>;
struct Transfer {
    Robust row[9][5]{};
    int count=0;
    void search(int p,int code,Robust mask){
        if(p==9){
            if(code && all_of(mask.begin(),mask.end(),[](L m){return !m;}))count++;
            return;
        }
        for(int z=0;z<(p?5:1);z++){
            Robust r;
            for(int i=0;i<49;i++)r[i]=mask[i]&row[p][z][i];
            search(p+1,code+z,r);
        }
    }
    void test(W x,int h){
        int k=0;while(k<9&&x[k]%5==0)k++;
        if(k>=9-h||*max_element(x.begin(),x.end())>40||*min_element(x.begin(),x.end())==0)exit(3);
        swap(x[0],x[k]);
        for(int i=0;i<9;i++)for(int z=0;z<5;z++)for(int j=0;j<3125;j++){
            if(5*cen(2*j*x[i]+1250*z+3125*(h&&i==8),6250)>=3125+5*x[i])
                row[i][z][j/64]|=1ULL<<(j%64);
        }
        Robust mask;mask.fill(~0ULL);
        search(0,0,mask);
        bool ok=set<int>(x.begin(),x.end()).size()!=9;
        for(int j=0;j<10&&!ok;j++){
            ok=true;
            for(int i=0;i<9;i++)if(cen(j*x[i]+5*(h&&i==8),10)==0)ok=false;
        }
        if(!ok||count)exit(3);
    }
};
void run(){
    for(int v=0;v<=62;v++)for(int i=1;i<=62;i++){
        int j=i*v%125;
        if(j>=13&&j<=112)row[v]|=1ULL<<i;
        else zero[i]|=1ULL<<v;
        if(j>50&&j<75)lose[i]|=1ULL<<v;
    }
    vector<thread> pool;job=1;
    for(int i=0;i<16;i++)pool.emplace_back([](){
        while(true){
            int a=job++;if(a>62)return;
            W x{1,a};rec(2,x,row[1]&row[a],1+(a%5!=0));
        }
    });
    for(auto& t:pool)t.join();
    for(int h:{0,1}){
        long long c=0;for(auto& l:out)c+=l[h].size();
        set<W> init;
        for(auto& l:out)for(auto x:l[h])init.insert(canon(x,125,h));
        cout<<"tree "<<h<<" "<<c<<" "<<init.size();
        if(init.size()!=(h?93898u:27118u))exit(4);
        for(int d:{125,625}){int D=5*d;
        vector<W> work(init.begin(),init.end());
        for(auto& a:grid)for(auto& b:a)b={};for(int k:{0,1})for(int v=0;v<=D/2;v++)for(int i=1;i<=D/2;i++){
            if(5*cen(2*v*i+k*D,2*D)>=D)grid[k][v][i/64]|=1ULL<<(i%64);
        }
        Lift workers[16];job=0;pool.clear();
        for(auto& w:workers)pool.emplace_back([&,ptr=&w](){
            while(true){int i=job++;if(i>=int(work.size()))break;ptr->go(work[i],h,d);}
        });
        for(auto& t:pool)t.join();
        set<W> leaves;
        for(auto& w:workers)for(auto x:w.keep)leaves.insert(canon(x,D,h));
        cout<<" "<<leaves.size();
        if(leaves.size()!=(d==125?(h?37u:2u):(h?14u:1u)))exit(4);
        if(d==625)cout<<endl;
        init=leaves;
        for(auto x:leaves)if(d==625){
            W best=x,pat=x;sort(best.begin(),best.end(),greater<int>());
            for(int i=1;i<=D/2;i++)if(i%5){
                W y;for(int j=0;j<9;j++)y[j]=cen(x[j]*i,D);
                W z=y;sort(z.begin(),z.end(),greater<int>());if(z<best){best=z;pat=y;}
            }
            Transfer().test(pat,h);
        }}
    }
}
}


namespace more{
using namespace tree;
int p,base,D;
using M=array<L,36>;
int inv[2200];M g[2][2200];L loseLast[2][64];
void build(){
    for(int i=1;i<=D/2;i++)if(i%p){int r=1;while(i*r%D!=1)r++;inv[i]=r;}
    for(auto& a:loseLast)for(auto& m:a)m=0;
    for(int h:{0,1})for(int v=0;v<=D/2;v++){
        g[h][v]={};
        for(int i=1;i<=D/2;i++)if(5*cen(2*v*i+h*D,2*D)>=D)
            g[h][v][i/64]|=1ULL<<(i%64);else if(D==base)loseLast[h][i]|=1ULL<<v;
    }
}
W canonical(W x,int h){
    W z=x;
    for(int i=0;i<9-h;i++)if(x[i]%p){
        int r=inv[x[i]];
        W y;for(int j=0;j<9;j++)y[j]=cen(x[j]*r,D);sort(y.begin(),y.begin()+9-h);
        z=min(z,y);
    }
    return z;
}
struct Worker{
    set<W> keep;
    int m[9][3];W x;int h;
    void solve(int k,L r,int u){
        if(k==8&&D==base){
            L options=((1ULL<<(D/2+1))-1)&(~0ULL<<(h?0:x[7]));
            for(;r&&options;r&=r-1)options&=loseLast[h][__builtin_ctzll(r)];
            for(;options;options&=options-1){
                x[8]=__builtin_ctzll(options);
                if(u+(x[8]%p!=0)<p||none_of(x.begin(),x.end()-h,[](int n){return n%(p==2?8:9)==0;}))continue;
                // x is sorted within start classes. Reject any smaller reanchoring.
                bool best=true;
                for(int i=1;i<9-h;i++)if(x[i]%p&&x[i]!=x[i-1]){
                    W y;
                    for(int j=0;j<9;j++)y[j]=cen(x[j]*inv[x[i]],D);
                    sort(y.begin(),y.end()-h);
                    if(y<x){best=false;break;}
                }
                if(best)keep.insert(x);
            }
            return;
        }
        if(k==9){
            if(u<p || r)return;
            for(int i=1;i<=D/128;i++){
                L t=g[0][1][i];
                for(int j=1;j<9;j++)t&=g[h&&j==8][x[j]][i];
                if(t)return;
            }
            keep.insert(canonical(x,h));return;
        }
        if(D==base){
            for(int v=x[k-1];v<=D/2;v++){
                x[k]=v;solve(k+1,r&g[h&&k==8][v][0],u+(v%p!=0));
            }
        }else if(k==8){
            for(int j=0;j<p;j++){
                int v=m[8][j];
                if(!(r&g[h][v][0])){x[8]=v;solve(9,0,u+(v%p!=0));}
            }
        }else for(int j=0;j<p;j++){
            int v=x[k]=m[k][j];
            solve(k+1,r&g[h&&k==8][v][0],u+(v%p!=0));
        }
    }
    void go(int i,const vector<W>& rows,int H){
        h=H;x[0]=1;
        if(base==D){
            x[1]=i%42;x[2]=i/42;
            if(x[1]==0||x[1]>x[2])return;
            solve(3,g[0][1][0]&g[0][x[1]][0]&g[0][x[2]][0],1+(x[1]%p!=0)+(x[2]%p!=0));
        }else{
            for(int k=1;k<9;k++)for(int j=0;j<p;j++)m[k][j]=cen(rows[i][k]+j*(D/p),D);
            solve(1,g[0][1][0],1);
        }
    }
};
void verify(W x,int d,int h){
    int k=0;while(k<9&&x[k]%p==0)k++;
    if(k>=9-h||*min_element(x.begin(),x.end())<=0)exit(8);
    swap(x[0],x[k]);
    bool ok=set<int>(x.begin(),x.end()).size()!=9;
    for(int j=0;j<10&&!ok;j++){
        ok=true;
        for(int i=0;i<9;i++)if(cen(j*x[i]+5*(h&&i==8),10)==0)ok=false;
    }
    vector<W> alive(1);
    for(int e=1;e<=2&&!alive.empty();e++){
        int t=1;for(int j=0;j<e;j++)t*=p;
        vector<W> next;
        for(auto z:alive){
            int m=p==2?256:6561; // p^8 extensions of the eight nonanchor digits
            for(int j=0;j<m;j++){
                if(e==1&&!j)continue;
                int u=j;W b=z;
                for(int i=1;i<9;i++){b[i]+=t/p*(u%p);u/=p;}
                bool good=false;
                for(int a=1;a<t&&!good;a++)if(a%p)
                for(int r=0;r<d;r++){
                    good=true;
                    for(int i=0;i<9;i++){
                        int v=2*r*x[i]*t+2*b[i]*a*d+(h&&i==8)*d*t;
                        if(5*cen(v,2*d*t)<d*t+5*x[i]*t){good=false;break;}
                    }
                    if(good)break;
                }
                if(!good)next.push_back(b);
            }
        }
        alive.swap(next);if(alive.size()>100)exit(7);
    }
    if(!alive.empty()||!ok)exit(9);
}
void run(){
    for(p=2;p<=3;p++){
        base=p==2?64:81;
        for(int h:{0,1}){
            vector<W> rows;
            for(D=base;D<=4096;D*=p){
                build();job=0;
                Worker w[16];vector<thread> pool;
                for(auto& t:w)pool.emplace_back([&,ptr=&t](){
                    for(;;){int a=job++;if(a>=(D==base?42*(D/2+1):int(rows.size())))break;ptr->go(a,rows,h);}
                });
                for(auto& t:pool)t.join();
                set<W> next;for(auto& t:w)next.merge(t.keep);
                rows.assign(next.begin(),next.end());
                const size_t expected[2][2][7]={
                    {{98518,27406,27,3,1,1,1},{1527925,615705,46824,110,14,13,13}},
                    {{46641,67,1,1},{292146,697,15,14}}
                };
                int depth=0;for(int n=D;n>base;n/=p)depth++;
                if(rows.size()!=expected[p-2][h][depth])exit(7);
                cout<<"tree "<<p<<" "<<h<<" "<<D<<" "<<rows.size()<<endl;
            }
            D/=p;
            for(auto x:rows){
                W best=x,pat=x;sort(best.begin(),best.end(),greater<int>());
                for(int i=1;i<=D/2;i++)if(i%p){
                    W y;for(int j=0;j<9;j++)y[j]=cen(x[j]*i,D);
                    W z=y;sort(z.begin(),z.end(),greater<int>());if(z<best){best=z;pat=y;}
                }
                int d=D;
                while(best[0]>40){
                    d/=p;if(d<128)exit(7);
                    for(int i=1;i<=d/2;i++)if(i%p){
                        W y;for(int j=0;j<9;j++)y[j]=cen(x[j]*i,d);
                        W z=y;sort(z.begin(),z.end(),greater<int>());if(z<best){best=z;pat=y;}
                    }
                }
                if(d<2048)exit(7);
                verify(pat,d,h);
            }
        }
    }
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
        if(count(hit,hit+600,false)>60 || (!hit[0]&&!(twin&&a==1&&b==1))){
            cerr<<"bad "<<a<<" "<<b<<" "<<count(hit,hit+600,false)<<endl;exit(2);
        }
    }
}
void run(){
    for(int p:{0,2,5})for(int h:{0,1}){
        List a{{1,0},{2,0},{3,0},{5,0}},b{{1,h},{2,h},{3,h},{5,h}};
        if(p){a={{1,0},{p,0}};b={{1,h},{p,0},{p,1},{p*p,1-h}};}
        int r=p==5?18:8,s=p==5?3:8;
        for(const auto& list:{a,b}){
            int mass=0;
            for(int x=0;x<600;x++)mass+=good(list,x,600)&&good(list,x+1,600);
            if(mass<=60)exit(2);
        }
        lines(a,a,r,r,false);lines(a,b,r,s,!p&&h);
        small(a,b);
    }
}
}
int main(){

    triple::run();tree::run();more::run();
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
    for(H=0;H<=1;H++)for(mode=0;mode<6;mode++){
        job=0;
        for(auto& t:pat)t.clear();
        for(auto& c:total)c={};
        vector<thread> workers;
        for(int i=0;i<16;i++)workers.emplace_back([](){for(;;){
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
        const size_t expected[2][6]={{68,6,0,2,0,340},{250,1,0,8,0,1334}};
        if(all.size()!=expected[H][mode])exit(10);
        if(mode==0||mode==3)wanted=all;
        else if(mode==1||mode==5){
            int compatible=0;
            for(auto w:all){
                bool absent=false;
                for(int j=0;j<7-H;j++)if(w[j]%5){
                    int r=1;
                    while(w[j]*r%25!=1)r++;
                    Box y=w;
                    for(int& t:y)t=tree::cen(t*r,25);
                    sort(y.begin(),y.end()-H,[](int a,int b){
                        return a+25*(a%5==0)<b+25*(b%5==0);
                    });
                    if(!all.count(y))absent=true;
                }
                if(!absent){
                    if(mode==1)exit(10);
                    compatible++;
                }
            }
            if(mode==5&&compatible!=int(all.size()))exit(10);
        }else if(!all.empty())exit(11);
    }
}
"""
if __name__ == "__main__":
    pairs()
    five()
    with TemporaryDirectory(dir=Path(__file__).parent) as tmp:
        exe = Path(tmp) / "run"
        run(
            ["g++", "-std=c++17", "-O3", "-march=native", "-pthread",
             "-x", "c++", "-", "-o", str(exe)],
            input=KERNEL, text=True, check=True, env=dict(environ, TMPDIR=tmp),
        )
        run([str(exe)], check=True)
    print("Wave 71D passed")
