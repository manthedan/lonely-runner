"""Wave 54F. Integer plane descent and exact translation checks."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import gcd, lcm
from pathlib import Path
import sys

wave = Path(__file__).resolve().parent
native = wave.parent.parent
if not native.joinpath("oracle.py").is_file():
    native = wave.parent.joinpath("native")
sys.path.insert(0, str(native))
from oracle import (
    CANONICAL_SETS,
    exact_L,
    verify_g2_barrier_exact,
    verify_f_kill_mass,
    verify_239_240_exact,
)


def check(ok, message):
    if not ok:
        raise ValueError(message)


def second_rows(b):
    # Every minimum on the real b-line occurs at some breakpoint (possibly tied).
    B = sum(b)
    radius = Fraction(6 * B, B - 2 * (B % 2))
    if 2 * radius <= B:
        return
    seen = set()
    for i, pivot in enumerate(b):
        if not pivot:
            continue
        top = (radius.numerator * pivot - 1) // radius.denominator
        for ci in range(pivot):
            ranges = [
                range((ci * v - top + pivot - 1) // pivot, (ci * v + top) // pivot + 1)
                if j != i
                else (ci,)
                for j, v in enumerate(b)
            ]
            for c in product(*ranges):
                cost = sum(abs(pivot * y - ci * x) for x, y in zip(b, c))
                if cost > top or 2 * cost < B * pivot:
                    continue
                # Normalize by b and by sign.
                r = c[-1] // b[-1]
                row = tuple(y - r * x for x, y in zip(b, c))
                key = tuple(sorted((x, y if x else abs(y)) for x, y in zip(b, row)))
                if key in seen:
                    continue
                seen.add(key)
                if (
                    sum(map(abs, row)) < B
                    or sum(abs(x - y) for x, y in zip(b, row)) < B
                ):
                    continue
                minors = [
                    x * v - u * y for (x, y), (u, v) in combinations(zip(b, row), 2)
                ]
                if gcd(*minors) != 1:
                    continue
                C = min(
                    Fraction(sum(abs(x * v - u * y) for u, v in zip(b, row)), x)
                    for x, y in zip(b, row)
                    if x
                )
                if 2 * C >= B:
                    yield row, C


def bivector(b, c):
    if c:
        a, d, e, f, g, h = [
            x * v - u * y for (x, y), (u, v) in combinations(zip(b, c), 2)
        ]
        return ((0, h, -g, f), (-h, 0, e, -d), (g, -e, 0, a), (-f, d, -a, 0))
    x, y, z = b
    return ((0, z, -y), (-z, 0, x), (y, -x, 0))


def planes(k):
    seen = set()
    for b in combinations_with_replacement(range(14 if k == 4 else 9), k):
        B = sum(b)
        if not 3 <= B <= (13 if k == 4 else 8) or gcd(*b) != 1:
            continue
        for c, C in second_rows(b) if k == 4 else [((), Fraction(B))]:
            P = bivector(b, c)
            signed = set(P) | {tuple(-v for v in row) for row in P}
            if len(signed) != 2 * k or (P, C) in seen:
                continue
            seen.add((P, C))
            yield b, c, C, P


def defect(b, c):
    if not c:
        return Fraction(sum(b) % 2, sum(b))
    # Test parity points in half the zonotope.
    B = sum(b)
    H = sum(map(abs, c))
    best = Fraction(1, 2)
    edges = [
        (x, y, sum(abs(x * v - u * y) for u, v in zip(b, c)))
        for x, y in zip(b, c)
        if x or y
    ]
    for s in range(B % 2, B // 2 + 1, 2):
        for t in range(-(H // 2) + (H + H // 2) % 2, H // 2 + 1, 2):
            if all(2 * abs(x * t - y * s) < w for x, y, w in edges):
                best = min(
                    best, max(Fraction(abs(x * t - y * s), w) for x, y, w in edges)
                )
    return best


def directions(P, gap):
    k = len(P)
    n, d = gap.numerator, gap.denominator
    sizes = [(max(map(abs, row)) * d - 1) // n for row in P]
    i, j = min(
        ((i, j) for i, j in combinations(range(k), 2) if P[i][j]),
        key=lambda ij: sizes[ij[0]] * sizes[ij[1]],
    )
    m = P[i][j]
    rest = [(P[l][j], P[i][l]) for l in range(k) if l not in (i, j)]
    for x in range(2, sizes[i] + 1):
        for y in range(-sizes[j], sizes[j] + 1):
            if abs(y) < 2 or abs(y) == x:
                continue
            if gcd(x, y) > abs(m):
                continue
            nums = [a * x + b * y for a, b in rest]
            if any(u % m for u in nums):
                continue
            w = tuple(sorted([x, abs(y)] + [abs(u // m) for u in nums]))
            if w[0] >= 2 and len(set(w)) == k and gcd(*w) == 1:
                yield w


def special(P):
    rows = set(P) | {tuple(-v for v in row) for row in P}
    k = len(P)
    for r in rows:
        if all(tuple(i * v for v in r) in rows for i in range(1, k)):
            return "core"
        for s in rows:
            if all(x * v == y * u for (x, y), (u, v) in combinations(zip(r, s), 2)):
                continue
            if tuple(x + y for x, y in zip(r, s)) in rows and (
                k == 3 or tuple(x - y for x, y in zip(r, s)) in rows
            ):
                return "roots"
    raise ValueError(P)


def check_planes(k):
    counts = Counter()
    candidates = set()
    for b, c, C, P in planes(k):
        gap = Fraction(k - 2, k) - defect(b, c)
        if gap <= 0:
            counts[special(P)] += 1
        elif gap * C >= 2:
            counts["skip"] += 1
        else:
            counts["finite"] += 1
            candidates.update(directions(P, gap))
    totals = tuple(counts[name] for name in ("core", "roots", "skip", "finite"))
    expected_planes = (1, 1, 9, 13) if k == 3 else (8, 3, 13452, 3892)
    check(totals == expected_planes, (k, totals))
    print(k, counts, len(candidates), max(map(max, candidates)), flush=True)
    times = [(a, q) for q in range(k, 30) for a in range(1, q // 2 + 1)]
    masks = {
        v: sum(
            1 << i
            for i, (a, q) in enumerate(times)
            if k * min(a * v % q, -a * v % q) >= q
        )
        for v in range(2, 1 + max(map(max, candidates)))
    }
    for w in sorted(candidates):
        mask = masks[w[0]]
        for v in w[1:]:
            mask &= masks[v]
        if mask:
            counts["small"] += 1
            continue
        x, y, z = w[:3]
        if x + y == z and (k == 3 or w[3] in (z + x, z + y)):
            counts["known"] += 1
            continue
        counts["oracle"] += 1
        check(exact_L(w)[0] >= Fraction(1, k), ("unexpected near-tight set", w))
    expected = (681, 2, 0) if k == 3 else (201851, 26, 39)
    check(tuple(counts[z] for z in ("small", "known", "oracle")) == expected, counts)
    print(k, counts)


def forms(k, x, y):
    return (x, y, x + y, 2 * x + y, 3 * x + y, 3 * x + 2 * y)[:k]


def check_chambers():
    for k in (3, 4, 6):
        # Perturb a centre by lambda*(u,v)/k for 0<=lambda<=1/5.
        moves = []
        for i, j in product(range(k), repeat=2):
            residues = [r % k for r in forms(k, i, j)]
            if min(residues) == 0:
                continue
            for u, v in product(range(-6, 7), repeat=2):
                if all(
                    4 <= 5 * r + s <= 5 * (k - 1) + 1
                    for r, s in zip(residues, forms(k, u, v))
                ):
                    moves.append((i, j, u, v))
        cases = 0
        for a, b in product(range(k), repeat=2):
            if gcd(a, b, k) != 1:
                continue
            cases += 1
            check(
                any(
                    (b * i - a * j + l) % k == 0
                    and min(u, -v) >= l
                    and ((k != 3 and a * b % 2 == 0) or max(u, -v) >= 2 * l)
                    for i, j, u, v in moves
                    for l in range(k)
                ),
                (k, a, b),
            )
        print("root chambers", k, len(moves), cases)
        for a, b in product(range(2, 9), repeat=2):
            if gcd(a, b) == 1:
                check_parity(forms(k, a, b))
    check(exact_L((2, 3, 5, 7))[0] > Fraction(1, 5), "boundary B2")
    check(exact_L((2, 3, 5, 8))[0] > Fraction(1, 5), "boundary B2")


def check_parity(w):
    k = len(w)
    m = min(x + y for x, y in combinations(w, 2) if (x + y) % 2)
    L = exact_L(w)[0]
    check(k * L >= 1 - Fraction(1, m) and L > Fraction(1, k + 1), w)
    for a in range(1, min(w)):
        U = exact_L([v - a for v in w])[0]
        check(2 * U <= 1 - Fraction(1, m - 2 * a) < k * L, (w, a))


def classified_exceptions():
    # Only the min >= 2 exceptions in Yi et al. Theorems 14.10, 14.11 and Table C1.
    # The external completeness hypothesis is not checked by this list.
    for w in (
        (2, 5, 7, 8, 9),
        (2, 3, 5, 8, 19),
        (3, 5, 8, 9, 13),
        (3, 5, 8, 11, 13),
        (2, 5, 6, 8, 10, 11),
        (2, 3, 5, 6, 8, 11),
        (2, 5, 6, 7, 8, 11),
        (2, 6, 7, 8, 10, 13, 14),
        (2, 7, 9, 11, 12, 13, 20),
        (2, 7, 9, 11, 13, 20, 54),
    ):
        check_parity(w)
        check(len(w) * exact_L(w)[0] < 1, w)


def check_limit(v, a):
    check(all((Fraction(1, 2) + n * 0) % 1 == Fraction(1, 2) for n in v), v)
    x = min(v) + a
    d = max(v) - min(v)
    g = gcd(*(n - min(v) for n in v))
    h = gcd(x, g)
    q = g // h
    e = Fraction(1, 2) - exact_L([n + a for n in v])[0]
    upper = Fraction((q % 2) * d, 2 * q * (2 * x + d))
    lower = max(min(Fraction(g, 2 * d), upper), Fraction((q % 2) * h, 2 * (2 * x + d)))
    check(lower <= e <= upper, (v, a, lower, e, upper))
    if (len(v) - 1) * x >= d:
        check(e <= Fraction(1, 2) - Fraction(1, len(v) + 1), (v, a))
    return Fraction(1, 2) - e


def gap_area(v, beta, width):
    """Integrate the free-shift length by exact affine cells in time."""
    cuts = {Fraction(0), Fraction(1)}
    for (x, b), (y, d) in combinations(zip(v, beta), 2):
        for offset in (0, width, -width):
            # Changes of cyclic order or a gap crossing the forbidden width.
            for j in range(-2, y - x + 3):
                t = Fraction(j + offset + b - d, y - x)
                if 0 < t < 1:
                    cuts.add(t)
    cells = sorted(cuts)
    area = Fraction(0)
    for left, right in zip(cells, cells[1:]):
        t = (left + right) * Fraction(1, 2)
        phases = sorted((n * t + b) % 1 for n, b in zip(v, beta))
        phases.append(phases[0] + 1)
        area += (right - left) * sum(
            max(0, y - x - width) for x, y in zip(phases, phases[1:])
        )
    return area


def check_strips():
    for v in ((1, 2), (2, 4, 6), (1, 3, 4, 7), (1, 2, 4, 8, 16)):
        k = len(v)
        c = Fraction(1, k + 1)
        r = Fraction(1, 3 * k * (k + 1))
        lower = (1 - k * (c + r)) ** 2
        for beta in ([0] * k, [Fraction(j, k) for j in range(k)]):
            area = gap_area(v, beta, 2 * (c + r))
            check(area >= lower, (v, beta, area))
            if k == 2:
                check(area == lower, (v, beta, area))
            if not any(beta):
                # Include the k negative shifts having an identically zero speed.
                count = k + sum(exact_L([n + a for n in v])[0] <= c for a in range(4))
                check(2 * r * area * count <= (1 - area) * (1 - 2 * r), v)


def check_translation():
    check(
        verify_239_240_exact() and verify_g2_barrier_exact() and verify_f_kill_mass(),
        "controls",
    )
    for v, _ in list(CANONICAL_SETS.values()) + [([1, 3, 4, 7], 5)]:
        k = len(v)
        c = Fraction(1, k + 1)
        r = Fraction(1, 3 * k * (k + 1))
        P = (1 - k * (c + r)) ** 2
        count = sum(check_limit(v, a) <= c for a in range(5))
        check(P * count * 2 * r <= (1 - P) * (1 - 2 * r), v)
    for k in range(2, 6):
        for w in combinations(range(1, 11), k):
            check_limit(w, 0)
    for d in range(3, 20, 2):
        x = d * (d - 1) // 2 - 1
        check(check_limit((1, 3, d + 1), x - 1) == Fraction(d - 1, 2 * d), d)
    for k in range(3, 8):
        m = k * k + 1
        v = [*range(1, 2 * k - 2, 2), 2 * m]
        check(gcd(*v) == gcd(*(i + 1 for i in v)) == 1, v)
        check(
            check_limit(v, 1) == Fraction(1, k)
            and exact_L(v)[0] >= Fraction(1, 2) - Fraction(2 * k - 3, 4 * m),
            k,
        )


def check_radix():
    for k, R in ((2, 5), (3, 5), (4, 7), (5, 9), (3, 15)):
        N = R // (2 * k - 1)
        Q = lcm(*range(1, R + 1))
        offsets = [0] + [Q * (R * R + 1) ** i for i in range(k - 1)]
        origins = set()
        for s in range(1, N + 1, 2):
            for digits in product(range(1, N + 1), repeat=k - 1):
                if gcd(s, digits[0]) != 1:
                    continue
                value = sum(v * t for v, t in zip(offsets[1:], digits))
                x = value // s
                check(value == s * x and x > 1 and x not in origins, (s, digits))
                row = (s + sum(digits),) + tuple(-a for a in digits)
                check(
                    sum(abs(i) for i in row) <= R
                    and sum(row) % 2 == 1
                    and sum(i * (x + v) for i, v in zip(row, offsets)) == 0,
                    row,
                )
                origins.add(x)
        check(len(origins) * 18 >= N**k, k)
        binary = {
            sum(v * t for v, t in zip(offsets[1:], digits))
            for digits in product((0, 1), repeat=k - 1)
        }
        check(len(binary) == 2 ** (k - 1) and min(binary - {0}) > 1, k)
        if k == 2:
            for x in origins | (binary - {0}):
                check(exact_L([x + v for v in offsets])[0] <= Fraction(R - 1, 2 * R), x)
    # Same construction with small common multiple for direct oracle checks.
    for x in (2, 20, 22):
        check(exact_L([x, x + 2, x + 20])[0] <= Fraction(2, 5), x)


if __name__ == "__main__":
    check_translation()
    check_strips()
    check_radix()
    check_chambers()
    classified_exceptions()
    check_planes(3)
    check_planes(4)
    print("wave54f OK")
