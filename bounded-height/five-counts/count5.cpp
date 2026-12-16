// Finite count verifier for powers of five. Read README.md for the hypotheses.
// Usage ./count5 z v groups mode weakest words...
// Modes s = stationary, a = alternating, o = opposite offsets.
// Uppercase A,O also use strict omission bounds on first-word digits greater
// than the corresponding second-word digit. S uses every positive digit strictly.
// In a two-phase mode, words come in pairs. weakest=1 requires one known
// allowed sum in every first class with omitted-count bound five.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <ctime>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
#ifdef NDEBUG
#error Assertions required
#endif

namespace {
using std::array;
using std::vector;
using std::string;
using Word = std::uint64_t;
using Five = array<int,5>;
constexpr int K = 7776, N = K*K;
constexpr int pow6[] = {1,6,36,216,1296,K};
int pc(unsigned n) { return __builtin_popcount(n); }

Five digits(string s) {
    assert(s.size()==5);
    Five x;
    for(int i=0;i<5;i++){
        x[i]=s[i]-'0';
        assert(0<=x[i] && x[i]<=5);
    }
    return x;
}
struct Local {
    int u[6][6][6],d[6][6][6],strict[6][6][6];
    Local(bool weak) {
        for(int k=0;k<=5;k++)for(int x=0;x<=5;x++)for(int y=0;y<=5;y++)
            u[k][x][y]=d[k][x][y]=5;
        for(int f=0;f<32;f++)for(int a=0;a<32;a++)for(int b=0;b<32;b++) {
            int v=0,w=0;
            for(int i=0;i<5;i++)for(int j=0;j<5;j++){
                if(!(a>>i&1)||!(b>>j&1)||(f>>((i+j)%5)&1))continue;
                v|=1<<i; w|=1<<((5+j-i)%5);
            }
            int k=pc(f),x=pc(a),y=pc(b);
            u[k][x][y]=std::min(u[k][x][y],pc(v));
            d[k][x][y]=std::min(d[k][x][y],pc(w));
        }
        if(weak)for(int a=0;a<=5;a++)for(int b=0;b<=5;b++)
            u[5][a][b]=d[5][a][b]=std::max(0,a+b-6);
        for(int f=1;f<=5;f++)for(int a=0;a<=5;a++)for(int b=0;b<=5;b++)
            strict[f][a][b]=std::max(d[f][a][b],std::min(d[f-1][a][b],a+b-f-1));
    }
};

// A five-bit unary field for each count. Word union takes maxima.
// Decode the first three and final two digits with the same lookup.
struct Decode {
    std::uint16_t parts[32768];
    Five val[K];
    int twice[K],price[K],total;
    Decode(int z,int v):total(5*z+20*v) {
        assert(v>0 && v<=z && total<=3000);
        for(int i=0;i<32768;i++)
            parts[i]=pc(i&31)+6*pc((i>>5)&31)+36*pc(i>>10);
        for(int i=0;i<K;i++){
            twice[i]=price[i]=0;
            for(int h=0;h<5;h++){
                int t=i/pow6[h]%6;
                val[i][h]=t;
                twice[i]+=t*pow6[2*h%5];
                price[i]+=t*(h?v:z);
            }
        }
        assert(price[K-1]==total);
    }
    int encode(Word n) const {
        return parts[n&32767]+216*parts[(n>>15)&1023];
    }
};

template<int J,class F>
inline void loop(const Word (&d)[5][6],int index,Word out,F& visit) {
    for(int k=0;k<=5;k++) {
        if constexpr(J==0)visit(index*6+k,out|d[0][k]);
        else loop<J-1>(d,index*6+k,out|d[J][k],visit);
    }
}

template<class V>
void close(vector<V>& B){
    for(int h=1;h<N;h*=6)for(int a=0;a<N;a+=6*h){
        for(int i=a+h;i<a+6*h;i++)B[i]=std::max(B[i],B[i-h]);
    }
}

// The arrays bound path cost (total loss less last difference price).
template<int G,int Phases,class V>
int verify(const Decode& T,const Local& L,char mode,const Five& H,const Five& J) {
    const int W=T.total;
    assert(W<=((sizeof(V)==1)?127:32767));
    vector<V> loss(N);
    vector<int> cap[Phases];
    vector<V> cost[Phases][G];
    Five word[2]={H,J};
    for(int t=0;t<Phases;t++){
        cap[t].resize(N);
        vector<V> terminal(N);
        const auto &fd=word[t],&fu=word[(mode=='o'||mode=='O')?1-t:t];
        for(int a=0;a<K;a++){
            Word d[5][6]{};
            for(int i=0;i<5;i++)for(int j=0;j<5;j++)if(i||j){
                int q=(i+j)%5,s=T.val[a][i];
                for(int y=0;y<6;y++){
                    bool strict=(mode=='S' && fd[q]>0) ||
                              ((mode=='A'||mode=='O') && t==0 && H[q]>J[q]);
                    int u=L.u[fu[q]][s][y];
                    int v=strict?L.strict[fd[q]][s][y]:L.d[fd[q]][s][y];
                    d[j][y]|=((Word(1)<<u)-1)<<(5*(2*i%5));
                    d[j][y]|=((Word(1)<<v)-1)<<(25+5*((5+j-i)%5));
                }
            }
            auto record=[&](int b,Word d0) {
                int u=T.encode(d0),v=T.encode(d0>>25);
                int state=a*K+b;
                cap[t][state]=N-1-u*K-v;
                int x=T.price[a]+T.price[b]-W;
                loss[state]=x;
                int bound=std::max(-W,x-T.price[v]);
                if(bound>0)throw string("terminal at ")+std::to_string(state);
                terminal[state]=bound;
            };
            loop<4>(d,0,0,record);
        }
        for(int g=0;g<G;g++){
            if constexpr(G==7) {
                if(g<6){cost[t][g].assign(N,-W);continue;}
            }
            cost[t][g]=terminal;
        }
    }
    for(int step=0;step<200;step++){
        for(auto &a:cost)for(auto &b:a)close(b);
        bool changed=false;
        for(int t=0;t<Phases;t++){
            auto &here=cost[t];
            auto &left=cost[Phases-1-t];
            auto &right=cost[(mode=='a'||mode=='A')?1-t:t];
            for(int z=0;z<N;z++){
                int i=cap[t][z],j=(i%K)*K+i/K;
                int l=K-1-T.twice[z/K];
                int a=l*K+i%K,b=(i%K)*K+l;
                auto set=[&](int g,int v){
                    int r=loss[z]+v;
                    if(r>0)throw string("continuation at ")+std::to_string(z)+" group "+std::to_string(g)+" phase "+std::to_string(t)+" pass "+std::to_string(step);
                    if(r>here[g][z]){here[g][z]=r;changed=true;}
                };
                if constexpr(G==1) {
                    set(0,std::max(left[0][i],right[0][j]));
                }else if constexpr(G==2){
                    int w=std::max(left[0][a],right[0][j]);
                    set(0,std::max(w,int(left[1][i])));
                    set(1,w);
                }else if constexpr(G==5) {
                    set(0,std::max({left[0][a],left[1][a],left[2][a]}));
                    set(1,left[3][i]);
                    set(2,std::max(left[4][i],right[4][j]));
                    set(3,std::max({right[2][j],right[3][j],right[1][b]}));
                    set(4,right[0][b]);
                }else if constexpr(G==7){
                    set(0,std::max(left[0][a],left[1][a]));
                    set(1,std::max(left[2][a],left[3][a]));
                    set(2,std::max(left[4][i],left[5][i]));
                    set(3,std::max(left[6][i],right[6][j]));
                    set(4,std::max(right[5][j],right[4][j]));
                    set(5,std::max(right[3][j],right[2][b]));
                    set(6,std::max(right[1][b],right[0][b]));
                }
            }
        }
        if(!changed)return step;
    }
    throw string("iteration limit");
}

template<int H,class V>
int job(const Decode &T,const Local &L,int groups,char mode,const Five& A,const Five& B) {
    switch(groups) {
        case 1:return verify<1,H,V>(T,L,mode,A,B);
        case 2:return verify<2,H,V>(T,L,mode,A,B);
        case 5:return verify<5,H,V>(T,L,mode,A,B);
        case 7:return verify<7,H,V>(T,L,mode,A,B);
        default:throw string("unknown group count");
    }
}
}

