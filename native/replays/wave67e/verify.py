"""Exact finite replay for Wave 67E. The quantified arguments are in blueprint.md."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import gcd, prod
from pathlib import Path
import sys


def require(test, *detail):
    if not test:
        raise ValueError(detail)


def dist(x, m):
    return min(x % m, -x % m)


def constants():
    eta = Fraction(1, 2**16)
    err = Fraction(6, 2**27)
    # Square the prime factors in the bound for 2^omega(q).
    require(prod(Fraction(4 * p, (p - 1) ** 2) for p in (2, 3, 5)) <= 36)
    require(4 * 7 <= 6**2)
    require(1 + Fraction(10 * 5, 4) <= 14)
    require(42 * 22 * (eta + err) < Fraction(3, 200))
    require(Fraction(1, 50) - err - Fraction(3, 200) >= Fraction(42, 2**25))
    require(Fraction(8, 35) * eta - 16 * err >= eta / 8)
    require(eta >= Fraction(8 * 44, 2**25))
    require(2 * 12 <= 44 and 12 + 10 <= 22)
    require(3**6 < 2**10)
    roots = [Fraction(3, 4), Fraction(3, 5), Fraction(1, 2), Fraction(2, 5)]
    require(all(p * r * r >= 1 for p, r in zip((2, 3, 5, 7), roots)))
    require(prod(Fraction(1) / (1 - r) for r in roots) < 40)
    require(40 < 2**7 and 137**4 < 2**29)
    print("Unit and sieve bounds passed")


def core(x):
    for p in 2, 3, 5, 7:
        while x % p == 0:
            x //= p
    return x


def sets():
    for k in range(15, 91):
        for g in (2, 4, 6, 12):
            for saving in range(2):
                n = k + saving
                P = set(range(g, g * n + 1, g))
                groups = {}
                for q in range(1, n + 1):
                    groups.setdefault(core(q), []).append(g * q)
                choices = {c: [] for c in groups}
                for v in range(1, 20 * k + 1):
                    c = core(v)
                    if c in choices and v % g:
                        choices[c].append(v)
                for m in [2, 3]:
                    for C in combinations(list(groups)[:5], m):
                        for j in range(3):
                            H = {groups[c][(-1, 0, len(groups[c]) // 2)[j]] for c in C}
                            W = {
                                choices[c][(0, -1, len(choices[c]) // 2)[j]]
                                for c in C[saving:]
                            }
                            yield k, g, saving, m, (P - H) | W


def pass_at(V, n, a, b):
    z = (b - 1) // n
    return all((a * v + z) % b > 2 * z for v in V)


def search(V, n, g):
    for q in range(1, n):
        if g * q in V:
            continue
        x = min(n, 2 * (n - q))
        for a in (1, 2, 3, 5, 7):
            b = 2 * n * n * g * q
            if pass_at(V, n, 2 * n * n * a + x, b):
                return 2 * n * n * a + x, b
    for b in (g * n, g * (n - 1), *range(2, 2 * n + 1)):
        for a in range(1, b // 2 + 1):
            if pass_at(V, n, a, b):
                return a, b
    for v in V:
        for j in range(v):
            if pass_at(V, n, n * j + 1, n * v):
                return n * j + 1, n * v
    raise ValueError((V, n, g))


def screen():
    counts = Counter()
    for k, g, s, m, V in sets():
        seed = set(range(g, g * (k + s) + 1, g))
        deleted = Counter(map(core, seed - V))
        installed = Counter(map(core, V - seed))
        require(len(V) == k and min(V) > 0 and max(V) <= 20 * k, k, g)
        require(len(deleted) == m and not (installed - deleted), deleted, installed)
        a, b = search(V, k + 1, g)
        require(min(dist(a * v, b) for v in V) * (k + 1) >= b, k, g, s, m)
        counts[m, s] += 1
    require(counts == {(2, 0): 8856, (2, 1): 8940, (3, 0): 8760, (3, 1): 8868}, counts)
    print("Indexed cooperation screens", dict(counts))


def closed_cover(n, V):
    # Reflect [0,1/2]. At x/y the furthest closed right endpoint
    # for v comes from the last center not above x/y + 1/(nv).
    x, y = 0, 1
    while 2 * x <= y:
        h, j = x, y
        for v in V:
            a = (n * x * v + y) // (n * y)
            if (n * a - 1) * y <= n * x * v and (n * a + 1) * j > h * n * v:
                h, j = n * a + 1, n * v
        if h * y == x * j:
            return False
        x, y = h, j
    return True


def criterion(n, H, b):
    return all(gcd(q, u) > 1 for q, u in combinations(H, 2)) and all(
        gcd(q, i) > 1 for q in H for i in range(n - q, b * (n - q))
    )


def replacement(n, H, b):
    V = set(range(1, n)) - set(H) | {b * q for q in H}
    require(len(V) == n - 1 and min(dist(v, n) for v in V) >= 1, n, H, b)
    return V


def equality():
    count = 0
    for n in range(5, 35):
        for b in range(2, 7):
            holes = range(b * n // (b + 1) + 1, n)
            for m in (1, 2, 3):
                for H in combinations(holes, m):
                    V = replacement(n, H, b)
                    require(closed_cover(n, V) == criterion(n, H, b), n, H, b)
                    count += 1
    require(count == 3505, count)
    for n, H, C in [
        (284, (282, 280), (47, 1)),
        (23174, (23172, 23170, 23166), (1931, 331, 143)),
    ]:
        require(tuple(map(core, H)) == C and len(set(C)) == len(H), H)
        require(3 * min(H) > 2 * n and criterion(n, H, 2), H)
        V = replacement(n, H, 2)
        require(max(V) * 2 <= 20 * (n - 1), H)
        if n == 284:
            require(closed_cover(n, V), H)
        # For each primitive numerator with positive residual x,
        # certify a retained neighbor for the whole interval 1/2 <= x <= 1.
        for q in H:
            for a in range(1, q):
                if gcd(a, q) != 1:
                    continue
                i = pow(-a, -1, q)
                j = i if i >= n - q else i + q
                require(
                    j in V and (a * j + 1) % q == 0 and 2 * (n - q) <= j < n, q, a, j
                )
    print("Simultaneous equality", count, "controls and both extremizers")


def planes():
    for k, B, limit in [(7, 28, 481890304), (8, 36, 78364164096)]:
        require(2 * B == k * (k + 1) and B ** (k - 1) == limit)
        require(Fraction(1, k) - Fraction(1, 2 * B) == Fraction(1, k + 1))
    require(72**7 < 2**44 and 72**8 < 2**50)
    require(Fraction(1, 8) - Fraction(1, 72) == Fraction(1, 9))
    print("Plane rounding passed")


@lru_cache(None)
def shallow_mask(m, w, moving):
    return sum(
        1 << i for i in range(m // 2 + 1) if 8 * dist(i * w + moving * (m // 2), m) >= m
    )


def shallow_pair():
    """Extra direct check. The marked mover always has a stationary twin."""
    expected = {8: [35, 7, 18, 8, 8, 0], 16: [449, 254, 20, 0], 32: [5226, 320, 6, 0]}
    for start, target in expected.items():
        m = start
        rows = []
        for tail in combinations_with_replacement(range(1, m // 2 + 1), 4):
            t = (1,) + tail + (m // 2,)
            rows.extend((t, u) for u in set(t))
        counts = []
        while rows:
            failed = set()
            for t, u in rows:
                live = shallow_mask(m, u, True)
                for w in t:
                    live &= shallow_mask(m, w, False)
                if not live:
                    failed.add((t, u))
            counts.append(len(failed))
            require(m <= 512 and (m < 512 or not failed), m, len(failed))
            rows = []
            for t, u in failed:
                # Normalize the odd stationary anchor back to 1. Keeping
                # any matching stationary lift overcounts compatible pairs.
                for tail in product(*({w, m - w} for w in t[1:])):
                    lifted = (1,) + tuple(sorted(tail))
                    rows.extend((lifted, v) for v in {u, m - u} if v in lifted)
            m *= 2
        require(counts == target, start, counts)
    print("Shallow mixed pairs exhausted through denominator 512")


def heavy_bases():
    # u and 33u agree on the denominator-32u grid. The reflected
    # phase changes sign, since 32|u. Test the original pair as well.
    for ratio, phase in ((1, 0), (1, 16), (33, 16)):
        for power in (1, 2, 4, 5):
            for sign in (-1, 1):
                require(
                    dist(sign * power * 5 * ratio + phase, 32) >= 4, ratio, phase, power
                )

    # The stationary heavy pair with a light mover. At equal valuations
    # both original speeds are divisible by 32, so the shift is zero.
    def clears(x, half_possible):
        return all(dist(power * x, 960) >= 120 for power in (1, 2, 3, 4)) and (
            not half_possible or dist(x + 480, 960) >= 120
        )

    for x in (120, 150):
        require(clears(x, True), x)
    require(32 * (150 - 120) == 960)
    pairs = 0
    for a in range(2, 32):
        for b in range(1, a):
            if gcd(a, b) != 1:
                continue
            pairs += 1
            require(
                any(
                    clears(a * i, a % 2 != b % 2) and clears(b * i, a % 2 != b % 2)
                    for i in range(960)
                ),
                a,
                b,
            )
    require(pairs == 307, pairs)


def light_patterns(light_pair):
    # One raw label for both phases of the mixed pair. The full
    # five-row multiset, including the twin, controls admissibility.
    size = 4 if light_pair else 5
    for tail in combinations_with_replacement(range(1, 9), size - 1):
        t = (1,) + tail
        for twin in sorted(set(t)) if light_pair else [None]:
            full = tuple(sorted(t + ((twin,) if light_pair else ())))
            odds = sum(w % 2 for w in full)
            if odds < 2 or (odds < 4 and all(w % 4 != 2 for w in full)):
                continue
            if any(
                tuple(sorted(dist(w * r, 16) for w in full)) < full for r in (3, 5, 7)
            ):
                continue
            yield t, t.index(twin) if light_pair else -1


@lru_cache(None)
def cell_masks(w, paired, d, power):
    # Under power*y + i*r/16 a whole closed cell [z,z+1]/d
    # has width power/d. The start is added AFTER multiplication.
    def inside(x):
        return d <= 8 * x and 8 * (x + power) <= 7 * d

    return tuple(
        sum(
            1 << i
            for i in range(16)
            for x in [(power * z + i * w * (d // 16)) % d]
            if inside(x) and (not paired or inside((x + d // 2) % d))
        )
        for z in range(d)
    )


def common_digit(columns, z):
    live = (1 << 16) - 1
    for column, b in zip(columns, z):
        live &= column[b]
    return live


def missed_boxes(t, twin):
    # Test powers 1,2,4 on successively finer cells. A missed
    # box can include points already solved, never the reverse.
    def walk(prefix, d):
        cols = [cell_masks(w, i == twin, d, d // 16) for i, w in enumerate(t)]
        choices = [range(max(1, d // 32))]
        if d == 16:
            choices.extend([range(16)] * (len(t) - 1))
        else:
            choices.extend(range(2 * b, 2 * b + 2) for b in prefix[1:])
        for z in product(*choices):
            if common_digit(cols, z):
                continue
            if d == 64:
                yield z
            else:
                yield from walk(z, 2 * d)

    return walk((), 16)


def mixed_five():
    heavy_bases()
    for light_pair, target in [(True, (154, 396264, 904)), (False, (136, 7192, 3840))]:
        patterns = boxes = partners = 0
        for t, twin in light_patterns(light_pair):
            patterns += 1
            seq = list(missed_boxes(t, twin))
            boxes += len(seq)
            reflected = {tuple(v % 32 for v in z) for z in seq}
            extra = [
                cell_masks(w, i == twin, 64, 3 if light_pair else 5)
                for i, w in enumerate(t)
            ]
            for z in seq:
                possible = tuple((2 * w - 1 - b) % 32 for w, b in zip(t, z))
                if possible in reflected:
                    partners += 1
                    require(common_digit(extra, z), t, twin, z)
        counts = (patterns, boxes, partners)
        require(counts == target, light_pair, counts)
        print("Five lights, pair on", "light" if light_pair else "heavy", counts)


def dyadic():
    heavy = (1, 3, 5, 7, 8)
    require(all(min(dist(a * v, 16) for v in heavy) * 9 < 16 for a in range(16)))
    require(min(dist(15 * v, 32) for v in heavy) * 9 >= 32)
    require(Fraction(1, 4) - Fraction(48, 2**10) > Fraction(1, 9))
    for A in (8, 9, 43, 44, 100, 1000):
        D = 2 ** (A + 2)
        for M in [*range(1, 32, 2), prod(range(1, 104, 2))]:
            s = (15 * pow(M, -1, 32) + 16) % 32 - 16
            j = 2**A + s
            V = (1, 2, 3) + tuple(v * M * 2 ** (A - 3) for v in heavy)
            require(len(set(V)) == 8 and j % 2 == 1, A, M)
            require(all(9 * dist(v * j + (v == 3) * (D // 2), D) >= D for v in V), A, M)
    # A persistent integral direction, with a single half start.
    V = (1, 2, 3, 4, 5, 7, 8, 9)
    require(all(dist(2 * v + 9 * (v == 9), 18) >= 2 for v in V))
    # Closed cover at radius 1/9, allowing shifted centers.
    right = Fraction(0)
    arcs = sorted(
        (
            Fraction(18 * j - 9 * (v == 9) - 2, 18 * v),
            Fraction(18 * j - 9 * (v == 9) + 2, 18 * v),
        )
        for v in V
        for j in range(v + 1)
    )
    for a, b in arcs:
        if a <= right:
            right = max(right, b)
    require(right >= 1, right)
    print("Delay and persistent half-start direction passed")


def oracle_controls():
    native = Path(__file__).resolve().parent.parent.parent
    if not (native / "oracle.py").is_file():
        return
    sys.path.insert(0, str(native))
    from oracle import exact_L

    for n, H, b in [(20, (18,), 2), (19, (18,), 2), (18, (14, 15), 2)]:
        V = replacement(n, H, b)
        require((exact_L(V)[0] * n == 1) == criterion(n, H, b), V)


if __name__ == "__main__":
    constants()
    oracle_controls()
    screen()
    equality()
    planes()
    shallow_pair()
    mixed_five()
    dyadic()
