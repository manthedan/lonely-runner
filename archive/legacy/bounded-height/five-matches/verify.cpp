// Replay the match and vacancy certificate for the remaining upper fifth.
// Run with check.py, or supply the three files as in main(). No solver.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <string>
#include <unordered_map>
#include <vector>

#ifdef NDEBUG
#error Assertions must be enabled
#endif

namespace {
using std::max;
using std::min;
using Counts = std::array<int, 5>;
using Byte = std::uint8_t;
using Word = std::uint64_t;
constexpr int K = 7776, N = K*K;
constexpr int base[] = {1, 6, 36, 216, 1296};
struct Step { int g,h; bool reverse,full; };
constexpr Step steps[] = {
    {0,0,false,true}, {0,1,false,true}, {0,2,false,true},
    {1,3,false,false}, {2,4,false,false}, {2,4,true,false},
    {3,2,true,false}, {3,3,true,false}, {3,1,true,true}, {4,0,true,true}
};
Counts digits[K];
int price[K], twice[K], lowU[6][6], lowD[6][6];
std::vector<Byte> table[5], cutoff[5];

// Brute force the two one-digit projection minima with one forbidden
// sum. By translation we may always take that sum to be zero.
int bits(int x) {
    int r=0;
    while (x) {r+=x&1; x>>=1;}
    return r;
}

void initialize() {
    for(int a=0;a<K;a++)for(int i=0;i<5;i++){
        int v=a/base[i]%6;
        digits[a][i]=v;
        price[a]+=v*(i?1:2);
        twice[a]+=v*base[2*i%5];
    }
    for(int i=0;i<=5;i++)for(int j=0;j<=5;j++)lowU[i][j]=lowD[i][j]=5;
    for(int a=0;a<32;a++)for(int b=0;b<32;b++){
        int u=0,d=0;
        for(int i=0;i<5;i++)for(int j=0;j<5;j++)
            if((a>>i&1)&&(b>>j&1)&&(i+j)%5){
                u|=1<<i;
                d|=1<<((j+5-i)%5);
            }
        int x=bits(a),y=bits(b);
        lowU[x][y]=min(lowU[x][y],bits(u));
        lowD[x][y]=min(lowD[x][y],bits(d));
    }
}

// "abcde/fghij" reads low digit first in each of two limbs.
int code(std::string s) {
    assert(s.size()==11 && s[5]=='/');
    int n=0;
    for(int j=0;j<5;j++){
        assert(s[j]>='0' && s[j]<='5' && s[6+j]>='0' && s[6+j]<='5');
        n+=base[j]*(K*(s[j]-'0')+s[6+j]-'0');
    }
    return n;
}
bool covers(int y,int z){
    for(int i=0;i<5;i++)
        if(digits[y/K][i]<digits[z/K][i] || digits[y%K][i]<digits[z%K][i])
            return false;
    return true;
}

struct Flag {int z,i,v;};
std::vector<Flag> flags[5];
int wide;
void read_tables(const char* data,const char* extra){
    std::ifstream f(data,std::ios::binary), in(extra);
    assert(f&&in);
    for(int g=0;g<5;g++){
        auto &s=table[g]; s.resize(N);
        f.read(reinterpret_cast<char*>(s.data()),N);
        assert(f.gcount()==N);
        assert(*std::max_element(s.begin(),s.end())<=120);
        cutoff[g]=s;
    }
    assert(f.peek()==std::char_traits<char>::eof());
    for(int a=0;a<K;a++)assert(table[0][a*K]<=4*(30-price[a]));
    int g,i,w,nf=0;
    std::string state;
    while(in>>g>>state>>i>>w){
        assert(0<=g && g<5 && 0<=i && i<5 && 0<=w && w<=30);
        int z=code(state);
        assert(digits[z/K][i]+digits[z%K][4-i]==4);
        flags[g].push_back({z,i,4*w});
        cutoff[g][z]=min(int(cutoff[g][z]),4*w);
        ++nf;
    }
    assert(in.eof()&&nf==73);
    wide=code("05455/50000");
    cutoff[4][wide]=min(40,int(cutoff[4][wide]));
    // Check monotonicity of the original table on all coordinate
    // edges. In the copy, propagate every conditional upper limit to
    // each larger cap. This gives a lower bound at every allowed child.
    for(int k=0;k<5;k++){
        auto &s=table[k]; auto &c=cutoff[k];
        for(int t=1;t<N;t*=6)for(int start=0;start<N;start+=6*t)
            for(int j=start+t;j<start+6*t;j++){
                assert(s[j-t]>=s[j]);
                c[j]=min(c[j-t],c[j]);
            }
    }
    std::cout<<"Verified 5 price tables, 73 flags and 7776 terminal bounds\n";
}

// The entry at v covers all offers with a ceiling at least v.
// 'take' charges the later round and 'give' pays the earlier one.
struct Offers {int take[5][6]{},give[5][6]{};};
std::unordered_map<int,Offers> costs;
std::vector<std::uint16_t> changed(N);
void offer(int edge,int z,int i,int limit,int value,bool earlier){
    changed[z]|=1<<edge;
    Offers &r=costs[10*z+edge];
    for(int k=0;k<=limit;k++){
        int &v=earlier?r.give[i][k]:r.take[i][k];
        v=max(v,value);
    }
}
void read_offers(const char* path){
    std::ifstream f(path);
    assert(f);
    int edge,i,k,v,n=0; std::string word;
    while(f>>edge>>word>>i>>k>>v){
        assert(edge>=0 && edge<10 && i>=0 && i<5 && k>=0 && k<=5 && v>0 && v<=4);
        const int z=code(word);
        assert(digits[z/K][i]+digits[z%K][4-i]>=6);
        offer(edge,z,i,k,v,false);
        // Enumerate every earlier input. The two matched counts
        // must both drop by one. Any other count may drop by one.
        const int required=(1<<(5+i))|(1<<(4-i));
        for(int mask=0;mask<1024;mask++)if((mask&required)==required){
            int y=z;
            for(int j=0,l=1;j<10;j++,l*=6)if(mask>>j&1){
                if(z/l%6==0){y=-1;break;}
                y-=l;
            }
            if(y>=0)offer(edge,y,i,k,v,true);
        }
        ++n;
    }
    assert(f.eof()&&n==895);
    std::cout<<"Verified 895 offers and generated earlier charges\n";
}

int ui(int i){return 2*i%5;}
int di(int i){return (4-2*i+5)%5;}
int key(const Counts &a){
    int w=0;
    for(int i=0;i<5;i++){assert(a[i]>=0&&a[i]<=5);w+=a[i]*base[i];}
    return w;
}
int child(bool reverse,int u,int d){return N-1-(reverse?d*K+u:u*K+d);}
long long refined=0,cases=0;

// Detailed check for one edge. All counts here use their actual
// first-class indices, including u and d. No search tables are inputs.
void refine(int e,int z,int raw,int fast){
    ++refined;
    const auto [g,h,r,p]=steps[e];
    const auto &a=digits[z/K], &b=digits[z%K];
    Counts u{},d{},m{};
    bool full[5]{};
    if(p)for(int i=0;i<5;i++)u[ui(i)]=a[i];
    for(int i=0;i<5;i++)for(int j=0;j<5;j++)if(i||j){
        int x=a[i],y=b[j],l=(j+5-i)%5;
        bool sparse=(i+j)%5==4;
        int nu=sparse?max(0,x+y-6):lowU[x][y];
        int nd=sparse?max(0,x+y-6):lowD[x][y];
        u[ui(i)]=max(u[ui(i)],nu);
        d[l]=max(d[l],nd);
        if(!sparse&&x+y>=8)full[l]=true;
    }
    assert(child(r,key(u),key(d))==fast);
    const Offers zero{};
    auto it=costs.find(10*z+e);
    const auto &fees=it==costs.end()?zero:it->second;
    int possible_pos=0,possible_neg=0;
    for(int i=0;i<5;i++){
        m[i]=a[i]+b[4-i]-5;
        int low=min(u[ui(i)],d[di(i)]);
        assert(low>=m[i]-1);
        if(low<m[i])possible_pos|=1<<i;
        if(m[i]>=-1&&m[i]<5&&fees.give[i][max(low,m[i]+1)]>0)
            possible_neg|=1<<i;
    }

    for(int neg=possible_neg;;neg=(neg-1)&possible_neg){
        int avail=possible_pos&~neg;
        for(int pos=avail;;pos=(pos-1)&avail){
            ++cases;
            auto U=u,D=d;
            int adjustment=0;
            for(int i=0;i<5;i++){
                int v=m[i]+((neg>>i)&1)-((pos>>i)&1);
                U[ui(i)]=max(U[ui(i)],v);
                D[di(i)]=max(D[di(i)],v);
                if(pos>>i&1)adjustment-=fees.take[i][m[i]-1];
                if(neg>>i&1)adjustment+=fees.give[i][min(U[ui(i)],D[di(i)])];
            }
            int price_here=table[g][z];
            if(g==4&&(neg&4)&&covers(z,wide))price_here=min(price_here,40);
            for(auto f:flags[g])if(z==f.z && (neg>>f.i&1))
                price_here=min(price_here,f.v);
            int demand=price_here+raw+adjustment;
            int y=child(r,key(U),key(D));
            if(demand>table[h][y]){
                std::cerr<<"ordinary failure "<<e<<" "<<z<<" "<<pos<<" "<<neg<<" "<<y<<" "<<demand<<" "<<int(table[h][y])<<"\n";
                std::abort();
            }
            if(h==4&&covers(y,wide)&&(r||!full[2]))assert(demand<=40);
            for(auto f:flags[h])if(demand>f.v&&covers(y,f.z)){
                // At this particular child, both matched inputs are
                // really occupied and the rounded joint vacancy is zero.
                int j=f.i;
                if(full[r?j:4-j])continue;
                int i=3*(r?4-j:j)%5;
                assert((r?di(i):ui(i))==j);
                if(m[i]>1 || ((neg>>i&1)&&m[i]!=-1))continue;
                int extra=0;
                if(m[i]==1&&!(pos>>i&1)){
                    int lim=5-max(digits[f.z/K][j],digits[f.z%K][4-j]);
                    extra=fees.take[i][lim];
                }
                if(demand>f.v+extra){
                    std::cerr<<"flag failure "<<e<<" "<<z<<" "<<pos<<" "<<neg<<" "<<y<<" "<<f.z<<" "<<demand<<" "<<f.v<<" "<<extra<<"\n";
                    std::abort();
                }
            }
            if(!pos)break;
        }
        if(!neg)break;
    }
}

// Use ten fields of five bits each to compute all weak caps, taking
// maxima by bitwise union. Map five such fields to a base-six limb.
Word mark(int x,int i){return ((Word(1)<<x)-1)<<(5*i);}
int first3[32768],last2[1024];
int limb(Word w){return first3[w&32767]+last2[(w>>15)&1023];}

void verify(){
    for(int i=0;i<32768;i++)
        first3[i]=bits(i&31)+6*bits((i>>5)&31)+36*bits(i>>10);
    for(int i=0;i<1024;i++)last2[i]=216*bits(i&31)+1296*bits(i>>5);
    long long checked=0;
    for(int a=0;a<K;a++){
        Word effect[5][6]{};
        for(int j=0;j<5;j++)for(int i=0;i<5;i++)if(i||j){
            int x=digits[a][i];
            for(int y=0;y<=5;y++){
                int t=max(0,x+y-6);
                bool sparse=(i+j)%5==4;
                effect[j][y]|=mark(sparse?t:lowU[x][y],ui(i))
                            |mark(sparse?t:lowD[x][y],5+(j-i+5)%5);
            }
        }
        for(int b=0;b<K;b++){
            Word w=0;
            for(int j=0;j<5;j++)w|=effect[j][digits[b][j]];
            int z=a*K+b,u=limb(w),d=limb(w>>25);
            int L=4*(price[a]+price[b]-30);
            for(int i=0;i<10;i++){
                auto [g,h,r,p]=steps[i];
                int y=child(r,p?twice[a]:u,d);
                if(table[g][z]+L>cutoff[h][y]||(changed[z]>>i&1))
                    refine(i,z,L,y);
                ++checked;
            }
        }
    }
    assert(checked==604661760);
    std::cout<<"Verified "<<checked<<" source and step pairs\n";
    std::cout<<"Detailed checks "<<refined<<" with "<<cases<<" mask assignments\n";
}
}  // namespace

int main(int argc,char**argv){
    assert(argc==4);
    initialize();
    read_tables(argv[1],argv[2]);
    read_offers(argv[3]);
    verify();
}
