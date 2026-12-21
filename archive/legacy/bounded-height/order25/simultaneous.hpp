// Exact check of simultaneous attainability of the five difference minima.
// Each variable (A_r, B_s, F_t, D_h) is a five-bit mask. A set of possible
// masks is stored in a 32-bit word, one bit for each mask.
struct Simultaneous {
    using Word = uint32_t;
    using Domains = array<Word,20>;
    Word sizes[6]{}, translates=0;
    Word allowed[2][2][32][32][32]{};

    static Word bit(int x) { return Word(1) << x; }
    Simultaneous() {
        Word supersets[32]{};
        for (int x=0; x<32; x++) {
            sizes[__builtin_popcount(x)] |= bit(x);
            bool first=true;
            int z=x;
            for (int k=1; k<5; k++) {
                z=(2*z)%32+z/16;
                if (z<x) first=false;
            }
            if (first) translates |= bit(x);
            for (int y=0; y<32; y++) if ((y&x)==x)
                supersets[x] |= bit(y);
        }
        for (int carry : {0,1}) for (int borrow : {0,1})
            for (int a=0; a<32; a++) for (int b=0; b<32; b++)
                for (int f=0; f<32; f++) {
                    int d=0;
                    for (int i=0; i<5; i++) if ((a>>i)&1)
                        for (int j=0; j<5; j++) if ((b>>j)&1)
                            if (!((f>>((i+j+carry)%5))&1))
                                d |= 1<<((j-i+5-borrow)%5);
                    allowed[carry][borrow][a][b][f]=supersets[d];
                }
    }

    bool solve(Domains v) const {
        // Delete each option unsupported by a local four-variable relation.
        bool changed;
        do {
            changed=false;
            for (int r=0; r<5; r++) for (int s=0; s<5; s++) if (r+s) {
                Word &A=v[r], &B=v[5+s], &F=v[10+(r+s)%5],
                     &D=v[15+(s-r+5)%5];
                const auto &table=allowed[r+s>=5][s<r];
                Word a=0,b=0,f=0,d=0;
                for (Word x=A; x; x&=x-1) {
                    const auto &tx=table[__builtin_ctz(x)];
                    for (Word y=B; y; y&=y-1) {
                        const auto &ty=tx[__builtin_ctz(y)];
                        for (Word z=F; z; z&=z-1) {
                            Word h=ty[__builtin_ctz(z)] & D;
                            if (h) {
                                a|=x&-x;
                                b|=y&-y;
                                f|=z&-z;
                                d|=h;
                            }
                        }
                    }
                }
                if (!a) return false;
                if (a!=A || b!=B || f!=F || d!=D) {
                    changed=true;
                    A=a; B=b; F=f; D=d;
                }
            }
        } while (changed);
        // Try every option in a smallest domain still having multiple options.
        int best=-1, count=33;
        for (int j=0; j<20; j++) {
            int n=__builtin_popcount(v[j]);
            if (!n) return false;
            if (n>1 && n<count) {
                best=j;
                count=n;
            }
        }
        if (best<0) return true;
        for (Word t=v[best]; t; t&=t-1) {
            v[best]=t&-t;
            if (solve(v)) return true;
        }
        return false;
    }

    bool possible(const Counts &a,const Counts &b,
                  const Counts &f,const Counts &d) const {
        Domains v;
        for (int r=0; r<5; r++) {
            v[r]=sizes[a[r]];
            v[5+r]=sizes[b[r]];
            v[10+r]=sizes[f[r]];
            v[15+r]=sizes[d[r]];
        }
        // Multiplication by 1+5t, followed by adding 5u to A and 5v to B,
        // shifts F_0,F_1,D_j by u+v,t+u+v,jt+v-u. Prescribe all three shifts.
        v[10]&=translates;
        v[11]&=translates;
        for (int r=0; r<5; r++) if (d[r] && d[r]!=5) {
            v[15+r]&=translates;
            break;
        }
        return solve(v);
    }
};
