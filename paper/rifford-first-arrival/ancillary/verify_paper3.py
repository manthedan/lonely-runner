#!/usr/bin/env python3
"""Exact checks for "How late can the first lonely time be?".

Standard library only; int and fractions.Fraction only, no floating point.
Run:  python3 -OB verify_paper3.py [WORKERS]     (exit status 0 on success)
WORKERS defaults to the number of processors. The run needs about six minutes of
processor time in total, shared among the workers.

PART OF A PROOF. The checks C1-C11 are the finite computations of the table in
the appendix, with the node counts printed there. The checks of the explicit
families, of the table of vectors for k = 8,...,16 and of Bonfioli's family for
k = 8 are complete as well. The constants of the hand proofs are recomputed.

SAMPLES. Checks whose title starts with "sample" test statements that the paper
proves by hand, on finitely many exact examples. They prove nothing by themselves.

NOT CHECKED. The upper bound S_4 <= 31/45, which the paper quotes for comparison
and does not use. The program checks only the family that approaches 31/45.

Conventions. Indices are 0-based here and 1-based in the paper. Endpoints (i,u)
stand for the time u/v_i in the variable s = D*t with D = k+1. The box searches
use integers in units of 1/MESH; enclosures are rounded outward.
"""
import sys
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import ceil, comb, gcd, lcm
from multiprocessing import Pool, cpu_count


class Failed(Exception):
    """A failed check. An ordinary exception, so that worker processes report it."""


def require(ok, message):
    # An explicit exception: unlike an assert statement, it survives python3 -O.
    if not ok:
        raise Failed(message)


# ================================================== first arrivals and chains

def walk_to_good_time(v):
    """Greedy chain for distinct positive integers v, as a list of endpoints (i,u).

    While u/v_i lies in an open interval ((Dq-1)/v_j, (Dq+1)/v_j), jump to its right
    end. The walk stops at the first good time (Lemma "chains").
    """
    D = len(v) + 1
    i = v.index(min(v))
    chain = [(i, 1)]
    for _ in range(100000):
        i, u = chain[-1]
        for j, w in enumerate(v):
            q, r = divmod(u * w, D * v[i])
            if r < v[i] or r > (D - 1) * v[i]:
                chain.append((j, D * (q + (r > v[i])) + 1))
                break
        else:
            return chain
    raise Failed("walk does not end")


def tau(v):
    """First good time in laps of the slowest runner."""
    require(len(set(v)) == len(v) and min(v) > 0, "distinct positive speeds")
    i, u = walk_to_good_time(v)[-1]
    return F(u * min(v), (len(v) + 1) * v[i])


def affine_family(A, B, chain, start=1):
    """Check chain and final good time for v = n*A + B and all integers n >= start.

    Every inequality is linear in n. It is checked for n = start (strictly for the
    jumps) and weakly for the leading coefficients A. Returns lim tau.
    """
    k, D = len(A), len(A) + 1
    v = [start * a + b for a, b in zip(A, B)]
    require(all(a > 0 and b >= 0 for a, b in zip(A, B)), "family coefficients")
    require(all(x < y for x, y in zip(v, v[1:])) and
            all(x <= y for x, y in zip(A, A[1:])), "speed order")
    require(chain[0] == (0, 1), "chain start")
    for (i, u), (j, w) in zip(chain, chain[1:]):
        require(i != j and w % D == 1 and w > D, "endpoint")
        require((w - 2) * v[i] < u * v[j] < w * v[i], "strict jump")
        require((w - 2) * A[i] <= u * A[j] <= w * A[i], "leading jump")
    i, u = chain[-1]
    laps = []
    for j in range(k):
        m = u * v[j] // (D * v[i])
        laps.append(m)
        for x in (v, A):
            require((D * m + 1) * x[i] <= u * x[j] <= (D * m + D - 1) * x[i], "good end")
    require(tau(v) == F(u * v[0], D * v[i]), "walk and chain agree")
    return F(u * A[0], D * A[i]), laps


def printed(chain):
    """Read '(i,u) value' data with 1-based indices as in the paper."""
    data = [item.split(":") for item in chain.split()]
    return ([(int(i) - 1, int(u)) for i, u, _ in data], [x for _, _, x in data])


def four_decimals(x):
    n = (2 * 10**4 * x.numerator + x.denominator) // (2 * x.denominator)
    return "%d.%04d" % divmod(n, 10**4)


FAMILIES = (
    ("k=5", (38, 90, 110, 145, 190), (0, 0, 1, 1, 1), F(95, 66), [1, 3, 4, 5, 7],
     "1:1:1.0000 5:7:1.4000 4:7:1.8345 3:7:2.4182 2:7:2.9556 4:13:3.4069 5:19:3.8000 "
     "3:13:4.4909 4:19:4.9793 2:13:5.4889 1:7:7.0000 5:37:7.4000 2:19:8.0222 "
     "3:25:8.6364"),
    ("k=6", (3509, 8580, 11310, 14520, 19140, 21054), (0, 1, 1, 1, 1, 1), F(55, 42),
     [1, 3, 4, 5, 7, 7],
     "1:1:1.0000 6:8:1.3333 5:8:1.4667 4:8:1.9333 3:8:2.4821 2:8:3.2718 4:15:3.6250 "
     "6:22:3.6667 5:22:4.0333 3:15:4.6538 6:29:4.8333 4:22:5.3167 2:15:6.1346 "
     "1:8:8.0000 6:50:8.3333 2:22:8.9974 5:50:9.1667"),
    ("k=7", (297, 698, 931, 1243, 1551, 1719, 2209), (0, 2, 1, 2, 1, 2, 2),
     F(26433, 17672), [1, 3, 4, 6, 7, 8, 11],
     "1:1:1.0000 7:9:1.2100 6:9:1.5550 5:9:1.7234 4:9:2.1504 7:17:2.2856 3:9:2.8711 "
     "6:17:2.9372 5:17:3.2553 2:9:3.8295 4:17:4.0619 6:25:4.3194 7:33:4.4368 "
     "5:25:4.7872 3:17:5.4232 6:33:5.7016 4:25:5.9735 5:33:6.3191 7:49:6.5880 "
     "2:17:7.2335 1:9:9.0000 5:49:9.3830 4:41:9.7965 2:25:10.6375 5:57:10.9149 "
     "6:65:11.2304 4:49:11.7080 7:89:11.9660"),
)


def check_families(run):
    for name, A, B, limit, laps, text in FAMILIES:
        chain, values = printed(text)
        require(affine_family(A, B, chain) == (limit, laps), name + " family")
        require([four_decimals(F(u * A[0], A[i])) for i, u in chain] == values,
                name + " printed limits")
    require(len(printed(FAMILIES[2][5])[0]) == 28, "27 jumps")
    for n in (1, 2, 3, 1000):
        require(tau([38*n, 90*n, 110*n + 1, 145*n + 1, 190*n + 1])
                == F(475 * n, 3 * (110 * n + 1)), "k=5 formula")
        require(tau([n * a + (a > 3509) for a in FAMILIES[1][1]])
                == F(50 * 3509 * n, 7 * (19140 * n + 1)), "k=6 formula")
        require(tau([n * a + b for a, b in zip(*FAMILIES[2][1:3])])
                == F(26433 * n, 8 * (2209 * n + 2)), "k=7 formula")
    require(tau([297, 700, 932, 1245, 1552, 1721, 2211]) == F(801, 536), "k=7, n=1")
    require(801 * 66 > 95 * 536 and 95 * 42 > 55 * 66, "S_6 < S_5 < 801/536")
    require(2209 < 8 * 297 and 2211 < 8 * 297, "seven-speed ratio below 8")
    require(F(518, 79) > F(85, 13) and F(518, 79) < F(361, 55)
            and tau([79, 228, 300, 396, 518]) == F(553, 444) == F(49 * 79, 6 * 518),
            "example in the exceptional interval")
    return "S_5 >= 95/66, S_6 >= 55/42, S_7 >= 26433/17672 for all n >= 1"


