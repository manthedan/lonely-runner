// Exhaust all sums of arbitrary numbers of sections in a few small groups.
// Each state is a sumset up to translation. Periodic sumsets stay periodic.
// Counts and tests are independent of the proof in the paper.
#include <algorithm>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#ifdef NDEBUG
#error Compile with assertions enabled.
#endif

using Bits=std::uint32_t;
struct State {
    Bits set;
    int score = -1;
    // For families attaining the best score, distinguish one summand and
    // longer lists. Bit d means common step d up to sign. Bit 0 means none.
    Bits one=0, many=0;
    bool broken_long=false; // at least three summands, no common unit step
};
struct Atom {
    Bits set;
    int weight;
    Bits type;
};

template<int p, int n> void run() {
    constexpr int m=p*n;
    static_assert(m<32);
    constexpr Bits limit=1u<<m, all=limit-1;
    auto rotate=[](Bits a, int b) {return ((a<<b)&all)|(a>>(m-b));};
    auto steps=[&](Bits a) {
        int size=std::popcount(a);
        Bits type=0;
        for (int d=1; d<=m/2; ++d) if (d%p) {
            Bits test=0;
            for (int i=0; i<size; ++i) test|=1u<<(i*d%m);
            for (int j=0; j<m; ++j) if (rotate(test,j)==a) type|=1u<<d;
        }
        assert(std::popcount(type)<=1);
        return type ? type : 1u;
    };
    std::vector<int> index(limit,-1);
    std::vector<State> dp;
    std::vector<std::vector<int>> bucket(m+1);
    std::vector<Atom> atoms;
    constexpr Bits kernel=all/((1u<<n)-1);
    for (Bits a=1; a<limit; ++a) {
        if (index[a]!=-1 || rotate(a,n)==a) continue;
        int id=int(dp.size());
        for (int i=0; i<m; ++i) index[rotate(a,i)]=id;
        dp.push_back({a});
        int len=std::popcount(a);
        bucket[len].push_back(id);
        if (len<2 || len>n) continue;
        bool injective=true;
        for (int i=0; i<n; ++i) if (std::popcount(a&(kernel<<i))>1) injective=false;
        if (injective) atoms.push_back({a,len-1,steps(a)});
    }
    for (auto [a,w,t]: atoms) {
        State& init=dp[index[a]];
        init.score=w;
        init.one=t;
    }
    // Adding another set strictly increases the size unless a period arises.
    long long reached=0;
    std::vector<int> equality(p);
    for (int len=2; len<m; ++len) for (int id:bucket[len]) {
        State s=dp[id];
        if (s.score<0) continue;
        ++reached;
        int k=p;
        for (int i=0; i<n; ++i) {
            int h=std::popcount(s.set&(kernel<<i));
            if (h>0) k=std::min(k,h);
        }
        assert(k<p && s.score<=(k+1)*n-2);
        if (s.score==(k+1)*n-2) {
            ++equality[k];
            assert(!s.broken_long && (k==1 || !(s.many&1u)));
        }
        Bits shifts[m];
        for (int i=0; i<m; ++i) shifts[i]=rotate(s.set,i);
        for (auto [a,w,t]: atoms) {
            if (len+w+1>m) continue;
            Bits z=0;
            for (Bits b=a; b; b&=b-1) z|=shifts[std::countr_zero(b)];
            int target=index[z];
            if (target==-1) continue;
            assert(std::popcount(z)>len);
            State& dest=dp[target];
            int value=s.score+w;
            if (value<dest.score) continue;
            if (value>dest.score) dest={dest.set,value};
            Bits old=s.one|s.many;
            dest.many|=old&t;
            if (old&~t) dest.many|=1u;
            if ((s.many&~t) || (s.many&1u)) dest.broken_long=true;
        }
    }
    std::cout<<"Order "<<m<<" atoms "<<atoms.size()<<" reached "<<reached<<" equality";
    for (int k=1; k<p; ++k) {
        assert(equality[k]>0);
        std::cout<<" "<<equality[k];
    }
    std::cout<<"\n";
}

int main() {
    run<2,4>();
    run<3,3>();
    run<2,8>();
    run<5,5>();
#ifdef INCLUDE_ORDER_27
    run<3,9>();
#endif
}
