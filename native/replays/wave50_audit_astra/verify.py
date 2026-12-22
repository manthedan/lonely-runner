"""Independent exact checks of first-arrival laps. No imports from the source replay."""

from collections import Counter
from fractions import Fraction as Q


def require(test, message):
    if not test:
        raise ValueError(message)


def ordered(V):
    require(0 < V[0] and all(a < b for a, b in zip(V, V[1:])), V)


def cover(V, tau):
    """Sweep ALL bad arcs meeting [0,tau/v1]. Equal endpoints leave a hole."""
    ordered(V)
    D = len(V) + 1
    end = Q(tau, V[0])
    arcs = []
    for i, v in enumerate(V):
        phase = end * v
        f = phase % 1
        require(1 <= D * f <= D - 1, (V, i, f))
        for m in range(int(phase) + 2):
            left, right = Q(D * m - 1, D * v), Q(D * m + 1, D * v)
            if left < end:
                arcs.append((left, right, i, m))
    front = Q(0)
    chain = []
    for left, right, i, m in sorted(arcs):
        if right <= front:
            continue
        require(left < front, (V, "gap", front, left))
        front = right
        chain.append((i, m))
    require(front == end and chain[0][1] == 0, (V, front, end))
    return chain


def family(A, slopes, contact, limit):
    D = len(A) + 1
    i, m = contact
    P = [a + Q(b, 1000) for a, b in zip(A, slopes)]
    ordered(A)
    require(A[0] == P[0] == 1, "normalization")
    end = Q(D * m + 1, D * P[i])
    chain = cover(P, end)
    require(chain[-1] == contact and Q(D * m + 1, D * A[i]) == limit, contact)
    # Cross-multiply at both ends of the parameter segment.
    for (j, n), (h, r) in zip(chain, chain[1:]):
        for u, p, v, q in ((j, n, h, r), (h, r, j, n)):
            require((D * p + 1) * A[v] >= (D * q - 1) * A[u], (p, q, "limit"))
            require((D * p + 1) * P[v] > (D * q - 1) * P[u], (p, q, "overlap"))
    for j, speed in enumerate(P):
        n = int(speed * end)
        for V in (A, P):
            require(
                (D * n + 1) * V[i] <= (D * m + 1) * V[j] <= (D * n + D - 1) * V[i],
                (j, n),
            )
    print("family", len(A), "limit", limit, "arcs", len(chain))


def lower():
    family([1, Q(9, 4), Q(33, 10), 9], [0, 0, 0, 1], (3, 6), Q(31, 45))
    family([1, Q(12, 5), Q(55, 19), Q(19, 5), 5], [0, 0, 1, 0, 1], (2, 4), Q(95, 66))
    require(Q(31, 45) > Q(77, 120) and Q(95, 66) > Q(39083, 32088), "comparison")
    for V, value in DATA:
        chain = cover(V, value)
        print("k", len(V), "tau", value, "arcs", len(chain))
    require(
        [len(V) for V, _ in DATA] == [4, 5, 7, 8, 9, 10, 11, 12, 14, 16], "dimensions"
    )
    require(max((value, len(V)) for V, value in DATA) == (Q(5050, 3077), 9), "maximum")
    require(1641208 * 3077 < 5050 * 10**6 < 1641209 * 3077, "nine")


DATA = [
    ((100000, 225000, 330000, 900001), Q(620000, 900001)),
    ((95000, 228000, 275001, 361000, 475001), Q(1187500, 825003)),
    ((1000, 2357, 3240, 4185, 5223, 5786, 7439), Q(11125, 7439)),
    ((5000, 6308, 17164, 22899, 28603, 31513, 37144, 40001), Q(56875, 41787)),
    ((2000, 4596, 5642, 6479, 8056, 10239, 12308, 15043, 18006), Q(5050, 3077)),
    (
        (10000, 16498, 26651, 37606, 44104, 57295, 61948, 71070, 84070, 100269),
        Q(277500, 170357),
    ),
    (
        (10000, 26925, 32128, 43240, 50070, 60320, 70209, 76685, 90235, 102923, 111548),
        Q(10625, 6486),
    ),
    (
        (
            10000,
            36003,
            44184,
            50556,
            56903,
            62185,
            69308,
            79032,
            91042,
            97546,
            108360,
            120009,
        ),
        Q(236000, 161681),
    ),
    (
        (
            1000,
            4525,
            5013,
            5532,
            5826,
            6507,
            7170,
            7947,
            8502,
            9406,
            10315,
            11287,
            12253,
            14002,
        ),
        Q(728, 543),
    ),
    (
        (
            10000,
            15327,
            35536,
            42635,
            49885,
            55276,
            65159,
            78851,
            88705,
            94315,
            103945,
            115275,
            121827,
            136365,
            144626,
            160027,
        ),
        Q(410000, 301597),
    ),
]