def check_small_families(run):
    # The chain found by the walk at n = start is valid for every n >= start.
    for A, B, start, limit in (((1,), (0,), 1, F(1, 2)), ((1, 2), (0, 1), 1, F(2, 3)),
                               ((1, 2, 3), (0, 0, 1), 4, F(3, 4)),
                               ((11, 24, 36, 99), (0, 1, 1, 1), 2, F(31, 45))):
        v = [start * a + b for a, b in zip(A, B)]
        require(affine_family(A, B, walk_to_good_time(v), start)[0] == limit, "limit")
    return "tau approaches 1/2, 2/3, 3/4, 31/45 for k = 1, 2, 3, 4"


WITNESSES = (
    ((5000, 6308, 17164, 22899, 28603, 31513, 37144, 40001), F(56875, 41787), "1.3611"),
    ((2000, 4596, 5642, 6479, 8056, 10239, 12308, 15043, 18006), F(5050, 3077),
     "1.6412"),
    ((10000, 16498, 26651, 37606, 44104, 57295, 61948, 71070, 84070, 100269),
     F(277500, 170357), "1.6289"),
    ((10000, 26925, 32128, 43240, 50070, 60320, 70209, 76685, 90235, 102923, 111548),
     F(10625, 6486), "1.6381"),
    ((10000, 36003, 44184, 50556, 56903, 62185, 69308, 79032, 91042, 97546, 108360,
      120009), F(236000, 161681), "1.4597"),
    ((1000, 4525, 5013, 5532, 5826, 6507, 7170, 7947, 8502, 9406, 10315, 11287, 12253,
      14002), F(728, 543), "1.3407"),
    ((10000, 15327, 35536, 42635, 49885, 55276, 65159, 78851, 88705, 94315, 103945,
      115275, 121827, 136365, 144626, 160027), F(410000, 301597), "1.3594"),
)


def union_reaches(v, end):
    """Is (0,end), in laps of v[0], covered by the open forbidden intervals?

    A second method, independent of the walk: sort all intervals and sweep.
    """
    D, arcs = len(v) + 1, []
    for x in v:
        for q in range(ceil(F(end * x, v[0])) + 2):
            arcs.append((F((D * q - 1) * v[0], D * x), F((D * q + 1) * v[0], D * x)))
    front = F(0)
    for a, b in sorted(arcs):
        if a >= front > 0:
            break
        front = max(front, b)
    return front >= end


def check_witnesses(run):
    for v, value, decimal in WITNESSES:
        D = len(v) + 1
        require(tau(list(v)) == value and four_decimals(value) == decimal, "table entry")
        require(union_reaches(v, value), "independent sweep")
        for x in v:
            phase = F(value * x, v[0]) % 1
            require(F(1, D) <= phase <= F(D - 1, D), "good time")
    sizes = [len(v) for v, _, _ in WITNESSES]
    require(sizes == [8, 9, 10, 11, 12, 14, 16], "table sizes")
    require(F(5050, 3077) > F(164, 100) and F(5050, 3077) > F(26433, 17672), "S_9")
    return "k = 8, 9, 10, 11, 12, 14, 16: all seven values, by two methods"


def check_bonfioli(run):
    slow = (100000, 283329, 369499, 462079, 514224, 642780, 803475)
    good = [(F(1, 9), F(8, 9))]
    for x in slow[1:]:
        lap = F(slow[0], x)
        out = []
        for a, b in good:
            for q in range(int(F(b, lap)) + 1):
                lo, hi = max(a, (q + F(1, 9)) * lap), min(b, (q + F(8, 9)) * lap)
                if lo <= hi:                      # closed sets: keep single points
                    out.append((lo, hi))
        good = out
    times = [F(n, 289251) for n in (40000, 50000, 140000, 175000)]
    require(good == [(t, t) for t in times], "good times of the first seven")
    # Runner 8 has speed 5785020*j and completes j times the following laps.
    require([F(5785020 * t, slow[0]) for t in times] == [8, 10, 28, 35], "laps")
    require(tau(list(slow) + [5785020]) == F(328000, 289251), "j = 1")
    for j in range(1, 31):
        require(tau(list(slow) + [5785020 * j]) > F(8, 9), "late")
    return "four isolated good times, all hit by runner 8, for every j >= 1"


# =========================================================== chain searches

def impose(A, i, j, q):
    """Add v_i < q*v_j to a closed matrix of strict bounds; None if inconsistent."""
    if q >= A[i][j]:
        return A
    if q * A[j][i] <= 1:
        return None
    return tuple(tuple(min(old, row[i] * q * right) for old, right in zip(row, A[j]))
                 if row[i] * q < row[j] else row for row in A)


def chain_search(k, ratio):
    """All nodes (A,i,u) of the chain search of the paper."""
    D = k + 1

    def tree(A, i, u):
        yield A, i, u
        for j in range(k):
            if j == i:
                continue
            w = D + 1
            while w - 2 < u * A[j][i]:
                if w * A[i][j] > u:
                    B = impose(A, i, j, F(u, w - 2))
                    C = B and impose(B, j, i, F(w, u))
                    if C:
                        yield from tree(C, j, w)
                w += D

    root = tuple(tuple(F(1 if i <= j else ratio) for j in range(k)) for i in range(k))
    return tree(root, 0, 1)


def five_sample(B, i, u, lo, hi):
    """A rational vector realizing the node, at the midpoint of its ratio interval."""
    v = {0: F(1), 4: (lo + hi) * F(1, 2)}
    for j in (1, 2, 3):
        a = max(F(x, B[l][j]) for l, x in v.items())
        b = min(x * B[j][l] for l, x in v.items())
        require(a < b, "extension")
        v[j] = (a + b) * F(1, 2)
    scale = lcm(*(x.denominator for x in v.values()))
    require(6 * tau([int(v[j] * scale) for j in range(5)]) >= F(u, v[i]), "realized")


