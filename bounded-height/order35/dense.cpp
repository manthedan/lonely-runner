// Construct and verify all six large-set potential tables.
#include "project.hpp"
#include <numeric>
#include <utility>
namespace projected {
using Scores = vector<uint16_t>;
constexpr int groups=7;
using Table=array<Scores,groups>;
struct Children{
    int left,right,pure_left,pure_right;
};
struct Check {
    Space S;
    int N,total;
    vector<int> offsets,loss,cap;
    vector<Children> next;
    int role(int c)const{ return S.full?pc(c):c; }
    int complement(int c)const{ return S.classes-1-c; }
    int doubled(int c)const{ return S.full?rotate5(c,2):c; }
    int size(int c,int a)const{
        if(S.full) return 10*(a/14)+19*(a/2%7)+23*pc(c)+44*(a%2);
        return 5*(a/14)+9*(a/2%7)+12*c+22*(a%2);
    }
    // The actual D is at least one point of the returned lower frontier.
    // Compute the running minimum over smaller mask, nonunit and zero coordinates.
    void reduce(Byte *v){
        auto dim=[&](int h,int n){
            for(int i=0;i<S.types;i+=n*h)
                for(int j=i+h;j<i+n*h;++j)v[j]=min(v[j],v[j-h]);
        };
        dim(1,2);dim(2,7);
        if(S.full)for(int h=14;h<S.types;h*=2)dim(h,2);
        else dim(14,5);
    }
    bool dominated(const Byte *v,int j)const{
        if(j%2 && v[j-1]<=v[j])return true;
        if(j/2%7 && v[j-2]<=v[j])return true;
        if(!S.full)return j>=14 && v[j-14]<=v[j];
        for(int k=14;k<S.types;k*=2)if(j/k%2 && v[j-k]<=v[j])return true;
        return false;
    }
    void block(int k,vector<Byte>& raw){
        auto [ma,mb]=S.blocks[k];
        for(int a=0;a<size1;++a)for(int b=0;b<size1;++b){
            int state=S.index(ma,mb,a,b);
            loss[state]=size(ma,a)+size(mb,b)-total;
            int n=b/14, f=b/2%7, g=role(mb), h=b%2;
            // If more than two partners have compatible types no element
            // is lost. Otherwise fixing a partner loses at most two.
            auto keep=[&](int x,int partners){
                if(!partners)return 0;
                if(S.full||partners>2)return x;
                return max(0,x-2);
            };
            int au=keep(a/14,n+f+g+h),af=keep(a/2%7,n+g),ah=keep(a%2,n);
            int am=S.full?(n+f?doubled(ma):0):keep(ma,n+f);
            int u=14*au+2*af+ah;
            offsets[state]=next.size();
            Byte *v=&raw[(a*size1+b)*S.types];
            reduce(v);
            for(int j=0;j<S.types;++j)if(v[j]<25&&!dominated(v,j)){
                int dm=j/14, d=14*v[j]+j%14;
                cap[state]=min(cap[state],size(dm,d));
                auto child=[&](int x,int y,int r,int s){
                    return S.index(complement(x),complement(y),size1-1-r,size1-1-s);
                };
                next.push_back({child(am,dm,u,d),child(dm,am,d,u),
                                child(doubled(ma),dm,a,d),child(dm,doubled(ma),d,a)});
            }
            assert((int)next.size()>offsets[state]);
        }
    }
    explicit Check(const string& s):S(s=="00000",s),N(area*S.blocks.size()),total(S.full?490:244),
        offsets(N+1),loss(N),cap(N,total){
        assert(size(S.classes-1,size1-1)==total);
    }
    void generate(){
        next.reserve(S.full?40000000:11000000);
        vector<Byte> raw;
        for(int i=0;i<(int)S.blocks.size();++i){
            S.enumerate(i,raw);
            block(i,raw);
        }
        offsets[N]=next.size();
        cout<<"  states per group "<<N<<", frontier records "<<next.size()<<endl;
    }
    // Map J(A,B) to max J(C,D) over componentwise supersets. Both masks
    // may be simultaneously dilated in the full case.
    void close(Scores &z)const{
        vector<int> order(S.blocks.size());
        iota(order.begin(),order.end(),0);
        auto height=[&](int i){auto [a,b]=S.blocks[i];return role(a)+role(b);};
        sort(order.begin(),order.end(),[&](int i,int j){return height(i)>height(j);});
        for(int idx:order){
            auto [x,y]=S.blocks[idx];
            auto v=z.data()+idx*area;
            auto raise=[&](int a,int b){
                auto u=z.data()+S.index(a,b,0,0);
                for(int j=0;j<area;++j)v[j]=max(v[j],u[j]);
            };
            if(S.full){
                for(int h=1;h<16;h*=2){
                    if(!(x&h))raise(x+h,y);
                    if(!(y&h))raise(x,y+h);
                }
            }else{
                if(x<4)raise(x+1,y);
                if(y<4)raise(x,y+1);
            }
            int step=1;
            for(int len:{2,7,25,2,7,25}){
                for(int i=0;i<area;i+=len*step)for(int j=len-1;j>0;--j){
                    int b=i+(j-1)*step;
                    for(int k=b;k<b+step;++k)v[k]=max(v[k],v[k+step]);
                }
                step*=len;
            }
        }
    }
    // Group k contains bins 2k and 2k+1. Each bin targets one entire group.
    template<class Op>void visit(Op f)const{
        for(int s=0;s<N;++s)for(int r=offsets[s];r<offsets[s+1];++r){
            auto [l,h,u,v]=next[r];
            for(int i=0;i<14;++i){
                int j=i<7?i:13-i;
                int t=i<4?u:i<7?l:i<11?h:v;
                f(i/2,s,j,t);
            }
        }
    }
    void run()const{
        Table P,Q;
        for(auto &t:P)t.resize(N);
        int iter=0;
        for(;;){
            assert(++iter<100);
            for(auto &t:Q)t.assign(N,0);
            visit([&](int g,int s,int k,int t){Q[k][t]=max(Q[k][t],P[g][s]);});
            int changes=0;
            for(int g=0;g<groups;++g){
                close(Q[g]);
                for(int s=0;s<N;++s){
                    int v=max(0,Q[g][s]+loss[s]);
                    assert(v>=P[g][s] && v<=65000);
                    if(v>P[g][s]){P[g][s]=v;++changes;}
                }
            }
            if(!changes)break;
        }
        // Verify the finite obligations on the resulting table.
        for(int s=0;s<N;++s)assert(P[6][s]<=cap[s]);
        for(int g=0;g<groups;++g){
            for(int s=0;s<N;++s){
                int v=P[g][s]-loss[s];
                assert(v>=0&&v<=65535);
                Q[g][s]=v;
            }
            auto raised=Q[g];close(raised);assert(raised==Q[g]);
        }
        visit([&](int g,int s,int k,int t){assert(P[g][s]<=Q[k][t]);});
        cout<<"  verified in "<<iter<<" passes"<<endl;
    }
};
} // namespace projected
int main(){
    for(auto s:{"00000","20000","02000","11000","01100","01001"}){
        std::cout<<"Omissions by residue modulo five "<<s<<std::endl;
        projected::Check C(s);C.generate();C.run();
    }
}
