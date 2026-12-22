"""Wave 56C. Exact ordinates on the half circle, squared cyclic gaps on the torus."""

from fractions import Fraction
from itertools import combinations
from math import gcd, lcm
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
import oracle

OLD = Fraction(6409391227, 19884636200)
V51 = (1, 6, 7, 10, 11, 13, 16, 17, 19, 23, 27, 29)
TARGET = Fraction(1071, 4000)


def check(ok, message):
    if not ok:
        raise ValueError(message)


def grid(moduli):
    d = lcm(2, *moduli)
    return d, sorted({j for m in moduli | {2} for j in range(0, d // 2 + 1, d // m)})


def ordinary(vs):
    mods = {2 * v for v in vs}
    for a, b in combinations(sorted(vs), 2):
        mods.update((b - a, b + a))
    d, points = grid(mods)
    total = last = height = 0
    for t in points:
        y = d
        for v in vs:
            r = v * t % d
            if r > d - r:
                r = d - r
            if r < y:
                y = r
                if not r:
                    break
        total += (t - last) * (height + y)
        last, height = t, y
    return Fraction(len(vs) * total, d * d)


def rank_two(us):
    k = len(us)
    d, points = grid({abs(a - b) for a, b in combinations(us, 2)})
    total = 0
    for l, r in zip(points, points[1:]):
        order = sorted(us, key=lambda u: (l + r) * u % (2 * d))
        # Lift each directed gap from its midpoint, retaining the value d at a wrap.
        for a, b in zip(order, order[1:] + order[:1]):
            h = (b - a) * (l + r) // (2 * d)
            x, y = (b - a) * l - h * d, (b - a) * r - h * d
            total += (r - l) * (x * x + x * y + y * y)
    return Fraction(k * total, 6 * d**3)


def ap(k):
    return Fraction(k, 12) * sum(
        Fraction(2 * q + 2 * r - k, q * q * r * r)
        for q in range(1, k)
        for r in range(k - q, k)
        if gcd(q, r) == 1
    )


def gap_bound(k):
    return Fraction(1, 4) + Fraction(k * k, 48 * (k - 1) ** 2)


def deletion(h):
    d, points = grid(set(range(1, 2 * h + 1)))
    active = set(range(1, h + 1))
    losses = [0] * (h + 1)
    cells = [[] for _ in losses]

    def update(i):
        t = points[i]
        best, second, label = d, d, 0
        for v in active:
            r = v * t % d
            if r > d - r:
                r = d - r
            if r < best:
                second, best, label = best, r, v
            elif r < second:
                second = r
        weight = points[min(i + 1, len(points) - 1)] - points[max(i - 1, 0)]
        change = (second - best) * weight
        losses[label] += change
        cells[label].append((i, change))
        return best * weight

    num = sum(update(i) for i in range(len(points)))
    while len(active) >= 5:
        yield tuple(sorted(active)), Fraction(len(active) * num, d * d)
        drop = min(active, key=lambda v: (losses[v], v))
        num += losses[drop]
        active.remove(drop)
        # Removal may change second place at nodes won by another speed.
        for v in list(active) + [drop]:
            old, cells[v] = cells[v], []
            for i, change in old:
                t = points[i]
                x, y = v * t % d, drop * t % d
                if (
                    v == drop
                    or (min(y, d - y) - min(x, d - x))
                    * (points[min(i + 1, len(points) - 1)] - points[max(i - 1, 0)])
                    == change
                ):
                    losses[v] -= change
                    update(i)
                else:
                    cells[v].append((i, change))


def peak_cost(vs, h=Fraction(1, 2)):
    k = len(vs)
    out = Fraction(0)
    for u, v in combinations(vs, 2):
        z = Fraction(2 * k * gcd(u, v), u + v)
        out += Fraction((u + v) * gcd(u, v), k * u * v) * sum(
            max(0, h * h - (j * z - 1) ** 2) for j in range(1, (1 + h) // z + 1)
        )
    return out


def cone(c):
    n = c // 1
    x = c - n
    return Fraction(1, 12) - Fraction(
        x * (x - 1) * (2 * x - 1), 12 * c * (c + 1) * (2 * c + 1)
    )


def cones(qmax):
    return sum(Fraction(oracle.euler_phi(q), q * q) for q in range(1, qmax + 1))


def check_blocks():
    eff = [Fraction(0)]
    for n in range(1, 95):
        eff.append(eff[-1] + Fraction(oracle.euler_phi(n), n))
        check(eff[n] <= Fraction(2 * n, 3) + 1, "totient bound")
    for d in range(2, 62):
        k = d + 1
        for m in range(1, d // 2 + 1):
            n = d + m
            z = max(0, 1 - Fraction(2 * m + d, m * (n + 1)))
            check(
                Fraction(k, 4 * eff[n]) + Fraction(k * m, n * (2 * m + d)) * z * z
                > Fraction(1, 3),
                "near",
            )
    check(Fraction(3, 8) - Fraction(41, 16 * 62) > Fraction(1, 3), "analytic cutoff")
    check(Fraction(4, 25) * cones(11) > Fraction(1, 3), "large shift")
    count = 0
    for d in range(2, 22):
        k = d + 1
        m = d // 2 + 1
        check(ap(k) > Fraction(1, 3), "translation tail")
        while ap(k) - Fraction(k * d, 4 * (2 * m + d)) <= Fraction(1, 3):
            coeff = cone(Fraction(m, d))
            check(coeff >= Fraction(2, 25), "cone bound")
            if 2 * coeff * Fraction(k, d) * cones(d // 2) <= Fraction(1, 3):
                check(ordinary(range(m, m + k)) > Fraction(1, 3), "finite shift")
                count += 1
            m += 1
    return count


def envelope(vs):
    # Each row gives an affine piece a*t+b and its right endpoint p/q.
    if len(vs) == 1:
        v = vs[0]
        for i in range(1, v + 1):
            if i % 2:
                yield v, -(i // 2), i, 2 * v
            else:
                yield -v, i // 2, i, 2 * v
        return
    mid = len(vs) // 2
    a, b = envelope(vs[:mid]), envelope(vs[mid:])
    x, y = next(a), next(b)
    l, r = 0, 1
    prev = None
    while x and y:
        m, c, p, q = x
        n, e, u, v = y
        if p * v > u * q:
            p, q = u, v
        left, right = (m - n) * l + (c - e) * r, (m - n) * p + (c - e) * q
        first = (m, c) if left < 0 or (not left and right < 0) else (n, e)
        if prev and prev[:2] != first:
            yield prev
        if left * right < 0:
            yield first[0], first[1], abs(e - c), abs(m - n)
            first = (n, e) if left < 0 else (m, c)
        prev = first[0], first[1], p, q
        l, r = p, q
        if x[2] * q == x[3] * p:
            x = next(a, None)
        if y[2] * q == y[3] * p:
            y = next(b, None)
    yield prev


def large_mean(vs):
    sums = {}
    l, r = 0, 1
    for m, b, p, q in envelope(vs):
        sums[q] = sums.get(q, 0) + p * (m * p + 2 * b * q)
        sums[r] = sums.get(r, 0) - l * (m * l + 2 * b * r)
        l, r = p, q
    check(2 * l == r, "envelope endpoint")
    return len(vs) * sum(Fraction(value, q * q) for q, value in sums.items())


def sidon(p):
    return [1 + 2 * p * j + j * j % p for j in range(p)]


def sweep():
    primes = [i for i in range(2, 300) if oracle.euler_phi(i) == i - 1]
    dense = [i for i in range(1, 300) if gcd(i, 30) == 1]
    factors = [i for i in range(1, 1000) if 27720 % i == 0]
    greedy = {len(v): (v, m) for v, m in deletion(136)}
    best = {}
    for k in range(5, 61):
        p = next(i for i in primes if i >= k)
        vs, m = greedy[k]
        check(m == large_mean(vs), "greedy integration")
        cases = dict(
            greedy=vs,
            primes=primes[:k],
            dense=dense[:k],
            divisors=factors[:k],
            block=range(1, k + 1),
            translated=range(k + 1, 2 * k + 1),
            sidon=sidon(p)[:k],
        )
        for name, v in cases.items():
            check(len(v) == len(set(v)) == k, "size")
            if name == "sidon":
                check(
                    len({a + b for a in v for b in v if a <= b}) == k * (k + 1) // 2,
                    "Sidon",
                )
            value = m if name == "greedy" else large_mean(v)
            if name not in best or value < best[name][0]:
                best[name] = value, k
            if k in (5, 12, 16, 20, 24, 30, 40, 50, 60) and name != "sidon":
                check(
                    avoidance(v, Fraction(1, 2 * k)) == oracle.exact_p_N(v, 2 * k),
                    "family profile",
                )
        if k in (5, 12, 16, 20, 24, 30, 40, 50, 60):
            print("greedy", k, m)
    print("sweep minima", best)
    check(all(x >= OLD for x, k in best.values()), "new record")


def avoidance(vs, x):
    mass = Fraction(0)
    l = Fraction(0)
    for m, b, p, q in envelope(vs):
        r = Fraction(p, q)
        boundary = Fraction(x - b, m)
        if m > 0:
            mass += max(0, r - max(l, boundary))
        else:
            mass += max(0, min(r, boundary) - l)
        l = r
    return 2 * mass


def check_rank():
    check(rank_two((0, 1, 3, 4)) == Fraction(5, 12), "four offsets")
    best = {}
    for k in range(2, 14):
        values = [(rank_two((0,) + v), v) for v in combinations(range(1, 13), k - 1)]
        best[k] = min(values)
        check(best[k][0] >= gap_bound(k), "gap density")
        check(ap(k) == rank_two(range(k)), "Farey gaps")
    print("rank-two minima in [0,12], with 0 omitted from offsets", best)
    check(best[4][0] == Fraction(85, 216) and best[5][0] == Fraction(3467, 8640), "box")
    for k in range(3, 9):
        u = [2**i for i in range(k)]
        print("powers", k, rank_two(u))
        check(rank_two(u) >= gap_bound(k), "powers bound")
    for k in (5, 8, 12, 16, 20, 24, 30, 40, 50, 60):
        seed = k
        points = {0}
        while len(points) < k:
            seed = (1664525 * seed + 1013904223) % (2**32)
            points.add(seed % (4 * k))
        result = rank_two(sorted(points))
        check(result >= gap_bound(k), "random bound")
        print("pseudorandom", k, result, "AP", ap(k))
    for p in (5, 7, 11):
        v = sidon(p)
        check(rank_two(v) >= gap_bound(p), "Sidon bound")
        print("Sidon", p, rank_two(v))
    check(1 - 5 * Fraction(7, 33) < 0, "Gram obstruction")


def controls():
    check(ordinary(V51) == large_mean(V51) == OLD, "Wave 51")
    for vs, _ in list(oracle.CANONICAL_SETS.values()) + [([1, 3, 4, 7], 4), (V51, 12)]:
        k = len(vs)
        a = ordinary(vs)
        check(a == large_mean(vs), "independent envelopes")
        check(rank_two(vs) >= gap_bound(k), "canonical gaps")
        for s in (Fraction(1, 2), Fraction(1), Fraction(3, 2)):
            check(
                avoidance(vs, Fraction(s, 2 * k))
                == oracle.exact_p_N(vs, Fraction(2 * k, s)),
                "profile",
            )
        for h in (Fraction(1, 2), Fraction(1, 3)):
            check(4 * a >= 1 + h * h - peak_cost(vs, h), "peak charge")
    for v in V51:
        for w in range(1, 61):
            if w not in V51:
                candidate = (set(V51) - {v}) | {w}
                check(ordinary(candidate) >= OLD, "improving swap")
    h = Fraction(8, 17)
    integral = Fraction(4 * h**3, 3)
    bound = Fraction(
        1
        + h * h
        - Fraction(17, 16) * integral
        - Fraction(Fraction(3, 2) * h * h - integral, 72),
        4,
    )
    check(bound == Fraction(142087, 530604) > TARGET, "atlas bound")
    m = Fraction(8, 9)
    check(
        Fraction(1, 4 * m) - Fraction(1 - m, 12 * m * m) == Fraction(69, 256) > TARGET,
        "split",
    )
    for b in range(2, 33):
        for q in range(1, 33):
            residues = [min(j, b - j) for j in range(b) if gcd(j, gcd(b, q)) == 1]
            check(
                Fraction(sum(residues), len(residues) * b) >= Fraction(1, 16),
                "rational phase spread",
            )
    for k in range(2, 61):
        p = Fraction(1, k - 1)
        check(
            p * p + k * p * (1 - p) == 1 and p * p + p * (1 - p) == p, "pair marginals"
        )
        mean = Fraction(k, 2) * (
            p * p * Fraction(p, k + 1) + (1 - p * p) * Fraction(p, 2)
        )
        check(Fraction(1, 4) <= mean <= Fraction(k, 4 * (k - 1)), "abstract barrier")
        for a in range(1, k + 1):
            c = Fraction(a, k)
            check(
                cone(c)
                == sum((c - i) ** 2 for i in range(c // 1 + 1))
                * Fraction(1, 2 * c * (c + 1) * (2 * c + 1)),
                "cone integral",
            )
    check(
        Fraction(1, 4) + Fraction(16, 867) > TARGET and Fraction(13, 48) > TARGET,
        "thresholds",
    )
    for a, b in combinations(range(1, 21), 2):
        check(ordinary((a, b)) == Fraction(1, 3), "pair integral")


if __name__ == "__main__":
    controls()
    check_rank()
    check(check_blocks() == 588, "block audit")
    sweep()
    print("Wave 56C exact replay passed")
