// Optimize the output separately at each residue for every input pair.
// Counts refer to normalized inputs. See README for the normalizations.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
#ifdef NDEBUG
#error Compile with assertions enabled
#endif

namespace {
constexpr int max_q=100;
using Table=std::array<int,12>;
using Counts=std::array<int,max_q>;

int mod(int a,int n) {return (a%n+n)%n;}

struct Search {
    int m,q,r;
    std::vector<Table> words;
    std::vector<int> units;
    Search(int base,int order): m(base),q(order),r(q/m) {
        assert(q<=max_q && q%m==0 && m<=int(Table{}.size()));
        for (int d=1;d<q;++d) if (std::gcd(d,q)==1) units.push_back(d);
        Table a{};
        generate(a,1);
    }

    // Both inputs may be translated independently, translating the output
    // by their sum. Include 0 in each, and reduce only the first further.
    void generate(Table& a,int pos) {
        if (pos==m) {words.push_back(a);return;}
        for (int x=pos;x<q;x+=m) {a[pos]=x;generate(a,pos+1);}
    }
    bool canonical(const Table& a) const {
        for (int d:units) for (int j=0;j<m;++j) {
            Table b{};
            for(int i=0;i<m;++i) {
                int x=mod((a[i]-a[j])*d,q);
                b[x%m]=x;
            }
            if (b<a) return false;
        }
        return true;
    }

    // List the possible starts at each step. No step is presumed a unit
    // modulo q, since q can have extra prime divisors.
    std::vector<std::pair<int,int>> progressions(const Table& a) const {
        std::vector<std::pair<int,int>> out;
        for (int j=0;j<m;++j) for (int d=1;d<q;++d) if (std::gcd(d,m)==1) {
            bool ok=true;
            for (int i=1;i<m;++i) {
                int x=(a[j]+d*i)%q;
                if (a[x%m]!=x) {ok=false;break;}
            }
            if (ok) out.emplace_back(a[j],d);
        }
        return out;
    }

    void check_extrema(const Table& a,const Table& b,const Counts& freq,
                       const Counts& peak, long long choices) const {
        auto first=progressions(a),second=progressions(b);
        std::vector<Table> optimal;
        for (auto [x,d]:first) for (auto [y,e]:second) if (d==e) {
            for (int s=(m-1)/2;s<=m/2;++s) {
                Table c{};
                for (int i=0;i<m;++i) {
                    int z=(x+y+(i+s)*d)%q;
                    assert(freq[z]==peak[z%m]);
                    c[z%m]=z;
                }
                if (std::find(optimal.begin(),optimal.end(),c)==optimal.end())
                    optimal.push_back(c);
            }
        }
        assert((long long)optimal.size()==choices);
    }

    void run() const {
        int h=1;
        for (int i=1;i<=m;++i) if (m%i==0 && std::gcd(i,r)==1) h=i;
        int d=m/h;
        int target=h*h*((d*d)/4);
        std::uint64_t trials=0,extreme=0,third=0;
        for (const Table& a:words) if (canonical(a)) {
            for (const Table& b:words) {
                ++trials;
                Counts freq{},peak{};
                for (int i=0;i<m;++i) for (int j=0;j<m;++j) {
                    int x=a[i]+b[j];
                    if (x>=q) x-=q;
                    ++freq[x];
                }
                long long choices=1;
                int successes=0;
                for (int i=0;i<m;++i) {
                    int cnt=0;
                    for (int x=i;x<q;x+=m) {
                        if (freq[x]>peak[i]) {peak[i]=freq[x];cnt=0;}
                        if (freq[x]==peak[i]) ++cnt;
                    }
                    choices*=cnt;
                    successes+=peak[i];
                }
                int errors=m*m-successes;
                assert(errors>=target);
                if (errors==target) {
                    ++extreme;
                    third+=choices;
                    if (h==1) check_extrema(a,b,freq,peak,choices);
                }
            }
        }
        assert(extreme>0);
        std::cout<<"Base "<<m<<" order "<<q<<" pairs "<<trials<<" minimum "<<target
                 <<" optimal pairs "<<extreme<<" triples "<<third<<"\n"<<std::flush;
    }
};
}

int main() {
    for (int m=2;m<=7;++m) Search(m,m*m).run();
    for (auto [m,q]:std::vector<std::pair<int,int>>{
             {3,18},{4,8},{4,24},{5,50},{6,12},{6,18},{6,24},
             {8,16},{9,27},{10,20},{12,24}}) Search(m,q).run();
}
