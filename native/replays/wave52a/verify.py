"""Wave 52A. Integer masks certify closed phase rectangles, including both ends."""

from functools import lru_cache
from collections import defaultdict
from itertools import combinations_with_replacement
from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm
import sys
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle


def check(test, info):
    if not test:
        raise ValueError(info)


def stationary(A, q):
    D = q * lcm(*A)
    h = D // q
    runs = []
    end = 0
    for l, r in sorted(
        ((i * D - h) // a, (i * D + h) // a) for a in A for i in range(a + 1)
    ):
        if l >= end:
            runs.append((end, l))
        end = max(end, r)
    return D, runs


def window(D, runs, q, u, v):
    # Erode by 1/(qv), in units of 1/(Dv)
    h = D // q
    period = D * v
    width = 2 * h * (u + v)
    arcs = []
    for a, b in runs:
        start = u * (a * v + h)
        size = u * ((b - a) * v - 2 * h)
        if size >= width:
            return True
        if size >= 0:
            arcs.append((start % period, size))
    return bool(arcs) and not any(
        all((a - c) % period + s < width for a, s in arcs) for c, _ in arcs
    )


def sample(points, u, v, period, width):
    if not points:
        return False
    xy = [(u * t % period, v * t % period) for t in points]
    chosen = []
    high = period - width
    for x, y in xy:
        if all(
            width <= abs(x - a) <= high and width <= abs(y - b) <= high
            for a, b in chosen
        ):
            chosen.append((x, y))
            if len(chosen) == 3:
                return True
    for a, _ in xy:
        rest = sorted(y for x, y in xy if (x - a) % period >= width)
        if (
            not rest
            or rest[-1] - rest[0] < width
            or any(c - b > high for b, c in zip(rest, rest[1:]))
        ):
            return False
    return True


def contact(A, u, v, q, offset=1):
    R = lcm(*A, u, v)
    M = 16 * R * R
    D = R * q * M
    h = R * (M - offset)
    fixed = [((i * D - h) // x, (i * D + h) // x) for x in A for i in range(x + 1)]
    for a in A:
        for i in range(a):
            s = ((i * D + h) // a + h // u) % (D // u)
            arcs = fixed + [
                (s + (j * D - h) // u, s + (j * D + h) // u) for j in range(-1, u + 1)
            ]
            end = 0
            gaps = []
            for left, right in sorted(arcs):
                if left > end and end < D:
                    gaps.append((v * end, v * min(left, D)))
                end = max(end, right)
            if not gaps or any(
                all((l - b) % D + r - l <= 2 * h for l, r in gaps) for b, _ in gaps
            ):
                return True
    return False


def fits(arcs, period, width):
    return bool(arcs) and any(
        all((a - c) % period + s < width for a, s in arcs) for c, _ in arcs
    )


def screen(A, stats):
    q = len(A) + 3
    D, runs = stationary(A, q)
    H = max(b - a for a, b in runs)
    check(H > 0, A)
    stop = (4 * (D // q) + H - 1) // H

    def test(u, v, scale):
        B = tuple(scale * a for a in A)
        stats["pairs"] += 1
        stats["maxv"] = max(v, stats["maxv"])
        stats["outside"] += v > 16
        if scale != 1:
            stats["lift"] += 1
        if sample(points[:15], u, v, 2 * D * scale, 4 * (D // q) * scale):
            return
        full = [x + 2 * j * D for x in points for j in range(scale)]
        if sample(full, u, v, 2 * D * scale, 4 * (D // q) * scale):
            return
        more = [
            i * a + (12 - i) * b + 12 * j * D
            for a, b in runs
            for i in range(13)
            for j in range(scale)
        ]
        if not sample(more, u, v, 12 * D * scale, 24 * (D // q) * scale):
            stats["contact"] += 1
            check(
                (contact(B, u, v, q), contact(B, v, u, q)) == (False, False), (B, u, v)
            )

    points = [x for a, b in runs for x in (2 * a, a + b, 2 * b)]
    for u in range(1, stop):
        if u in A:
            continue
        v = u + 1
        while not window(D, runs, q, u, v):
            check(v < 2000, (A, u, v))
            if v not in A:
                test(u, v, 1)
            v += 1
    for scale, width in [(2, 4 * D // q), (4, 8 * D // q - D)]:
        small = {
            u
            for u in range(1, stop)
            if u * H < width
            and fits([(u * a % D, u * (b - a)) for a, b in runs], D, width)
        }
        for u, v in combinations(sorted(x for x in small if x % 2), 2):
            if scale == 4 or ((v - u) // 2 in small and (u + v) // 2 in small):
                test(u, v, scale)
    stats["A"] += 1


def cores():
    # First test the shared oracle data, used here as stationary sets.
    for name, (V, _) in oracle.CANONICAL_SETS.items():
        screen(tuple(V), Counter())
    screen((1, 3, 4, 7), Counter())
    check(not sample([], 1, 5, 6, 2), "empty sample")
    check(
        (contact((2, 3, 4), 1, 5, 6, 0), contact((2, 3, 4), 5, 1, 6, 0))
        == (False, True),
        "order",
    )
    for k, N, expected in [
        (5, 18, (712, 21763, 485, 30, 3)),
        (6, 14, (965, 17043, 584, 39, 1)),
        (7, 13, (1281, 18008, 1639, 47, 0)),
        (8, 13, (1715, 19260, 2041, 47, 0)),
    ]:
        stats = Counter()
        for A in combinations(range(1, N + 1), k - 2):
            if gcd(*A) == 1:
                screen(A, stats)
        check(
            tuple(stats[x] for x in ("A", "pairs", "outside", "maxv", "contact"))
            == expected
            and not stats["lift"],
            stats,
        )
        print("cores", k, N, stats, flush=True)


def phase_mask(D, v, x, width, bound):
    """Bit i certifies [iv+x,iv+x+width] modulo D inside [bound,D-bound]."""
    return sum(
        1 << i for i in range(D) if bound <= (i * v + x) % D <= D - bound - width
    )


def binary_tails(q, D, C, h, cells, half=False):
    """Off-direction lift modulo 4H. H >= h. The anchor has no new digits."""
    anchor = next(i for i, v in enumerate(C) if gcd(v, h) == 1)
    M = 4 * D

    @lru_cache(None)
    def good(v, x, width):
        # ceil(M/q + M*abs(v)/(2h))
        den = 2 * h * q
        bound = (M * (2 * h + q * abs(v)) + den - 1) // den
        return phase_mask(M, v, 4 * x, 4 * width, bound)

    def missed(digits, mult, boxes):
        offsets = [b * mult * D // 4 for b in digits]
        mask = (1 << M) - 1
        for v, x in zip(C[:-2], offsets):
            mask &= good(v, x, 0)
        w = int(not half)
        return [
            (x, y)
            for x, y in boxes
            if not (
                mask & good(C[-2], x + offsets[-2], w) & good(C[-1], y + offsets[-1], w)
            )
        ]

    vectors = list(product(*[(0,) if i == anchor else (0, 1) for i in range(len(C))]))
    count = 0
    for bits in vectors:
        if not any(bits):
            continue
        left = missed(bits, 2, cells)
        if not left:
            continue
        count += 1
        for high in vectors:
            digits = [a + 2 * b for a, b in zip(bits, high)]
            rest = missed(digits, 3, missed(digits, 1, left))
            check(not rest, (C, h, digits, rest[:1]))
    return count


def direction(V, D, q, cap, divisors):
    # Retain mover signs, since their phase cells have not been reflected.
    for z in divisors:
        h = D // z
        for r in range(1, cap + 1):
            if gcd(r, h) != 1:
                continue
            C = tuple((r * v + h // 2) % h - h // 2 for v in V)
            if max(map(abs, C)) <= cap:
                return C, h
    raise ValueError(("no template", V, D, q))


def exceptional(q, u, w, a, b, expected):
    start = tuple(v for v in range(1, q) if v not in (u, w)) + (u, w)
    anchor = start.index(1)
    cases = [(start, a + i, b + j) for i, j in product((-1, 0), repeat=2)]
    D = q
    counts = []
    for p in [2, 3, 2, 2, 2] if q == 6 else [2] * 6:
        E = D * p

        @lru_cache(None)
        def fixed(v):
            return phase_mask(E, v, 0, 0, E // q)

        @lru_cache(None)
        def moving(v, x):
            return phase_mask(E, v, x, 1, E // q)

        lifts = list(
            product(*[(0,) if i == anchor else range(p) for i in range(q - 1)])
        )
        fresh = []

        @lru_cache(None)
        def children(V):
            data = []
            for lift in lifts:
                U = tuple(v + D * i for i, v in zip(lift, V))
                r = (1 << E) - 1
                for v in U[:-2]:
                    r &= fixed(v)
                data.append((U, r))
            return data

        for V, x, y in cases:
            for U, r in children(V):
                for i in range(x * p, x * p + p):
                    z = r & moving(U[-2], i)
                    for j in range(y * p, y * p + p):
                        if not z & moving(U[-1], j):
                            fresh.append((U, i, j))
        cases = fresh
        D = E
        counts.append(len(cases))
    check(counts == expected, (u, w, counts))
    groups = defaultdict(set)
    for V, x, y in cases:
        C, h = direction(V, D, q, 10 if q == 6 else 21, (1, 2))
        C = tuple(sorted(map(abs, C[:-2]))) + C[-2:]
        groups[C, h].add((x, y))
    extras = 0
    exact = set()
    for (C, h), cells in groups.items():
        extras += binary_tails(q, D, C, h, cells)
        B = tuple(map(abs, C))
        if len(set(B)) == len(C):
            A = B[:-2]
            i, j = B[-2:]
            exact.add(tuple(sorted(B)))
            check((contact(A, i, j, q), contact(A, j, i, q)) == (False, False), B)
    print(
        "exceptional",
        q,
        u,
        w,
        counts,
        "groups",
        len(groups),
        "quarter tests",
        extras,
        "distinct",
        sorted(exact),
        flush=True,
    )


def half_grid(m, k, expected):
    q = k + 1
    cases = {
        (1, *A, m // 2, m // 2)
        for A in combinations_with_replacement(range(1, m // 2 + 1), k - 3)
    }
    D = m
    counts = []
    for p in [2, 3, 2, 2, 2, 2] if m == 6 else [2] * 6:
        E = D * p

        @lru_cache(None)
        def good(v, x):
            return phase_mask(E, v, x, 0, (E + q - 1) // q)

        new = set()
        options = list(product(range(p), repeat=k - 1))
        for V in cases:
            for lift in options:
                W = [min(v + D * i, E - v - D * i) for v, i in zip(V[1:], lift)]
                r = good(1, 0) & good(W[-1], E // 2)
                for v in W[:-1]:
                    r &= good(v, 0)
                if not r:
                    new.add((1, *sorted(W[:-1]), W[-1]))
        cases = new
        D = E
        counts.append(len(cases))
    check(counts == expected, (m, k, counts))
    templates = set()
    for V in cases:
        C, h = direction(V, D, q, 13, (2,))
        C = tuple(sorted(map(abs, C[:-1]))) + (abs(C[-1]),)
        check(len(set(C)) < k, C)
        templates.add(C)
    for C in templates:
        binary_tails(q, D, C, D // 2, [(0, D // 2)], half=True)
    print("single half", m, k, counts, sorted(templates), flush=True)


def finite_grids():
    exceptional(6, 5, 1, 1, 1, [6, 100, 64, 96, 192])
    exceptional(6, 2, 1, 2, -1, [36, 224, 376, 868, 3028])
    exceptional(8, 4, 6, 4, 4, [256, 12800, 16896, 2048, 6144, 12544])
    exceptional(8, 2, 6, 2, 2, [320, 4416, 9728, 8576, 512, 640])
    half_grid(6, 5, [1, 3, 10, 0, 0, 0])
    half_grid(6, 6, [5, 136, 553, 17, 8, 8])
    half_grid(8, 7, [7, 36, 36, 8, 0, 0])
    half_grid(8, 8, [28, 450, 4657, 1798, 122, 16])


def slow_windows():
    # Check the cap table against the full phase rectangles at the boundary moduli.
    for q in range(6, 73, 2):
        for kind, n in [(1, 4), (2, 4), (3, 6), (4, 6)]:
            if q % n:
                continue
            for eta, g, rho in product((-1, 1), repeat=3):
                if kind == 1:
                    centers = [q // 2, q // 2]
                elif kind == 2:
                    centers = [q // 4, q // 4]
                elif kind == 3:
                    centers = [q // 6, q // 6]
                else:
                    tau = -rho * g
                    centers = [
                        tau * rho * eta * q // 3 % q,
                        -tau * rho * g * q // 6 % q,
                    ]
                    check(
                        centers == [q // 3 if eta != g else 2 * q // 3, q // 6], centers
                    )
                for c in centers:
                    for j in range(1, 25):
                        ratio = Fraction(j, 12)
                        lower = c - 1 + ratio
                        upper = c + 1 + Fraction(3, 2) * ratio
                        safe = 1 <= lower and upper <= q - 1
                        limit = 2
                        if (kind, q) == (1, 8) or (kind, q, c) in [
                            (4, 6, 2),
                            (4, 12, 8),
                        ]:
                            limit = Fraction(4, 3)
                        if (q, c) == (6, 4):
                            limit = 0
                        check(
                            safe
                            == (ratio <= limit and ((q, c) != (6, 1) or ratio >= 1)),
                            (q, c, ratio),
                        )
    # E3 with both movers fast, E4 with the third fast, E2 with a stationary outlier.
    for q, z, F in [(6, 2, (61, 65)), (12, 6, (100,)), (8, 4, (37,))]:
        coarse = Fraction(2 * len(F), q) + sum(Fraction(4 * z, v) for v in F)
        exact = 0
        for v in F:
            x = Fraction(v, 2 * q * z)
            p = Fraction(2, q)
            exact += Fraction((x // 1) * p + min(p, x % 1), x)
        check(exact <= coarse < 1, (q, exact, coarse))
    V = (1, 2, 3, 4, 13, 6, 7)
    for sign in (-1, 1):
        for x in [1, Fraction(3, 2)]:
            t = Fraction(1, 2) + sign * Fraction(x, 32)
            check(abs(13 * t - (6 if sign < 0 else 7)) < Fraction(1, 8), t)
    check(
        min(
            oracle.dist_to_int(Fraction(v, 5) + (Fraction(1, 4) if v in (2, 6) else 0))
            for v in V
        )
        >= Fraction(1, 8),
        V,
    )
    print("slow windows and two-sign obstruction OK", flush=True)


if __name__ == "__main__":
    slow_windows()
    finite_grids()
    cores()
    print("WAVE 52A OK")
