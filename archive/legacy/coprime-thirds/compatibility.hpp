#pragma once
#include <array>
#include <stdexcept>

using Bits = unsigned __int128;
constexpr Bits one = 1;
inline int first(Bits u) {
    unsigned long long lo = u;
    return lo ? __builtin_ctzll(lo) : 64+__builtin_ctzll((unsigned long long)(u>>64));
}
inline int pop(Bits u) {
    return __builtin_popcountll(u)+__builtin_popcountll(u>>64);
}

struct Compatibility {
    using Graph = std::array<Bits,128>;
    Graph bad[128]{};
    Graph graph{};
    unsigned long long nodes=0;

    explicit Compatibility(int n) {
        for (int i=0;i<n;++i) graph[i]=((one<<n)-1)^(one<<i);
    }
    void forbid(Bits mask) {
        for (Bits m=mask;m;m&=m-1) {
            int k=first(m);
            Bits r=mask^(one<<k);
            if (pop(r)==1) graph[k]&=~r;
            else for (Bits b=r;b;b&=b-1) {
                int j=first(b);
                bad[k][j]|=r^(one<<j);
            }
        }
    }
    // In the compatibility graph vertices can be chosen together only if
    // adjacent. Adding x deletes pairs which would form a triple with x.
    template<class Found>
    void explore(Bits chosen, Bits pool, int left, const Graph &g, const Found &found) {
        if (++nodes==0) throw std::overflow_error("search node count");
        if(!left) {
            found(chosen,pool);
            return;
        }
        int spare=pop(pool)-left;
        if (spare<0) return;
        int order[128], used=0, groups=0;
        for (Bits rest=pool;rest;) {
            ++groups;
            ++spare;
            // Greedy coloring. One vertex per color at most in a clique.
            Bits eligible=rest;
            do {
                int j=first(eligible);
                // Even one new color per remaining vertex would not suffice.
                if (--spare<0) return;
                rest^=eligible & -eligible;
                if (groups>=left) order[used++]=j;
                eligible=(eligible & (eligible-1)) & ~g[j];
            } while (eligible);
        }
        for(int k=used-1;k>=0;--k) {
            int x=order[k];
            pool^=one<<x;
            Bits sub=pool&g[x];
            if (pop(sub)<left-1) continue;
            Graph next;
            for (Bits b=sub;b;b&=b-1) {
                int j=first(b);
                next[j]=g[j]&~bad[x][j];
            }
            explore(chosen|(one<<x),sub,left-1,next,found);
        }
    }
};
