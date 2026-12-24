"""Wave 72D. Unit tenths and the normalized tripling map on eight lights."""
from os import environ
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory


KERNEL = r"""
#include <algorithm>
#include <array>
#include <atomic>
#include <climits>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <stdexcept>
#include <thread>
#include <vector>
using namespace std;
using U=unsigned;
using L=long long;
using B=array<U,10>;
B b[2][300];
int w[300],z[300];
using Word=uint64_t;
vector<Word> P[1<<20];
Word two(U m,U n){
    return ((m>>3)&1048575)|(Word((n>>3)&1048575)<<20);
}
// Phase cell [z,z+span]/d. One mask per multiplier, digit i adds iw/25.
B cell(int w,int z,int h,int span=2,int d=50){
    B r{};
    for(int n=1;n<=9;n++)
    for(int i=0;i<25;i++){
        int a=(n*z+20*d+i*w*(d/25)+(d/2)*(1-n)*h)%d;
        if(d<=10*a && 10*(a+span*n)<=9*d)r[n]|=1u<<i;
    }
    return r;
}
using A=array<int,8>;
using T=array<int,5>;
using Q=array<int,2>;
int cen(int a){return min(a%25,25-a%25);}
// The mover is assigned after normalization. Any unit can be the anchor.
set<A> orbit(A v){
    set<A> out;
    for(int i:v)if(i%5){
        int r=1;while(r*i%25!=1)r++;
        A a;
        for(int j=0;j<8;j++)a[j]=cen(v[j]*r);
        sort(a.begin(),a.end());out.insert(a);
    }
    return out;
}
set<A> universe;
void gen(A a={},int k=1){
    a[0]=1;
    if(k==8){
        if(count_if(a.begin(),a.end(),[](int i){return i%5!=0;})>=5 && *orbit(a).begin()==a)universe.insert(a);
        return;
    }
    for(int i=a[k-1];i<=12;i++){a[k]=i;gen(a,k+1);}
}
map<T,vector<Q>> groups;
void greedy(){
    gen();
    if(universe.size()!=7035)throw logic_error("orbit count");
    // Choose one representative split per orbit. The ratio only orders the work.
    const auto original=universe;
    map<T,map<A,Q>> options;
    for(auto a:universe)for(auto r:orbit(a))for(int i=1;i<8;i++)for(int j=i+1;j<8;j++){
        T t;int s=0;
        for(int h=1;h<8;h++)if(h!=i&&h!=j)t[s++]=r[h];
        options[t][a]={r[i],r[j]};
    }
    map<T,L> cost;
    for(auto &p:options){
        L c=1;int l=0,d=0;
        for(int a:p.first){
            if(a!=l)l=a,d=0;
            c=c*(25+d)/(d+1);d++;
        }
        cost[p.first]=c;
    }
    L total=0;
    while(!universe.empty()){
        T best{}; L n=0,c=1;
        for(auto& [t,m]:options){
            L u=m.size();
            if(u*c>n*cost[t])n=u,c=cost[t],best=t;
        }
        for(auto [a,q]:options.at(best))groups[best].push_back(q),universe.erase(a);
        for(auto& [t,m]:options)for(auto [a,q]:options.at(best))if(t!=best)m.erase(a);
        options.erase(best);
        total+=c;
    }
    set<A> covered;
    for(auto& [t,list]:groups)for(auto q:list){
        A v{1,t[0],t[1],t[2],t[3],t[4],q[0],q[1]};
        covered.insert(*orbit(v).begin());
    }
    if(covered!=original || groups.size()!=249 || total!=613866285)
        throw logic_error("incomplete slope table");
    cout<<covered.size()<<" orbits, "<<groups.size()<<" groups, "<<total<<" prefixes"<<endl;
}
B anchor[2],fine[2][300][2];
using W=__uint128_t;
using Counts=array<W,13>;
// At 125, row 300 always denotes the anchor [0,1/250] with slope 1.
// At multiplier one consider the 100 digits outside the 25-grid.
// pref marks good digits and suf marks losing triples of lift choices per digit.
W pref[301][5],suf[301][3][100];
void coarseLifts(){
    for(int l=0;l<=300;l++)for(int j=0;j<5;j++){
        int r=0;
        for(int i=1;i<125;i++)if(i%5){
            int a=(250+(l==300?0:10*z[l]-5)+2*i*((l==300?1:w[l])+25*j))%250;
            if(25<=a&&a+(l==300?1:10)<=225)pref[l][j]|=W(1)<<r;
            else for(int k=0;k<125;k++){
                if(k%5==j)suf[l][0][r]|=W(1)<<k;
                if(k/5%5==j)suf[l][1][r]|=W(1)<<k;
                if(k/25==j)suf[l][2][r]|=W(1)<<k;
            }
            r++;
        }
    }
}
W masks[2][301][5][2][10];
void halfCells(){
    for(int h:{0,1})for(int l=0;l<=300;l++)for(int j=0;j<5;j++)for(int f:{0,1})for(int n=1;n<=9;n++)
    for(int i=0;i<125;i++){
        int a=(2500+(l==300?0:n*(10*z[l]-5+5*f))+2*i*((l==300?1:w[l])+25*j)+125*h*(1-n))%250;
        if(25<=a&&a+(l==300?1:5)*n<=225)masks[h][l][j][f][n]|=W(1)<<i;
    }
}
vector<A> lift(A l, Counts&cnt){
    vector<A> out;
    cnt[5]++;
    W lose[100];
    for(int i=0;i<100;i++)lose[i]=suf[l[5]][0][i]|suf[l[6]][1][i]|suf[l[7]][2][i];
    bool ret=false;
    // The first four choices are the base-five digits of id, low first.
    // Intersect the remaining codes over every digit passing those four and the anchor.
    int id=0;
    for(W d:pref[l[4]])for(W c:pref[l[3]])for(W b:pref[l[2]])for(W a:pref[l[1]]){
        int r=id++;
        W m=pref[300][0]&a&b&c&d, x=(W(1)<<125)-1;
        for(unsigned long long k=m;k&&x;k&=k-1)x&=lose[__builtin_ctzll(k)];
        for(unsigned long long k=m>>64;k&&x;k&=k-1)x&=lose[64+__builtin_ctzll(k)];
        if(x){
            ret=true;
            for(;x;x&=x-1){
                int j=(uint64_t)x?__builtin_ctzll(x):64+__builtin_ctzll(x>>64);
                out.push_back({0,r%5,r/5%5,r/25%5,r/125,j%5,j/5%5,j/25});cnt[7]++;
            }
        }
    }
    cnt[6]+=ret;
    return out;
}
W sub[2][113][100][30],root[2][30];
void hundredths(){
    for(int h:{0,1})for(int v=1;v<=112;v++)for(int x=0;x<100;x++)for(int n=1;n<30;n++)if(n%10)for(int i=0;i<125;i++){
        if(v==1&&!x){int t=(10000+250*h*(1-n)+4*i)%500;if(50<=t&&t+n*2<=450)root[h][n]|=W(1)<<i;}
        int a=(10000+250*h*(1-n)+5*n*x+4*v*i)%500;
        if(50<=a&&a+n*5<=450)sub[h][v][x][n]|=W(1)<<i;
    }
}
// Return only with a common digit on each child or the strict concentration bound.
void deep(A v,A x,int h,int D,Counts&cnt){
    int peak=0,mx=0;
    for(int i=1;i<8;i++){
        int r=(x[i]+D)%(D/2);
        int s=2*v[i]%125;
        peak=max(peak,min(s,125-s));
        mx=max(mx,min(D/2-r,r+1));
    }
    if(8*125*mx<peak*D){cnt[10]++;return;}
    if(D==400)throw logic_error("unresolved phase box");
    cnt[11+(D==200)]++;
    W m[8][2][30]{};
    for(int k=1;k<8;k++)for(int j=0;j<2;j++)
    for(int n=1;n<30;n++)if(n%10)for(int i=0;i<125;i++){
        int q=(2*D)*125;
        int r=((40*2*D+(1-n)*D*(h==k)+n*(2*x[k]+j))*125+2*D*i*v[k])%q;
        if(10*r>=q&&10*(r+125*n)<=9*q)m[k][j][n]|=W(1)<<i;
    }
    for(int a=0;a<128;a++){
        for(int n=1;n<30;n++)if(n%10){
            W r=root[!h][n];
            for(int i=1;i<8;i++)r&=m[i][a>>(7-i)&1][n];
            if(r)goto ok;
        }
        {
            A y{};
            for(int i=1;i<8;i++)y[i]=2*x[i]+(a>>(7-i)&1);
            deep(v,y,h,D*2,cnt);
        }
        ok:;
    }
}
void split(A v,A x,int h,Counts&cnt){
    cnt[8]++;
    W* m[8][2];
    for(int i=1;i<8;i++)for(int a:{0,1})m[i][a]=sub[h==i][v[i]][(100+x[i]*2+a)%100];
    for(int a=0;a<128;a++){
        for(int n=1;n<30;n++)if(n%10){
            W r=root[!h][n];
            for(int i=1;i<8;i++)r&=m[i][a>>(7-i)&1][n];
            if(r)goto ok;
        }
        cnt[9]++;
        {
            A y{};
            for(int i=1;i<8;i++)y[i]=2*x[i]+(a>>(7-i)&1);
            deep(v,y,h,100,cnt);
        }
        ok:;
    }
}
void test(A l,Counts& cnt){
    bool done=false;
    vector<A> choices;
    // h is the moving index, 8 means no mover. Seven independent half choices.
    for(int h=8;h>=0;h--){
        for(int n:{2,4,6,8}){
            U m=anchor[!h][n];
            for(int j=1;j<8;j++)m&=b[j==h][l[j]][n];
            if(m)goto fail;
        }
        cnt[3]++;
        for(int i=0;i<128;i++){
            for(int n:{2,3,5,4,7,6,9,8}){
                U m=anchor[!h][n];
                for(int j=1;j<8;j++)m&=fine[j==h][l[j]][(i>>(j-1))&1][n];
                if(m)goto bad;
            }
            cnt[4]++;
            if(!done){
                choices=lift(l,cnt);if(choices.empty())return;
                done=true;
            }
            for(auto& a:choices){
                for(int n:{1,2,3,5,4,7,6,9,8}){
                    W m=masks[!h][300][0][0][n];
                    for(int j=1;j<8;j++)m&=masks[j==h][l[j]][a[j]][(i>>(j-1))&1][n];
                    if(m)goto next;
                }
                {
                    A x{},v{1};
                    for(int j=1;j<8;j++){
                        x[j]=2*z[l[j]]-1+((i>>(j-1))&1);v[j]=w[l[j]]+25*a[j];
                    }
                    split(v,x,h,cnt);
                }
                next:;
            }
            bad:;
        }
        fail:;
    }
}
// In each equal-slope block enumerate labels in nondecreasing order.
void solve(T t,const vector<Q>& q,int a,Counts& cnt){
    bool ok[13][13]={};
    for(auto [i,j]:q)ok[i][j]=true;
    for(int c=25*(t[1]-1)+(t[1]==t[0]?a%25:0);c<25*t[1];c++)
    for(int d=25*(t[2]-1)+(t[2]==t[1]?c%25:0);d<25*t[2];d++)
    for(int e=25*(t[3]-1)+(t[3]==t[2]?d%25:0);e<25*t[3];e++)
    for(int f=25*(t[4]-1)+(t[4]==t[3]?e%25:0);f<25*t[4];f++){
        B x;for(int n:{1,3,5,7,9})x[n]=anchor[0][n]&b[0][a][n]&b[0][c][n]&b[0][d][n]&b[0][e][n]&b[0][f][n];
        cnt[0]++;
        Word mask=two(x[3],x[5]);
        for(Word u:P[x[1]>>3&1048575]){
            if(mask&u)continue;
            int g=(u>>40)&511,h=u>>49;
            if(!ok[w[g]][w[h]])continue;
            cnt[1]++;
            if((x[7]&b[0][g][7]&b[0][h][7])||(x[9]&b[0][g][9]&b[0][h][9]))continue;
            cnt[2]++;
            test({0,a,c,d,e,f,g,h},cnt);
        }
    }
}
int main(){
    if(CHAR_BIT!=8 || sizeof(int)!=4 || sizeof(unsigned long long)!=8 || sizeof(W)!=16)
        throw logic_error("unsupported word sizes");
    int s=0;
    for(int v=1;v<=12;v++)for(int j=0;j<25;j++){
        for(int h:{0,1})b[h][s]=cell(v,2*j-1,h);
        w[s]=v;z[s++]=j;
    }
    // Suffix pairs indexed by all subsets spoiled at 1 inside digits 3..22.
    // The low 40 bits encode common passes there at 3 and 5. Higher bits hold row IDs.
    for(int i=299;i>=0;i--)for(int j=i;j<300;j++){
        U M=(~(b[0][i][1]&b[0][j][1])>>3)&1048575;
        Word pairMask=two(b[0][i][3]&b[0][j][3],b[0][i][5]&b[0][j][5]);
        for(U m=M;;m=(m-1)&M){
            P[m].push_back(pairMask|(Word(i)<<40)|(Word(j)<<49));
            if(!m)break;
        }
    }
    for(int h:{0,1})anchor[h]=cell(1,0,h,1,250);
    for(int h:{0,1})for(int i=0;i<300;i++)for(int j:{0,1})fine[h][i][j]=cell(w[i],2*z[i]-1+j,h,1);

    greedy();coarseLifts();halfCells();hundredths();
    vector<pair<T,int>> jobs;
    for(auto& [t,q]:groups)for(int i=0;i<25;i++)jobs.push_back({t,25*(t[0]-1)+i});

    atomic<int> next{};
    vector<thread> workers;
    Counts result[24]{},all{};
    for(auto& r:result)workers.emplace_back([&,out=&r](){
        while(true){
            int j=next++;
            if(j>=int(jobs.size()))break;
            auto [t,a]=jobs[j];
            solve(t,groups.at(t),a,*out);
        }
    });
    for(auto& thr:workers)thr.join();
    for(auto& r:result)for(size_t i=0;i<all.size();i++)all[i]+=r[i];
    const Counts expected{
        613866285,408326187,293537045,55223720,11160395,1800879,477623,28097620,
        1976054,5844,5746,98,1
    };
    if(all!=expected)throw logic_error("replay count mismatch");
    cout<<"Counts";
    for(W c:all)cout<<" "<<Word(c);
    cout<<endl<<"Wave 72D passed"<<endl;
}
"""


if __name__ == "__main__":
    with TemporaryDirectory(dir=Path(__file__).parent) as tmp:
        exe = Path(tmp) / "run"
        run(
            ["g++", "-O3", "-std=c++17", "-march=native", "-pthread",
             "-x", "c++", "-", "-o", str(exe)],
            input=KERNEL, text=True, check=True, env=dict(environ, TMPDIR=tmp),
        )
        run([str(exe)], check=True)
