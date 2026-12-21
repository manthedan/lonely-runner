// Read the Python checker's exact supply masks and branch on omitted sizes.
#include "../coprime-thirds/compatibility.hpp"
#include <cstdio>
#include <vector>

int read_int(int low, int high) {
    int n;
    if (std::scanf("%d",&n)!=1 || n<low || n>high)
        throw std::logic_error("invalid lower search input");
    return n;
}

int main() {
    int n=read_int(1,127);
    std::vector<std::pair<int,Bits>> edges(read_int(1,n*n));
    for (auto &[mask,edge]: edges) {
        mask=read_int(0,7);
        int size=read_int(1,3);
        for (int i=0;i<size;++i) edge|=one<<read_int(0,n-1);
        if (pop(edge)!=size) throw std::logic_error("repeated vertex");
    }
    for (int trans=1;trans<=7;++trans) {
        Compatibility search(n);
        Bits pool=(one<<n)-1;
        for (auto [mask,edge]: edges) if (!(mask&trans)) {
            if (pop(edge)==1) pool&=~edge;
            else search.forbid(edge);
        }
        struct Witness {};
        try {
            search.explore(0,pool,read_int(1,n),search.graph,
                           [](Bits, Bits) { throw Witness{}; });
            std::printf("%llu\n",search.nodes);
        } catch (Witness) {
            std::printf("0\n");
        }
    }
}
