"""Exact Wave 56A replay. Integer boxes enclose continuous real parameters."""
from fractions import Fraction

M = 1 << 20
WINDOWS = ((1, 0), (1, 1), (2, 0), (3, -1))


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def trains(p, P, x, X, n, j):
    """Outer open intervals for offset n*x and period 6*p. Units are 1/M."""
    left = (6*j + 1)*M
    right = left + 4*M
    # At a hit, 6*k differs from (time - n*offset)/period_parameter by < 1.
    # For n>0 this quotient lies in [-92,44], for n=0 in [1,80].
    for k in range(-16 if n else 0, 9 if n else 15):
        a = n*x + (6*k - 1)*(p if k > 0 else P)
        b = n*X + (6*k + 1)*(P if k >= 0 else p)
        if a < right and b > left:
            yield a, b


def holes(arcs, j):
    """Closed complement inside a window, retaining isolated points."""
    cursor = (6*j + 1)*M
    end = cursor + 4*M
    for a, b in sorted(arcs):
        if a >= cursor:
            yield cursor, a
        cursor = max(cursor, b)
    if cursor <= end:
        yield cursor, end


def possible(segments, lo, hi):
    """Can one last train cover every hole? False certifies infeasibility."""
    segments.sort(key=lambda z: z[1] - z[0], reverse=True)

    def extend(i, low, high, rows):
        if i == len(segments):
            return True
        a, b, n = segments[i]
        # Each row encodes (b-c*r)/n < offset < (a-d*r)/n.
        # r>M/8, 0<offset<6*r and -5*M<=time<=11*M.
        for k in range(-10, 16):
            c, d = 6*k+1, 6*k-1
            s, t = low, high
            for e, f, h, u, v in rows:
                # Cross compare both lower/upper pairs. Each gives w < m*r.
                w, m = h*b - n*e, h*c - n*v
                if m > 0:
                    s = max(s, w//m)
                elif m < 0:
                    t = min(t, -(-w//m))
                elif w >= 0:
                    break
                w, m = n*f - h*a, n*u - h*d
                if m > 0:
                    s = max(s, w//m)
                elif m < 0:
                    t = min(t, -(-w//m))
                elif w >= 0:
                    break
                if s >= t:
                    break
            else:
                if extend(i+1, s, t, rows + [(a, b, n, c, d)]):
                    return True
        return False

    return extend(0, lo, hi, [(0, 0, 1, 0, -6)])


def split(search, box, i):
    a, b = box[i:i+2]
    mid = (a+b)//2
    require(a < mid < b, "unresolved box")
    return (1 + search(box[:i+1] + (mid,) + box[i+2:])
            + search(box[:i] + (mid,) + box[i+1:]))


def multiples(box):
    p, P, x, X, q, Q, y, Y = box
    if q >= P or x >= 6*P or y >= 6*Q:
        return 1
    segments = []
    high = min(P, Q)
    low = 0
    for n, j in WINDOWS:
        first = list(trains(p, P, x, X, n, j))
        second = list(trains(q, Q, y, Y, n, j))
        if not first or not second:  # two trains cannot cover a full window
            return 1
        for a, b in holes(first + second, j):
            low = max(low, (b-a)//2)
            if low >= high:
                return 1
            segments.append((a, b, n))
    if low > M//8 and not possible(segments, low, high):
        return 1
    sizes = (8*(P-p), X-x, 8*(Q-q), Y-y)
    return split(multiples, box, 2*sizes.index(max(sizes)))


def bounded(box):
    p, P, q, Q, r, R = box
    if q >= P or r >= Q:
        return 1
    arcs = [arc for i in (0, 2, 4)
            for arc in trains(box[i], box[i+1], 0, 0, 0, 0)]
    if any(b-a >= M//8 for a, b in holes(arcs, 0)):
        return 1
    i = max((0, 2, 4), key=lambda j: Fraction(box[j+1]-box[j], box[j]))
    return split(bounded, box, i)


def tail():
    large = multiples((2*M//5, M, 0, 6*M, M//4, M, 0, 6*M))
    small = bounded((5*M//17, M, M//9, M, M//16, M))
    print("Tail box counts", large, small)
    require((large, small) == (41609, 7357), "tail trees")


def impose(A, i, j, q):
    """Add the strict edge v_i < q*v_j and take multiplicative closure."""
    if q*A[j][i] <= 1:
        return None
    if q >= A[i][j]:
        return A
    return tuple(tuple(min(old, row[i]*q*right)
                       for old, right in zip(row, A[j])) for row in A)


def tree(A, i, u):
    yield A, i, u
    for j in range(5):
        if j == i:
            continue
        w = 7
        while w-2 < u*A[j][i]:
            if w*A[i][j] > u:
                B = impose(A, i, j, Fraction(u, w-2))
                if B is not None:
                    C = impose(B, j, i, Fraction(w, u))
                    if C is not None:
                        yield from tree(C, j, w)
            w += 6


def first_scaled(speeds):
    """Direct open union in six times lap time for samples with max/min < 16."""
    arcs = sorted((Fraction((6*j-1)*speeds[0], v), Fraction((6*j+1)*speeds[0], v))
                  for v in speeds for j in range(34))
    end = 0
    for a, b in arcs:
        if a >= end:
            break
        end = max(end, b)
    require(0 < end < 12, "sample window")
    require(all(1 <= (Fraction(end*v, speeds[0]) % 6) <= 5 for v in speeds),
            "sample contact")
    return end


def sample(B, i, u, l, h):
    """Construct a strict member at the midpoint of a profile's ratio interval."""
    speeds = {0: Fraction(1), 4: (l+h)*Fraction(1, 2)}
    for j in (1, 2, 3):
        a = max(Fraction(v, B[k][j]) for k, v in speeds.items())
        b = min(v*B[j][k] for k, v in speeds.items())
        require(a < b, "anchor extension")
        speeds[j] = (a+b)*Fraction(1, 2)
    require(first_scaled([speeds[k] for k in range(5)]) >= Fraction(u, speeds[i]),
            "sample coverage")


def envelope():
    F = Fraction
    A = tuple(tuple(F(1 if i <= j else 16) for j in range(5)) for i in range(5))
    nodes = late = 0
    profiles = set()
    for bounds, i, u in tree(A, 0, 1):
        nodes += 1
        B = impose(bounds, i, 0, F(u, 5))
        if B is None:
            continue
        late += 1
        profile = (F(1, B[0][4]), B[4][0], u*B[0][i], u*B[4][i], i, u)
        if profile not in profiles:
            sample(B, i, u, profile[0], profile[1])
            profiles.add(profile)
    print("Chain nodes, late nodes, distinct profiles", nodes, late, len(profiles))
    require((nodes, late, len(profiles)) == (3333, 1110, 103), "chain counts")

    end = F(1235, 187)
    left, right = F(85, 13), F(361, 55)
    D, C, E = F(475, 11), F(2527, 319), F(89167, 2057)
    for l, h, c, d, i, u in profiles:
        require(5 <= l < h <= end, "projection")
        require(c <= 7 or d <= D or (c <= C and d <= E)
                or (left <= l and h <= right and d <= 49), "domination")
        if i == 0:
            require(u == 7, "slowest endpoint")
        if i == 4:
            require(u <= 43 or (u == 49 and left <= l and h <= right),
                    "fastest endpoint")

    # Each row occurs in a nonempty strict chain region.
    lower = {
        (5, end, 7, 7*end, 0, 7),
        (5, F(5239, 935), F(95, 11), D, 2, 25),
        (F(493, 91), F(7657, 1309), C, E, 1, 19),
        (F(493, 91), F(89167, 14399), F(133, 17), E, 1, 19),
        (left, right, F(637, 85), 49, 4, 49),
    }
    require(lower <= profiles, "lower profiles")
    require(43 < D < E and D == 5*F(95, 11) and 7 < F(133, 17) < C,
            "height order")
    require(5 < F(493, 91) < F(D, C) < F(E, C) < F(E, F(133, 17))
            < F(5239, 935) < F(7657, 1309) < F(E, 7) == F(89167, 14399)
            < left < right < end < 7, "breakpoint order")
    require(F(49, left) == F(637, 85) < F(95, 11), "exceptional peak")
    require(left < F(518, 79) < right and
            first_scaled((79, 228, 300, 396, 518)) == F(49*79, 518) == 6*F(553, 444),
            "exceptional integer example")
    print("Sharp ratio interval", 5, end, "and global supremum", F(95, 66))


if __name__ == "__main__":
    tail()
    envelope()
