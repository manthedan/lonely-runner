// Exact rational replay for the nonlinear ten-slot estimate.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <limits>
#include <utility>
#include <vector>

#ifdef NDEBUG
#error "Assertions required"
#endif

using namespace std;
using Count = uint64_t;
using Point = array<int,10>;
using Priority = array<int,7>;
using Total = array<Count,4>;

constexpr int unit = 100000;
constexpr int slots = 1024;
constexpr int infinity_cost = 1 << 29;
constexpr int target = 167490; // .83745 times 2*unit

// Bounds for every accumulated total, before a possible final doubling.
// The rounded distances are positive and below unit.
constexpr Count max_cells = 3628800ULL * 7996928;
static_assert(max_cells <= numeric_limits<Count>::max() / (4*unit));

Count twice(Count z) {
    assert(z <= numeric_limits<Count>::max()/2);
    return 2*z;
}

int bits(int n) {
    int count = 0;
    for (; n; n &= n-1) ++count;
    return count;
}

int reverse_word(int s) {
    int y = 0;
    for (int i=0; i<7; i++) y = y*2 + ((s>>i)&1);
    return y;
}

int canonical(int s) {
    int t = reverse_word(s);
    return min({s,t,127-s,127-t});
}

void display(const char *name, Count value, Count mass) {
    cout << name << " " << value << " / " << twice(mass)*unit << endl;
    assert(value < mass*target);
}

// Cost times 1024 plus a minimizing mask, with the least mask preferred.
// Skip any gap marked in skip.
int optimum(const Point& x, int word, int skip=0) {
    int best[5] = {0,infinity_cost,infinity_cost,infinity_cost,infinity_cost};
    for (int g=0; g<7; g++) if (!(skip>>g&1)) {
        for (int j=0; j<4; j++) {
            int i=g+j;
            int cost=(word>>g&1)? unit-x[i] : x[i];
            best[j+1]=min(best[j+1],best[j]+slots*cost+(1<<i));
        }
    }
    return best[4];
}

// Test the plain rank partition, or refine a small number of its cases
// by splitting at the midpoint.
struct Case {
    int word,other;
    Count raw=0;
    Count chosen=0;
    array<Total,slots> dist{};

    void add(const Point& x, int candidate, int base, Count weight) {
        raw += weight*base;
        int cost = candidate / slots;
        if (7*cost >= 8*base) {
            chosen += weight*base;
            return;
        }
        chosen += weight*cost;
        int mask = candidate % slots;
        auto& row = dist[mask];
        int j=0;
        for (int i=0; i<10; i++) if (mask>>i&1) {
            row[j] += weight * ((word>>(i-j)&1)?unit-x[i]:x[i]);
            ++j;
        }
    }

    Count bound() const {
        Count sum=0;
        for (auto& row:dist) sum += *min_element(row.begin(),row.end());
        return twice(chosen)-sum;
    }
};

struct Plain {
    vector<pair<int,int>> pairs;
    vector<Count> val;
    vector<Case> small;
    Count mass=0;

    Plain() {
        for(int s=0;s<128;s++) if(s==canonical(s)) {
            if(s!=7 && s!=30) small.push_back(Case{s,s});
            for(int t=s+1;t<128;t++) if(s<=canonical(t)) {
                int h=bits(s^t);
                if(h==1) {
                    if((s==3 && t==7) || (s==7 && t==15))continue;
                    small.push_back(Case{s,t});
                } else if(h<7) pairs.emplace_back(s,t);
            }
        }
        val.resize(pairs.size());
    }
    void test(Point x) {
        do {
            ++mass;
            int best[128];
            for(int s=0;s<128;s++)best[s]=optimum(x,s);
            for(size_t i=0;i<pairs.size();i++) {
                auto [s,t]=pairs[i];
                val[i]+=min(best[s],best[t])/slots;
            }
            for(auto& z:small) {
                int s=z.word,t=z.other;
                int candidate=s==t ? best[s] : optimum(x,s,s^t);
                z.add(x,candidate,min(best[s],best[t])/slots,1);
            }
        } while(next_permutation(x.begin(),x.end()));
        assert(mass==3628800);
        cout << pairs.size() << " pair tests, " << small.size() << " grouped tests" << endl;
        display("plain pair maximum",twice(*max_element(val.begin(),val.end())),mass);
        Count single=0,paired=0;
        for(auto& z:small) {
            Count& q=z.word==z.other?single:paired;
            q=max(q,z.bound());
        }
        display("plain single maximum",single,mass);
        display("plain variable-gap maximum",paired,mass);
    }
};

struct Mask {
    array<int,4> at{},gap{},bit{};
    int count=0;
    int reps=0;
    bool variable=false;

    explicit Mask(int subset) {
        for(int i=0,j=0;i<10;i++)if(subset>>i&1) {
            at[j]=i;
            gap[j]=i-j;
            bit[j]=(120>>gap[j])&1;
            if(gap[j]==3)variable=true;
            j++;
        }
        for(int j=0;j<4;j++) {
            // In a repeated gap use the first occurrence for bit one
            // and the last occurrence for bit zero.
            bool head=(j==0 || gap[j-1]!=gap[j]);
            bool tail=(j==3 || gap[j+1]!=gap[j]);
            if(bit[j]?head:tail) {
                reps|=1<<j;
                ++count;
            }
        }
    }
};

