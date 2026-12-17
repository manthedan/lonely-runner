// At the upper offset keep the greatest arriving value and the possible
// fresh start on the same edge. A direct payment at the child after
// group one uses only its lower bound on the second input in class zero.
namespace {
struct Arrival {
    int role = -1, carried = 0, threshold = 0, fresh = 0, pay = 0;
    bool operator<(const Arrival &b) const {
        return std::tie(role, carried, threshold, fresh, pay) <
               std::tie(b.role, b.carried, b.threshold, b.fresh, b.pay);
    }
};
constexpr int weight(int i) {
    return i ? 5 : 7;
}
constexpr int half(int a) {
    return (a + 1) / 2;
}
constexpr int successor(int i) {
    return (14 - 2 * i) % 5;
}
constexpr bool start(int a, int b) {
    return a >= 7 && b >= 1 && b <= 8 && !((a & b) & 1) && a + b >= 9 && a + b < 19 && half(a) != half(b);
}
constexpr int lower_start(int a, int b) {
    int c = 10 - half(a) - half(b);
    return (a >= 7 && b >= 1 && b <= 8 && ((a | b) & 1) && half(a) != half(b) && c >= 1 && c <= 5) ? c : 0;
}
constexpr int gain(int i, int a, int b) {
    return weight(i) * a + weight(4 - i) * (b - 10);
}

struct High {
    std::map<Arrival, int> lookup;
    vector<Arrival> data{Arrival{}};
    int save(Arrival h) {
        if (!h.pay && !h.carried && !h.fresh)
            return 0;
        auto &id = lookup[h];
        if (!id) {
            id = data.size();
            data.push_back(h);
        }
        return id;
    }
    int paid(int target) { return save(Arrival{-1, 0, 0, 0, target}); }
    int incoming(int tag, const Five &a, const Five &b, int &loss, int rate) const {
        auto h = data[tag];
        if (h.pay && b[0] >= h.pay)
            loss += rate;
        if (h.role < 0)
            return 0;
        int v = h.carried;
        if (h.threshold && a[h.role] >= h.threshold)
            v = std::max(v, h.fresh);
        return v;
    }
    int outgoing(int tag, int score, int g, int child, const Five &a, const Five &b) {
        if (g != 1 && g != 3)
            return 0;
        if (child == 2)
            return 0;
        int role = data[tag].role;
        for (int i : {0, 1, 2, 4}) {
            if ((g == 1 && i != 2) || (child == 1 && i != 1))
                continue;
            int x = a[i], y = b[4 - i];
            if (!x)
                continue;
            bool full = true, loose = true;
            for (int j = 0; j < 5; j++)
                if (j != i) {
                    if (a[j] > 1 || b[4 - j] < 9)
                        full = false;
                    if (a[j] > 1 || b[4 - j] < 7)
                        loose = false;
                }
            bool fresh = full && start(x, y);
            int carried = i == role && score ? std::clamp(score + gain(i, x, y), 0, 91) : 0;
            if (g == 1) {
                if (!loose || x < 6 || y > 5)
                    return 0;
                if (carried >= 31)
                    return paid(8);
                if (fresh)
                    return paid(std::max(8, 19 - x - y));
                return 0;
            }
            if (!full || (!carried && !fresh))
                continue;
            int offer = fresh ? (child == 1 ? 91 : weight(i) * x) : 0;
            if (offer <= carried)
                offer = 0;
            return save(Arrival{successor(i), carried, offer ? 19 - x - y : 0, offer, 0});
        }
        return 0;
    }
};

// At the lower offset retain a finite list of possible upper pairs.
// Tag 0 has no prepaid charge. Tags 1..10 require a terminal B_0
// threshold. Larger tags refer to the pool below.
struct Low {
    struct State {
        int i, a, b;
        bool first;
        array<int, 9> values;
        array<int, 121> next{};
    };
    std::deque<State> pool;
    std::map<__int128, int> index;
    int cap[11][11]{};
    void init() {
        for (auto file : {"upper1.txt", "upper2.txt"}) {
            std::ifstream in(file);
            for (int i = 0; i < 5; i++)
                for (int a = 0; a <= 10; a++)
                    for (int b = 0; b <= 10; b++) {
                        int u, d;
                        in >> u >> d;
                        assert(in);
                        if (i == 4)
                            cap[a][b] = std::max(cap[a][b], 10 - d);
                    }
        }
    }
    int role(int tag) const {
        assert(tag >= 100);
        return successor(pool[tag - 100].i);
    }
    int save(State s) {
        __int128 key = s.first + 2 * (s.b + 11 * (s.a + 11 * s.i));
        bool live = false;
        for (int v : s.values) {
            assert(0 <= v && v <= 91);
            key = 100 * key + v;
            live |= v > 0;
        }
        if (!live)
            return -1;
        auto &id = index[key];
        if (!id) {
            id = 100 + pool.size();
            pool.push_back(s);
        }
        return id;
    }
    static int slot(int a, int b, int x, int y) { return 3 * (x - a + 1) + y - b + 1; }
    static bool valid(int a, int b, int c, int x, int y, int z) {
        int r = half(x), s = half(y), t = half(z);
        if (!r || !s || !t || r + s + t != 10 || (r == s && r >= 3) || x + y + z < 19)
            return true;
        return a <= 2 * r && b <= 2 * s && c <= 2 * t && a + b + c <= 37 - x - y - z;
    }
    int begin(int i, int a, int b, bool direct) {
        State v{i, a, b, true, {}};
        for (int x = a - (a & 1); x <= a + (a & 1); x++)
            for (int y = b - (b & 1); y <= b + (b & 1); y++) {
                if (start(x, y))
                    v.values[slot(a, b, x, y)] = direct ? 91 : weight(i) * x;
            }
        return save(v);
    }
    int advance(int tag, int c, int d) {
        auto &s = pool[tag - 100];
        auto &answer = s.next[c * 11 + d];
        if (answer)
            return answer;
        int i = s.i, a = s.a, b = s.b, j = successor(i);
        State v{j, c, d, false, {}};
        for (int r = 0; r < 9; r++)
            if (s.values[r]) {
                int x = a - 1 + r / 3, y = b - 1 + r % 3;
                for (int z = std::max(1, c - (c & 1)); z <= c + (c & 1); z++) {
                    if (z > cap[x][y] || !valid(a, b, c, x, y, z) || (s.first && x + y + z < 19))
                        continue;
                    for (int w = d - (d & 1); w <= d + (d & 1); w++) {
                        if (x + w > 10)
                            continue;
                        int &dest = v.values[slot(c, d, z, w)];
                        dest = std::max(dest, std::min(91, s.values[r] + gain(j, z, w)));
                    }
                }
            }
        return answer = save(v);
    }
    bool ending(int tag, int e) const {
        const auto &s = pool[tag - 100];
        assert(s.i == 2);
        for (int r = 0; r < 9; r++)
            if (s.values[r] >= 31) {
                int x = s.a - 1 + r / 3, y = s.b - 1 + r % 3;
                if (x < 6 || y > 5)
                    continue;
                for (int z = std::max(8, e - (e & 1)); z <= e + (e & 1); z++)
                    if (z <= cap[x][y] && valid(s.a, s.b, e, x, y, z))
                        return true;
            }
        return false;
    }
};
} // namespace
