// Optional exact search for the sixteen smallest sum counts in Z/25Z
// for sets of sizes six and nine. Point i is encoded by bit i.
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

// Common multiplication by a unit and independent translations of
// the two inputs only permute the 25 counts.
static void mark_orbit(Mask A, std::vector<bool> &seen) {
    for (int u=1; u<25; ++u) if (u%5)
        for (int base=0; base<25; ++base) if ((A>>base)&1) {
            Mask image=0;
            for (int i=0; i<25; ++i) if ((A>>i)&1)
                image |= Mask(1) << (u*(i+25-base)%25);
            require((image&1) && __builtin_popcount(image)==6);
            seen[image]=true;
        }
}

static Row make_masks(Mask A) {
    Row row{};
    for (int z=0; z<25; ++z)
        for (int a=0; a<25; ++a) if ((A>>a)&1)
            row[z] |= Mask(1) << ((25+z-a)%25);
    return row;
}

static int score(const Row &m, Mask B) {
    int hist[7]={};
    for (Mask mask : m) ++hist[__builtin_popcount(mask & B)];
    int result=0, left=16;
    for (int i=0; i<=6; ++i) {
        int take=std::min(left,hist[i]);
        result += i*take;
        left -= take;
    }
    return result;
}

int main() {
    std::vector<bool> seen(1u<<25);
    std::vector<Mask> choices, representatives;
    for (Mask S=1; S<(1u<<25); S+=2) {
        int size=__builtin_popcount(S);
        if (size==9) choices.push_back(S);
        if (size==6 && !seen[S]) {
            representatives.push_back(S);
            mark_orbit(S,seen);
        }
    }
    require(choices.size()==735471 && representatives.size()==366);
    require(score(make_masks(63),511)==9);
    // Translating B permutes all 25 counts for every A. Enumerate
    // every second set above, then score each translation orbit once.
    // A nonzero translation has cycles of length 5 or 25, so it cannot
    // stabilize a set of size 9. Exactly 9 translates contain zero.
    std::fill(seen.begin(),seen.end(),false);
    std::vector<Mask> distinct;
    for (Mask B : choices) if (!seen[B]) {
        distinct.push_back(B);
        for (Mask bases=B; bases; bases&=bases-1) {
            int base=__builtin_ctz(bases);
            Mask image=0;
            for (Mask bits=B; bits; bits&=bits-1) {
                int i=__builtin_ctz(bits);
                image |= Mask(1) << ((i+25-base)%25);
            }
            require((image&1) && !seen[image]);
            seen[image]=true;
        }
    }
    require(distinct.size()*9==choices.size());
    int best=54;
    for (Mask A : representatives) {
        Row m=make_masks(A);
        for (Mask B : distinct)
            best=std::min(best,score(m,B));
    }
    std::cout << representatives.size() << " representatives, "
              << choices.size() << " second sets, minimum " << best << '\n';
    require(best==9);
}
