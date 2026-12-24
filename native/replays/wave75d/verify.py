"""Wave 75D. Eight lights with one possibly blocked class."""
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
#include <numeric>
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
        if(d<=11*a && 11*(a+span*n)<=10*d)r[n]|=1u<<i;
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
        if(count_if(a.begin(),a.end(),[](int i){return i%5!=0;})>=4 && *orbit(a).begin()==a)universe.insert(a);
        return;
    }
    for(int i=a[k-1];i<=12;i++){a[k]=i;gen(a,k+1);}
}
map<T,vector<Q>> groups;
void greedy(){
    gen();
    if(universe.size()!=7394)throw logic_error("orbits");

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
    if(covered!=original || groups.size()!=258 || total!=630741910)
        throw logic_error("incomplete slope table");
    cout<<covered.size()<<" orbits, "<<groups.size()<<" groups, "<<total<<" prefixes"<<endl;
}
B anchor[2],fine[2][300][2];
using W=__uint128_t;
using Counts=array<W,11>;
// At 125, row 300 always denotes the anchor [0,1/50] with slope 1.
// At multiplier one consider the 100 digits outside the 25-grid.
// pref marks good digits and suf marks losing triples of lift choices per digit.
W pref[301][5],suf[301][3][100];
void coarseLifts(){
    for(int l=0;l<=300;l++)for(int j=0;j<5;j++){
        int r=0;
        for(int q=1;q<=4;q++)for(int i=q;i<125;i+=5){
            int a=(250+(l==300?0:10*z[l]-5)+2*i*((l==300?1:w[l])+25*j))%250;
            if(250<=11*a&&11*(a+(l==300?5:10))<=2500)pref[l][j]|=W(1)<<r;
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
        if(250<=11*a&&11*(a+5*n)<=2500)masks[h][l][j][f][n]|=W(1)<<i;
    }
}
template<bool stationaryLights> vector<A> lift(A l, Counts&cnt){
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
        if constexpr(stationaryLights){
            // x permits zero classes with a common mark so far, partial permits one.
            W partial=x;
            for(int q=0;q<4 && partial;q++){
                W y=(W(1)<<125)-1;
                U k=U(m>>(25*q))&33554431;
                while(k){
                    y&=lose[25*q+__builtin_ctz(k)];
                    k&=k-1;
                }
                partial=(partial&y)|x;
                x&=y;
            }
            x=partial;
        }else{
            Word k=m;
            while(__builtin_popcountll(k)>=4){
                W a0=lose[__builtin_ctzll(k)];k&=k-1;
                W a1=lose[__builtin_ctzll(k)];k&=k-1;
                W a2=lose[__builtin_ctzll(k)];k&=k-1;
                W a3=lose[__builtin_ctzll(k)];k&=k-1;
                x&=a0&a1&a2&a3;
                if(!x)break;
            }
            for(;k&&x;k&=k-1)x&=lose[__builtin_ctzll(k)];
            for(Word k=m>>64;k&&x;k&=k-1)x&=lose[64+__builtin_ctzll(k)];
        }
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

constexpr W digits=((W(1)<<125)-1)/31;
// Argument zero allows all classes. Otherwise accept class zero or two classes.
inline bool hit(W m,int n){
    if(!m)return false;
    if(!n||(m&digits))return true;
    if(m&(digits<<1))return m&~(digits<<1);
    if(m&(digits<<2))return m&~(digits<<2);
    return (m&(digits<<3))&&(m&(digits<<4));
}
W sub[2][113][100][9],deep[2][113][200][9];
void hundredths(){
    for(int h:{0,1})for(int v=1;v<=112;v++)for(int x=0;x<100;x++)for(int n=1;n<=8;n++)for(int i=0;i<125;i++){
        int a=(10000+250*h*(1-n)+5*n*x+4*v*i)%500;
        if(500<=11*a&&11*(a+n*5)<=5000)sub[h][v][x][n]|=W(1)<<i;
    }
}
bool refine(A v,A x,int h,int a,Counts&cnt){
    W* p[8][2];
    for(int i=0;i<8;i++)for(int j:{0,1})p[i][j]=deep[h==i][v[i]][(200+x[i]*4+2*(a>>i&1)+j)%200];
    for(int t=0;t<256;t++){
        for(int n=1;n<=(h==8?7:8);n++){
            W r=p[0][t&1][n];
            for(int i=1;i<8;i++)r&=p[i][t>>i&1][n];
            if(hit(r,n==1&&h!=8?0:n))goto ok;
        }
        {
            cnt[10]++;
            W tail[8][2][9]{};
            for(int i=0;i<8;i++)for(int j:{0,1})for(int n=1;n<=8;n++)for(int k=0;k<125;k++){
                int y=8*x[i]+4*(a>>i&1)+2*(t>>i&1)+j;
                int r=(20000+1000*(h==i)*(1-n)+5*n*y+16*v[i]*k)%2000;
                if(184<=r&&r+5*n<=1816)tail[i][j][n]|=W(1)<<k;
            }
            for(int b=0;b<256;b++){
                for(int n=1;n<=(h==8?7:8);n++){
                    W r=tail[0][b&1][n];
                    for(int i=1;i<8;i++)r&=tail[i][b>>i&1][n];
                    if(hit(r,n==1&&h!=8?0:n))goto next;
                }
                return false;
                next:;
            }
        }
        ok:;
    }
    return true;
}
void split(A v,A x,int h,Counts&cnt){
    cnt[8]++;
    W* m[8][2];
    for(int i=0;i<8;i++)for(int a:{0,1})m[i][a]=sub[h==i][v[i]][(100+x[i]*2+a)%100];
    W lo[16],hi[16];
    for(int a=0;a<16;a++){
        lo[a]=m[0][a&1][1];hi[a]=m[4][a&1][1];
        for(int i=1;i<4;i++){
            lo[a]&=m[i][a>>i&1][1];hi[a]&=m[4+i][a>>i&1][1];
        }
    }
    for(int a=0;a<256;a++){
        if(hit(lo[a&15]&hi[a>>4],h==8))continue;
        for(int n=2;n<=(h==8?7:8);n++){
            W r=m[0][a&1][n];
            for(int i=1;i<8;i++)r&=m[i][a>>i&1][n];
            if(hit(r,n==1&&h!=8?0:n))goto ok;
        }
        cnt[9]++;
        if(!refine(v,x,h,a,cnt))throw logic_error("unresolved cell");
        ok:;
    }
}
using Vec=U __attribute__((vector_size(32)));
Vec packed[3][2][300][6];
void pack(){
  for(int k=0;k<3;k++)for(int h:{0,1})for(int l=0;l<300;l++)for(int n:{2,3,5})
  for(int i=0;i<8;i++)packed[k][h][l][n][i]=fine[h][l][(i>>k)&1][n];
}
template<bool stationaryLights> void test(A l,Counts& cnt){
    bool done=false;
    vector<A> choices;
    // h is the moving index, 8 means no mover. Seven independent half choices.
    for(int h=stationaryLights?8:7;h>=(stationaryLights?8:0);h--){
        for(int n:{2,4,6,8}){if(stationaryLights&&n==8)continue;
            U m=anchor[!h][n];
            for(int j=1;j<8;j++)m&=b[j==h][l[j]][n];
            if(m)goto fail;
        }
        cnt[3]++;
        Vec tail[6];
        for(int n:{2,3,5})tail[n]=packed[0][h==1][l[1]][n]&packed[1][h==2][l[2]][n]&packed[2][h==3][l[3]][n]&anchor[!h][n];
        for(int g=0;g<128;g+=8){
            Vec live{};
            for(int n:{2,3,5}){
                U m=~0u;
                for(int j=4;j<8;j++)m&=fine[h==j][l[j]][(g>>(j-1))&1][n];
                live|=tail[n]&m;
            }
            for(int i=g;i<g+8;i++){
                if(live[i-g])continue;
                for(int n:{4,7,6,8}){if(stationaryLights&&n==8)continue;
                    U m=anchor[!h][n];
                    for(int j=1;j<8;j++)m&=fine[j==h][l[j]][(i>>(j-1))&1][n];
                    if(m)goto bad;
                }
                cnt[4]++;
                if(!done){
                    choices=lift<stationaryLights>(l,cnt);if(choices.empty())return;
                    done=true;
                }
                for(auto& a:choices){
                    for(int n:{1,2,3,5,4,7,6,8}){if(stationaryLights&&n==8)continue;
                        W m=masks[!h][300][0][0][n];
                        for(int j=1;j<8;j++)m&=masks[j==h][l[j]][a[j]][(i>>(j-1))&1][n];
                        if(hit(m,n==1&&!stationaryLights?0:n))goto next;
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
        B x;for(int n:{1,3,5,7})x[n]=anchor[0][n]&b[0][a][n]&b[0][c][n]&b[0][d][n]&b[0][e][n]&b[0][f][n];
        cnt[0]++;
        Word mask=two(x[3],x[5]);
        for(Word u:P[x[1]>>3&1048575]){
            if(mask&u)continue;
            int g=(u>>40)&511,h=u>>49;
            if(!ok[w[g]][w[h]])continue;
            cnt[1]++;
            if((x[7]&b[0][g][7]&b[0][h][7]))continue;
            cnt[2]++;
            test<true>({0,a,c,d,e,f,g,h},cnt);test<false>({0,a,c,d,e,f,g,h},cnt);
        }
    }
}

// Project the two good sets to bx=az. At coefficients >=55
// the intervals in the proof already suffice.
void pairs(){
    constexpr int D=27720;
    using Mask=array<bool,D>;
    for(int mode=0;mode<3;mode++){
        vector<Mask> X(55),Z(55);
        for(int j=0;j<D;j++)for(int k:{0,1}){
            bool good=true;
            int h=k&&mode==1;
            for(int n=1;n<=(mode==1?7:8);n++){
                int t=(n*j+h*(D/2))%D;
                if(min(t,D-t)<2520)good=false;
            }
            if(k&&mode==2&&min(5*j%D,D-5*j%D)<12600)good=false;
            if(good)for(int u=1;u<55;u++)(k?Z:X)[u][u*j%D]=true;
        }
        for(int a=1;a<55;a++)for(int b=1;b<55;b++){
            if(a==b||gcd(a,b)!=1||(mode==2&&a%5))continue;
            bool ok=false;
            for(int i=0;i<D;i++)if(X[b][i]&&Z[a][i]){ok=true;break;}
            if(!ok)throw logic_error("pair");
        }
    }
}
int main(){
    if(CHAR_BIT!=8 || sizeof(int)!=4 || sizeof(unsigned long long)!=8 || sizeof(W)!=16)
        throw logic_error("unsupported word sizes");
    pairs();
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
    for(int h:{0,1})anchor[h]=cell(1,0,h,1,50);
    for(int h:{0,1})for(int i=0;i<300;i++)for(int j:{0,1})fine[h][i][j]=cell(w[i],2*z[i]-1+j,h,1);

    for(int h:{0,1})for(int v=1;v<=112;v++)for(int x=0;x<200;x++)for(int n=1;n<=8;n++)for(int i=0;i<125;i++){
        int a=(10000+500*h*(1-n)+5*n*x+8*v*i)%1000;
        if(92<=a&&a+n*5<=908)deep[h][v][x][n]|=W(1)<<i;
    }
    pack();greedy();coarseLifts();halfCells();hundredths();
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
    cout<<"Counts";
    for(W c:all)cout<<" "<<Word(c);
    cout<<endl;
    if(all!=Counts{630741910,506287166,399690224,99540508,16758414,6385379,
                   1707776,77804363,2406426,1351,36})throw logic_error("counts");
    cout<<"Wave 75D passed"<<endl;
}
"""



def merge():
    """Exact maximal B for each possible numerator A below the grid cutoff."""
    d = 27720
    expected = {
        7: [291]*7 + [0]*4 + [291,116,174,166] + [0]*7 + [41],
        8: [333]*8 + [0]*3 + [333,166,199,333,238,249] + [0]*5
           + [66,333,142,166] + [0]*7 + [47,83],
    }
    for n in (7, 8):
        runs = []
        for j in range(d):
            if all(2520 <= i*j % d <= 25200 for i in range(1, n+1)):
                if runs and runs[-1][1]+1 == j:
                    runs[-1][1] = j
                else:
                    runs.append([j, j])
        for a in range(1, 44):
            r = min(0 if (a*l+d-1)//d <= a*u//d else min(a*l % d, d-a*u % d)
                    for l, u in runs)
            cap = max(0, (n*2750*r-1)//(6*d))
            if cap != (expected[n] + [0]*43)[a-1]:
                raise ValueError((n, a, cap))


if __name__ == "__main__":
    merge()
    with TemporaryDirectory(dir=Path(__file__).parent) as tmp:
        exe = Path(tmp) / "run"
        run(
            ["g++", "-O3", "-std=c++17", "-march=native", "-pthread",
             "-x", "c++", "-", "-o", str(exe)],
            input=KERNEL, text=True, check=True, env=dict(environ, TMPDIR=tmp),
        )
        run([str(exe)], check=True)
