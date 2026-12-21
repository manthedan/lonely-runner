"""Exact checks for index colors and sparse hits. No asymptotic claims."""

from collections import Counter
from fractions import Fraction as Fr
from itertools import product
from math import gcd, lcm, prod
from random import Random


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def projections():
    """Lift counting, gcd dependence and projected ownership in period §1."""
    count = 0
    for g in range(1, 25):
        labels = [v for v in range(1, 32) if (v * v + 3 * g * v) % 7 not in (0, 4)]
        used = set()
        for v in labels:
            a, b = v // gcd(g, v), g // gcd(g, v)
            retained = {
                n for n in range(v) if all((w * n) % v for w in labels if w < v)
            }
            by_gcd = {}
            for j in range(a):
                lifts = [
                    (u, (j + a * u) // b) for u in range(g) if (j + a * u) % b == 0
                ]
                assert len(lifts) == g // b
                assert {n % v for _, n in lifts} == {
                    n for n in range(v) if (b * n - j) % a == 0
                }
                kept = [(u, n) for u, n in lifts if n % v in retained]
                assert by_gcd.setdefault(gcd(j, a), len(kept)) == len(kept)
                c, q = Fr(j, a).as_integer_ratio()
                for u, n in kept:
                    assert gcd(n, a) == a // q
                    assert (c + q * u) % b == 0
                    assert (c, q, u) not in used
                    used.add((c, q, u))
                count += 1
            # Test the periodization also at windows wrapping several turns.
            for y in (Fr(0), Fr(1, 11), Fr(8, 11), Fr(1, 2)):
                actual = sum(
                    n % v in retained and abs(v * (y + u) / g - n) <= Fr(2, 5)
                    for u in range(g)
                    for n in range(-1, v + 2)
                )
                projected = sum(
                    by_gcd[gcd(j, a)]
                    for j in range(-b, a + b + 1)
                    if abs(a * y - j) <= b * Fr(2, 5)
                )
                assert actual == projected
    return count


def local_covariance():
    """Check the binary-correlation reduction for p not dividing D."""
    count = 0
    for p, exp in product((2, 3, 5, 7), range(1, 4)):
        q = p**exp
        for a, b, det in product(range(1, 6), range(1, 6), range(-6, 7)):
            if not (a * b * det) % p:
                continue
            pairs = [
                (gcd(m, q), gcd((det + b * m) * pow(a, -1, q), q)) for m in range(q)
            ]
            assert all(i == 1 or j == 1 for i, j in pairs)
            marg = Counter(gcd(m, q) for m in range(q))
            assert Counter(i for i, _ in pairs) == marg
            assert Counter(j for _, j in pairs) == marg
            # The two binary indicators have p-divisibility probability 1/p.
            cov = Fr(sum(i > 1 and j > 1 for i, j in pairs), q) - Fr(1, p**2)
            assert cov / (Fr(1, p) * (1 - Fr(1, p))) == -Fr(1, p - 1)
            count += 1
    return count


def alignment():
    """Check exact equality after a strong resonance, and denominator lift."""
    count = 0
    n, t, g = 7200, 5, 60
    labels = sorted({g * a // b for a in range(1, 13) for b in divisors(g)})
    for v, w in product(labels, repeat=2):
        ell = lcm(v, w)
        h = max(v, w) // gcd(v, w)
        p, b = Fr(ell, g).as_integer_ratio()
        hits = min(n // (h * b), n * t // p)
        if hits <= 10:
            continue
        assert b * h * 10 < n and 10 * p < n * t
        for k in range(0, g, 7):
            for e in (-1, 0, 1):
                r = Fr(k, g) + Fr(e, g * n * t)
                d = round(ell * r)
                if abs(ell * r - d) > Fr(2 * h, n):
                    continue
                assert d * g == k * ell
                a0 = v // gcd(v, w)
                b0 = w // gcd(v, w)
                m = (-d * pow(b0, -1, a0)) % a0 if a0 > 1 else 0
                m2 = (d + b0 * m) // a0
                assert Fr(m2, w) == Fr(m, v) + Fr(k, g)
                c, q = Fr(g * m, v).as_integer_ratio()
                aw, bw = Fr(w, g).as_integer_ratio()
                assert q == aw // gcd(m2, aw)
                assert (c + q * k) % bw == 0
                count += 1
    return count


def blocker_influence():
    """Exact primewise check of the conditional-variance inequality in blockers."""
    count = 0
    rng = Random(241217)
    divs = {n: divisors(n) for n in range(1, 111)}
    mobius = {1: 1}
    for d in range(2, 111):
        mobius[d] = -sum(mobius[e] for e in divs[d] if e < d)

    def ramanujan(q, j):
        return sum(e * mobius[q // e] for e in divs[gcd(q, j)])

    for v in range(2, 111):
        ds = divisors(v)
        for trial in range(8):
            rng.shuffle(ds)
            moduli = [d for d in ds if d > 1 and rng.randrange(3) == 0]
            chosen = [next((d for d in moduli if n % d == 0), 0) for n in range(v)]
            # Independently sum by exact character order using the
            # unnormalized Fourier coefficient on each gcd class.
            energy = {}
            for order in ds:
                coeff = sum(
                    ramanujan(v // t, v // order) for t in ds if not chosen[t % v]
                )
                energy[order] = ramanujan(order, 0) * coeff**2
            assert sum(energy.values()) == v * chosen.count(0)
            for p in (d for d in ds if len(divs[d]) == 2):
                e = 0
                while v % (p ** (e + 1)) == 0:
                    e += 1
                for k in range(1, e + 1):
                    cell_mod = v // (p ** (e - k + 1))
                    size = v // cell_mod
                    accepted = Counter(
                        n % cell_mod for n, d in enumerate(chosen) if not d
                    )
                    numerator = sum(h * (size - h) for h in accepted.values())
                    paying = sum(bool(d and d % (p**k) == 0) for d in chosen)
                    assert numerator <= size * paying
                    # Fourier mass of orders divisible by p**k from character orthogonality.
                    good = [n for n, d in enumerate(chosen) if not d]
                    spectral_num = sum(
                        v * (x == y) - cell_mod * ((x - y) % cell_mod == 0)
                        for x in good
                        for y in good
                    )
                    assert spectral_num * size == numerator * v
                    assert spectral_num == sum(energy[d] for d in ds if d % (p**k) == 0)
                    count += 1
    return count


def poisson_support():
    """Check harmonic exclusion for two-dimensional separated boxes in quadratic §4."""
    count = 0
    for n in range(3, 9):
        scale = (n, 1)
        c = (60, 60 * (n**8 + 1))
        box = list(product(*(range(-n * length, n * length + 1) for length in scale)))
        freq = {c[0] * z[0] + c[1] * z[1]: z for z in box}
        assert len(freq) == len(box)
        for u in ((1, 1), (-1, 2), (2, 1), (1, 0)):
            g = c[0] * u[0] + c[1] * u[1]
            t = min(Fr(s, abs(i)) for i, s in zip(u, scale) if i)
            for d in range(1, n * n + 1):
                if g % d:
                    continue
                for j in range(1, int(d * n * t) + 1):
                    if (z := freq.get(j * g // d)) is None:
                        continue
                    assert j % d == 0
                    assert z == tuple(j * a // d for a in u)
                    count += 1
    return count


def projected_overlaps():
    """Compare a branch sweep on [0,1) with the full signed determinant sum."""
    rng = Random(121726)
    wrapped = far = 0
    trials = 1000
    for _ in range(trials):
        g, size = rng.randint(1, 41), rng.randint(3, 9)
        speeds = [rng.randint(1, 18) for _ in range(2)]
        a, c = (v // gcd(v, g) for v in speeds)
        # One turn in the phase variable has this many ticks. Each determinant
        # step is exactly size ticks. We omit the same normalization on both sides.
        turn = size * lcm(a, c)
        changes = [Counter(), Counter()]
        weights, offsets = [], []
        for i, v in enumerate(speeds):
            left, right = sorted(rng.sample(range(-size, size + 1), 2))
            accepted = {d for d in divisors(v) if rng.randrange(4)}
            scale, rem = divmod(g * turn, size * v)
            assert rem == 0
            offsets.append((scale * left, scale * right))
            # Direct sweep. For y in [0,1) and t=(y+u)/g only 0 <= n <= v
            # can give a positive-length interval for these windows.
            for u in range(g):
                for n in range(v + 1):
                    if gcd(n, v) not in accepted:
                        continue
                    center = n * size * scale - u * turn
                    lo, hi = (
                        max(0, center + scale * left),
                        min(turn, center + scale * right),
                    )
                    if lo < hi:
                        changes[i][lo] += 1
                        changes[i][hi] -= 1
            # Projected weights multiplied by g.
            num, den = Fr(v, g).as_integer_ratio()
            weights.append(
                Counter((den * n) % num for n in range(v) if gcd(n, v) in accepted)
            )
        active = [0, 0]
        sweep = last = 0
        for tick in sorted(set(changes[0]) | set(changes[1])):
            sweep += (tick - last) * active[0] * active[1]
            for i in (0, 1):
                active[i] += changes[i][tick]
            last = tick
        assert active == [0, 0]

        (lo, hi), (lo2, hi2) = offsets
        h = gcd(a, c)
        aa, cc = a // h, c // h
        total = 0
        distant = False
        for det in range((lo - hi2) // size, (hi - lo2) // size + 1):
            gap = det * size
            overlap = max(0, min(hi, hi2 + gap) - max(lo, lo2 + gap))
            j0 = (-det * pow(cc, -1, aa)) % aa
            for j in range(j0, a, aa):
                k, rem = divmod(det + cc * j, aa)
                assert rem == 0
                mass = weights[0][j] * weights[1][k % c] * overlap
                total += mass
                distant |= mass > 0 and abs(gap) >= turn
        assert sweep == total
        wrapped += max(hi - lo, hi2 - lo2) > turn
        far += distant
    assert wrapped and far
    return trials, wrapped, far


def translated_cells():
    """Check the summed common-prime bound on fixed small-prime cells."""
    rng = Random(51217)
    q = 5**2 * 7**2
    ds = divisors(q)
    inv = pow(2, -1, q)
    count = 0
    for start in (-(10**80), -24, 10**90 + 5):
        cells = {}
        for det in range(start, start + 65):
            if det == 0:
                continue
            rest = abs(det)
            for p in (2, 3):
                while rest % p == 0:
                    rest //= p
            cells.setdefault(abs(det) // rest, []).append(det)
        for cell in cells.values():
            # Use two fixed valuation functions in this cell. The determinant
            # relation is 2n=3m+D, with both marginals uniform modulo q.
            left, right = [{d for d in ds if rng.randrange(2)} for _ in range(2)]
            f = [gcd(m, q) in left for m in range(q)]
            g = [gcd(n, q) in right for n in range(q)]
            observed = sum(
                g[((3 * m + det) * inv) % q] for det in cell for m in range(q) if f[m]
            )
            centered = Fr(observed, q) - Fr(len(cell) * sum(f) * sum(g), q * q)
            bound = max(
                sum(1 if d % p == 0 else Fr(1, p - 1) for d in cell) for p in (5, 7)
            )
            # Cauchy–Schwarz with the actual centered mask norms.
            vf, vg = (Fr(sum(mask) * (q - sum(mask)), q * q) for mask in (f, g))
            assert centered**2 <= bound**2 * vf * vg
            count += 1
    return count


def divisor_conditioning():
    """Check conditional Bonferroni bounds with a nonuniform residue law."""
    small = (2, 3, 5)
    primes = (*small, 7, 11)
    modulus, size = prod(primes), 160
    # Uniform for every divisor through size**(3/2), but not modulo the lcm.
    weights = [
        1 + prod((k % p == 0) - (k % p == 1) for p in primes) for k in range(modulus)
    ]
    assert weights[0] == 2 and sum(weights) == modulus
    assert modulus**2 > size**3
    for d in divisors(modulus):
        if d * d <= size**3:
            assert all(sum(weights[i::d]) == modulus // d for i in range(d))
    count = different = 0
    for r, c, q in product(divisors(77), range(5), (1, 13)):
        # Any two small-prime tests are independent given r | c + qk.
        assert (r * max(small) ** 2) ** 2 <= size**3
        profile = Counter()
        for k, weight in enumerate(weights):
            y = c + q * k
            if y % r == 0:
                profile[frozenset(p for p in small if y % p == 0)] += weight
        assert sum(profile.values()) == modulus // r
        for d in divisors(prod(small)):
            a = frozenset(p for p in small if d % p == 0)
            if len(a) > 2:
                continue
            prob = Fr(sum(n for t, n in profile.items() if a <= t), modulus // r)
            assert prob == Fr(1, d)
            observed = Fr(profile[a], modulus // r)
            independent = Fr(1, d) * prod(1 - Fr(1, p) for p in small if p not in a)
            error = abs(observed - independent)
            bound = 2 * sum(Fr(1, b) for b in (6, 10, 15) if b % d == 0)
            assert error <= bound
            different += error > 0
            count += 1
    assert different
    return count, different


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    for check in (
        projections,
        projected_overlaps,
        local_covariance,
        translated_cells,
        alignment,
        blocker_influence,
        poisson_support,
        divisor_conditioning,
    ):
        print(check.__name__, check())
