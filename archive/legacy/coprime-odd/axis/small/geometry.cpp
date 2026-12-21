// Cycle bounds for rows at a simple prime 13 or 19.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using Mask = std::uint32_t;

struct Check {
    const int p, k;
    const Mask all;
    std::vector<int> size, width, idx;
    std::vector<Mask> small;

    Mask shift(Mask u, int i) const {
        return ((u << i) | (u >> (p-i))) & all;
    }

    Mask dilate(Mask u, int d) const {
        Mask v=0;
        for (int i=0; i<p; ++i) if ((u>>i)&1u)
            v |= 1u << (i*d%p);
        return v;
    }

    explicit Check(int p_) : p(p_), k(p/3), all((1u<<p)-1u),
        size(all+1), width(all+1), idx(all+1) {
        for (Mask u=1; u<=all; ++u) {
            size[u]=1+size[u&(u-1)];
            if (size[u]>k+1) continue;
            small.push_back(u);
            Mask v=u;
            for (int i=1; i<p; ++i) v=std::min(v,shift(u,i));
            for (v>>=1; v; v>>=1) ++width[u];
        }
    }

    Mask allowed(Mask marker, Mask u) const {
        Mask out=(u&1u) ? (marker&~1u) : 0u;
        for (int i=1; i<p; ++i) if ((u>>i)&1u)
            out |= shift(marker,i);
        return all^out;
    }

    bool admit(Mask u, int stage) const {
        // Larger losses are covered by the final potential cap.
        if (size[u]<=k-4) return false;
        if (stage==1) return true;
        if (size[u]==k+1 && width[u]>k) return false;
        if (width[u&~1u]>k) return false;
        return stage==2 || size[u]<3 || width[u]<=k;
    }

    void test(Mask marker, int stage) {
        const int a=stage==2 ? 8 : 5;
        std::vector<Mask> states;
        std::fill(idx.begin(),idx.end(),-1);
        for (auto u : small) if (admit(u,stage)) {
            idx[u]=int(states.size());
            states.push_back(u);
        }
        int n=int(states.size());
        std::vector<std::vector<int>> next(n);
        for (int i=0; i<n; ++i) {
            Mask r=allowed(marker,states[i]);
            if (stage==1) {
                for (Mask v=r; v; v=(v-1)&r)
                    if (idx[v]>=0) next[i].push_back(idx[v]);
            } else {
                for (int j=0; j<n; ++j)
                    if ((states[j]&~r)==0) next[i].push_back(j);
            }
        }
        std::vector<int> potential(n);
        for (int t=0; t<100; ++t) {
            bool changed=false;
            for (int i=0; i<n; ++i) {
                int best=0;
                for (int j : next[i]) best=std::max(best,potential[j]);
                int cost=100*(size[states[i]]-k)-a;
                if (potential[i]<cost+best) {
                    potential[i]=cost+best;
                    changed=true;
                }
            }
            if (!changed) break;
        }
        for (int i=0; i<n; ++i) {
            int score=100*(size[states[i]]-k)-a;
            if (potential[i]<std::max(0,score) || potential[i]>400)
                throw std::runtime_error("Cycle potential cap failed");
            for (int j : next[i])
                if (potential[i]<score+potential[j])
                    throw std::runtime_error("Cycle edge failed");
        }
    }

    void run() {
        int count[4]={};
        for (auto m : small) {
            if (!(m&1u)) continue;
            if (size[m]==k+1) {
                int best=p;
                bool first=true;
                for (int d=1; d<p; ++d) {
                    Mask b=dilate(m,d);
                    best=std::min(best,width[b]);
                    first=first && b>=m;
                }
                if (first && best>k && (p==13 || best==k+1)) {
                    test(m,1);
                    ++count[1];
                }
            }
            if (dilate(m,p-1)<m || width[m]<=k) continue;
            if (size[m]==3 && width[m&~1u]<=k) {
                test(m,2);
                ++count[2];
            }
            if (size[m]==2) {
                test(m,3);
                ++count[3];
            }
        }
        std::cout << "Cycle bounds at " << p << " passed for " << count[1]
                  << ", " << count[2] << ", " << count[3] << " markers.\n";
    }
};

int main() {
    Check(13).run();
    Check(19).run();
}
