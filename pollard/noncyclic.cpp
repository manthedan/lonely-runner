// Optional exact search at (a,b,t) = (12,12,6) in the plane over F_5.
// Points (x,y) are bits x+5y. No floating point and no search library.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using Mask = std::uint32_t;
using Row = std::array<Mask,25>;

static void require(bool b) {
    if (!b) throw std::logic_error("consistency check failed");
}

static int point(int x, int y) {
    return (100+x)%5 + 5*((100+y)%5);
}

static int minus_point(int x, int y) {
    return point(x%5-y%5, x/5-y/5);
}

static Row make_masks(Mask A) {
    Row row{};
    for (int z=0; z<25; ++z)
        for (int b=0; b<25; ++b)
            if ((A >> minus_point(z,b)) & 1)
                row[z] |= Mask(1) << b;
    return row;
}

static int score(const Row &m, Mask B) {
    int result=0;
    for (Mask mask : m)
        result += std::min(6, __builtin_popcount(B & mask));
    return result;
}

// Every invertible linear map followed by a translation to put an
// element of A at zero. Applying the same linear map to B preserves
// the score. B may be translated independently.
static void mark_orbit(Mask A, std::vector<bool> &seen) {
    for (int u=0; u<25; ++u) for (int v=0; v<25; ++v) {
        if (((u%5)*(v/5)-(u/5)*(v%5)) % 5 == 0) continue;
        for (int base=0; base<25; ++base) if ((A>>base)&1) {
            Mask image=0;
            for (int i=0; i<25; ++i) if ((A>>i)&1) {
                int x=i%5-base%5, y=i/5-base/5;
                int j=point(x*(u%5)+y*(v%5),x*(u/5)+y*(v/5));
                image |= Mask(1)<<j;
            }
            require((image&1) && __builtin_popcount(image)==12);
            seen[image]=true;
        }
    }
}

int main() {
    std::vector<bool> seen(1u<<25);
    std::vector<Mask> choices, representatives;
    for (Mask S=1; S<(1u<<25); S+=2) if (__builtin_popcount(S)==12) {
        choices.push_back(S);
        if (!seen[S]) {
            representatives.push_back(S);
            mark_orbit(S, seen);
        }
    }
    require(choices.size()==2496144 && representatives.size()==492);
    // The two identical sets consisting of points 0,...,11 attain 109.
    require(score(make_masks(4095), 4095)==109);
    // Translating B permutes all 25 counts for every A. Enumerate
    // every second set above, then score each translation orbit once.
    // A nonzero translation has cycles of length 5 or 25, so it cannot
    // stabilize a set of size 12. Exactly 12 translates contain zero.
    std::fill(seen.begin(),seen.end(),false);
    std::vector<Mask> distinct;
    for (Mask B : choices) if (!seen[B]) {
        distinct.push_back(B);
        for (Mask bases=B; bases; bases&=bases-1) {
            int base=__builtin_ctz(bases);
            Mask image=0;
            for (Mask bits=B; bits; bits&=bits-1) {
                int i=__builtin_ctz(bits);
                image |= Mask(1) << (minus_point(i,base));
            }
            require((image&1) && !seen[image]);
            seen[image]=true;
        }
    }
    require(distinct.size()*12==choices.size());
    int best=144;
    for (Mask A : representatives) {
        Row m=make_masks(A);
        for (Mask B : distinct)
            best=std::min(best, score(m,B));
    }
    std::cout << representatives.size() << " representatives, "
              << choices.size() << " second sets, minimum " << best << '\n';
    require(best==109);
}
