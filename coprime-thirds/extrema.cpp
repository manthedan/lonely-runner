// Exhaustive finite tests only. Every hyperedge is generated from the definition.
// Build with a compiler supporting unsigned __int128, e.g. GCC or Clang.
#include <algorithm>
#include "compatibility.hpp"
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
struct Test : Compatibility {
    int n, target;
    Bits all;
    vector<Bits> claimed, seen;

    template<class Pred> void pattern(Pred use) {
        Bits answer=0;
        for (int i=0;i<n;++i)
            if (use(i)) answer|=one<<i;
        claimed.push_back(answer);
    }
    explicit Test(int order):Compatibility(order),n(order),all((one<<n)-1) {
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
        for (int x=0;x<n;++x)
            for (int y=0;y<n;++y) if (gcd(gcd(x,y),n)==1) {
                Bits mask=(one<<x)|(one<<y)|(one<<((x+y)%n));
                if (pop(mask)<2) throw logic_error("singleton edge");
                forbid(mask);
                for (Bits c: claimed) if ((c&mask)==mask)
                    throw logic_error("claimed example contains a primitive sum");
            }
    }
    void check() {
        explore(0,all,target,graph,[&](Bits chosen, Bits pool) {
            if (pool) throw logic_error("larger set found");
            seen.push_back(chosen);
        });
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
