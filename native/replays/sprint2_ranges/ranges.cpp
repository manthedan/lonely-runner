// Standalone integer replay for every 5001 <= n < 200000000.
// Build: c++ -O3 -std=c++17 ranges.cpp -o ranges
#include <algorithm>
#include <iostream>
#include <limits>
#include <vector>

int main() {
    static_assert(std::numeric_limits<int>::digits >= 31);
    constexpr int first = 5001, last = 199999999;
    const int limit = last / 2;
    // Odd integers y use index y/2. err[y/2] = 2^omega(y).
    std::vector<int> phi(limit/2 + 1), err(limit/2 + 1, 1);
    for (int y=1; y<=limit; y+=2) phi[y/2] = y;
    for (int p=3; p<=limit; p+=2) {
        if (phi[p/2] != p) continue;
        for (int y=p; y<=limit; y+=2*p) {
            phi[y/2] -= phi[y/2]/p;
            err[y/2] *= 2;
        }
    }
    int blocks = 0;
    for (int L=first; L<=last; ) {
        const int U = std::min(last, L + L/5), N = U/2;
        std::vector<int> hist(N+1, 0);
        for (int y=1; y<=N; y+=2) {
            int v = phi[y/2];
            const long long m = 1LL*(L-y)*v - 1LL*(err[y/2]-1)*y;
            const int root = std::max(v, int((m+3*y-1)/(3*y)));
            const int floor_even = int((3LL*L*v-8LL*y*(2*err[y/2]-1)+24LL*y-1)/(24LL*y));
            int x = y;
            while (2*x <= N) {
                // Record the first even label of a pair, or the last singleton.
                ++hist[std::min(std::max(v, floor_even), root)];
                x *= 4;
                v *= 4;
            }
            // Even number of even labels, including zero.
            if (x <= N) ++hist[root];
        }
        int cap=0, at=-1;
        long long worst=-500LL*N;
        for (int t=0; t<=N; ++t) {
            cap += hist[t];
            const long long net = 500LL*cap - 499LL*t;
            if (net > 0) {
                std::cerr << "FAIL L=" << L << " U=" << U << " t=" << t
                          << " capacity=" << cap << '\n';
                return 1;
            }
            if (hist[t] && net>worst) { worst=net; at=t; }
        }
        std::cout << L << ' ' << U << ' ' << cap << ' ' << worst << ' ' << at << std::endl;
        L = U+1;
        ++blocks;
    }
    std::cout << "PASS " << first << ' ' << last << ' ' << blocks << '\n';
}