def check_c3(run):
    nodes, late, data = 0, 0, set()
    for A, i, u in chain_search(5, 16):
        nodes += 1
        B = impose(A, i, 0, F(u, 5))
        if B is None:
            continue
        late += 1
        row = (F(1, B[0][4]), B[4][0], u * B[0][i], u * B[4][i], i, u)
        if row not in data:
            five_sample(B, i, u, row[0], row[1])
            data.add(row)
    require((nodes, late, len(data)) == (3333, 1110, 103), "C3 counts")
    top, left, right = F(1235, 187), F(85, 13), F(361, 55)
    d1, c2, d2 = F(475, 11), F(2527, 319), F(89167, 2057)
    for lo, hi, c, d, i, u in data:
        inside = left <= lo and hi <= right
        require(5 <= lo < hi <= top, "(L1) range")
        require(c <= 7 or d <= d1 or (c <= c2 and d <= d2) or (inside and d <= 49), "(L1)")
        require(i != 0 or u == 7, "(L2) i=1")
        require(i != 4 or u <= 43 or (u == 49 and inside), "(L2) i=5")
    require({(5, top, 7, F(8645, 187), 0, 7),
             (5, F(5239, 935), F(95, 11), d1, 2, 25),
             (F(493, 91), F(7657, 1309), c2, d2, 1, 19),
             (F(493, 91), F(89167, 14399), F(133, 17), d2, 1, 19),
             (left, right, F(637, 85), 49, 4, 49)} <= data, "(L3)")
    points = [5, F(493, 91), F(725, 133), F(7163, 1309), F(4693, 847), F(5239, 935),
              F(7657, 1309), F(d1, 7), F(89167, 14399), left, right, top, 7]
    require(all(a < b for a, b in zip(points, points[1:])), "breakpoint order")
    require(F(d1, c2) == F(725, 133) and F(d2, c2) == F(7163, 1309)
            and F(d2, F(133, 17)) == F(4693, 847) and F(d2, 7) == F(89167, 14399),
            "breakpoints")
    require(43 < d1 and max(c2, 7, F(49 * 13, 85)) < F(95, 11) == F(d1, 5), "supremum")
    return "3333 nodes, 1110 late, 103 data; (L1)-(L3), so S_5 = 95/66"


def six_chains(_):
    nodes, late, best, spans = 0, 0, F(0), []
    for A, i, u in chain_search(6, 24):
        nodes += 1
        value = u * A[0][i]
        if value > 6:
            late += 1
            best = max(best, value)
            require(i != 0 or value <= 8, "slowest endpoint")
            require(value < F(55, 6) or i != 0, "maximum not at i=1")
            spans.append((F(1, A[0][5]), min(A[5][0], A[5][i] * F(u, 6))))
    require((nodes, late, best) == (140876, 9935, F(55, 6)), "C9 counts")
    union = []
    for lo, hi in sorted(spans):
        require(lo < hi, "ratio interval")
        if union and lo < union[-1][1]:
            union[-1][1] = max(hi, union[-1][1])
        else:
            union.append([lo, hi])
    require(union == [[6, F(43, 6)], [F(468, 55), F(3509, 390)],
                      [F(123, 11), F(473, 39)]], "ratio set")
    return nodes


# ================================================ box searches for five speeds

FIVE = 1 << 20


def halves(search, box, i, *data):
    """Bisect coordinate i of the box at a mesh point; count nodes."""
    a, b = box[i:i + 2]
    mid = (a + b) // 2
    require(a < mid < b, "unresolved box")
    return (1 + search(box[:i + 1] + (mid,) + box[i + 2:], *data)
            + search(box[:i] + (mid,) + box[i + 1:], *data))


def holes(arcs, start, end):
    """Closed components of [start,end] minus open arcs; single points are kept."""
    for a, b in sorted(arcs):
        if a >= start:
            yield start, a
        start = max(start, b)
    if start <= end:
        yield start, end


def five_window(j):
    return (6 * j + 1) * FIVE, (6 * j + 5) * FIVE


def five_arcs(p, P, x, X, n, j):
    """Enlarged intervals p*(6m-1,6m+1) + n*x meeting window j, p<=P and x<=X."""
    left, right = five_window(j)
    for m in range(-16 if n else 0, 9 if n else 15):
        a = n * x + (6 * m - 1) * (p if m > 0 else P)
        b = n * X + (6 * m + 1) * (P if m >= 0 else p)
        if a < right and b > left:
            yield a, b