# Integer tick sizes for speed and for u = 5t. The last tick is exactly 5B.
S = 2**20
T = 9 * 2**28
END = 31 * T // 9
ST = S * T


def ceildiv(x, y):
    return -(-x // y)


def windows(times, a, b):
    """Inward rounding. A tick interval is good for every speed in [a,b]/S."""
    for s, e in times:
        for n in range(a * s // (5 * ST), b * e // (5 * ST) + 1):
            left = max(s, ceildiv((5 * n + 1) * ST, a))
            right = min(e, (5 * n + 4) * ST // b)
            if left < right:
                yield left, right


def possible_z(intervals, low):
    """Outward rounding. Failure requires one open bad arc per interval."""
    s, e = intervals[0]
    high = ceildiv(2 * ST, e - s)
    parts = [(low, high)] if low < high else []
    for s, e in intervals:
        nxt = []
        for lower, upper in parts:
            for n in range(lower * s // (5 * ST), (upper * e + ST) // (5 * ST) + 1):
                a = max(lower, (5 * n - 1) * ST // s)
                b = min(upper, ceildiv((5 * n + 1) * ST, e))
                if a < b:
                    nxt.append((a, b))
        parts = nxt
        if not parts:
            break
    return parts


def impose(U, i, j, q):
    """Add strict v_j < q*v_i. Off-diagonal entries are strict upper bounds."""
    if U[i][j] <= q:
        return U
    if U[j][i] * q <= 1:
        return None
    return [[min(U[p][r], U[p][i] * q * U[j][r]) for r in range(4)] for p in range(4)]


def exclude_chain(box, count):
    # Enlarge even the closed edges before using strict constraints.
    count["boxes"] += 1
    lo = [S] + [a - 1 for a, b in box]
    hi = [S] + [b + 1 for a, b in box]
    require(min(lo) > 0, box)
    U = [[Q(hi[j], lo[i]) if i != j else Q(1) for j in range(4)] for i in range(4)]
    for k in range(1, 4):
        U = impose(U, k, k - 1, Q(1))
        if U is None:
            return
    # Every failure would allow an uninterrupted chain from u=1 past 31/9.
    tasks = [(U, 0, 1)]
    while tasks:
        U, i, c = tasks.pop()
        count["nodes"] += 1
        require(9 * c * U[i][0] <= 31, ("unresolved chain", box, i, c))
        for j in range(4):
            if i == j:
                continue
            for m in range(1, int(c * U[i][j] + 1) // 5 + 1):
                W = impose(U, i, j, Q(5 * m + 1, c))
                if W is not None:
                    W = impose(W, j, i, Q(c, 5 * m - 1))
                    if W is not None:
                        tasks.append((W, j, 5 * m + 1))


def four():
    require(9 * END == 31 * T and Q(22, 45) > Q(8, 100), "window")
    require(Q(3, 5) * Q(20, 3) == 4, "second range")
    count = Counter()
    pending = []
    for i in range(8, 160):
        a, b = i * S // 8, (i + 1) * S // 8
        w = list(windows([(T, END)], a, b))
        width = max(e - s for s, e in w)
        hi = 20 * ST // width + 1
        require(width * hi > 20 * ST and hi > a, "y tail")
        pending.append((a, b, a, hi, w))
    while pending:
        a, b, c, d, w = pending.pop()
        count["xy"] += 1
        if d <= a:
            continue
        common = sorted(windows(w, c, d), key=lambda p: p[0] - p[1])
        if common:
            zs = possible_z(common, c)
            if not zs:
                continue
            if max(b - a, d - c) <= S // 16:
                for lower, upper in zs:
                    exclude_chain([(a, b), (c, d), (lower, upper)], count)
                continue
        require(max(b - a, d - c) > 1, "unresolved box")
        if b - a >= d - c:
            m = (a + b) // 2
            for lower, upper in ((a, m), (m, b)):
                pending.append(
                    (lower, upper, c, d, list(windows([(T, END)], lower, upper)))
                )
        else:
            m = (c + d) // 2
            pending.extend([(a, b, c, m, w), (a, b, m, d, w)])
    require(count == {"xy": 18666, "boxes": 180, "nodes": 1104}, count)
    print("four", dict(count))


def gap():
    for k in range(1, 65):
        D = k + 1
        d = Q(1, D)
        for n in range(8 * D + 1):
            r = 1 + Q(n, 4)
            f = (r * d) % 1
            require((d <= f <= 1 - d) == (1 <= r % D <= k), (k, r))
        cover(list(range(1, k + 1)), d)
        if k == 1:
            continue
        ratio = Q(2 * k, k - 1)
        require((1 - 2 * d) * ratio == 2 - 2 * d, k)
        left, right = d, 1 - d
        v = Q(1)
        for j in range(k - 1):
            v *= ratio
            n = ceildiv((v * left - d).numerator, (v * left - d).denominator)
            a, b = Q(n + d, v), Q(n + 1 - d, v)
            require(left <= a < b <= right, (k, j))
            left, right = a, b
    cover([1, 4], Q(1, 3))
    cover([1, 3], Q(4, 9))
    print("gap: residue, threshold and nesting checks passed")


def mirrors():
    # The limsup statement cannot be strengthened to a pointwise bound.
    for q in (20, 100, 1000, 10**9):
        value = Q(3 * (q + 1), 5 * q)
        require(value > Q(3, 5), q)
        chain = cover([q + 1, 2 * q, 3 * q - 1, 4 * q + 8], value)
        require(chain == [(0, 0), (3, 1), (2, 1), (1, 1)], chain)
    for D in range(3, 129):
        # Detect units and contacts by the full residue permutation.
        peaks = {}
        for r in range(1, D):
            residues = [r * i % D for i in range(D)]
            if 0 not in residues[1:]:
                require(len(set(residues)) == D, (D, r))
                peaks[r] = (residues.index(1), residues.index(D - 1))
        h = min(r for r in peaks if 2 * r > D)
        require(h == D - max(r for r in peaks if 2 * r < D) and h < D, D)
        if D in (3, 4, 6, 10, 12):
            require(h == {3: 2, 4: 3, 6: 5, 10: 7, 12: 7}[D], D)
        fallers = {f for r, (c, f) in peaks.items() if 2 * r < D}
        for r, (c, f) in peaks.items():
            require(peaks[D - r] == (f, c) and f == D - c, (D, r))
            require((f in fallers) == (2 * r < D) == (c not in fallers), (D, r))
        if D > 24:
            continue
        q = 100 * D * D
        for offsets in (
            [int(i in fallers) for i in range(1, D)],
            [-int(i in fallers) for i in range(1, D)],
            [-i for i in range(1, D)],
            [(-1) ** i * (i % 4) for i in range(1, D)],
        ):
            V = [q * i + b for i, b in enumerate(offsets, 1)]
            r = min(r for r, (c, f) in peaks.items() if V[c - 1] * f >= V[f - 1] * c)
            require(r <= h, (D, offsets))
            if offsets == [int(i in fallers) for i in range(1, D)]:
                require(r == h, D)
            c = peaks[r][0]
            cover(V, Q(V[0] * r * c, D * V[c - 1]))
    print("mirror contacts through D=128 and signed first arrivals through D=24 passed")


if __name__ == "__main__":
    gap()
    lower()
    mirrors()
    four()
    print("ALL PASS")
