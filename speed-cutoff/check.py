"""Exact arithmetic checks for the subexponential speed bound."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, pairwise, product
from math import gcd, prod
from random import Random

F = Fraction

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")


def distance_num(a, q):
    a %= q
    return min(a, q - a)


def check_block(rng, p, n, e, b):
    # Work with an exact rational x = u/q. Use q coprime to p and much larger
    # than n to allow actual near-hits as well as distinct distances.
    q = rng.randrange(7 * n, 20 * n)
    while q % p == 0:
        q += 1
    u = rng.randrange(1, q)
    while gcd(u, q) > 1:
        u = rng.randrange(1, q)
    speeds = []
    labels = {}
    for _ in range(100):
        v = rng.randrange(1, q) * p ** rng.randrange(e)
        if v in speeds:
            continue
        trial = {p**j * v: distance_num(p**j * v * u, q) for j in range(b + 1)}
        if any(d * n <= q for d in trial.values()):
            continue
        if any(
            w != w1 and abs(d - d1) * n <= q
            for w, d in trial.items()
            for w1, d1 in (labels | trial).items()
        ):
            continue
        labels.update(trial)
        speeds.append(v)
        if len(speeds) == 10:
            break

    totals = {}
    seen = set()
    shell_mass = {}
    near = 0
    active = 0
    for r in range(1, e + 1):
        pr = p**r
        units = [j for j in range(pr) if j % p]
        for v in speeds:
            h = pr // gcd(v, pr)
            bad = sum(
                distance_num(v * (u * pr + j * q), q * pr) * n <= q * pr for j in units
            )
            if h == 1:
                assert bad == 0
                continue
            prob = Fraction(bad, len(units))
            assert prob <= Fraction(2, n) + Fraction(4, h)
            if h > p**b or 3 * h >= n:
                continue
            near += 1
            assert (h, h * v) not in seen
            seen.add((h, h * v))
            assert prob <= Fraction(2, h)
            if bad:
                active += 1
                assert labels[h * v] * n <= h * q
                totals[h] = totals.get(h, 0) + 1
                shell_mass[h] = shell_mass.get(h, Fraction()) + prob
    assert all(totals[h] <= h for h in totals)
    assert all(m <= 2 for m in shell_mass.values())
    assert sum(shell_mass.values()) <= 2 * b
    return near, active


def check_piecewise_bound():
    successes = 0
    for n in range(3, 10):
        for speeds in combinations(range(1, 12), n - 1):
            # All possible maxima lie on one
            # of these grids. Compute exact arc measure separately by merging.
            grids = {2 * a for a in speeds} | {
                a + b for a, b in combinations(speeds, 2)
            }
            best = max(
                Fraction(min(distance_num(v * i, d) for v in speeds), d)
                for d in grids
                for i in range(d)
            )
            if best <= Fraction(1, n):
                continue
            r = max(speeds)
            assert best - Fraction(1, n) >= Fraction(1, 2 * n * r)
            arcs = sorted(
                (
                    max(Fraction(), Fraction(j * n - 1, v * n)),
                    min(Fraction(1), Fraction(j * n + 1, v * n)),
                )
                for v in speeds
                for j in range(v + 1)
            )
            covered = Fraction()
            end = Fraction()
            for left, right in arcs:
                covered += max(Fraction(), right - max(left, end))
                end = max(end, right)
            assert 1 - covered >= Fraction(1, n * r * r)
            successes += 1
    return successes


def grid_tests(rng):
    """Check the subgroup order with some first digits frozen."""
    cases = repeated = 0
    for _ in range(200):
        primes = rng.sample([2, 3, 5, 7], 3)
        powers = [p ** rng.randint(1, 3 if p <= 3 else 2) for p in primes]
        q = prod(powers)
        a = rng.randrange(1, 2 * q)
        b = q // gcd(q, a)
        for state in product((0, 1, 2), repeat=3):
            # 0 = entirely fixed, 1 = fixed first digit, 2 = no fixed digit
            step = prod([mod, p, 1][st] for p, mod, st in zip(primes, powers, state))
            d = 1
            for p, mod, st in zip(primes, powers, state):
                if st:
                    d *= gcd(mod, b if st == 2 or b % p else b // p)
            j = rng.randrange(step)
            cnt = Counter((a * k) % q for k in range(j, q, step))
            assert len(cnt) == d and len(set(cnt.values())) == 1
            assert all((k - a * j) * d % q == 0 for k in cnt)
            n = rng.randrange(5, 50)
            x0, x1 = rng.randrange(-70, 70), 71
            hits = sum(
                c
                for k, c in cnt.items()
                if n * min((k * x1 + a * x0) % (q * x1), (-k * x1 - a * x0) % (q * x1))
                <= q * x1
            )
            assert F(hits, q // step) <= F(2, n) + F(1, d)
            repeated += int(q // step > d > 1)
            cases += 1
    assert repeated > 100
    return cases, repeated


def conditional_avoidance(rng):
    """Exact enumeration of conditional probabilities on restricted products."""
    checks = extra = increasing = 0
    primes = (5, 7, 11, 13, 17)
    edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]
    z = F(1, 6)
    for _ in range(25):
        domains = [rng.sample(range(p), rng.randrange(p - 2, p + 1)) for p in primes]
        # One forbidden pair per edge (a single CRT class), first digits restricted.
        bad = {
            (u, v): (rng.choice(domains[u]), rng.choice(domains[v])) for u, v in edges
        }
        assert all(
            1 <= z * (1 - z) ** 2 * len(domains[u]) * len(domains[v]) for u, v in edges
        )
        more = (rng.choice(domains[0]), rng.choice(domains[2]))
        dist = Counter()
        for digits in product(*domains):
            mask = sum(
                1 << i
                for i, (u, v) in enumerate(edges)
                if (digits[u], digits[v]) == bad[u, v]
            )
            dist[mask, (digits[0], digits[2]) == more] += 1
        mass = []
        for avoid in range(1 << len(edges)):
            mass.append(sum(cnt for (mask, _), cnt in dist.items() if not mask & avoid))
            assert mass[-1] > 0
        for avoid in range(len(mass)):
            for i in range(len(edges)):
                if avoid & (1 << i):
                    continue
                rate = 1 - F(mass[avoid | (1 << i)], mass[avoid])
                assert rate <= z
                increasing += rate > 1 - F(mass[1 << i], mass[0])
                checks += 1
        nz = sum(1 for edge in edges if set(edge) & {0, 2})
        after = F(dist[0, True], mass[-1])
        assert after <= F(1, len(domains[0]) * len(domains[2])) / (1 - z) ** nz
        extra += 1
    assert increasing > 0
    return checks, extra, increasing


def gap(t):
    return abs(t - round(t))


def charges(t):
    """Integral from 0 to t of the unit-period arc indicator, radius stored in r."""
    a = t.numerator // t.denominator
    s = t - a
    return 2 * r * a + min(s, r) + max(s - 1 + r, 0)


def interval_tests(rng):
    global r
    inside = boundary = count = 0
    for _ in range(16000):
        n = rng.randrange(4, 100)
        k = rng.randrange(1, n)
        r = F(1, n) + F(int(k <= n - 2), 2 * n * n) + F(n - 1 - k, 4 * n**3)
        x = F(rng.randrange(-500, 501), 256)
        w = F(rng.randint(1, 1800), rng.randint(1, 100))
        h = F(rng.randint(1, 64), 2 ** rng.randint(1, 16))
        width = w * h / n
        actual = (charges(x + width) - charges(x - width)) / (2 * width)
        assert 0 <= actual <= 1
        assert actual <= 2 * r + min(1, n * r / (w * h))
        if gap(x) * n > n * r + w * h:
            assert actual == 0
            boundary += 1
        inside += 0 < actual < 1
        count += 1
    assert inside > 500
    return count, inside, boundary


def digit_tests(rng):
    """Construct witnesses on which all pairs of distinct labels separate."""
    trials = active = tight = collisions = 0
    for p in (3, 5, 7, 11, 17, 31):
        for _ in range(360):
            n = rng.randint(5 * p, 30 * p)
            k = rng.randrange(1, n)
            # r=r_k with n standing for N.
            mul = 4 * n * n + int(k <= n - 2) * 2 * n + n - 1 - k
            den = 4 * n**3
            q = 2 * den
            while q % p == 0:
                q += 1
            # The phase is a/q. Include deliberately close numerators.
            labels = {}
            group = []
            for _ in range(6 * p):
                digit = rng.choice((-1, 1)) * rng.randint(1, 2 * p)
                shift = rng.randrange(p)
                a = shift * q + digit * mul
                if a <= 0 or a % p == 0:
                    continue
                if a in group:
                    continue
                extra = {w: distance_num(w, q) for w in (a, 2 * a)}
                merged = labels | extra
                vals = sorted(merged.values())
                if vals[0] * den <= q * mul or any(
                    (y - x) * den <= q * mul for x, y in pairwise(vals)
                ):
                    continue
                labels = merged
                group.append(a)
            reps = {}
            for a in group:
                hits = [
                    j
                    for j in range(p)
                    if distance_num(a * (1 + q * j), p * q) * den <= mul * p * q
                ]
                assert len(hits) <= 1
                if hits:
                    active += 1
                    collisions += int(hits[0] in reps)
                    reps[hits[0]] = a
                    tight += int(distance_num(a, q) * den == mul * p * q)
            low = {
                a for a in reps.values() if 2 * distance_num(a, q) * den <= p * mul * q
            }
            assert not {2 * a for a in low}.intersection(reps.values())
            assert len(reps) + len(low) <= p
            assert 4 * len(reps) <= 3 * p + 2 and 5 * (p - len(reps)) >= p
            trials += 1
    assert active > trials and tight and collisions
    return trials, active, tight, collisions


def main():
    rng = Random(20261217)
    near = active = 0
    for p, e in [(2, 6), (3, 4), (5, 3), (7, 2), (11, 2)]:
        for _ in range(200):
            n = rng.randrange(100, 500)
            b = rng.randrange(1, min(e, 3) + 1)
            h, k = check_block(rng, p, n, e, b)
            near += h
            active += k
    assert active > 50
    print("Unit-shift speed / level pairs and active pairs", near, active)
    print("Lists with strict success", check_piecewise_bound())
    print("First digits, hits, boundary hits, collisions", digit_tests(rng))
    print("Conditional CRT grids and repeated phases", grid_tests(rng))
    print("Conditionings, extra events, increased rates", conditional_avoidance(rng))
    print("Translations, partial overlaps, disjoint interiors", interval_tests(rng))
    print("All six speed and measure checks passed.")


if __name__ == "__main__":
    main()
