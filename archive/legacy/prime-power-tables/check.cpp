// Independent finite checks. Enumerate only the first two sections and
// optimize over the third, with every minimizer retained at odd excess.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <utility>
#include <vector>
#ifdef NDEBUG
#error Enable assertions for these checks
#endif
using namespace std;
using List=vector<int>;
using Count=uint64_t;
namespace {
int mod(int x,int n){return (x%n+n)%n;}
List transform_list(const List &a,int step,int shift,int q){
    List b;
    for(int x:a)b.push_back(mod(step*x+shift,q));
    sort(b.begin(),b.end());
    return b;
}
bool canonical(const List &a,int q,int d=1){
    for(int x:a)if(transform_list(a,d,-d*x,q)<a)return false;
    return true;
}

int center(int p,int n,const List &a,bool require=false){
    int m=a.size(),q=p*n;
    assert(m);
    if(n==1)return (p==2?2:1)*a[0];
    vector<List> child(p);
    for(int x:a)child[x%p].push_back(x/p);
    int hi=0,lo=m,top=0,sum=0;
    for(int i=0;i<p;i++){
        int k=child[i].size();
        if(k>hi)hi=k,top=i;
        lo=min(lo,k);
        sum+=i*k;
    }
    if(require)assert(hi-lo<=1);
    if(hi==lo){
        int z=(p==2?1:(p-1)/2);
        for(auto &u:child)z+=center(p,n/p,u);
        return z%(p==2?4:p);
    }
    if(p==2 && hi-lo==1)return 2*((top+m/2)%2);
    if(p!=2 && m%p){
        for(int x=0;x<p;x++)if((x*m-sum)%p==0)return x;
        assert(false);
    }
    for(int x:a)if(canonical(transform_list(a,1,-x,q),q))
        return p==2?(m-1+2*x)%4:x%p;
    assert(false);
    return -1;
}

struct Search{
    int p,n,q;
    vector<List> first[10],second[10];
    array<int,50> freq{};
    array<int,10> cost{};
    Count pairs=0, sizes=0, triples=0;
    bool seen[10][10][10]{};
    List units;
    Search(int p,int n):p(p),n(n),q(p*n){
        assert(n<=9 && q<=50);
        for(int d=1;d<q;d++)if(gcd(d,q)==1)units.push_back(d);
    }
    void generate(List &a,int pos){
        if(pos==n){
            List v(a.begin(),a.end());
            sort(v.begin(),v.end());
            if(!canonical(v,q))return;
            second[v.size()].push_back(v);
            for(int d:units)if(!canonical(v,q,d))return;
            first[v.size()].push_back(v);
            return;
        }
        for(int x=pos;x<q;x+=n){
            a.push_back(x);
            generate(a,pos+1);
            a.pop_back();
        }
        generate(a,pos+1);
    }
    int start(const List &a,int d){
        for(int x:a){
            bool ok=true;
            for(int i=1;i<(int)a.size();i++)if(find(a.begin(),a.end(),(x+i*d)%q)==a.end()){ok=false;break;}
            if(ok)return x;
        }
        return -1;
    }
    bool aligned(const List &a,const List &b,const List &c){
        if(a.size()==1)return true;
        for(int d:units){
            int x=start(a,d);if(x<0)continue;
            int y=start(b,d);if(y<0)continue;
            int z=start(c,d);if(z<0)continue;
            if((x+y+z+d*((a.size()+b.size()+c.size()-3)/2))%q==0)return true;
        }
        return false;
    }
    void check_triple(const List &a,const List &b,const List &c){
        ++triples;
        assert(aligned(a,b,c));
        for(int d:units){
            int z=0;
            for(auto v:{&a,&b,&c})z+=center(p,n,transform_list(*v,d,0,q),true);
            assert(z%(p==2?4:p)==0);
        }
    }
    void ties(const List &a,const List &b,List &c,int i,int left,int cut){
        if(left<0||left>n-i)return;
        if(i==n){check_triple(a,b,c);return;}
        if(cost[i]>=cut)ties(a,b,c,i+1,left,cut);
        if(cost[i]>cut || !left)return;
        int best=0;
        for(int x=i;x<q;x+=n)best=max(best,freq[x]);
        for(int x=i;x<q;x+=n)if(freq[x]==best){
            c.push_back(x);
            ties(a,b,c,i+1,left-1,cut);
            c.pop_back();
        }
    }
    void event(const List &a,const List &b){
        ++pairs;
        int x=a.size(),y=b.size();
        freq.fill(0);
        for(int v:a)for(int w:b)freq[mod(-v-w,q)]++;
        for(int i=0;i<n;i++){
            int total=0,best=0;
            for(int z=i;z<q;z+=n){
                total+=freq[z];
                best=max(best,freq[z]);
            }
            cost[i]=total-best;
        }
        auto order=cost;
        for(int i=1;i<n;++i)for(int j=i;j>0 && order[j]<order[j-1];--j)
            swap(order[j],order[j-1]);
        int value=0;
        for(int z=1;z<=n;++z){
            value+=order[z-1];
            int s=x+y+z-2*n;
            if(z<y||s<=0)continue;
            ++sizes;
            assert(value>=s*s/4);
            if(value==s*s/4){
                seen[x][y][z]=true;
                if(s%2){
                    List c;
                    ties(a,b,c,0,z,order[z-1]);
                }
            }
        }
    }
    void run(){
        List a{0};
        generate(a,1);
        for(int i=1;i<=n;i++)for(int j=i;j<=n;j++)if(i+j>n){
            for(auto &u:first[i])for(auto &v:second[j])event(u,v);
            for(int k=j;k<=n;k++)if(i+j+k>2*n)assert(seen[i][j][k]);
        }
        cout<<"Order "<<n<<" pairs "<<pairs<<" sizes "<<sizes
            <<" odd equality triples "<<triples<<endl;
    }
};
}
int main(){
    for(auto [p,n]:vector<pair<int,int>>{{2,2},{3,3},{2,4},{5,5},{7,7},{2,8},{3,9}})
        Search(p,n).run();
}
