// Finite induction step for partial addition tables at powers of five.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#ifdef NDEBUG
#error Run with assertions enabled.
#endif
using Mask=std::uint32_t;
using Row=std::array<int,16>;
using Shape=std::array<int,5>;
constexpr int mod(int v) { return ((v%5)+5)%5; }
constexpr int inv[5]={0,1,3,2,4};
constexpr int f(int v) { return v<0 ? 0 : v*v/4; }
long long candidates=0, reductions=0, feasible=0, odd=0;
std::array<Row,25> line;

// Echelon form, last column is the constant in an equation equal to zero.
struct System {
    std::array<Row,15> basis{};
    bool reduce(Row r, bool add=false) {
        for(int i=0;i<15;++i) if (r[i]) {
            if (!basis[i][i]) {
                if (!add) return false;
                int v=inv[r[i]];
                for(int j=i;j<=15;++j) basis[i][j]=v*r[j]%5;
                return true;
            }
            int v=5-r[i];
            for(int j=i;j<=15;++j) r[j]=(r[j]+v*basis[i][j])%5;
        }
        return !r[15];
    }
};

void subsets(Mask all, Mask left, Mask erased, int count, bool require, const Row& goal, bool known) {
    if (count) {
        while (std::popcount(left)>=count) {
            Mask bit=left&-left;
            left^=bit;
            subsets(all,left,erased|bit,count-1,require,goal,known);
        }
        return;
    }
    ++reductions;
    System sys;
    for (Mask keep=all^erased; keep; keep&=keep-1)
        if (!sys.reduce(line[std::countr_zero(keep)],true)) return;
    ++feasible;
    // None of the erased equations may hold together with the others.
    for (Mask x=erased; x; x&=x-1) {
        System test=sys;
        assert(!test.reduce(line[std::countr_zero(x)],true));
    }
    if (require) {
        ++odd;
        assert(known && sys.reduce(goal));
    }
}

bool color(Shape a, int offset, Row& goal) {
    int v=0, total=0;
    for (int i=0;i<5;++i) {
        int x=(a[i]-a[0])/5;
        total+=x;
        v+=x*i;
    }
    if (mod(total)) {
        goal[15]=mod(goal[15]+v*inv[mod(total)]);
        return true;
    }
    if (a!=Shape{}) return false;
    for (int i=0;i<5;++i) goal[offset+i]=1;
    goal[15]=mod(goal[15]+2);
    return true;
}

int row_min(int sum) {
    if (sum<0) return 0;
    return (5-sum%5)*f(sum/5)+(sum%5)*f(sum/5+1);
}

std::vector<Shape> shapes(int s) {
    std::vector<Shape> out;
    for (int code=0;code<6*6*6*6*6;++code) {
        Shape a;
        int total=0,v=code;
        for (int& x:a) {x=v%6;v/=6;total+=x;}
        if (*std::min_element(a.begin(),a.end())!=0) continue;
        int loss=0;
        for (int& x:a) {x=5*x-total;loss+=row_min(s+x);}
        if (loss<=f(s)) out.push_back(a);
    }
    return out;
}

void check(int s) {
    auto list=shapes(s);
    for (const Shape& a:list) for (const Shape& b:list) for (const Shape& c:list) {
        if ((s+a[0]+b[0]+c[0])%5) continue;
        int budget=f(s);
        Mask all=0;
        for (int i=0;i<5;++i) for (int j=0;j<5;++j) {
            int k=mod(-i-j);
            int t=(s+a[i]+b[j]+c[k])/5;
            budget-=f(t);
            if (t>0 && t%2) all|=1u<<(5*i+j);
        }
        if (budget<0) continue;
        ++candidates;
        assert(budget<=std::popcount(all));
        Row goal{};
        bool known=color(a,0,goal) && color(b,5,goal) && color(c,10,goal);
        subsets(all,all,0,budget,s%2,goal,known);
    }
}
int main() {
    for(int i=0;i<5;++i) for(int j=0;j<5;++j) {
        int k=mod(-i-j);
        Row& r=line[5*i+j];
        r[i]=r[5+j]=r[10+k]=1;
        r[15]=(i+j+k)/5;
    }
    for (int s=1;s<=69;++s) check(s);
    std::cout<<"Ordered profiles "<<candidates<<" linear systems "<<reductions
             <<" consistent "<<feasible<<" odd implications "<<odd<<"\n";
}
