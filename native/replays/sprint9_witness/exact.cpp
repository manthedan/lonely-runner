#include "race.hpp"
using Mask=uint64_t;
static inline Mask bit(int v){return Mask(1)<<(v-1);}
static inline int sizeOf(Mask x){return __builtin_popcountll(x);}
static inline int lo(Mask x){return __builtin_ctzll(x)+1;}
struct Clause{Mask b; int weight;};
struct Exact: Race {
    vector<vector<Clause>> active;
    vector<Mask> prefix;
    uint64_t nodes=0;
    // best is an exclusive target. In the enumeration pass it stays one
    // above the smallest value, so ties are collected, including the seed.
    bool enumerate;
    vector<vector<int>> ties;
    int best;
    vector<int> answer;
    int through=0;
    Exact(int n,int d,vector<int> v,int band,bool all):Race(n,d),active(N+1),prefix(last+1),enumerate(all),answer(v){
        if(N>63||cap<1||!check(v))throw invalid_argument("initial list");
        through=band*n;
        best=value(v)+int(enumerate);
        if(through) {
            // More than the entire number of reduced trials through 6n.
            best=36*n*n+1; answer.clear();
        }
        for(int i=1;i<=N;i++)for(int g:memberships[i])prefix[g]|=bit(i);
        map<Mask,int> weights;
        for(auto&r:rows){Mask b=0;for(int i:r.b)b|=bit(i);weights[b]+=(r.q<=through ? 36*n*n+1 : r.w);}
        for(auto [b,w]:weights)active[0].push_back({b,w});
        sort(active[0].begin(),active[0].end(),[](Clause a,Clause b){
            return make_tuple(sizeOf(a.b),-a.weight,a.b)<make_tuple(sizeOf(b.b),-b.weight,b.b);
        });
        if(through){
            // Only a requirement compulsory for feasibility can imply another
            // one at no cost. Never drop an optional row due to a softer one.
            vector<Clause> keep;
            for(auto q:active[0]){
                bool implied=false;
                for(auto c:keep)if(c.weight>=36*n*n+1 && !(c.b&~q.b)){implied=true;break;}
                if(!implied)keep.push_back(q);
            }
            active[0].swap(keep);
            stable_partition(active[0].begin(),active[0].end(),[&](Clause c){
                return c.weight>=36*n*n+1;
            });
        }
        for(int j=1;j<=N;j++)active[j].resize(active[0].size());
    }
    void finish(Mask s,int score){
        if(score>=best)return;
        vector<int> v;
        while(s){v.push_back(lo(s));s&=s-1;}
        if(check(v)){
            if(enumerate) {
                if(score+1<best)ties.clear();
                ties.push_back(v);
            }
            answer=v;best=score+int(enumerate);
        }
    }
    void dfs(int depth,int len,Mask chosen,Mask free,int left,int paid){
        if(paid>=best || sizeOf(free)<left)return;
        ++nodes;
        const Clause* r=active[depth].data();
        int l=0,small=1000,heavy=0;
        Mask branch=0, packed=0;
        auto out=active[depth+1].data();
        int count=0,forced=0; Mask required=0;
        for(int i=0;i<len;i++){
            auto [b,w]=r[i]; if(b&chosen)continue;
            Mask opts=b&free;
            if(!opts){
                paid+=w;if(paid>=best)return;
                continue;
            }
            out[l++]={opts,w};
            if(!(opts&packed) && w>=2){
                packed|=opts;
                if(++count>left && paid+2*(count-left)>=best)return;
            }
            int z=sizeOf(opts);
            if(through && w>=36*n*n+1) {
                z-=100;
                if(!(opts&required)){
                    required|=opts;
                    if(++forced>left)return;
                }
            }
            if(z<small || (z==small && w>heavy)){branch=opts;heavy=w;small=z;}
        }
        if(paid+2*max(0,count-left)>=best)return;
        // Give each residual row a charge between 0 and its weight.
        // Each additional selected speed removes charge <= price, so if the
        // total exceeds the remaining budget plus price * left, prune.
        if(left>=3 && l){
            int price=2*max(1,l/(left*2));
            int budget=best-paid+price*left;
            int room[64]={}; Mask full=0;
            for(int j=0;j<l;++j){
                Mask b=out[j].b;
                if(b&full)continue;
                int give=out[j].weight;
                for(Mask a=b;a;a&=a-1)give=min(give,price-room[lo(a)]);
                budget-=give;
                if(budget<=0)return;
                for(Mask a=b;a;a&=a-1)if((room[lo(a)]+=give)==price)full|=a&-a;
            }
        }
        if(!branch)branch=free;
        // Include the first selected option, or exclude all options.
        Mask a=free;
        for(Mask j=branch;j;j&=j-1){
            Mask take=j&-j;
            a^=take;
            Mask f=a,s=chosen|take;
            for(int g:memberships[lo(take)])if(sizeOf(s&prefix[g])==cap)f&=~prefix[g];
            if(left>2)dfs(depth+1,l,s,f,left-1,paid);
            else {
                // Last two positions, remove newly covered rows in the final scan.
                int total=paid,gain[64]={};
                for(int i=0;i<l;i++)if(!(out[i].b&take)){
                    total+=out[i].weight;
                    for(Mask b=out[i].b&f;b;b&=b-1)gain[lo(b)]+=out[i].weight;
                }
                for(;f;f&=f-1)finish(s|(f&-f),total-gain[lo(f)]);
            }
        }
        if(paid+heavy<best && l)dfs(depth+1,l,chosen,a,left,paid);
    }
    void run(){
        dfs(0,int(active[0].size()),0,bit(N+1)-1,k,0);
        if(enumerate){
            sort(ties.begin(),ties.end());
            if(ties.empty()||adjacent_find(ties.begin(),ties.end())!=ties.end())throw logic_error("empty or duplicate");
            for(auto& v:ties)emit("exact",v,best-1,nodes);
        }
        else if(answer.empty()) cout<<"impossible "<<n<<" "<<d<<" -1 "<<nodes<<endl;
        else {
            if(through)for(auto& r:rows)if(r.q<=through && none_of(r.b.begin(),r.b.end(),[&](int i){return binary_search(answer.begin(),answer.end(),i);})) throw logic_error("missed cutoff");
            emit(through?"blocked":"exact",answer,best,nodes);
        }
    }
};
int main(int argc,char**argv){
    bool all=argc==2 && string(argv[1])=="all";
    int band=(argc==2 && !all)?stoi(argv[1]):0;
    if(argc>2 || (band!=0 && band!=3))return 2;
    string tag;int n,d,val;uint64_t steps;
    while(cin>>tag>>n>>d>>val>>steps){
        if(n<6||n>21||d<1||d>=n/2)return 2;
        vector<int> v(n-1);
        for(int& x:v)cin>>x;
        Exact t(n,d,v,band,all);
        t.run();
    }
}
