"""Wave 76D. Linked residue tests for nine lights."""
from os import environ
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

KERNEL = r"""
#include <algorithm>
#include <array>
#include <atomic>
#include <climits>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <thread>
#include <vector>
#include <stdexcept>
using namespace std;
using U=uint64_t;
using W=__uint128_t;

using A=array<int,8>;

template<int D> struct Sieve{
    static constexpr int F=5*D,N=D/2,T=F/2,K=D==275?100:D==605?220:1100;
    static constexpr int L=(K+63)/64,J=(5*K+63)/64,R=(F+63)/64;
    static constexpr int G=D==275?55:D==605?121:605;
    static constexpr int B=D==605?4:3,E=D==275?2:1;
    static bool allowed(int v){return D==605||v%25;}
    struct Bits{
        U a[L]{};
        Bits operator&(const Bits& y)const{
            Bits r;for(int i=0;i<L;i++)r.a[i]=a[i]&y.a[i];return r;
        }
        int size()const{
            int s=0;for(U k:a)s+=__builtin_popcountll(k);return s;
        }
        int first()const{
            for(int j=0;j<L;j++)if(a[j])return 64*j+__builtin_ctzll(a[j]);
            return -1;
        }
    };
    inline static Bits p[(D+1)];
    inline static vector<int> ids[K];
    static int rad(int v){return min(v%D,D-v%D);}
    inline static int ratio[(N+1)][(N+1)];
    static int ranker(int j){return j%G==1||j%G==G-1?j:j+D;}
    static void build(){
        int inv[N+1]{};
        for(int k=1;k<=N;k++)if(gcd(k,D)==1){int q=1;while(k*q%D!=1)q++;inv[k]=q;}
        int j=0;
        for(int i=1;i<=N;i++)if(gcd(i,D)==1){
            for(int k=1;k<=(D-1);k++){
                int v=(k-1)%N+1,h=k>N;if(!allowed(v))continue;
                int r=(2*v*i+D*h)%(2*D);
                if(min(r,(2*D)-r)>=2*D/11)p[k].a[j/64]|=U(1)<<(j%64);
                else ids[j].push_back(k);
            }
            int r=inv[i];
            for(int k=1;k<=N;k++)if(gcd(k,D)==1)ratio[i][k]=min(rad(k*r),rad(i*inv[k]));
            j++;
        }
        if(j!=K)throw logic_error("unit count");
    }
    struct Solver{
        W cnt[10]{};
        A a{1};
        int cuts[D]{};
        vector<A> out;
        struct Entry{int k,hit;};
        void rec(int d,Bits m,int mv,int e,int b,Entry *prev=nullptr,int count=0,int upper=K){
            cnt[d]++;
            int j=m.first();
            if(j<0){cnt[0]++; cnt[9]+=d<7;A q=a;fill(q.begin()+d,q.end(),0);out.push_back(q);return;}
            if(d==2){
                for(int k:ids[j]){
                    if(cuts[k]||mv+(k>N)>1)continue;
                    int v=(k-1)%N+1;
                    if(e+(v%11==0)>E||b+(v%5==0)>B)continue;
                    cuts[k]=d;a[d]=k;
                    rec(d+1,m&p[k],mv+(k>N),e+(v%11==0),b+(v%5==0));
                }
                for(int k:ids[j])if(cuts[k]==d)cuts[k]=0;
                return;
            }
            int y=m.size(),low=(y+7-d)/(8-d),len=0;
            if(upper<low)return;
            Entry list[(D-1)];
            // Score at depth three bounds every later marginal score.
            if(d==3){
                int mx=0;
                for(int k=1;k<=(mv?N:(D-1));k++)if(!cuts[k]){
                    int v=(k-1)%N+1;
                    if(!allowed(v)||e+(v%11==0)>E||b+(v%5==0)>B)continue;
                    int hit=y-(m&p[k]).size();
                    list[len++]={k,hit};mx=max(mx,hit);
                }
                if(mx<low)return;
                int lim=max(1,y-4*mx);
                int head[(K+1)]={},links[(D+1)];
                for(int i=0;i<len;i++)if(list[i].hit>=lim){
                    int k=list[i].k,h=list[i].hit;links[k]=head[h];head[h]=k;
                }
                for(int h=mx;h>=lim;h--)for(int k=head[h];k;k=links[k])list[count++]={k,h};
                for(int i=0;i<count&&list[i].hit>=low;i++){
                    int k=list[i].k,v=(k-1)%N+1;
                    a[d]=k;
                    rec(d+1,m&p[k],mv+(k>N),e+(v%11==0),b+(v%5==0),list+i+1,count-i-1,list[i].hit);
                }
                return;
            }
            for(int i=0;i<count&&prev[i].hit>=low;i++){
                int k=prev[i].k;
                if(cuts[k]||mv+(k>N)>1)continue;
                int v=(k-1)%N+1;
                if(e+(v%11==0)>E||b+(v%5==0)>B)continue;
                int hit=y-(m&p[k]).size();
                if(hit>upper||hit<low)continue;
                if(d==7){cnt[8]++;a[d]=k;out.push_back(a);continue;}
                list[len++]={k,hit};
            }
            if(d==7||!len)return;
            sort(list,list+len,[](Entry x,Entry z){return x.hit!=z.hit?x.hit>z.hit:x.k<z.k;});
            for(int i=0;i<len;i++){
                int k=list[i].k,v=(k-1)%N+1;
                a[d]=k;cuts[k]=d;
                rec(d+1,m&p[k],mv+(k>N),e+(v%11==0),b+(v%5==0),prev,count,list[i].hit);
            }
            for(int i=0;i<len;i++)cuts[list[i].k]=0;
        }
    };
    static A canon(A a){
        A best=a;
        sort(best.begin(),best.end());
        for(int v:a)if(v&&v<=N&&gcd(v,D)==1){
            int r=1;while(r*v%D!=1)r++;
            A c=a;
            for(int& k:c)if(k)k=rad(((k-1)%N+1)*r)+N*(k>N);
            sort(c.begin(),c.end());best=min(best,c);
        }
        return best;
    }
    struct Full{
        U a[J]{};
        Full operator&(const Full& y)const{
            Full r;for(int i=0;i<J;i++)r.a[i]=a[i]&y.a[i];return r;
        }
        int count(int l=J)const{
            int s=0;for(int i=0;i<l;i++)s+=__builtin_popcountll(a[i]);return s;
        }
    };
    inline static Full pass[F+1];inline static U bad[(5*K)][R]{};
    static int liftId(int k,int t){
        int v=(k-1)%N+1+D*t;
        return min(v,F-v)+T*(k>N);
    }
    static void prep(){
        int j=0;
        for(int i=1;i<=T;i++)if(gcd(i,F)==1){
            int x=i*7919%F;
            for(int k=1;k<=(F-1);k++){
                int v=(k-1)%T+1;
                int r=(2*x*v+F*(k>T))%(2*F);
                if(min(r,(2*F)-r)>=2*F/11)pass[k].a[j/64]|=U(1)<<(j%64);else if(v%25)bad[j][k/64]|=U(1)<<(k%64);
            }
            j++;
        }
        if(gcd(7919,F)!=1||j!=(5*K))throw logic_error("permutation");
    }
    static bool wild(Full m,int s){
        if(s==1){
            for(int k=0;k<R;k++){
                U x=~U(0);
                for(int i=0;i<J&&x;i++)for(U a=m.a[i];a&&x;a&=a-1)x&=bad[64*i+__builtin_ctzll(a)][k];
                if(x)return true;
            }
            return false;
        }
        // A pair covering m has a row covering at least half the sample.
        int size=m.count(min(6,J));
        for(int k=1;k<=(F-1);k++)if(((k-1)%T+1)%25){
            int y=0;
            for(int i=0;i<min(6,J);i++)y+=__builtin_popcountll(m.a[i]&pass[k].a[i]);
            if(y*s>size*(s-1))continue;
            Full n=m&pass[k];
            if(!n.count())return true;
            if(s==2&&wild(n,1))return true;
        }
        return false;
    }
    static void tail(A a,int r){
        int s=count(a.begin(),a.end(),0);
        if(s>2||a[s]!=1)throw logic_error("canon");
        // The order-25 row has centered coefficient 1..12 omitting 5 and 10.
        const Full *q[8];
        q[0]=&pass[G*(1+r%10+(r%10)/4)];r/=10;
        for(int i=s+1;i<=7;i++){
            int k=liftId(a[i],r%5);r/=5;
            if(((k-1)%T+1)%25==0)return;
            q[i-s]=&pass[k];
        }
        if(!s){
            for(int i=0;i<J;i++){
                U m=pass[1].a[i];
                for(int j=0;j<8;j++)m&=q[j]->a[i];
                if(m)return;
            }
            throw logic_error("full");
        }
        Full m=pass[1];
        for(int i=0;i<8-s;i++)m=m&*q[i];
        if(!m.count()||wild(m,s))throw logic_error("wild");
    }
    static void check(vector<A>&sets){
        prep();
        vector<thread> jobs;
        for(int j=0;j<24;j++)jobs.emplace_back([&,j](){
            for(A a:sets){
                int n=10;for(int k=1+count(a.begin(),a.end(),0);k<8;k++)n*=5;
                for(int i=j;i<n;i+=24)tail(a,i);
            }
        });
        for(auto& j:jobs)j.join();
    }
    static void run(){
        build();
        Solver t[24];
        vector<thread> jobs;
        for(int w=0;w<24;w++)jobs.emplace_back([&,w](){
            auto& r=t[w];
            for(int j=1;j<=N;j++)if(j%24==w&&ratio[1][j]==j){
                for(int k=1;k<=N;k++)r.cuts[k]=(ratio[1][k]&&min(ranker(ratio[1][k]),ranker(ratio[j][k]))<ranker(j));
                r.a[1]=j;
                r.rec(2,p[1]&p[j],0,0,0);
            }
        });
        for(auto& j:jobs)j.join();
        for(int w=1;w<24;w++)for(int i=0;i<10;i++)t->cnt[i]+=t[w].cnt[i];
        vector<A> sets;
        // Zero codes leave freely varying rows for the lift.
        for(auto &s:t)for(A a:s.out){
            for(int i=7;i>=0;i--)if(a[i]){
                Bits m;for(auto &u:m.a)u=~U(0);
                for(int j=0;j<8;j++)if(i!=j&&a[j])m=m&p[a[j]];
                if(m.first()<0)a[i]=0;
            }
            sets.push_back(canon(a));
        }
        sort(sets.begin(),sets.end());sets.erase(unique(sets.begin(),sets.end()),sets.end());
        cout<<"Grid "<<D<<", "<<sets.size()<<" lists"<<endl;
        int z[9]={};
        for(A a:sets)z[count(a.begin(),a.end(),0)]++;
        for(int n:z)cout<<n<<" ";cout<<endl;
        const W expected[3][10]={
            {76,0,51,1887,78418,242538,61492,2692,862,3},
            {70,0,111,9342,503514,318886,28843,4309,2109,2},
            {270,0,551,219018,9739638,1491593,260987,48076,19496,2}
        };
        const int hist[3][3]={{14,22,3},{341,12,2},{50,1,2}};
        int row=D==275?0:D==605?1:2;
        if(!equal(t->cnt,t->cnt+10,expected[row])||!equal(z,z+3,hist[row]))
            throw logic_error("cover counts");
        check(sets);
        for(W x:t->cnt)cout<<U(x)<<" ";cout<<endl;
    }
};

// All eight repeated rows have slope one. Position 8 means no mover,
// position 9 moves the exceptional row.
namespace repeated{
using B=array<W,31>;
B masks[5][2][400],anchor[2][63];
W suffix[26];
thread_local int v=1;
thread_local W cnt[8];
void init(){
    for(int u=1;u<=62;u++)if(u%25)for(int h:{0,1})for(int n=1;n<=30;n++)if(n%11)for(int i=0;i<125;i++){
        int z=(5000+2*i*u+125*h*(1-n))%250;
        if(250<=11*z&&11*(z+(u%5?1:5)*n)<=2500)anchor[h][u][n]|=W(1)<<i;
    }
    for(int t=0;t<=4;t++){
        int d=25<<t;
        for(int h:{0,1})for(int k=0;k<d;k++)for(int n=1;n<=30;n++)if(n%11)for(int i=0;i<125;i++){
            int r=(80000+n*(2000/d)*k+16*i+(1-n)*h*1000)%2000;
            if(2000<=11*r&&11*(r+n*(2000/d))<=20000)masks[t][h][k][n]|=W(1)<<i;
        }
    }
}
void deep(A a,int h,int t){
    cnt[t]++;
    W lo[16],hi[16];
    for(int b=0;b<16;b++){
        lo[b]=anchor[0][v][1];hi[b]=~W(0);
        for(int i=0;i<4;i++){
            lo[b]&=masks[t][0][2*a[i]+(b>>i&1)][1];
            hi[b]&=masks[t][0][2*a[i+4]+(b>>i&1)][1];
        }
    }
    for(int b=0;b<256;b++){
        if(lo[b&15]&hi[b>>4])continue;
        A x;
        B *p[8];
        for(int i=0;i<8;i++){x[i]=2*a[i]+(b>>i&1);p[i]=&masks[t][h==i][x[i]];}
        for(int n=2;n<=30;n++)if(n%11){
            W y=anchor[h==9][v][n];
            for(auto r:p)y&=(*r)[n];
            if(y)goto ok;
        }
        if(t==4)throw logic_error("unresolved cell");
        else deep(x,h,t+1);
        ok:;
    }
}
void rec(A a,int j,const B& b){
    if(j==8){
        for(int n=1;n<=15;n+=2)if(b[n])return;
        cnt[0]++;
        for(int h=0;h<=9;h++){
            for(int n=2;n<=14;n+=2){
                W y=anchor[h==9][v][n];
                for(int i=0;i<8;i++)y&=masks[0][h==i][a[i]][n];
                if(y)goto ok;
            }
            deep(a,h,1);
            ok:;
        }
        return;
    }
    for(int i=j?a[j-1]:0;i<25;i++){
        // Later equal-slope rows have labels at least i.
        if(b[1]&suffix[i])break;
        a[j]=i;B c{};
        for(int n=1;n<=15;n+=2)c[n]=b[n]&masks[0][0][i][n];
        rec(a,j+1,c);
    }
}
void run(){
    init();
    suffix[25]=~W(0);
    for(int i=24;i>=0;i--)suffix[i]=suffix[i+1]&masks[0][0][i][1];
    vector<thread> jobs;atomic<int> next{1};W result[24][8]{};
    for(int k=0;k<24;k++)jobs.emplace_back([&,k](){
        while((v=next++)<=62)if(v%25)rec({},0,anchor[0][v]);
        copy(cnt,cnt+8,result[k]);
    });
    for(auto &j:jobs)j.join();
    for(auto& r:result)for(int i=0;i<8;i++)cnt[i]+=r[i];
    const W expected[]={1539860,2760530,587545,13,0,0,0,0};
    if(!equal(cnt,cnt+8,expected))throw logic_error("phase counts");
    for(W c:cnt)cout<<U(c)<<" ";cout<<endl;
}
}
int main(){
    if(CHAR_BIT!=8||sizeof(int)!=4||sizeof(U)!=8||sizeof(W)!=16)throw logic_error("width");
    repeated::run();
    Sieve<275>::run();
    Sieve<605>::run();
    Sieve<3025>::run();
}
"""

def orbit():
    """The two prescribed states and the exact order of doubling."""
    height = 15487963315898
    if not 125*11**10 <= height < 125*11**11:
        raise ValueError("height")
    for a in range(3, 12):
        q = 11**a
        order = 10*11**(a-1)
        if pow(2, order, q) != 1 or any(
            pow(2, order//p, q) == 1 for p in (2, 5, 11)
        ):
            raise ValueError("doubling order")
        j = (q+1)//3
        k = q-2*j
        if not (q < 4*j < 2*q and q < 4*k < 2*q and j%11 and k%11):
            raise ValueError("normalized pair")


if __name__ == "__main__":
    orbit()
    with TemporaryDirectory(dir=Path(__file__).parent) as tmp:
        exe = Path(tmp) / "run"
        run(["g++", "-O3", "-std=c++17", "-march=native", "-pthread",
             "-x", "c++", "-", "-o", str(exe)],
            input=KERNEL, text=True, check=True, env=dict(environ, TMPDIR=tmp))
        run([str(exe)], check=True)
