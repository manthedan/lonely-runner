#pragma once
#include <bits/stdc++.h>
using namespace std;

// One row per reflection pair of reduced fractions. h stands for the
// inverse numerator, up to sign, so residues 0,+-h,...,+-floor(q/n)*h block.
// Denominator 1 is always blocked on a nonempty list;
// q=2 can survive on an all-odd list. Its unpaired numerator has weight 1.
struct Race {
    int n,N,k,d,cap,last;
    struct Row{int q,w;vector<int> b;};
    vector<Row> rows;
    vector<vector<int>> memberships;
    explicit Race(int count,int missing): n(count),N(3*n),k(n-1),d(missing),cap(n/2-d),last(N/(cap+1)),memberships(N+1){
        if(n<6||cap<0||d<1) throw invalid_argument("parameters");
        for(int g=1;g<=last;g++)
            for(int j=1;j<=n/2 && j*g<=N;j++) memberships[g*j].push_back(g);
        for(int q=2;q<=6*n;++q)for(int h=1;h<=q/2;++h)if(gcd(h,q)==1){
            Row r{q,q==2?1:2,{}};
            for(int j=-(q/n);j<=q/n;++j){
                int v=(j*h%q+q)%q;
                for(int x=v?v:q;x<=N;x+=q) r.b.push_back(x);
            }
            rows.push_back(move(r));
        }
    }
    bool check(const vector<int>& v) const {
        if(int(v.size())!=k || !is_sorted(v.begin(),v.end()) || adjacent_find(v.begin(),v.end())!=v.end() || v[0]<1 || v.back()>N)return false;
        int g=0;
        vector<int> c(last+1);
        for(int x:v){g=gcd(g,x);for(int a:memberships[x]) if(++c[a]>cap)return false;}
        return g==1;
    }
    int value(const vector<int>& v) const{
        vector<char> has(N+1);
        for(int x:v)has[x]=1;
        int score=0;
        for(auto &r:rows){
            bool ok=true;
            for(int x:r.b) if(has[x]){ok=false;break;}
            if(ok)score+=r.w;
        }
        return score;
    }
    void emit(string name,const vector<int>& v,int score,uint64_t nodes)const{
        if(!check(v)||value(v)!=score)throw logic_error("invalid output");
        cout<<name<<' '<<n<<' '<<d<<' '<<score<<' '<<nodes;
        for(int x:v)cout<<' '<<x;
        cout<<endl;
    }
};