constexpr int cases=14;
constexpr array<int,5> seconds={0,1,4,5,6};

struct Choice {
    array<int,cases> score{},pick{};
    Choice(int single,int paired) {
        pick.fill(-1);
        for(int h=0;h<cases;h++)score[h]=24*(h<7?single:paired);
    }

    void update(int h,int value,int candidate) {
        if(value<score[h]) {
            score[h]=value;
            pick[h]=candidate;
        }
    }
};

struct Split {
    Case single{30,30},paired{3,7};
    vector<Mask> masks;
    array<array<Total,210>,cases> distances{};
    array<Count,cases> selected{};
    Count mass=0;

    Split() {
        for(int m=0;m<slots;m++)if(bits(m)==4)masks.emplace_back(m);
        assert(masks.size()==210);
    }

    void add(const Point& x,Count weight) {
        int a=optimum(x,3),b=optimum(x,7),c=optimum(x,30);
        single.add(x,c,c/slots,weight);
        paired.add(x,optimum(x,3,4),min(a,b)/slots,weight);

        int one=optimum(x,120)/slots;
        int two=min(one,optimum(x,112)/slots);
        Choice choice(one,two);
        for(int m=0;m<210;m++) {
            const Mask& t=masks[m];
            int cost=0,dist[4];
            for(int j=0;j<4;j++) {
                int y=x[t.at[j]];
                dist[j]=t.bit[j]?unit-y:y;
                cost+=dist[j];
            }
            // Beyond this cutoff even the largest discount cannot
            // improve either of the two ordinary costs.
            if(2*cost>=2*one+unit)continue;
            int sum=0,largest=0;
            for(int j=0;j<4;j++)if(t.reps>>j&1) {
                sum+=dist[j];
                largest=max(largest,dist[j]);
            }
            if(2*cost>=2*one+largest)continue;
            int score[7];
            fill(score,score+7,24*cost-(12/t.count)*sum);
            bool contains2=false;
            for(int j=0;j<4;j++)if(t.reps>>j&1) {
                score[t.gap[j]]=24*cost-12*dist[j];
                if(t.gap[j]==2)contains2=true;
            }
            for(int g=0;g<7;g++)choice.update(g,score[g],m);
            if(t.variable)continue;
            for(int g=0;g<2;g++)choice.update(7+g,score[g],m);
            for(int h=0;h<5;h++)
                choice.update(9+h,score[contains2?2:seconds[h]],m);
        }
        for(int h=0;h<cases;h++) {
            int m=choice.pick[h];
            if(m<0) {
                selected[h]+=weight*(h<7?one:two);
                continue;
            }
            const Mask& t=masks[m];
            for(int j=0;j<4;j++) {
                int y=x[t.at[j]];
                Count cost=weight*(t.bit[j]?unit-y:y);
                selected[h]+=cost;
                distances[h][m][j]+=cost;
            }
        }
    }

    void test(Point x,Count weight) {
        do {
            assert(mass+weight<=max_cells);
            mass+=weight;
            add(x,weight);
        } while(next_permutation(x.begin(),x.end()));
    }

    Count bound(int h,const Priority& order) const {
        Count discount=0;
        for(int m=0;m<210;m++) {
            const Mask& t=masks[m];
            int i=-1;
            for(int j=0;j<4;j++)if(t.reps>>j&1)
                if(i<0 || order[t.gap[j]]<order[t.gap[i]])i=j;
            discount+=distances[h][m][i];
        }
        return twice(selected[h])-discount;
    }

    void finish() const {
        assert(mass==max_cells);
        display("split single 30",single.bound(),mass);
        display("split pair 3,7",paired.bound(),mass);
        Priority seq={0,1,2,3,4,5,6},order{};
        array<Count,cases> maxima{};
        array<int,cases> tested{};
        do {
            for(int i=0;i<7;i++)order[seq[i]]=i;
            int h=seq[0];
            maxima[h]=max(maxima[h],bound(h,order));
            ++tested[h];
            // Put the variable gap last and use reversal-complement
            // symmetry to take the first gap in the lower half.
            if(seq[6]!=3 || seq[0]>2)continue;
            h=7+seq[0];
            if(seq[0]==2) {
                h=9+(find(seconds.begin(),seconds.end(),seq[1])-seconds.begin());
                assert(h<cases);
            }
            maxima[h]=max(maxima[h],bound(h,order));
            ++tested[h];
        } while(next_permutation(seq.begin(),seq.end()));
        for(int h=0;h<cases;h++)assert(tested[h]==(h<7?720:(h<9?120:24)));
        display("oriented single maximum",*max_element(maxima.begin(),maxima.begin()+7),mass);
        display("oriented pair maximum",*max_element(maxima.begin()+7,maxima.end()),mass);
    }
};

Point next_table() {
    Point x{};
    for(auto& v:x) {
        cin>>v;
        assert(cin && 0<v && v<unit);
    }
    for(int i=1;i<10;i++)assert(x[i-1]<x[i]);
    return x;
}

int main() {
    Plain().test(next_table());
    Split split;
    for(int i=1;i<10;i++) {
        Count weight=0;
        cin>>weight;
        assert(cin && weight>0 && weight<4000000);
        split.test(next_table(),weight);
    }
    split.finish();
}
