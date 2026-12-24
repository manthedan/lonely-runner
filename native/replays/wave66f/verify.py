"""Wave 66F. Integer certificates for strict covers, plus a separate optimization sweep."""

import sys
from bisect import bisect_right as count
from collections import Counter
from fractions import Fraction
from math import gcd
from pathlib import Path

GS = (2, 4, 6, 12)


def require(ok, *data):
    if not ok:
        raise ValueError(data)


def smooth(N):
    a = [1]
    for p in (2, 3, 5, 7):
        part = []
        for v in a:
            while v <= N:
                part.append(v)
                v *= p
        a = part
    return sorted(a)


S = smooth(2**25)
sset = set(S)


def bounds():
    # Every jump of the smooth count up to the elementary tail.
    for i, v in enumerate(S, 1):
        if v >= 32768:
            require(i * 62 < v, v)
    require(62 * count(S, 32768) < 32768 and 62 * 26**4 < 2**25)
    # For a large core only c=11,13 can see a nonzero smooth residue.
    for c in (11, 13):
        for g in GS:
            for m in S:
                M = g * m
                if M >= 32768:
                    break
                phi = M
                for p in (2, 3, 5, 7):
                    if M % p == 0:
                        phi -= phi // p
                if 2 * count(S, M) < phi:
                    continue
                W = [w for w in S if w <= 20 * M and gcd(w, M) == 1]
                q = c * m
                for n in range(max(16, q + 1), c * M // (c - 10) + 1):
                    budget = count(S, (n - 1) // c)
                    if (1 + (n < M)) * budget < phi:
                        continue
                    x2 = min(n, 2 * (n - q))
                    cost = sum(
                        abs(w * x2 - 2 * n * n * sign) < 2 * n * M
                        for w in W
                        if c * w <= 20 * (n - 1)
                        for sign in (-1, 1)
                    )
                    require(cost < phi, c, g, m, n, cost, phi)
    print("Smooth tail and projected unit counts passed", flush=True)


# Strict covering constraints at a/b. A bit in a clause is an eligible speed.
def bits(m):
    while m:
        b = m & -m
        yield b
        m -= b


def excluded(A, k):
    """Refute a hitting set of size k. Prune by disjoint clauses, then branch."""
    if 0 in A:
        return True
    A = sorted(A, key=lambda a: (a.bit_count(), a))
    rows = {}
    for i, m in enumerate(A):
        for b in bits(m):
            rows[b] = rows.get(b, 0) | (1 << i)
    conflicts = []
    for m in A:
        u = 0
        for b in bits(m):
            u |= rows[b]
        conflicts.append(u)

    def rec(s, r):
        if not s:
            return True
        x = s
        for _ in range(r):
            x &= ~conflicts[(x & -x).bit_length() - 1]
            if not x:
                break
        if x:
            return False
        pivot = A[(s & -s).bit_length() - 1]
        for b in bits(pivot):
            if rec(s & ~rows[b], r - 1):
                return True
        return False

    return not rec((1 << len(A)) - 1, k)


def prove(k, g):
    """Exclude every feasible nonsmooth prefix by a finite subset of rational times."""
    n = k + 1
    W = S[: count(S, 20 * k)]
    R = [g * i for i in range(1, 20 * k // g + 1) if i not in sset][: k + 1]
    j = count(R, k * g)
    e = min(k, len(R))
    stack = [set() for _ in range(e + 1)]
    left = list(range(j, e + 1))
    seen = set()
    for H in (9, 18, 32) if k < 28 else (2, 4, 8, 16, 24):
        for b in [g * n] + list(range(2, H * k + 1)):
            if b in seen:
                continue
            seen.add(b)
            lim = (b - 1) // n
            # Sieve the first nonsmooth seed index hitting each numerator.
            cut = [e] * (b // 2 + 1)
            for ix in range(e - 1, -1, -1):
                v = R[ix]
                d = gcd(v, b)
                t = b // d
                u = pow(v // d, -1, t)
                for r in range(-(lim // d), lim // d + 1):
                    for a in range(u * r % t, b // 2 + 1, t):
                        cut[a] = ix
            for a in range(1, b // 2 + 1):
                ix = cut[a]
                if ix < left[0] or gcd(a, b) != 1:
                    continue
                m = 0
                for i, v in enumerate(W):
                    if (v * a + lim) % b <= 2 * lim:
                        m |= 1 << i
                if not m and ix >= left[-1]:
                    return H
                stack[ix].add(m)
        A = set()
        nxt = []
        for i in range(e, j - 1, -1):
            A.update(stack[i])
            if i not in left:
                continue
            if 0 in A:
                break
            acc = t = 0
            for m in sorted(A, key=int.bit_count):
                if not m & acc:
                    t += 1
                    acc |= m
                    if t > k - i:
                        break
            if t <= k - i and (t < k - i - 5 and H < 9 or not excluded(A, k - i)):
                nxt.append(i)
        if not nxt:
            return H
        left = nxt[::-1]
    raise ValueError((k, g, left))


def small():
    tally = {}
    for k in range(15, 72):
        for g in GS:
            h = prove(k, g)
            tally[h] = tally.get(h, 0) + 1
    print("Prefix exclusions", tally, flush=True)


def top(B):
    t = B - 1
    while t < B - 1 + count(S, t):
        t = B - 1 + count(S, t)
    while t + 1 in sset:
        t += 1
    require(t + 1 <= 2**25 and t - count(S, t) == B - 1, t, B)
    return t


def check(A, B, g, q, T):
    """Find a unit avoiding every nonzero residue throughout this interval."""
    M = g * q

    def test(l, r, D):
        # l<=s*D<=r
        # Use integer bounds for the entire displacement interval.
        P = A * D
        L = M * D
        for a in range(1, M + 1):
            if gcd(a, M) > 1:
                continue
            # rough nonzero requires -a*m == j mod q. all j in range
            if q > 1:
                u = pow(-a, -1, q)
            else:
                u = 0
            low = A * l * A - q * D
            high = T * r * A + q * D
            if any(
                any(i not in sset for i in range(A + (j * u - A) % q, T + 1, q))
                for j in range(low // P + 1, (high - 1) // P + 1)
                if j
            ):
                continue
            for v in S:
                if v > 20 * (B - 1):
                    return True
                if v % g == 0 and v < g * A:
                    continue
                low = v * l * A - L
                high = v * r * A + L
                j = low // P + 1
                j += (-a * v - j) % M
                if not j:
                    j += M
                if j * P < high:
                    break
            else:
                return True
        return False

    if 2 * q <= A:
        for b in range(48, 96):
            if b * B * B > 96 * A * (B - q):
                break
            if test(b, b, 96 * A):
                return True
    L = min((A - q) * B * B, (B - q) * A * A)
    H = max((A - q) * B * B, (B - q) * A * A)
    D = A * A * B * B
    if A <= 2 * q <= B:
        H = D // (4 * q) + 1
    return test(L, H, D)


def good(a, b, g):
    """Shrink the allowed rough prefix or bisect the parameter range."""
    Q = [q for q in S if q < b]
    T = top(b)
    while True:
        bad = [q for q in Q if not check(max(a, q + 1), b, g, q, T)]
        if not bad:
            return True
        U = b - 1
        left = len(bad)
        while left or U + 1 in sset:
            U += 1
            if U not in sset:
                left -= 1
        if U >= T:
            break
        Q = bad
        T = U
    if a == b:
        raise ValueError((a, g, bad))
    m = (a + b) // 2
    return good(a, m, g) and good(m + 1, b, g)


def medium():
    a = 73
    bands = 0
    while a < 32768:
        b = min(32767, a + max(2, a // (25 if a < 250 else 6)))
        for g in GS:
            require(good(a, b, g), a, b, g)
        bands += 1
        a = b + 1
    print("Unit tests for 73..32767 passed across", bands, "initial bands", flush=True)


def candidates(k):
    H0 = S[: count(S, k + 1)]
    for g in GS:
        for saved in (0, 1):
            N = k + saved
            H = [q for q in H0 if q <= N]
            for cap in (max(3, g), 20):
                W = [v for v in S[: count(S, cap * k)] if v % g]
                for r in (1, 2, 4, 8):
                    size = r + saved
                    for rem, add in (
                        (H[-size:], W[-r:]),
                        (
                            sorted(H, key=lambda h: (gcd(h, 210), h), reverse=True)[
                                :size
                            ],
                            W[:r],
                        ),
                        (H[:: len(H) // size][:size], W[:: len(W) // r][:r]),
                    ):
                        yield (
                            "packet",
                            g,
                            [g * m for m in range(1, N + 1) if m not in rem] + add,
                        )
        for d in (2, 3, 5, 7):
            H = [q for q in range(k // 2 + 1, k + 1) if q % d == 0]
            yield (
                "mixed",
                g,
                [g * i for i in range(1, k + 1) if i not in H] + [g * q + 1 for q in H],
            )
            W = sorted(range(1, 20 * k + 1), key=lambda v: (-gcd(210 * d * g, v), v))
            yield "divisor", g, W[:k]
            yield (
                "scale",
                g,
                [g * i for i in range(1, k // d + 1)]
                + [1 + g * i for i in range(k - k // d)],
            )


def cert(V, g, k):
    grid = {v // g for v in V if v % g == 0}
    rest = [v for v in V if v % g]
    for m in range(k, k // 2, -1):
        if m in grid or any(
            j in grid for j in range(2 * m, max(grid, default=0) + 1, m)
        ):
            continue
        b = m * g
        for a in range(1, b, m):
            if all((a * v * k + b - 1) % (b * k) >= 2 * b - 1 for v in rest):
                return a, b
    for q in range(1, k // 2 + 1):
        if q in grid:
            continue
        b = 2 * k * g * q
        for u in (1, 2, 3, 5, 7):
            a = 2 * k * u + 1
            if all((a * v * k + b - 1) % (b * k) >= 2 * b - 1 for v in V):
                return a, b
    for b in range(2, k):
        if all(v % b for v in V):
            return 1, b
    for b in (k, k - 1, k - 2, k - 3, k - 4, 2 * k, 3 * k, 4 * k, 6 * k, 12 * k):
        if not any(v % b == 0 for v in V):
            for a in range(1, min(10, b // 2 + 1)):
                if all((a * v * k + b - 1) % (b * k) >= 2 * b - 1 for v in V):
                    return a, b
    # greedy cover from 0 at radius 1/k open
    x = 0
    y = 1
    while 2 * x <= y:
        h = x
        j = y
        for v in V:
            m = (k * x * v + y - 1) // (k * y)
            if (k * m - 1) * y < k * x * v and (k * m + 1) * j > h * k * v:
                h, j = k * m + 1, k * v
        if h * y == x * j:
            return x, y
        x, y = h, j
    return None


def optimize():
    tally = Counter()
    for k in range(15, 201):
        seen = set()
        for name, g, V in candidates(k):
            V = tuple(sorted(V))
            require(
                len(set(V)) == len(V) == k and min(V) > 0 and max(V) <= 20 * k, k, V
            )
            if V in seen:
                continue
            seen.add(V)
            if V == tuple(range(1, k + 1)):
                continue
            tally[name] += 1
            w = cert(V, g, k)
            require(w is not None, name, g, k, V)
            a, b = w
            require(all(min(a * v % b, (-a * v) % b) * k >= b for v in V), V, w)
        if k == 200:
            require(
                tuple(
                    list(range(2, 400, 2)) + [max(v for v in S if v <= 4000 and v % 2)]
                )
                in seen
            )
    require(
        dict(tally) == {"packet": 26296, "mixed": 2976, "scale": 2790, "divisor": 2786},
        tally,
    )
    print(tally, flush=True)


def controls():
    # Closed cover at 1/20, including equality. Extend the component containing 0.
    V = [2 * m for m in range(1, 20) if m != 18] + [72]
    x = Fraction(0)
    while 2 * x < 1:
        right = x
        for v in V:
            j = (20 * x.numerator * v + x.denominator) // (20 * x.denominator)
            if 20 * v * x >= 20 * j - 1:
                right = max(right, Fraction(20 * j + 1, 20 * v))
        require(right > x, x)
        x = right
    require(min(min(v % 40, (-v) % 40) for v in V) == 2)
    native = Path(__file__).resolve().parent.parent.parent
    if (native / "oracle.py").is_file():
        sys.path.insert(0, str(native))
        from oracle import exact_L

        require(exact_L(V)[0] == Fraction(1, 20))
    require(max(v for v in S if v <= 4000 and v % 2) == 3969)
    require(min(3969 % 400, (-3969) % 400) >= 2)
    # Sharp nonzero price at M=2: one pulse, entirely inside the positive half-row.
    for n in range(7, 202, 2):
        v = n + 2
        left = max(Fraction(1, 2), Fraction(n - 2, v))
        right = min(Fraction(1), Fraction(n + 2, v))
        require(2 * (right - left) == Fraction(8, n + 2))
    print("Closed-cover control and sharp prices passed", flush=True)


if __name__ == "__main__":
    controls()
    optimize()
    bounds()
    medium()
    small()
    print("Wave 66F passed")
