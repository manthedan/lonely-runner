// Check the centered triangle bound at k = 10.
// C++17. No assumptions on assertions or native CPU extensions.
#include <cstdint>
#include <iostream>
#include <utility>
#include <vector>

using Mask = std::uint64_t;

int size(Mask x) {
    int n = 0;
    for (; x; x &= x-1) ++n;
    return n;
}

int main() {
    std::vector<std::pair<Mask, int>> shapes;
    for (int w=7; w<=12; ++w)
        for (Mask a=(1u<<w)+1; a<(2u<<w); a+=2)
            if (size(a)==8) shapes.push_back({a, w});
    if (shapes.size()!=792) return 1;

    for (auto [a, u] : shapes) for (auto [b, v] : shapes) {
        // Sums with at least one and at least two representations.
        // Bit 12 + i records the count for sum i.
        Mask represented=0, multiple=0;
        for (int i=0; i<=u; ++i) if ((a>>i)&1) {
            Mask t=b<<(12+i);
            multiple |= represented&t;
            represented |= t;
        }
        for (int w=7; w<=12; ++w) {
            for (int m=(u+v+w-14)/2; 2*m<=u+v+w+15; ++m) {
                // To have <=1 representation at target m, the third
                // summand's endpoints must avoid multiple, and at least
                // seven of its eight positions must avoid represented.
                Mask ends=(Mask(1)<<(12+m)) | (Mask(1)<<(12+m-w));
                if ((ends&multiple) || size(ends&represented)>1) continue;
                Mask all=((Mask(1)<<(w+1))-1)<<(12+m-w);
                if (size(all&~represented)<7) continue;
                if (size(all&~multiple)<8) continue;
                std::cerr << "Failure at " << a << " " << b << " "
                          << w << " " << m << "\n";
                return 1;
            }
        }
    }
    std::cout << "All triangle checks at 31 passed.\n";
}