int main(int argc,char **argv){
    assert(argc>=7);
    int z=std::stoi(argv[1]),v=std::stoi(argv[2]),g=std::stoi(argv[3]);
    char mode=argv[4][0];
    int weak=std::stoi(argv[5]);
    assert(string("sSoOaA").find(mode)!=string::npos);
    assert((weak==0||weak==1) && 0<v && v<=z && z<=600);
    int h=(mode=='s'||mode=='S')?1:2;
    assert((argc-6)%h==0);
    Decode T(z,v);
    Local L(weak);
    int failures=0;
    for(int i=6;i<argc;i+=h){
        string a=argv[i],b=argv[i+h-1];
        auto A=digits(a),B=digits(b);
        auto start=clock();
        try{
            int n;
            if(T.total<=127)n=h==1?job<1,std::int8_t>(T,L,g,mode,A,B):job<2,std::int8_t>(T,L,g,mode,A,B);
            else n=h==1?job<1,std::int16_t>(T,L,g,mode,A,B):job<2,std::int16_t>(T,L,g,mode,A,B);
            std::cout<<"PASS "<<a<<" "<<b<<" "<<z<<" "<<v<<" "<<g<<" "<<mode<<" "<<weak<<" "<<n
                     <<" "<<double(clock()-start)/CLOCKS_PER_SEC<<std::endl;
        }catch(const string &msg){
            std::cout<<"FAIL "<<a<<" "<<b<<" "<<msg<<std::endl;
            failures++;
        }
    }
    return failures?1:0;
}
