// Exhaustive finite tests only. Every hyperedge is generated from the definition.
// Build with a compiler supporting unsigned __int128, e.g. GCC or Clang.
#include <algorithm>
#include <array>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using Bits = unsigned __int128;
constexpr Bits one = 1;
int first(Bits u) {
    unsigned long long lo = u;
    return lo ? __builtin_ctzll(lo) : 64+__builtin_ctzll((unsigned long long)(u>>64));
}
int pop(Bits u) {
    return __builtin_popcountll(u)+__builtin_popcountll(u>>64);
}
struct Test {
    int n, target;
    Bits all;
    using Graph = array<Bits,128>;
    Graph bad[128]{};
    Graph graph{};
    vector<Bits> claimed, seen;
    unsigned long long nodes=0;

    template<class Pred> void pattern(Pred use) {
        Bits answer=0;
        for (int i=0;i<n;++i)
            if (use(i)) answer|=one<<i;
        claimed.push_back(answer);
    }
    explicit Test(int order):n(order),all((one<<n)-1) {
        if(n%2==0) {
            int q=3;
            while (q<=n && n%q!=0) q+=2;
            if (q<=n) pattern([=](int i){return i%2==0 || i%q==0;});
            else {
                pattern([](int i){return i%2==0;});
                pattern([](int i){return i%2==1;});
            }
        } else if (n==3) {
            for (int i=0;i<3;++i) claimed.push_back(one<<i);
        } else if (n%3==0 && n%9==0 && n%5!=0) {
            for (int u:{1,2,4}) pattern([=](int i){
                int j=i%9; return j==3||j==6||j==u||j==9-u;
            });
        } else if (n%3==0) {
            int q=5;
            while (q<=n && (q%3==0 || n%q!=0)) q+=2;
            if (q>n) throw logic_error("bad order");
            pattern([=](int i){return i%3==0 || i%q==0;});
        } else throw logic_error("unsupported order");
        target=pop(claimed[0]);
        for (int i=0;i<n;++i) graph[i]=all^(one<<i);
        for (int x=0;x<n;++x)
            for (int y=0;y<n;++y) if (gcd(gcd(x,y),n)==1) {
                Bits mask=(one<<x)|(one<<y)|(one<<((x+y)%n));
                if (pop(mask)<2) throw logic_error("singleton edge");
                for (Bits m=mask;m;m&=m-1) {
                    int k=first(m);
                    Bits r=mask^(one<<k);
                    if (pop(r)==1) graph[k]&=~r;
                    else for (Bits b=r;b;b&=b-1) {
                        int j=first(b);
                        bad[k][j]|=r^(one<<j);
                    }
                }
                for (Bits c: claimed) if ((c&mask)==mask)
                    throw logic_error("claimed example contains a primitive sum");
            }
    }
    // In the compatibility graph vertices can be chosen together only if
    // adjacent. Adding x deletes pairs which would form a triple with x.
    void explore(Bits chosen, Bits pool, int left, const Graph &g) {
        ++nodes;
        if(!left) {
            if (pool) throw logic_error("larger set found");
            seen.push_back(chosen);
            return;
        }
        if (pop(pool)<left) return;
        int order[128], color[128], used=0, groups=0;
        for (Bits rest=pool;rest;) {
            ++groups;
            // Greedy coloring. One vertex per color at most in a clique.
            Bits eligible=rest;
            do {
                int j=first(eligible);
                rest^=one<<j;
                order[used]=j;
                color[used++]=groups;
                eligible&=rest&~g[j];
            } while (eligible);
        }
        for(int k=used-1;k>=0 && color[k]>=left;--k) {
            int x=order[k];
            pool^=one<<x;
            Bits sub=pool&g[x];
            if (pop(sub)<left-1) continue;
            Graph next;
            for (Bits b=sub;b;b&=b-1) {
                int j=first(b);
                next[j]=g[j]&~bad[x][j];
            }
            explore(chosen|(one<<x),sub,left-1,next);
        }
    }
    void check() {
        explore(0,all,target,graph);
        sort(seen.begin(),seen.end());
        sort(claimed.begin(),claimed.end());
        if(seen!=claimed) throw logic_error("list of maximizers disagrees");
    }
};
int main(int argc,char** argv) {
    int low=argc>1?stoi(argv[1]):2;
    int high=argc>2?stoi(argv[2]):63;
    if(low<2||high<low||high>127) return 2;
    if (low==high && low%2 && low%3) {
        cerr<<"No applicable order (expected a multiple of 2 or 3)\n";
        return 2;
    }
    for (int n=low;n<=high;++n) if(n%2==0 || n%3==0) {
        Test test(n);
        test.check();
        cout<<"n="<<n<<" maximum="<<test.target<<" examples="<<test.seen.size()
            <<" search_nodes="<<test.nodes<<endl;
    }
}
