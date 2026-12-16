// Direct potential check on each line used in the separation argument.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
#ifdef NDEBUG
#error Run with assertions enabled
#endif
using namespace std;

struct Check {
    int p,q,n,m,N;
    vector<int> U,D,pure,L,term,P,Q;
    Check(int p,int q,int E):p(p),q(q),n(1<<p),m(n*n),N(14*q*m),
        U(m),D(m),pure(m),L(q*m),term(q*m),P(N),Q(N) {
        for(int c=0;c<m;++c){
            int a=c/n,b=c%n;
            for(int i=0;i<p;++i)if(a>>i&1){
                pure[c]|=1<<(2*i%p);
                for(int j=0;j<p;++j)if((b>>j&1)&&(i||j)&&(E>>((i+j)%p)&1)){
                    U[c]|=1<<(2*i%p);
                    D[c]|=1<<((p+j-i)%p);
                }
            }
        }
    }
    // All child pairs are subsets of the listed maximal child pair.
    template<class Op>void visit(Op f)const{
        for(int i=0;i<14;++i)for(int r=0;r<q;++r){
            int j=i<7 ? 2*i : 26-2*i;
            int t=i<7 ? (2*r)%q : (1+2*q-2*r)%q;
            for(int c=0;c<m;++c){
                int a=(i<4||i>=11)?pure[c]:U[c],b=D[c];
                if(i>=7)swap(a,b);
                int u=(i*q+r)*m+c,v=(j*q+t)*m+(n-1-a)*n+n-1-b;
                f(u,v);f(u,v+q*m);
            }
        }
    }
    void verify(int x,int y,int z){
        assert(0<=x&&x<=z&&0<=y&&y<=z&&0<z&&z<10000);
        if(q==1)assert(x==y);
        auto w=[&](int a,int r){
            int t= r%q==0?x:y;
            return (a&1)*(p-1)*t+__builtin_popcount(a>>1)*(z-t);
        };
        for(int r=0;r<q;++r)for(int c=0;c<m;++c){
            L[r*m+c]=w(c/n,r)+w(c%n,1-r)-(p-1)*z;
            term[r*m+c]=w(D[c],1-2*r);
        }
        fill(P.begin(),P.end(),0);
        for(int step=0;;++step){
            assert(step<200);
            fill(Q.begin(),Q.end(),0);
            visit([&](int u,int v){Q[v]=max(Q[v],P[u]);});
            for(int h=1;h<m;h*=2)for(int a=0;a<N;a+=2*h)
                for(int i=a;i<a+h;++i)Q[i]=max(Q[i],Q[i+h]);
            bool same=true;
            for(int i=0;i<N;++i){
                int v=max(0,L[i%(q*m)]+Q[i]);
                if(P[i]!=v)same=false;
                P[i]=v;
            }
            if(same)break;
        }
        for(int i=0;i<N;++i){
            int t=i%(q*m);
            Q[i]=P[i]-L[t];
            assert(P[i]>=0&&Q[i]>=0);
            if(i>=12*q*m)assert(P[i]<=term[t]);
        }
        for(int h=1;h<m;h*=2)for(int a=0;a<N;a+=2*h)
            for(int i=a;i<a+h;++i)assert(Q[i]>=Q[i+h]);
        visit([&](int u,int v){assert(P[u]<=Q[v]);});
    }
};
int main(){
    int rows=0,polys;
    cin>>polys;
    for(int t=0;t<polys;++t){
        int p,q,E,k;
        cin>>p>>q>>E>>k;
        assert(cin&&(p==5||p==7)&&(q==1||q*p==35)&&E>0&&E<(1<<p)&&k>0);
        Check test(p,q,E);
        while(k--){
            int x,y,z;cin>>x>>y>>z;assert(cin);
            test.verify(x,y,z);++rows;
        }
    }
    cout<<"Verified "<<rows<<" laws on "<<polys<<" line types."<<endl;
}
