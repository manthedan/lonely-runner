// Check two configurations modulo 25 under prescribed exclusions.
#include <array>
#include <bitset>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;
using Mask = uint32_t;
Mask at(int i) { return 1u << ((i + 100) % 25); }
vector<Mask> motifs;
void build() {
    for (int q = 1; q < 25; q++)
        if (q % 5)
            for (int h = q % 5; h < 25; h += 5) {
                Mask six = 0;
                for (int i = -3; i <= 2; i++)
                    six |= at(q + i * h);
                motifs.push_back(six);
                Mask units = 0;
                for (int i : {-2, 0, 1, 2, 3})
                    units |= at(q + i * h);
                motifs.push_back(units);
            }
}
long long tests[10]{};
void check(Mask omitted, int n) {
    for (int i = 0; i < 5; i++) {
        int count = 0;
        for (int j = i; j < 25; j += 5)
            count += bool(omitted & at(j));
        if (count > n - 5)
            return;
    }
    tests[n]++;
    Mask held[200];
    int count = 0;
    for (Mask m : motifs)
        if (!(m & omitted)) {
            if (n == 9)
                return;
            for (int j = 0; j < count; j++)
                if (bitset<25>(held[j] & m).count() <= 1)
                    return;
            held[count++] = m;
        }
    throw runtime_error("uncovered case");
}
void choose(int n, int left, int first = 0, Mask omitted = 0) {
    if (!left) {
        check(omitted, n);
        return;
    }
    for (int i = first; i <= 25 - left; i++)
        choose(n, left - 1, i + 1, omitted | at(i));
}
int main() {
    build();
    if (motifs.size() != 200)
        throw runtime_error("motif count");
    for (int n : {9, 8}) {
        choose(n, n);
        cout << n << " exclusions, " << tests[n] << " cases passed\n";
    }
}