def eliminate(segments, lo, hi, row, indices, D):
    """Test (B4): can one train of parameter r in (lo,hi) cover all segments?

    A segment (a,b,n) needs an integer m with (b-(Dm+1)r)/n < z < (a-(Dm-1)r)/n.
    The offset z is eliminated by comparing all lower with all upper bounds. False
    is returned only if this is impossible for every choice of the integers m.
    """
    segments.sort(key=lambda s: s[1] - s[0], reverse=True)

    def extend(i, low, high, rows):
        if i == len(segments):
            return True
        a, b, n = segments[i]
        for m in indices(a, b, n, low, high):
            c, d = D * m + 1, D * m - 1
            s, t = low, high
            for e, f, h, p, q in rows:
                w, g = h * b - n * e, h * c - n * q
                if g > 0:
                    s = max(s, w // g)
                elif g < 0:
                    t = min(t, -(-w // g))
                elif w >= 0:
                    break
                w, g = n * f - h * a, n * p - h * d
                if g > 0:
                    s = max(s, w // g)
                elif g < 0:
                    t = min(t, -(-w // g))
                elif w >= 0:
                    break
                if s >= t:
                    break
            else:
                if extend(i + 1, s, t, rows + [(a, b, n, c, d)]):
                    return True
        return False

    return extend(0, lo, hi, [row])


def five_indices(a, b, n, low, high):
    return range(-10, 16)


def five_multiples(box):
    """C1. Windows with multipliers; two trains with offsets and a last train."""
    p, P, x, X, q, Q, y, Y = box
    if q >= P or x >= 6 * P or y >= 6 * Q:
        return 1
    segments, low, high = [], 0, min(P, Q)
    for n, j in ((1, 0), (1, 1), (2, 0), (3, -1)):
        first = list(five_arcs(p, P, x, X, n, j))
        second = list(five_arcs(q, Q, y, Y, n, j))
        if not first or not second:
            return 1
        for a, b in holes(first + second, *five_window(j)):
            low = max(low, (b - a) // 2)
            if low >= high:
                return 1
            segments.append((a, b, n))
    if low > FIVE // 8 and not eliminate(segments, low, high, (0, 0, 1, 0, -6),
                                         five_indices, 6):
        return 1
    sizes = (8 * (P - p), X - x, 8 * (Q - q), Y - y)
    return halves(five_multiples, box, 2 * sizes.index(max(sizes)))


def five_bounded(box):
    """C2. Three slower trains with offset 0 leave a hole of length at least 1/8."""
    p, P, q, Q, r, R = box
    if q >= P or r >= Q:
        return 1
    arcs = [arc for i in (0, 2, 4) for arc in five_arcs(box[i], box[i + 1], 0, 0, 0, 0)]
    if any(b - a >= FIVE // 8 for a, b in holes(arcs, *five_window(0))):
        return 1
    i = max((0, 2, 4), key=lambda j: F(box[j + 1] - box[j], box[j]))
    return halves(five_bounded, box, i)


def check_c1_c2(run):
    M = FIVE
    c1 = five_multiples((2 * M // 5, M, 0, 6 * M, M // 4, M, 0, 6 * M))
    c2 = five_bounded((5 * M // 17, M, M // 9, M, M // 16, M))
    require((c1, c2) == (41609, 7357), "C1, C2 counts %d %d" % (c1, c2))
    return "%d and %d nodes; late five-speed vectors have ratio < 16" % (c1, c2)


# ================================================= box searches for six speeds
# Trains have parameters p,q,r (and z) and period 7 times the parameter. The gap
# G_j of the train of parameter 1 is the window [7j+1, 7j+6].

SIX = 1 << 24
SIGNED = (1, -1, 2, -2, 3, -3, 4, -4, 5, -5)


@lru_cache(200000)
def six_arcs(p, P, j):
    """Enlarged intervals of a train with offset 0 that meet G_j."""
    start, out = (7 * j + 1) * SIX, []
    end = start + 5 * SIX
    for m in range(start // P // 7, end // p // 7 + 2):
        a = (7 * m - 1) * (p if m > 0 else P)
        b = (7 * m + 1) * (P if m >= 0 else p)
        if b > start and a < end:
            out.append((a, b))
    return tuple(out)


def six_holes(arcs, j=0):
    return holes(arcs, (7 * j + 1) * SIX, (7 * j + 6) * SIX)


@lru_cache(500000)
def shifted_arcs(p, P, x, X):
    """For each signed multiplier n, enlarged intervals p*(7m + n*x -+ 1) in [1,6]."""
    M, table = SIX, []
    for n in SIGNED:
        lo, hi = sorted((x * n, X * n))
        out = []
        for m in range((M * M // P - hi - M) // (7 * M) + 1,
                       (6 * M * M // p - lo + M) // (7 * M) + 1):
            a, b = 7 * M * m + lo - M, 7 * M * m + hi + M
            a = a * (p if a > 0 else P) // M
            b = -(-b * P // M)
            if b > M and a < 6 * M:
                out.append((a, b))
        table.append(tuple(out))
    return table


def six_indices(a, b, n, low, high):
    first = (a // (low if a < 0 else high) - 4 * n - 1) // 7
    last = (b // (low if b > 0 else high) + 4 * n + 1) // 7
    return range(first, last + 1)


def fits_shifted(segments, low, high):
    """(B4) for a last train of parameter r with offset in (-4r, 4r)."""
    return eliminate(segments, low, high, (0, 0, 1, 4, -4), six_indices, 7)


def fits_unshifted(segments, low, high):
    """(B4) for a last train with offset 0: b/(7m+1) < r < a/(7m-1)."""
    segments.sort(key=lambda s: s[0] - s[1])

    def extend(i, lo, hi):
        if i == len(segments):
            return True
        a, b = segments[i]
        for m in range((b // hi - 1) // 7 + 1, (a // lo + 1) // 7 + 1):
            s, t = max(lo, b // (7 * m + 1)), min(hi, -(-a // (7 * m - 1)))
            if s < t and extend(i + 1, s, t):
                return True
        return False

    return extend(0, low, high)


def signed_triple(box, signs):
    """C4. Two trains with offsets; the three windows have multipliers in signs."""
    p, P, x, X, q, Q, y, Y = box
    if q >= P:
        return 1
    low, high, segments = 0, min(P, Q), []
    for n in signs:
        index = SIGNED.index(n)
        first, second = shifted_arcs(p, P, x, X)[index], shifted_arcs(q, Q, y, Y)[index]
        if not first or not second:
            return 1
        for a, b in six_holes(first + second):
            if b - a >= 2 * high:
                return 1
            low = max(low, (b - a) // 2)
            segments.append((a, b, n) if n > 0 else (-b, -a, -n))
    if low > SIX // 8 and not fits_shifted(segments, low, high):
        return 1
    i = max(range(0, 8, 2), key=lambda i: (box[i + 1] - box[i])
            * (5 * SIX // box[i + 1] if i % 4 == 0 else 1))
    return halves(signed_triple, box, i, signs)


def slow_train(p, P, Q, R):
    """Test (B5)."""
    return ((2 * Q <= p or 8 * R <= 3 * p)
            and (12 * P <= 5 * SIX or 10 * Q <= 5 * SIX // 2 - P
                 or 8 * R <= 5 * SIX // 2 - 3 * P or R <= SIX // 16))


def three_trains(box, gaps):
    """C5. Trains of b,c,e with offset 0, last train f, on the listed gaps G_j."""
    p, P, q, Q, r, R = box
    if q >= P or r >= min(P, Q) or slow_train(p, P, Q, R):
        return 1
    low, high, segments = 0, min(P, Q, R), []
    for j in gaps:
        for a, b in six_holes(six_arcs(p, P, j) + six_arcs(q, Q, j) + six_arcs(r, R, j),
                              j):
            if b - a >= 2 * high:
                return 1
            low = max(low, (b - a) // 2)
            segments.append((a, b))
    if low > high // 6 and not fits_unshifted(segments, low, high):
        return 1
    i = max((0, 2, 4), key=lambda i: (box[i + 1] - box[i]) * SIX // box[i + 1])
    return halves(three_trains, box, i, gaps)


@lru_cache(None)
def centre_excluded(p, P, x, X):
    """Lemma "excluded centres", for both signs."""
    if 12 * P > 5 * SIX:
        return False
    return any(p * (7 * j * SIX + a + SIX) >= SIX * SIX
               and 3 * P * (7 * j * SIX + b) - P * SIX <= 6 * SIX * SIX
               for a, b in ((x, X), (-X, -x)) for j in range(4))


@lru_cache(None)
def live_cases(p, P, x, X):
    """Bits 2m+(sign=1), 4 <= m <= 11: can sign*x = -7m/p mod 7 hold in the box?"""
    bits = 0
    for m in range(4, 12):
        for sign in (1, -1):
            a, b = (x, X) if sign == 1 else (-X, -x)
            l = (7 * m * SIX * SIX // P + a + 7 * SIX - 1) // (7 * SIX)
            if (7 * l * SIX - b) * p <= 7 * m * SIX * SIX:
                bits |= 1 << (2 * m + (sign == 1))
    return bits


def finite_case_possible(box, bits):
    """Can the trains with offset 0 cover G_{m-1},...,G_{6m-12} for a live m?"""
    p, P, _, _, q, Q, _, _, r, R, _, _ = box
    for m in range(4, 12):
        for bit in (2 * m, 2 * m + 1):
            if not (bits >> bit) & 1:
                continue
            segments, low, high = [], 0, min(P, Q, R)
            for j in range(m - 1, 6 * m - 11):
                for a, b in six_holes(six_arcs(p, P, j) + six_arcs(q, Q, j)
                                      + six_arcs(r, R, j), j):
                    low = max(low, (b - a) // 2)
                    segments.append((a, b))
                if low >= high:
                    break
            else:
                if low <= high // 6 or fits_unshifted(segments, low, high):
                    return True
    return False


def joint_search(box):
    """C6. Trains of b,c,e with independent offsets, last train f, case h >= 3."""
    p, P, x, X, q, Q, y, Y, r, R, z, Z = box
    if (q >= P or r >= min(P, Q) or centre_excluded(p, P, x, X)
            or slow_train(p, P, Q, R)):
        return 1
    low, high, segments = 0, min(P, Q, R), []
    bits = live_cases(p, P, x, X) & live_cases(q, Q, y, Y) & live_cases(r, R, z, Z)
    if (bits and max(P - p, Q - q, R - r) < SIX // 256
            and not finite_case_possible(box, bits)):
        bits = 0
    # Bits below 12 mean a live m <= 5; no bits mean that only m >= 12 is live.
    limit = 3 if bits & 4095 else 4 if bits else 5
    for n, first, second, third in zip(SIGNED, shifted_arcs(p, P, x, X),
                                       shifted_arcs(q, Q, y, Y),
                                       shifted_arcs(r, R, z, Z)):
        if n > limit:
            break
        for a, b in six_holes(first + second + third):
            if b - a >= 2 * high:
                return 1
            low = max(low, (b - a) // 2)
            segments.append((a, b, n) if n > 0 else (-b, -a, -n))
    if low > high // 5 and not fits_shifted(segments, low, high):
        return 1
    weights = (6, 6, 5, 5, 4, 4)
    i = max(range(0, 12, 2), key=lambda i: (box[i + 1] - box[i])
            * (5 * SIX // box[i + 1] if i % 4 == 0 else 1) * weights[i // 2])
    return halves(joint_search, box, i)


def joint_slab(j):
    M = SIX
    start = 3 * M // 17
    nodes = joint_search((start + (M - start) * j // 16,
                          start + (M - start) * (j + 1) // 16, 0, 7 * M // 2,
                          3 * M // 34, M, -7 * M // 2, 7 * M // 2,
                          M // 16, M, -7 * M // 2, 7 * M // 2))
    for cached in (six_arcs, shifted_arcs, centre_excluded, live_cases):
        cached.cache_clear()
    return nodes


def grid_row(b):
    """C7. For b/[b,b+1] and all a-boxes find m and signs with three free b-gaps."""
    def gap_is_free(a, start):
        # The gap [start,start+5]/b lies in [1,6] and in one gap of the a-train.
        return (start >= b + 1 and start + 5 <= 6 * b
                and any(start * a >= (7 * h + 1) * 100 * (b + 1)
                        and (start + 5) * (a + 1) <= (7 * h + 6) * 100 * b
                        for h in range(5)))

    for a in range(100, 450):
        require(any(all(gap_is_free(a, 7 * m * n + 1) or gap_is_free(a, 7 * m * n - 6)
                        for n in (1, 2, 3))
                    for m in range((b + 6) // 7, (6 * b + 6) // 21 + 1)),
                "C7 box a=%d/100, b=%d" % (a, b))
    return 350


def first_window(p, P):
    return six_arcs(p, P, 0)


def two_trains(box):
    """C8, first line. Trains of a,b leave a hole of length at least 10/128."""
    p, P, q, Q = box
    if q >= P or any((b - a) * 128 >= 10 * SIX for a, b in
                     six_holes(first_window(p, P) + first_window(q, Q))):
        return 1
    return halves(two_trains, box, 0 if P - p > Q - q else 2)


def three_first_trains(box):
    """C8, second line. Trains of a,b,c with 1/c >= 1/128 force e < 256."""
    p, P, q, Q, r, R = box
    if q >= P or r >= min(P, Q):
        return 1
    arcs = first_window(p, P) + first_window(q, Q)
    if any((b - a) * 128 >= 10 * SIX and b - a >= 10 * R for a, b in six_holes(arcs)):
        return 1
    if r > 0 and any((b - a) * 256 >= 4 * SIX
                     for a, b in six_holes(arcs + first_window(r, R))):
        return 1
    i = max((0, 2, 4), key=lambda i: (box[i + 1] - box[i]) * SIX // box[i + 1]
            if i != 4 or R > SIX // 128 else 0)
    return halves(three_first_trains, box, i)


@lru_cache(None)
def three_free_gaps(p, P, q, Q):
    """Three signed gaps of the b-train avoid the a-train, as in C7."""
    if q > SIX // 10:
        return False
    free = tuple(six_holes(first_window(p, P)))
    return any(all(any((7 * j + 1) * q >= a and (7 * j + 6) * Q <= b
                       for j in (m * n - 1, m * n) for a, b in free)
                   for n in (1, 2, 3))
               for m in range(1, 1 + (6 * SIX // Q + 6) // 21))


def four_trains(box):
    """C8, third line. Trains of a,b,c,e; the last train f has 1/f <= 1/24."""
    p, P, q, Q, r, R, z, Z = box
    if (three_free_gaps(p, P, q, Q) or q >= P or r >= min(P, Q) or z >= min(P, Q, R)):
        return 1
    # A full gap of the b-train fits into a hole of the a-train: bounds for c, e.
    if (12 * Q <= max(5 * p if 13 * P <= 6 * SIX else 0, 10 * SIX // 9)
            and (2 * R <= q or 8 * Z <= 3 * q)):
        return 1
    arcs = first_window(p, P) + first_window(q, Q)
    if any(b - a >= 10 * R for a, b in six_holes(arcs)):
        return 1
    arcs += first_window(r, R)
    if any(b - a >= 4 * Z for a, b in six_holes(arcs)):
        return 1
    high = min(Z, (SIX + 23) // 24)
    segments = list(six_holes(arcs + first_window(z, Z)))
    low = max(((b - a) // 2 for a, b in segments), default=0)
    if low >= high or (low > high // 8 and not fits_unshifted(segments, low, high)):
        return 1
    i = max((0, 2, 4, 6),
            key=lambda i: (box[i + 1] - box[i]) * SIX // box[i + 1] * (10 - i))
    return halves(four_trains, box, i)


def four_trains_slab(j):
    """The part j <= b <= j+1 of the final search."""
    M = SIX
    up = (M + j - 1) // j
    nodes = four_trains((2 * M // 9, M, M // (j + 1), up,
                         M // (2 * (j + 1)) if j >= 11 else M // 128, up,
                         3 * M // (8 * (j + 1)) if j >= 11 else M // 256, up))
    six_arcs.cache_clear()
    three_free_gaps.cache_clear()
    return nodes


def six_job(job):
    kind, value = job
    M = SIX
    if kind == "C5":
        return three_trains((3 * M // 17, M, 3 * M // 34, M, M // 16, M), value)
    return {"C6": joint_slab, "C8": four_trains_slab, "C9": six_chains}[kind](value)


def check_c4(run):
    M = SIX
    box = (M // 2, M, -7 * M // 2, 7 * M // 2, 3 * M // 8, M, -7 * M // 2, 7 * M // 2)
    counts = [signed_triple(box, signs)
              for signs in ((1, 2, 3), (1, -2, 3), (1, 2, -3), (1, -2, -3))]
    require(counts == [4271, 5253, 5765, 5537], "C4 counts")
    return "sign patterns +++, +-+, ++-, +--: 4271, 5253, 5765, 5537 nodes"


def check_c7(run):
    require(sum(run(grid_row, range(56, 401))) == 120750, "C7 count")
    # Case b >= 400: ranges for a and for y or a*y (scale), as in the table.
    rows = ((1, F(7, 4), None, (0, 0, 0)),
            (F(7, 4), F(5, 2), F(8, 3), (0, 0, 1)),
            (F(5, 2), F(7, 2), F(4), (0, 1, 1)),
            (F(7, 2), F(9, 2), F(5), (0, 1, 2)))
    for lo, hi, start, gaps in rows:
        if start is None:
            u, U, y, Y, length = lo, hi * F(21, 20), F(1), F(21, 20), F(1, 20)
        else:
            u, U = start, start + F(1, 10)
            y, Y, length = F(u, hi), F(U, lo), F(1, 10 * hi)
        require(y >= 1 and 3 * Y + F(6, 400) < 6 and length > F(7, 400), "y range")
        for n, j in zip((1, 2, 3), gaps):
            require(7 * j + 1 <= n * u and n * U + F(27, 400) <= 7 * j + 6, "a-gap")
    return "120750 boxes for 56 <= b <= 401, and the table for b >= 400"


def check_c5_c6_c8_c9(run):
    M = SIX
    require(two_trains((2 * M // 9, M, M // 11, M)) == 99, "C8, 99 nodes")
    require(three_first_trains((2 * M // 9, M, M // 11, M, M // 128, M)) == 1973,
            "C8, 1973 nodes")
    jobs = ([("C9", None), ("C5", (2, 3, 4, 5, 6)), ("C5", (1, 2, 3))]
            + [("C6", j) for j in reversed(range(16))]
            + [("C8", j) for j in range(1, 57)])
    total = {}
    for (kind, value), nodes in zip(jobs, run(six_job, jobs)):
        key = (kind, len(value)) if kind == "C5" else kind
        total[key] = total.get(key, 0) + nodes
    require(total == {("C5", 3): 126619, ("C5", 5): 573257, "C6": 4436182,
                      "C8": 705652, "C9": 140876}, "counts %s" % total)
    return ("126619, 573257, 4436182, 99, 1973, 705652 and 140876 nodes; "
            "late ratios as in the theorem, S_6 = 55/42")


# ================================================= seven speeds up to ratio 32
# Ratio bounds are pairs (numerator, denominator); this is faster than Fraction.

def tighten(A, i, j, u, w):
    """Add v_i/v_j < u/w. For i = j this is the numerical condition u > w."""
    if i == j:
        return A if u > w else None
    a, b = A[i][j]
    if a * w <= b * u:
        return A
    a, b = A[j][i]
    if a * u <= b * w:
        return None
    B = list(A)
    for l, row in enumerate(A):
        x, y = row[i][0] * u, row[i][1] * w
        a, b = row[j]
        if x * b < a * y:
            new = list(row)
            for m, (c, d) in enumerate(A[j]):
                a, b = row[m]
                if x * c * b < y * d * a:
                    new[m] = (x * c, y * d)
            B[l] = new
    return B


def seven_children(node):
    """Jumps with the two chain constraints and the shortest-chain constraint."""
    A, i, u, g, z = node                        # z = 0: no predecessor (g,z)
    for j, (a, b) in enumerate(A[i]):
        if i == j:
            continue
        x, y = A[j][i]
        w = 8 * max(1, (u * b - a) // (8 * a) + 1) + 1
        while (w - 2) * y < u * x:
            B = tighten(A, i, j, u, w - 2)
            B = B and tighten(B, j, i, w, u)
            if B and z:
                B = tighten(B, j, g, w - 2, z)
            if B:
                yield B, j, w, i, u
            w += 8


def seven_node(node):
    A, i, u, _, _ = node
    x, y = A[0][i]
    require(u * x * 2209 <= 26433 * y, "endpoint above 26433/2209")


def seven_walk(node):
    seven_node(node)
    return 1 + sum(map(seven_walk, seven_children(node)))


def check_c11(run):
    root = ([[(1 if i <= j else 32, 1) for j in range(7)] for i in range(7)], 0, 1, 0, 0)
    seven_node(root)
    first = list(seven_children(root))
    for node in first:
        seven_node(node)
    second = [child for node in first for child in seven_children(node)]
    nodes = 1 + len(first) + sum(run(seven_walk, second))
    require(nodes == 3153542, "C11 count %d" % nodes)
    require(28**6 == 481890304 and F(55, 42) + F(1, 56) == F(223, 168) < F(26433, 17672),
            "merging constants")
    return "3153542 nodes, every endpoint at most 26433/2209"


# =================================================================== dispersion

def poly_mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def poly_pow(p, n):
    out = [1]
    for _ in range(n):
        out = poly_mul(out, p)
    return out


def poly_at(p, x):
    out = F(0)
    for c in reversed(p):
        out = out * x + c
    return out


def poly_shift(p, h):
    """Coefficients of p(h + x)."""
    out = []
    for c in reversed(p):
        out = poly_mul(out, [h, 1])
        out[0] += c
    return out


def primitive(p):
    return [0] + [F(c, i + 1) for i, c in enumerate(p)]


PHI = poly_mul([0, 0, 60], poly_pow([1, -1], 3))
PSI = poly_mul(poly_pow([1, -1], 4), [1, 8])


def defect(case, region, n, x, s):
    """2*y^5*Delta of the lemma, at y = n + theta."""
    y = n + (x * s, x + (1 - 2 * x) * s, 1 - x * s)[region]
    points = [j + e for e in (x, -x) for j in range(1, int(y - e) + 1)]
    if case == 1:
        return 2 * y**6 - 60 * sum(t**2 * (y - t) ** 3 for t in points)
    return (sum(t**2 * (y - t) ** 4 * (y + 8 * t) for t in points)
            + 2 * x**2 * y**5 - 2 * F(4, 105) * y**8)


def interpolation(n, bernstein):
    """Matrix from values at i (or i/n) to monomial (or Bernstein) coefficients."""
    columns = []
    for j in range(n + 1):
        c = [F(1)]
        for i in range(n + 1):
            if i != j:
                c = [F((n if bernstein else 1) * a - i * b, j - i)
                     for a, b in zip([0] + c, c + [0])]
        if bernstein:
            c = [sum(c[i] * F(comb(m, i), comb(n, i)) for i in range(m + 1))
                 for m in range(n + 1)]
        columns.append(c)
    return list(zip(*columns))


def smallest_coefficient(job):
    case, region = job
    n, start = ((6, 1), (8, 8))[case - 1]
    values = {(i, j, l): defect(case, region, start + i, F(j, 8 * n), F(l, n))
              for i, j, l in product(range(n + 1), repeat=3)}
    for axis in range(3):
        matrix, out = interpolation(n, axis > 0), {}
        for a, b in product(range(n + 1), repeat=2):
            column = [values[j, a, b] for j in range(n + 1)]
            for m, row in enumerate(matrix):
                out[a, b, m] = sum(r * c for r, c in zip(row, column))
        values = out
    # The basis is binom(n,j) q^j (1-q)^(n-j), a positive multiple of the expansion.
    return min(values.values())


def check_c10(run):
    jobs = [(case, region) for case in (1, 2) for region in range(3)]
    require(run(smallest_coefficient, jobs) == [0] * 6, "C10")
    require(F(60, 8**3) < F(1, 8), "quadrature for y < 1")
    return "six expansions, smallest coefficient 0 in each"


def check_dispersion_constants(run):
    require(sum(primitive(PHI)) == 1 and poly_at(PHI, F(2, 5)) == F(1296, 625)
            < F(21, 10), "phi")
    slope = poly_mul(poly_mul([0, 60], poly_pow([1, -1], 2)), [2, -5])
    require([i * c for i, c in enumerate(PHI)][1:] == slope, "critical point of phi")
    second_moment = sum(primitive(poly_mul([0, 0, 1], PSI)))
    require(second_moment == F(1, 105) + F(8, 280) == F(4, 105), "I")
    require(F(1, 3) * F(7, 8) ** 3 * F(15, 16) ** 4 > F(1, 8), "dual integral")
    require(1024 * second_moment == F(4096, 105) < F(391, 10), "1024 I")
    require(8 * (F(391, 10) + F(1, 2560)) < 320 and F(320, 2560) == F(1, 8), "z < 1/2")
    delta = F(1, 8)                                      # the largest delta, k >= 7
    require(40 * delta**2 < F(7, 8) ** 3 and F(delta, 40) < F(1, 6) ** 3, "Theta, kappa")
    require(20 * F(5, 6) ** 3 * F(1, 40) == F(125, 432) > F(1, 4), "initial mass")
    require(2 * F(21, 10) * F(8, 7) < 5, "middle term")
    require(8 * 10**2 == 800 and 800**2 == 640000 and 128 * 10**2 == 12800, "windows")
    require(F(1, 8) * (F(1, 80) + F(11, 10)) <= F(1, 6), "case eps = delta/8")
    require(F(1, 128 * 80) + F(3, 32) * (1 + F(1, 80)) <= F(1, 6), "case eps = eta^2/128")
    require(F(1, 12) ** 2 * (F(1, 2) - F(1, 3)) == F(1, 864), "surviving mass")
    require(F(1, 864) - F(20, 32**3) > F(1, 2000), "mass reserve")
    # Four consecutive budgets. The identity is affine in each of five variables.
    for u, v, w, x, y in product((0, 1), repeat=5):
        require(v * (1 - u) + w * (1 - v) + x * (1 - w) + y * (1 - x)
                == 1 + v * (1 - u - w) + (1 - x) * (w + y - 1), "four-step identity")
    a = (0, 1, 3, 8, 8, 10)
    p = [v * (10 - u) for u, v in zip(a, a[1:])]
    require(p == [10, 27, 56, 16, 20] and max(sum(p[i:i + 3]) for i in range(3)) < 100,
            "three steps do not suffice")
    return "all displayed constants, the four-step identity and its example"


def check_shift_budgets(run):
    for k in range(3, 151):
        D = k + 1
        for m in range(1, k // 2 + 1):
            h = D - 2 * m
            r = ceil(F(6 * k, h))
            theta = F(2, h + 3)
            band = F(2, D) * (1 + F(1, r)) ** 2
            require(F(1, D) < theta <= F(1, 2) and (theta - F(1, D)) * D * r >= 1,
                    "cells")
            require(m * band < 1 and F(1, D * theta) + (m - 1) * band < 1, "budgets")
    return "budgets of the theorem with shifts for 3 <= k <= 150 and all M"


def one_side(rows, delta, eta, R, cut, equality):
    """Rows (speed, budget, loss) from outside to the cut; returns (P, Y)."""
    H, done = F(10, delta), []
    for a, b, loss in rows:
        x = max(F(a, cut), F(cut, a))
        cap = b * (1 - sum(max(0, 1 - F(H * x, y)) * l for y, _, l in done))
        if equality:
            loss = cap
        require(0 <= loss <= cap <= b, "one-sided recurrence")
        done.append((x, b, loss))
    P = 1 - sum(l for _, _, l in done)
    Y = sum(min(1, F(H, x)) * l for x, _, l in done)
    near = sum(b for x, b, _ in done if x <= R)
    require(P >= F(eta, 12) and Y <= (near + F(eta, 6)) * (P + Y), "one side")
    return P, Y


def median_sample(job):
    """Losses with equality in the pair inequality; checks the cut inequality."""
    k, m, mode = job
    delta, H = F(1, k + 1), 10 * (k + 1)
    eta = 1 - 2 * delta * m
    R = F(800, delta**2 * max(delta, F(eta**2, 16)))
    speeds = [(F(1), F(delta, 2))]
    for i in range(k - 1):
        group, r = divmod(i, m)
        speeds.append(((2 * R * R * H**3) ** group * (1, H ** (r % 3), 1 + r)[mode],
                       2 * delta))
    rows = []
    for a, b in sorted(speeds):
        rows.append((a, b, b * (1 - sum(max(0, 1 - F(H * x, a)) * l
                                        for x, _, l in rows))))
    for x, _, _ in rows:
        require(sum(b for a, b, _ in rows if x <= a <= x * R * R)
                <= 1 - eta + F(delta, 2), "concentration")
    rest, left, right = F(sum(b for _, b, _ in rows), 2), [], []
    for a, b, loss in rows:
        q = min(rest, b)
        if q:
            left.append((a, q, loss * F(q, b)))
        if q < b:
            right.append((a, b - q, loss * F(b - q, b)))
        rest -= q
    cut = left[-1][0]
    P, Y = one_side(left, delta, eta, R, cut, False)
    Q, Z = one_side(reversed(right), delta, eta, R, cut, True)
    require(1 - sum(l for _, _, l in rows) >= P * Q - Y * Z >= F(eta**3, 864), "cut")
    return 1


def pair_inequality(v):
    """Losses of actual trains under the density phi satisfy the pair inequality."""
    mass = primitive(PHI)
    delta = F(1, len(v) + 1)
    z = next(F(j, 1000) for j in range(1, 500)
             if poly_at(mass, F(j, 1000)) >= F(delta, 4))
    theta = F(delta, z)
    free = [(z, F(1))]
    rows = [(F(1 - delta, theta), poly_at(mass, z))]
    require(rows[0][1] <= F(delta, 2), "initial loss")
    for a in v:
        if a <= F(1 - delta, theta):
            continue
        y, out = a * theta, []
        for lo, hi in free:
            for n in range(int(lo * y), int(hi * y) + 1):
                l, r = max(lo, F(n + delta, y)), min(hi, F(n + 1 - delta, y))
                if l < r:
                    out.append((l, r))
        loss = (1 - sum(poly_at(mass, r) - poly_at(mass, l) for l, r in out)
                - sum(h for _, h in rows))
        require(0 <= loss <= 2 * delta * (1 - sum(
            max(0, 1 - F(10 * b, delta * a)) * h for b, h in rows)), "pair inequality")
        rows.append((a, loss))
        free = out
    return 1


def check_dispersion_samples(run):
    jobs = [(k, m, mode) for k in (7, 8, 19, 40, 61, 100)
            for m in sorted({1, k // 3, k // 2}) for mode in range(3)]
    cuts = sum(run(median_sample, jobs))
    trains = sum(run(pair_inequality,
                     [tuple(range(1, 25)), (1, 2, 8, 9, 25, 50, 1000)]))
    return "%d median cuts, %d sets of trains" % (cuts, trains)


# ================================================================= few outliers

def outlier_row(k):
    """tau of the extremal construction against B/(k+1), for all admissible m."""
    R, L, U = F(k + 2, k), F(2 * k + 1, k), F(2 * k + 3, k)
    for j in range(1, 81):
        # Logarithmic length of the hits in the window [j-delta, L*(j-delta)].
        a, end, total = j * (k + 1) - 1, (j * (k + 1) - 1) * L, F(1)
        while a < end:
            total *= F(min(a + 2, end), a)
            a += k + 1
        require(total <= R and (j > 1 or total == R), "logarithmic length")
    exact = overrun = 0
    for m in range(1, k):
        B = R**m
        if B >= U:
            break
        z = R - F(1, 10**8)
        slow = [1 + F(i, k) * (F(k, B) - 1) for i in range(k - m)]
        fast = [F(k + 2, z**i) for i in range(1, m + 1)]
        require(max(slow) * B <= k < min(fast) * B, "slow block")
        scale = lcm(*(x.denominator for x in slow + fast))
        s = (k + 1) * tau([int(x * scale) for x in slow + fast])
        if B <= L:
            require(z**m <= s < B, "outlier law")
            exact += 1
        else:
            require(B < s, "overrun")
            overrun += 1
            break
    return exact, overrun


def check_outliers(run):
    counts = run(outlier_row, range(3, 81))
    exact, overrun = (sum(c) for c in zip(*counts))
    require((exact, overrun) == (1130, 39), "outlier counts")
    return "3 <= k <= 80: %d cases below the bound, %d overruns" % (exact, overrun)


# ======================================================= arithmetic progressions

def distance(x):
    return min(x % 1, -x % 1)


def ap_bound(k):
    return min(F(k, k + 1), F(1, 2) + F(5, k))


def clear_grid(k, alpha, lam, M, q):
    """The good time of the lemma "clearing a grid"."""
    delta = F(1, k + 1)
    require(delta * (1 + F(k - 2, alpha)) <= F(1, q) - delta
            and 2 * delta <= F(lam * M, q) <= 1 - 2 * delta, "grid condition")
    theta = alpha * F(M, q) % F(1, q)
    if 2 * q * theta > 1:
        theta -= F(1, q)
    x = F(M, q)
    if abs(theta) < delta:
        x += F(delta - theta, alpha) if theta >= 0 else -F(delta + theta, alpha)
    return lam * x


def ap_time(k, alpha, lam):
    """The good time constructed in the proof for speeds 1 and (alpha+j)/lam."""
    D = k + 1
    delta = F(1, D)
    if alpha <= k * (lam - 1) + 2:
        return delta
    if 2 * lam <= 1:
        if alpha >= F(k - 2, k - 1):
            return clear_grid(k, alpha, lam, ceil(F(2 * delta, lam)), 1)
        if lam >= delta:
            return lam
        for M in range(ceil(F(delta, lam)), int(F(5 * delta, lam)) + 1):
            if distance(M * alpha) >= delta:
                return M * lam
        raise Failed("small lambda")
    if lam >= 1 + F(4, k):
        if lam >= 3:
            v2 = F(alpha, lam)
            return F(ceil((v2 - 1) * delta) + delta, v2)
        if lam < 2:
            return clear_grid(k, alpha, lam, 1, 4 if k >= 17 else 3)
        return clear_grid(k, alpha, lam, 1, 6 if k >= 17 else 4)
    if alpha >= 3 - 2 * delta:
        return clear_grid(k, alpha, lam, 1, 2)
    if distance(alpha) >= 2 * delta:
        return F(lam, 2)
    l = int(alpha + F(1, 2))
    theta = alpha - l
    require(l in (1, 2), "nearest integer")
    if distance(alpha) >= delta:
        mu = F(delta - F(abs(theta), 2), 2 + theta)
        return lam * (F(1, 2) + (mu if theta > 0 else -mu))
    shift = F(1, 2) if D % 2 else 1 if D % 4 == 0 else 2
    for u in (int(F(D, 2) - shift), int(F(D, 2) + shift)):
        require(gcd(u, D) == 1, "coprime")
        inverse = pow(u, -1, D)
        if (2 * inverse < D) == (theta >= 0):
            return F(lam * u, D + 2 * theta)
    raise Failed("inverses on one side")


def ap_row(k):
    """All lambda, alpha on a grid that contains the case boundaries."""
    D, count = k + 1, 0
    delta = F(1, D)
    lams = sorted({F(j, 2 * k) for j in range(1, 7 * k + 1, 1 if k < 13 else 3)}
                  | {F(1, 2), 1 + F(4, k), 1 + F(1, k), F(2), F(3)}
                  | {delta * F(j, 7) for j in range(1, 16)})
    for lam in lams:
        base = max(lam, k * (lam - 1) + 2)
        alphas = {base + F(j, 3 * D) for j in range(1, 7 * D, 2)}
        alphas |= {F(j, 4 * D) for j in range(1, 13 * D, 1 if k < 13 else 3)}
        alphas |= {F(k - 2, k - 1), 3 - 2 * delta, F(1), F(2)}
        for alpha in alphas:
            if alpha <= lam:
                continue
            t = ap_time(k, alpha, lam)
            x = F(t, lam)
            require(0 < t <= ap_bound(k) and distance(t) >= delta
                    and all(distance((alpha + j) * x) >= delta for j in range(k - 1)),
                    "constructed time k=%d alpha=%s lambda=%s" % (k, alpha, lam))
            count += 1
    return count


def ap_peak(k):
    """Largest first arrival for slow speed 10 and progressions a, a+h, ..."""
    return max(tau([10] + [a + j * h for j in range(k - 1)])
               for a in range(11, 401, 3) for h in range(1, 301, 3))


def check_ap_constants(run):
    # Polynomials in D. Positive after the substitution D = 11 + x.
    square = [-2, 0, 1]
    first = [a - b for a, b in zip(poly_mul([9, 1], square), [0, 0, 4, 1])]
    require(first == [-18, -2, 5, 0], "first identity")
    second = poly_mul([2 * c for c in poly_pow([-1, 1], 2)], square)
    second = [a - b for a, b in zip(second, [0, 0, 0, 4, 1])]
    require(second == [-4, 8, -2, -8, 1], "second identity")
    for p in (first[:3], second):
        require(all(c > 0 for c in poly_shift(p, 11)), "positive for D >= 11")
    # The lower bound (D-4)/(4(D+2/D)) >= 1/D, that is D^3 - 8D^2 - 8 >= 0.
    require(all(c > 0 for c in poly_shift([-8, 0, -8, 1], 11)), "lower bound")
    require(F(17 + 10, 6 * 18) == F(1, 4) and F(8 + 10, 6 * 9) == F(1, 3)
            and F(3, 18) == F(1, 6), "grid numerics")
    require(F(1, 11) * (2 + F(8, 12)) == F(8, 33), "k = 10")
    for k in range(10, 17):
        require(F(1, k + 1) * (2 + F(k - 2, k + 2)) <= F(1, 4), "k <= 16, q = 4")
        require(F(5, k) - F(1, k + 1) > F(1, 4) and F(3, 4) + F(2, k + 1) < 1, "3/4")
    for k in range(6, 61):
        require((k + 2) ** (k - 1) < k**k and tau(list(range(k, 2 * k))) == F(1, k + 1),
                "first intervals only")
    for k in range(10, 61):
        value = tau([1] + list(range(3, k + 2)))
        require(F(k, 2 * (k + 1)) < value <= ap_bound(k), "(1,3,4,...,k+1)")
    return "inequalities of the proof; (1,3,...,k+1) for 10 <= k <= 60"


def check_ap_samples(run):
    ks = (28, 25, 20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 10)
    count = sum(run(ap_row, ks))
    sizes = (50, 30, 20, 15, 12, 10)
    for k, peak in zip(sizes, run(ap_peak, sizes)):
        require(peak <= ap_bound(k), "progression above the bound")
    return ("the good time of the proof for %d pairs (alpha, lambda); "
            "first arrival of %d integer progressions" % (count, 6 * 130 * 100))


# ========================================================================= main

CHECKS = (
    ("explicit families for five, six and seven speeds", check_families),
    ("families for at most four speeds", check_small_families),
    ("table of vectors for k = 8,...,16", check_witnesses),
    ("Bonfioli's family for k = 8", check_bonfioli),
    ("C1, C2: ratio bound for five speeds", check_c1_c2),
    ("C3: chain search for five speeds", check_c3),
    ("C4: signed triples", check_c4),
    ("C7: grid of boxes", check_c7),
    ("C5, C6, C8, C9: six speeds", check_c5_c6_c8_c9),
    ("C10: quadrature inequalities", check_c10),
    ("C11: seven speeds up to ratio 32", check_c11),
    ("constants of the dispersion section", check_dispersion_constants),
    ("constants of the progression barrier", check_ap_constants),
    ("sample: progression barrier", check_ap_samples),
    ("sample: median cut and pair inequality", check_dispersion_samples),
    ("sample: theorem with shifts", check_shift_budgets),
    ("sample: outlier law", check_outliers),
)


def main():
    workers = int(sys.argv[1]) if len(sys.argv) > 1 else cpu_count()
    with Pool(workers) as pool:
        def run(function, jobs):
            return pool.map(function, jobs, chunksize=1)

        for title, check in CHECKS:
            try:
                detail = check(run)
            except Failed as error:
                raise SystemExit("FAILED: %s: %s" % (title, error)) from None
            print("ok  %s: %s" % (title, detail), flush=True)
    print("All %d checks passed." % len(CHECKS))


if __name__ == "__main__":
    main()
