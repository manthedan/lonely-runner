// Integer table verification for the finite question modulo 25.
// Compile as C++17 and run via check.py.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <filesystem>
#include <fstream>
#include <ctime>
#include <iostream>
#include <limits>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;

namespace {
constexpr int n = 7776;       // 6^5
constexpr int N = n*n;
using Counts = array<int,5>;

inline int encode(const Counts &a) {
    return a[0]+6*(a[1]+6*(a[2]+6*(a[3]+6*a[4])));
}
inline int swap_sides(int x) { return (x%n)*n + x/n; }
inline void require(bool b, const string &s) {
    if (!b) throw runtime_error(s);
}
Counts parse(string s) {
    require(s.size() == 5, "count vector length");
    Counts a;
    for (int i = 0; i < 5; i++) {
        a[i] = s[i]-'0';
        require(0 <= a[i] && a[i] <= 5, "count outside [0,5]");
    }
    return a;
}

struct Local {
    int u[6][6][6], d[6][6][6];
    Local() {
        for (int f=0; f<=5; f++)
            for (int a=0; a<=5; a++)
                for (int b=0; b<=5; b++)
                    u[f][a][b]=d[f][a][b]=5;
        auto size = [](int t) { return __builtin_popcount((unsigned)t); };
        for (int F=0; F<32; F++)
            for (int A=0; A<32; A++)
                for (int B=0; B<32; B++) {
                    int x=0,y=0;
                    for (int r=0; r<5; r++) if ((A>>r)&1)
                        for (int s=0; s<5; s++) if ((B>>s)&1)
                            if (!((F>>((r+s)%5))&1)) {
                                x |= 1<<r;
                                y |= 1<<((s+5-r)%5);
                            }
                    int f=size(F),a=size(A),b=size(B);
                    u[f][a][b]=min(u[f][a][b],size(x));
                    d[f][a][b]=min(d[f][a][b],size(y));
                }
    }
};

struct Weights {
    int Z,U,W;
    array<Counts,n> cells;
    array<int,n> price{}, twice{};
    Weights(int z,int u):Z(z),U(u),W(5*z+20*u) {
        require(0 < u && u <= z && W <= 300, "weight range");
        for (int i=0; i<n; i++) {
            Counts x;
            int j=i;
            for (int r=0; r<5; r++,j/=6) {
                int a=j%6;
                cells[i][r]=x[2*r%5]=a;
                price[i]+=a*(r ? U : Z);
            }
            twice[i]=encode(x);
        }
    }
};

// Compute the least nondecreasing majorant, one count coordinate at a time.
template<class V>
void close_up(vector<V> &b) {
    for (int step=1; step<N; step*=6)
        for (int t=0; t<N; t+=6*step)
            for (int i=t+step; i<t+6*step; i++)
                b[i]=max(b[i],b[i-step]);
}

// The two bounds on the projections are taken separately for each low digit.
struct Projection {
    Counts u{}, d{};
    void include(const Projection &q) {
        for (int r=0; r<5; r++) {
            u[r]=max(u[r],q.u[r]);
            d[r]=max(d[r],q.d[r]);
        }
    }
};

template<int s,class F>
void enumerate(const Projection (&part)[5][6], const Projection &sofar,
               int b, F &record) {
    for (int v=0; v<=5; v++) {
        Projection next=sofar;
        next.include(part[s][v]);
        if constexpr (s==0) record(b*6+v,next);
        else enumerate<s-1>(part,next,b*6+v,record);
    }
}

template<class V>
struct Profiles {
    const Weights &w;
    const Counts f;
    vector<int> cap;
    vector<V> loss, last;
    Profiles(const Weights &w,Counts f,const Local &p):
        w(w),f(f),cap(N),loss(N),last(N) {
        require(w.W<=numeric_limits<V>::max(), "table integer width");
        for (int a=0; a<n; a++) {
            Projection part[5][6];
            for (int s=0; s<5; s++) for (int r=0; r<5; r++) if (s+r) {
                int e=f[(r+s)%5], x=w.cells[a][r];
                for (int y=0; y<6; y++) {
                    part[s][y].u[2*r%5]=p.u[e][x][y];
                    part[s][y].d[(s+5-r)%5]=p.d[e][x][y];
                }
            }
            auto record=[&](int b, const Projection &q) {
                int i=n*a+b;
                int l=w.price[a]+w.price[b]-w.W;
                int d=encode(q.d);
                cap[i]=N-1-(n*encode(q.u)+d);
                loss[i]=l;
                // Raising any entry to at least -W strengthens the check.
                int value=max(-w.W,l-w.price[d]);
                if (value>0) throw runtime_error("terminal bound");
                last[i]=value;
            };
            enumerate<4>(part,Projection{},0,record);
        }
    }
    inline int pure(int t,int row) const {
        return t%n+n*(n-1-w.twice[row/n]);
    }
};

// The special cases use the same Bellman test with additional counting.
#include "look.hpp"

// B is an upper bound for terminal path costs. Each completed pass preserves
// B <= 0. At convergence it dominates every tested continuation.
template<int groups,class V,bool special>
int verify(Profiles<V> &p) {
    array<vector<V>,groups> B;
    Extensions<groups,V> extensions;
    if constexpr (special) extensions.prepare(p);
    for (auto &b:B) b=p.last;
    for (int iteration=0; iteration<100; iteration++) {
        for (auto &b:B) close_up(b);
        bool change=false;
        for (int i=0; i<N; i++) {
            int t=p.cap[i],r=swap_sides(t);
            int l=p.loss[i];
            auto update=[&](int g,int future) {
                int value=l+future;
                if (value>0) throw runtime_error("positive path bound");
                if (value>B[g][i]) {
                    B[g][i]=value;
                    change=true;
                }
            };
            if constexpr (special) {
                if (extensions.use[i]) {
                    extensions.apply(i,B,update);
                    continue;
                }
            }
            if constexpr (groups==1) {
                update(0,max(B[0][t],B[0][r]));
            } else if constexpr (groups==2) {
                int a=p.pure(t,i);
                int y=max(B[0][a],B[0][r]);
                update(0,max(y,int(B[1][t])));
                update(1,y);
            } else if constexpr (groups==5) {
                int a=p.pure(t,i),b=swap_sides(a);
                update(0,max({B[0][a],B[1][a],B[2][a]}));
                update(1,B[3][t]);
                update(2,max(B[4][t],B[4][r]));
                update(3,max({B[2][r],B[3][r],B[1][b]}));
                update(4,B[0][b]);
            } else {
                throw runtime_error("group count");
            }
        }
        if (!change) return iteration;
    }
    throw runtime_error("iteration limit");
}

template<class V>
int test(const Weights &w,const Local &p,int groups,const string &s) {
    Profiles<V> state(w,parse(s),p);
    if (s=="12222" || s=="21222" || s=="00054") {
        if (groups==2) return verify<2,V,true>(state);
        if (groups==5) return verify<5,V,true>(state);
        throw runtime_error("special case group count");
    }
    if (groups==1) return verify<1,V,false>(state);
    if (groups==2) return verify<2,V,false>(state);
    if (groups==5) return verify<5,V,false>(state);
    throw runtime_error("unknown geometry");
}
} // namespace

int main(int argc,char **argv) {
    require(argc>=5, "usage: check Z U groups omitted_counts...");
    Weights w(stoi(argv[1]),stoi(argv[2]));
    int groups=stoi(argv[3]);
    Local p;
    for (int j=4; j<argc; j++) {
        clock_t start=clock();
        string f=argv[j];
        int steps=w.W<=127 ? test<int8_t>(w,p,groups,f) :
                             test<int16_t>(w,p,groups,f);
        cout<<"PASS "<<f<<" "<<w.Z<<" "<<w.U<<" "<<groups<<" "<<steps
            <<" "<<double(clock()-start)/CLOCKS_PER_SEC<<endl;
    }
}
