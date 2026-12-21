// Exact finite sanity checks of the polynomial gap in polynomial.md.
// Compile with a C++17 compiler and assertions enabled.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

using Polynomial = std::vector<int>;

void multiply(Polynomial &poly, int p, int slope) {
    poly.push_back(0);
    for (int i = static_cast<int>(poly.size()) - 1; i; --i)
        poly[i] = (poly[i] + slope * poly[i - 1]) % p;
}

void verify(int p, int n, bool special_only) {
    const int h = n / p, bound = 2 * n - 3 * h;
    std::int64_t checks = 0;
    int widest = 0;
    for (int u = 2; u < p; ++u)
        for (int v = u + 1; v < p; ++v) {
            if (special_only && (u != p - 2 || v != p - 1))
                continue;
            Polynomial A{1};
            for (int a = 0; a < n; ++a) {
                Polynomial B = A;
                for (int b = 0; b < n && b + a <= bound; ++b) {
                    Polynomial C = B;
                    for (int c = 0; c < n && a + b + c <= bound; ++c) {
                        assert(C[0] && C.back());
                        int last = 0;
                        for (int j = 1; j <= a + b + c; ++j) {
                            if (C[j]) {
                                widest = std::max(widest, j - last);
                                last = j;
                            }
                        }
                        assert(widest <= 3 * h);
                        ++checks;
                        multiply(C, p, v);
                    }
                    multiply(B, p, u);
                }
                multiply(A, p, 1);
            }
        }
    std::cout << "p " << p << ", n " << n << ", triples " << checks << ", maximum gap " << widest
              << " of " << 3 * h << std::endl;
}

int main() {
#ifdef NDEBUG
#error "Assertions are required."
#endif
    for (auto p : {5, 7, 11, 13, 17, 19, 23, 29})
        verify(p, p, false);
    for (auto p : {5, 7})
        verify(p, p * p, false);
    verify(5, 125, false);
    verify(7, 343, true);
}
