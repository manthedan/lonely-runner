// Independent check of the full middle interval, via dynamic programming.
// No use of the closed form histogram update or the primary totient sieve.
#include <algorithm>
#include <cstdint>
#include <vector>
#include <iostream>
using namespace std;
using I=int64_t;
int main(){
    const int last=199999999, N=last/2;
    vector<int> phi(N/2+1,0), primes;
    vector<unsigned char> w(N/2+1,0);
    phi[0]=1;
    // Odd-only linear sieve, adjoining the least prime factor exactly once.
    for(int i=3;i<=N;i+=2){
        if(!phi[i/2]){phi[i/2]=i-1; w[i/2]=1; primes.push_back(i);}
        for(int p:primes){
            I j=I(p)*i;
            if(j>N)break;
            int fresh=(i%p!=0);
            phi[j/2]=phi[i/2]*(p-fresh);
            w[j/2]=w[i/2]+fresh;
            if(!fresh)break;
        }
    }
    int blocks=0;
    for(int L=5001;L<=last;){
        int U=min(last,(6*L)/5);
        vector<int> diff(U/2+1,0);
        for(int y=1;y<=U/2;y+=2){
            I v=phi[y/2], d=I(1)<<w[y/2];
            I R=max(v,(((L-y)*v+y-1)/y-d+3)/3);
            I J=((3*I(L)*v+8*y-1)/(8*y)-2*d+3)/3;
            // b keeps chain order, a will contain sorted thresholds.
            // At most 27 positions since y >= 1 and U/2 < 2^27.
            int a[32],b[32];
            a[0]=b[0]=R;
            int k=1;
            for(int x=2*y;x<=U/2;x*=2){
                a[k]=b[k]=min(R,max(J,v));++k;v*=2;
            }
            sort(a,a+k);
            int prev=0;
            for(int i=0;i<k;++i){
                if(i && a[i]==a[i-1])continue;
                // Maximum independent set for this threshold. Before adding
                // a vertex, skip is the optimum without the preceding vertex.
                int skip=0,best=0;
                for(int m=0;m<k;++m){
                    int next=max(best,skip+(b[m]<=a[i]));
                    skip=best;best=next;
                }
                diff[a[i]]+=best-prev;
                prev=best;
            }
        }
        I cap=0,worst=-I(500)*U,at=-1;
        for(int t=0;t<=U/2;++t)if(diff[t]){
            cap+=diff[t];
            I val=500*cap-499*I(t);
            if(val>0)return 1;
            if(val>worst){worst=val;at=t;}
        }
        cout<<L<<' '<<U<<' '<<cap<<' '<<worst<<' '<<at<<endl;
        L=U+1;
        ++blocks;
    }
    cout<<"PASS 5001 "<<last<<" "<<blocks<<endl;
}
