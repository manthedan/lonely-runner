// Exact checks for thirteen.md. Run from the supplement directory.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;
using Int = int64_t;
void require(bool condition) {
    if (!condition) throw runtime_error("certificate failed");
}
constexpr int N = 209;
constexpr int Q = 8192;
constexpr Int scale = 10000000;
struct Row {
    int mask, j, w, r, neg;
    bool has(int t) const {return (mask>>t)&1;}
    bool I() const {return r<=2 || (r==3 && w==4);}
    int T() const {return j ? 65 : 59;} // times 20
    bool family(int i) const {
        if (r!=5 && !(r==3 && w==4)) return false;
        switch(i) {
          case 1:return r==5 && !has(0);
          case 2:return (1<=j && j<=8) || (r==5 && (j==10 || j==12));
          case 3:return j!=0 && j!=9 && j!=11;
          case 4:return j!=0 && j!=9;
          default:return false;
        }
    }
};
vector<Row> shape;
int id[Q];
int forbidden[N][N];
void initialize() {
    fill(id,id+Q,-1);
    for (int mask=0;mask<Q;mask++) {
        int r=0;
        for(int i=0;i<13;i++) r+=(mask>>i)&1;
        for(int j=0;j<13;j++) {
            if (mask ? !((mask>>j)&1) : j!=0) continue;
            int w=0;
            for(int i=1;i<13;i++) if ((mask>>((i+j)%13))&1) w=i;
            if(w>4) continue;
            require(id[mask]==-1);
            id[mask]=int(shape.size());
            shape.push_back({mask,j,w,r,-1});
        }
    }
    require(shape.size()==N);
    int active=0;
    for(auto &U:shape) {
        int mask=0;
        for(int i=0;i<13;i++) if(U.has(i)) mask|=1<<((13-i)%13);
        U.neg=id[mask];
        require(U.neg>=0);
        active+=!U.I();
    }
    require(active==104);
    for(int m=0;m<N;m++) for(int u=0;u<N;u++)
      for(int i=0;i<13;i++) if(shape[m].has(i))
        for(int j=0;j<13;j++) if(shape[u].has(j) && (i||j))
          forbidden[m][u]|=1<<((26-i-j)%13);
}
int twiceD(int a,int b,int c) {
    if(forbidden[a][b]&shape[c].mask) return -100;
    auto A=shape[a],B=shape[b],C=shape[c];
    return (2*(A.j+B.j+C.j)+A.w+B.w+C.w)%26-13;
}
void triangles() {
    struct Face {int v,w,d;};
    vector<Face> high[N];
    int count=0;
    for(int u=0;u<N;u++) if(!shape[u].I())
      for(int v=0;v<N;v++) if(!shape[v].I())
        for(int w=0;w<N;w++) if(!shape[w].I()) {
            int d=twiceD(u,v,w);
            if(d==-100) continue;
            require(-7<=d && d<=7);
            if(d>=5) {
                high[u].push_back({v,w,d});
                count++;
            }
        }
    for(int u=0;u<N;u++) for(auto [v,w,d]:high[u])
      for(auto [x,y,e]:high[shape[u].neg])
        for(int z=0;z<N;z++) if(!shape[z].I()) {
            int f=twiceD(shape[v].neg,shape[x].neg,z);
            int g=twiceD(shape[w].neg,shape[y].neg,shape[z].neg);
            require(d+e+f+g!=26);
        }
    cout << count << " large ordered faces. Tetrahedra passed.\n";
}
struct Edge {int from,to; Int cost;};
struct Certificate {
    int mode,high,m,l,r;
    array<Int,13> price;
    void verify() const {
        auto M=shape[m];
        // Bounds in thousandths.
        array<int,13> b={208,9,-333,high?519:250,1154,
                         1154,1154,1154,1154,1154,1154,high?125:136,0};
        if(mode<=4) {
            b[0]=(mode==1?160:230);
            b[1]=0;
            b[11]=-125;
            if(mode>1) b[12]=(mode==2?24:1);
        }
        if(mode==7) b[0]=90;
        Int fixed=0;
        for(int i=0;i<13;i++) fixed-=price[i]*b[i];
        Int endCost[N];
        for(int u=0;u<N;u++) {
            auto U=shape[u];
            array<int,13> f={0,0,4-U.r,U.has(0),(U.r==5)*(3-(U.j==0 || U.j==9)),
                             0,0,0,0,0,0,(mode<=4?-1:1)*U.I(),
                             mode<=4 && U.family(mode-1)};
            if(high) for(int i=1;i<=6;i++) f[4+i]=U.has(0)+U.has(i)+U.has(13-i);
            Int total=0;
            for(int i=0;i<13;i++) total+=500*price[i]*f[i];
            endCost[u]=total;
            // Bad samples. Suffices for each endpoint individually.
            require(fixed+2*total+1000*price[0]>0);
        }
        vector<Edge> edges;
        for(int u=0;u<N;u++) for(int v=0;v<N;v++) {
            auto U=shape[u],V=shape[v];
            if(forbidden[m][u]&V.mask) continue;
            for(int a=0;a<=(mode>=5 && !U.I());a++)
              for(int c=0;c<=(mode>=5 && !V.I());c++) {
                int score=0; // 20 W
                if(a && c) {
                    const int J=M.j+U.j+V.j;
                    if(mode==5) {
                        const int W=M.w+U.w+V.w;
                        score=10*(U.w+V.w+(2*J+W)%26-W)-M.T();
                    } else {
                        int d=13;
                        int lo=20*(U.w+V.w)-260+shape[U.neg].T()+shape[V.neg].T()-r;
                        int hi=260-l-U.T()-V.T();
                        while(20*d>hi || (d+J)%13!=0) d--;
                        if(20*d<lo) continue;
                        score=10*(U.w+V.w)-20*d-r;
                    }
                } else if(a||c) {
                    auto R=(a?U:V);
                    score=10*(R.w-13)+R.T();
                }
                int maskCost=(mode>=5)*((!a && !U.I())+(!c && !V.I()));
                Int cost=fixed+endCost[u]+endCost[v]+500*price[1]*maskCost
                         +50*scale*score;
                edges.push_back({2*u+a,2*V.neg+c,cost});
              }
        }
        // For every edge require cost+P(from)-P(to) >= 1.
        array<Int,2*N> P{};
        for(int i=0;i<2*N;i++) {
            auto next=P;
            for(auto [u,v,c]:edges) next[u]=max(next[u],P[v]+1-c);
            if(next==P) break;
            P=next;
        }
        for(auto [u,v,c]:edges) require(c+P[u]-P[v]>=1);
    }
};
int main() {
    initialize();
    triangles();
    ifstream input("check13.dat");
    require(bool(input));
    Certificate C;
    int mask;
    bool seen[8][2][N][66]{};
    int count=0;
    while(input >> C.mode >> C.high >> mask >> C.l >> C.r) {
        require(1<=C.mode && C.mode<=7 && 0<=C.high && C.high<=1);
        require(0<=mask && mask<Q && id[mask]>=0);
        C.m=id[mask];
        require(0<=C.l && C.l<=C.r && C.r<=65);
        for(auto &x:C.price) {
            require(bool(input >> x));
            require(0<=x && x<=100*scale);
        }
        C.verify();
        count++;
        // Unit segments [i,i+1] (twentieths), or a single flag for modes 1-5.
        if(C.mode<=5) seen[C.mode][C.high][C.m][0]=true;
        else for(int i=C.l;i<C.r;i++) seen[C.mode][C.high][C.m][i]=true;
    }
    require(input.eof());
    for(int u=0;u<N;u++) {
        auto U=shape[u];
        for(int j=1;j<=4;j++) if(U.family(j))
            require(seen[j][1][u][0] || seen[j][1][U.neg][0]);
        for(int hi=0;hi<=1;hi++) {
            if(!U.I()) require(seen[5][hi][u][0]);
            if(U.r==1) for(int i=0;i<U.T();i++) require(seen[6][hi][u][i]);
            if(U.mask==1) for(int i=59;i<65;i++) require(seen[7][hi][u][i]);
        }
    }
    cout << count << " certificates passed. Coverage passed.\n";
}
