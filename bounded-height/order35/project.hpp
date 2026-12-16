#pragma once
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
#ifdef NDEBUG
#error Run this checker with assertions enabled
#endif

namespace projected {
using namespace std;
using Word = uint64_t;
using Byte = uint8_t;
constexpr int size1 = 350; // 25 choices for the total of units and 14 for the fiber at 0
constexpr int area = size1*size1;
int pc(unsigned a){ return __builtin_popcount(a); }
int rotate5(int mask,int r){
    int t=0;
    for(int i=1;i<5;++i) if(mask>>(i-1)&1) t|=1<<((r*i)%5-1);
    return t;
}
struct Profile{
    int f[5]{},units=0,mask=0;
    // Entries are 2*(number of nonzero inner residues) + (zero present).
    explicit Profile(int x){
        for(int i=1;i<5;++i){
            f[i]=x%14; x/=14;
            units+=f[i]/2;
            mask|=(f[i]&1)<<(i-1);
        }
    }
    int image(int r) const{
        int v=0;
        for(int i=4;i>=1;--i) v=14*v+f[r*i%5];
        return v;
    }
};
int tag(int bits){ return 2*pc(bits>>1)+(bits&1); }
// One byte for every output fiber. Six unary bits count nonzero residues,
// and the seventh bit records the presence of zero. OR takes maxima.
int packed(int bits){ return ((1<<pc(bits>>1))-1)|((bits&1)<<6); }
struct Local{
    Word lower[5][5][14][14]{};
    explicit Local(const string &shape){
        int mn[3][14][14];
        for(auto &t:mn)for(auto &r:t)for(int &c:r)c=127;
        for(int f=0;f<128;++f) if(pc(f)<=2){
            for(int a=0;a<128;++a)for(int b=0;b<128;++b){
                int d=0;
                for(int r=0;r<7;++r) if(a>>r&1)for(int s=0;s<7;++s) if(b>>s&1){
                    if((r||s)&&!(f>>((r+s)%7)&1))d|=1<<((7+s-r)%7);
                }
                mn[pc(f)][tag(a)][tag(b)]&=packed(d);
            }
        }
        for(int i=0;i<5;++i)for(int j=0;j<5;++j)if(i||j){
            int e=shape[(i+j)%5]-'0';
            for(int a=0;a<14;++a)for(int b=0;b<14;++b)
                lower[i][j][a][b]=Word(mn[e][a][b])<<(8*((5+j-i)%5));
        }
    }
};
struct Piece{
    Word nonzero[4][14]{}; // first input i>0 contributes to every j>0
    Word with0[14]{};
    explicit Piece(const Profile& x,const Local& T){
        for(int i=1;i<5;++i)for(int b=0;b<14;++b){
            with0[b]|=T.lower[i][0][x.f[i]][b];
            for(int j=1;j<5;++j)nonzero[j-1][b]|=T.lower[i][j][x.f[i]][b];
        }
    }
};
struct Other{
    Word with0[14]{};
    int y1,y2,y3,y4,n;
    explicit Other(const Profile& y,const Local& T):y1(y.f[1]),y2(y.f[2]),y3(y.f[3]),y4(y.f[4]),n(y.units){
        for(int j=1;j<5;++j)for(int a=0;a<14;++a)with0[a]|=T.lower[0][j][a][y.f[j]];
    }
};
// Each block holds one signature for the first set and one for the second.
// A signature is either the mask of occupied nonzero mod-5 rows at inner
// zero (full case) or just its size (two omissions).
struct Block{ int left,right; };
struct Space{
    bool full;
    int classes,types;
    vector<Block> blocks;
    int id[16][16]{};
    vector<Profile> inputs[16][25];
    vector<Other> seconds[16];
    Local T;
    Space(bool full,const string &s):full(full),classes(full?16:5),types(14*classes),T(s){
        assert((int)s.size()==5);
        for(int i=0;i<classes;++i)for(int j=0;j<classes;++j){
            int r=i*16+j;
            if(full)for(int k=2;k<=4;++k) r=min(r,rotate5(i,k)*16+rotate5(j,k));
            if(r==i*16+j){
                id[i][j]=blocks.size();
                blocks.push_back({i,j});
            }else id[i][j]=id[r/16][r%16];
        }
        assert(blocks.size()==(full?70:25));
        for(int i=0;i<14*14*14*14;++i){
            Profile v(i);
            int z=full?v.mask:pc(v.mask);
            seconds[z].emplace_back(v,T);
            bool use=true;
            for(int k=2;k<=4;++k){
                bool allowed=full?rotate5(z,k)==z:true;
                for(int h=1;h<5;++h)if(s[h]!=s[k*h%5])allowed=false;
                // In the full case the right mask could change too.
                if(!full&&allowed&&v.image(k)<i)use=false;
            }
            if(use)inputs[z][v.units].push_back(v);
        }
    }
    int index(int ma,int mb,int a,int b)const{ return id[ma][mb]*area+a*size1+b; }
    int output(int units,int mask,int inner)const{ return units*types+mask*14+inner; }
    // For each first pair record the minimal total unit count of the output
    // at each of the other three output coordinates. 25 means absent.
    void enumerate(int k,vector<Byte>& raw)const{
        auto [ma,mb]=blocks[k];
        raw.assign(area*types,25);
        const bool detailed=full;
        const int stride=types;
        const bool unordered=ma==mb;
        #pragma omp parallel for schedule(dynamic)
        for(int nx=0;nx<=24;++nx){
            for(const auto& x:inputs[ma][nx]){
                Piece h(x,T);
                for(const auto &y:seconds[mb]){
                    if(unordered && y.n<nx) continue;
                    Word base=h.nonzero[0][y.y1]|h.nonzero[1][y.y2]|h.nonzero[2][y.y3]|h.nonzero[3][y.y4];
                    int inner=2*pc(base&63)+((base>>6)&1);
                    Byte *start=&raw[((nx*14)*size1+14*y.n)*stride+inner];
                    for(int a=0;a<14;++a){
                        Word t=base|y.with0[a];
                        Byte* ptr=start+a*size1*stride;
                        for(int b=0;b<14;++b){
                            unsigned v=(t|h.with0[b])>>8;
                            int u=pc(v&0x3f3f3f3fU);
                            unsigned z=(v>>6)&0x01010101U;
                            int mask=detailed?int((z&1)+((z>>7)&2)+((z>>14)&4)+((z>>21)&8)):pc(z);
                            auto &r=ptr[b*stride+14*mask];
                            if(u<r)r=u;
                        }
                    }
                }
            }
        }
        if(unordered){
            for(int a=0;a<size1;++a)for(int b=0;b<size1;++b)if(a/14>b/14)
                for(int m=0;m<classes;++m)for(int j=0;j<14;++j)
                    raw[(a*size1+b)*types+m*14+j]=raw[(b*size1+a)*types+(full?rotate5(m,4):m)*14+j];
        }
    }
};
} // namespace projected
