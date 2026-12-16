// Independent small-group tests of the three-set bound.
// Invariant factors are written as direct-product orders, not group generators.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <utility>
#include <vector>

using Mask = std::uint32_t;

static void require(bool condition) {
    if (!condition) throw std::runtime_error("failed comparison");
}

static int pop(Mask x) { return __builtin_popcount(x); }

struct Group {
    int n = 1, l = 0;
    std::vector<int> factors;
    int add[20][20]{}, neg[20]{};

    int sum(int a, int b) const {
        int value = 0, place = 1;
        for (int d : factors) {
            value += ((a % d + b % d) % d) * place;
            a /= d;
            b /= d;
            place *= d;
        }
        return value;
    }

    explicit Group(std::vector<int> orders) : factors(std::move(orders)) {
        for (int d : factors) n *= d;
        require(n > 1 && n <= 20);
        // The smallest divisor equal to 2 mod 3, if any, is prime.
        for (int d = 2; d <= n; d += 3)
            if (n % d == 0) { l = n / d; break; }
        for (int a = 0; a < n; ++a)
            for (int b = 0; b < n; ++b)
                if ((add[a][b] = sum(a,b)) == 0) neg[a] = b;
    }
    Mask translate(Mask a, int r, bool reflect = false) const {
        Mask b = 0;
        while (a) {
            int x = __builtin_ctz(a);
            b |= Mask(1) << add[reflect ? neg[x] : x][r];
            a &= a-1;
        }
        return b;
    }
    bool canonical(Mask a) const {
        for (int r = 1; r < n; ++r) if (translate(a,r) < a) return false;
        return true;
    }
};

static long long profiles = 0, pairs = 0, sharp = 0;
static void check(const Group& g, int only = -1) {
    int n = g.n, l = g.l;
    std::vector<Mask> classes[21];
    for (Mask a = 1; a < Mask(1) << n; ++a) {
        int k = pop(a);
        if (only >= 0 && k != only) continue;
        if (3*k >= n+l && g.canonical(a)) classes[k].push_back(a);
    }
    for (int k = 1; k <= n; ++k) {
        const auto& v = classes[k];
        if (v.empty()) continue;
        ++profiles;
        int best = n*n+1;
        for (unsigned i = 0; i < v.size(); ++i) {
            // A and B can be translated independently. Compensate on C.
            Mask rev[20];
            for (int z = 0; z < n; z++) rev[z] = g.translate(v[i],z,true);
            for (unsigned j = 0; j <= i; ++j) {
                ++pairs;
                int freq[21]{};
                for (int z = 0; z < n; ++z) ++freq[pop(v[j] & rev[z])];
                // Exact minimum over all third sets of size k.
                int left = k, value = 0;
                for (int q = 0; left; ++q) {
                    int h = std::min(freq[q],left);
                    value += q*h;
                    left -= h;
                }
                best = std::min(best,value);
            }
        }
        int s = 3*k-n;
        if (s >= 2*l) {
            require(16*best >= 3*s*s);
        } else {
            int h = (s-l)/3;
            require(s-l == 3*h);
            int rhs = 3*l*h + (2*l == n ? 0 : h*h);
            require(16*best >= std::min(3*s*s,16*rhs));
            if (10*h <= l) {
                ++sharp;
                require(best == rhs);
            }
        }
    }
}

// Check every way of adding one extra to each fixed core in Z/55.
// Each of the two boundary labels has eleven lifts.
static void boundary() {
    int ways = 0, equal = 0;
    std::vector<int> outside;
    Mask low = 0;
    for (int x = 0; x < 55; ++x) {
        if (x%5 == 2 || x%5 == 3) low |= Mask(1) << (x%5);
        else outside.push_back(x);
    }
    for (int a : outside)
        for (int b : outside)
            for (int c : outside) {
                int total = 0;
                for (int x = 0; x < 55; ++x) {
                    if (x != a && !(low >> (x%5) & 1u)) continue;
                    for (int y = 0; y < 55; ++y) {
                        if (y != b && !(low >> (y%5) & 1u)) continue;
                        int z = (110-x-y)%55;
                        total += (z==c || (low >> (z%5) & 1u));
                    }
                }
                bool optimal = a%5 && b%5 && c%5 && !(a%5 == b%5 && b%5 == c%5);
                require(total >= 34 && (total == 34) == optimal);
                ++ways;
                equal += optimal;
            }
    require(ways == 35937 && equal == 7986);
    std::cout << ways << " extra triples, " << equal << " minimizers\n";
}

int main() {
    for (int n = 2; n <= 16; ++n) check(Group({n}));
    for (auto f : std::vector<std::vector<int>>{
            {2,2}, {2,4}, {2,2,2}, {3,3}, {2,6},
            {2,8}, {4,4}, {2,2,4}, {2,2,2,2}})
        check(Group(f));
    check(Group({20}),11);
    check(Group({2,10}),11);
    std::cout << profiles << " group-size cases, " << pairs
              << " unordered translation pairs, " << sharp << " sharp cases\n";
    boundary();
}
