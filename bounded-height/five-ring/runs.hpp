// For each group the low-offset automaton remembers all possible
// selected digits at once. Bits 0..4 are those digits. A completed
// block at group 0 sets bit 6, and a pending marker uses bit 5.
namespace {
constexpr int half(int x) { return (x + 1) / 2; }
constexpr int weight(int i) { return i ? 11 : 16; }

struct Runs {
    const int e; // sparse sum class
    const bool low;
    const string marker;
    const int demand;
    Runs(int digit, bool early)
        : e(digit), low(early),
          marker(e == 2 ? "KKAAKKAAKA" : e == 3 ? "KAKKAKAAAK" : "KKKK*KAAA*"),
          demand(e == 2 ? 90 : e == 3 ? 94 : 42) {}

    int partner(int i) const { return (e + 5 - i) % 5; }
    int next(int i) const { return (e + 10 - 2 * i) % 5; }
    bool marked(const Five &a, const Five &b) const {
        for (int i = 0; i < 10; i++)
            if (marker[i] != '*' && marker[i] - 'A' != (i < 5 ? a[i] : b[i - 5]))
                return false;
        return true;
    }
    bool covered(const Five &b) const {
        int missing = e == 3 ? 4 : 3;
        for (int i = 0; i < 5; i++) {
            bool found = false;
            for (int j = 0; j < 5; j++) {
                int s = (i + j) % 5;
                if ((i || j) && b[j] >= 2 && s != e && s != missing)
                    found = true;
            }
            if (!found)
                return false;
        }
        return true;
    }
    int advance(int g, int tag, const Five &a, const Five &b) const {
        if (!low || (e == 4 && g != 1 && g != 3))
            return 0;
        if (g == 1 && e != 4) {
            if (!(tag & 64))
                return 0;
            if (e == 2)
                return a == Five{10, 10, 0, 10, 10} && b == Five{10, 0, 0, 0, 0} ? 32 : 0;
            return a[0] == 10 && a[1] == 0 && a[2] == 10 && a[3] == 10 &&
                           b[0] == 10 && !b[1] && !b[2] && !b[3]
                       ? 32 : 0;
        }
        auto selected = [&](int i) { return (tag >> i & 1) || b[partner(i)] >= 9; };
        if (g == 0 || g == 1) {
            int i = e == 2 ? 1 : 2;
            if (!selected(i) || a[i] < 7)
                return 0;
            for (int j = 0; j < 5; j++)
                if (j != i && a[j])
                    return 0;
            return g == 0 ? 64 : 32;
        }
        if ((g == 2 || g == 3) && !covered(b))
            return 0;
        if (g == 4)
            return selected(3) ? 1 << next(3) : 0;
        if (g == 2)
            return selected(e == 2 ? 2 : 0) ? 1 << 3 : 0;
        int out = 0;
        for (int i = 0; i < 5; i++)
            if (selected(i))
                out |= 1 << next(i);
        return out;
    }
};
} // namespace
