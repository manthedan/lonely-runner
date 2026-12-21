"""Exact finite checks for common grids and interval product energy."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, isqrt, lcm, prod
from random import Random


def products(weights, t):
    r = Counter()
    for h, mass in weights.items():
        for a in range(1, t + 1):
            r[a * h] += mass
            r[-a * h] += mass
    return r


def margins():
    # Bound E_0 / theta using theta^2 <= 1/4, then b / theta^2,
    # c / theta^2 and R_0 theta. These inequalities cover all theta.
    for d in (1, 2):
        e = F(4 * (5 + 6 * d), 256) + F(14 + 17 * d, 1024)
        b = (1 + e / 2) / 4
        c = b + F(1, 512)
        rank = F(3, 2) + e / 2
        assert e <= F("0.3125") and b < F("0.29")
        assert c < F("0.292") and rank <= F("1.657")
        grid = F("0.3125") + F("1.657") * F("0.292")
        assert grid < F("0.8") and grid + F("0.292") / 2 < F("0.95")
        if d == 1:
            assert e < F("0.203") and c < F("0.278") and rank <= F("1.602")
            gap = F("0.203") + F("1.602") * F("0.278") + F(1, 1024)
            assert gap < F("0.651") < F(2, 3)
    for k in range(3, 1003):
        eta = F(1, 256 * (k - 1) ** 3)
        lam = (1 + eta / 4) / (k - 1)
        assert 1 - (k - 2) * lam >= eta / 4
        assert (k - 1) * (1 + lam) - eta / 2 == k - eta / 4
        if k >= 4:
            lam = (1 + eta) / (k - 1)
            assert (k - 2) * lam < 1 and lam < F(1, 2)
            assert lam**3 / 256 > eta
    print("Uniform margins for d = 1, 2 and relation exponents for k = 3 through 1002")


def convolution(a, b):
    out = Counter()
    for x, p in a.items():
        for y, q in b.items():
            out[x + y] += p * q
    return out


def squared(c):
    return sum(x * x for x in c.values())


def distribution(speeds, t):
    cuts = Counter()
    for v in speeds:
        for m in range(v + 1):
            l = max(F(0), F(t * m - 1, t * v))
            r = min(F(1), F(t * m + 1, t * v))
            cuts[l] += 1
            cuts[r] -= 1
    count = 0
    prev = F(0)
    lengths = Counter()
    for now, delta in sorted(cuts.items()):
        lengths[count] += now - prev
        count += delta
        prev = now
    assert count == 0 and prev == 1 and sum(lengths.values()) == 1
    mean = sum(f * prob for f, prob in lengths.items())
    assert mean == F(2 * len(speeds), t)
    return lengths


def product_tests(rng):
    counts = Counter()
    huge = 2**173 + 111
    for _ in range(140):
        n = rng.randint(3, 8)
        t = rng.randint(5, 16)
        j = t // 2
        base = rng.sample(range(1, 31), n)
        dist = distribution(base, t)
        for tag, values in [
            ("base", base),
            ("scaled", [huge * v for v in base]),
            ("mixed", [v * huge ** rng.randint(0, 3) for v in base]),
        ]:
            r = Counter(a * v for v in values for a in range(1, t + 1))
            assert sum(r.values()) == n * t
            second = squared(r)
            assert second == sum(
                t * gcd(v, w) // max(v, w) for v, w in product(values, repeat=2)
            )
            rr = convolution(r, r)
            energy = squared(rr)
            assert energy <= (n * t) ** 2 * second
            full = products(dict.fromkeys(values, 1), t)
            assert squared(full) == 2 * second
            signed = squared(convolution(full, full))
            assert energy <= signed <= (2 * n * t) ** 2 * squared(full)
            if tag == "base":
                assert dist[n] >= F(2, t * max(base))
                assert energy * (2 * t * max(base)) >= (t * n) ** 4
                counts["distributions"] += 1
            f = Counter()
            for v in values:
                for a in range(1, j):
                    f[a * v] += j - a
            for p, bound in ((2, second), (4, energy)):
                moment = squared(f if p == 2 else convolution(f, f))
                assert moment <= j**p * bound
                if tag != "mixed":
                    # |j D| >= (j/2)(4j X/pi^2 - n) on the positive part.
                    lower = sum(
                        max(F(0), F(j, 2) * (F(2 * j * x, 5) - n)) ** p * prob
                        for x, prob in dist.items()
                    )
                    assert lower <= moment
                    counts["moments"] += 1
            if tag == "base":
                original = energy, second
            elif tag == "scaled":
                assert original == (energy, second)
            counts["products"] += 1
    return dict(counts)


def d_r_c_tests(rng):
    counts = Counter()
    # Integer masses allow exact comparisons without rounding the threshold.
    for _ in range(150):
        a = {x: rng.randint(1, 6) for x in rng.sample(range(30), rng.randint(3, 14))}
        total = sum(a.values()) + rng.randrange(10)
        c = convolution(a, a)
        pop = {s for s, v in c.items() if 2 * v * total**2 >= squared(c)}
        rho = sum(c[s] for s in pop)
        assert rho > 0
        nbr = {x: {y for y in a if x + y in pop} for x in a}
        common = {
            (x, y): sum(a[z] for z in nbr[x] & nbr[y]) for x, y in product(a, repeat=2)
        }
        bad = {(x, y) for (x, y), m in common.items() if 128 * m * total**3 < rho**2}

        def score(U, a=a, bad=bad):
            left = sum(a[x] for x in U)
            bad_weight = sum(a[x] * a[y] for x, y in bad if x in U and y in U)
            return left * left - 64 * bad_weight

        U = max(nbr.values(), key=score)
        assert 2 * score(U) * total**2 >= rho**2
        left = sum(a[x] for x in U)
        Y = {x for x in U if 4 * sum(a[y] for y in U if (x, y) in bad) <= left}
        assert 2 * sum(a[x] for x in Y) >= left
        for x, y in product(Y, repeat=2):
            middle = sum(a[z] for z in U if (x, z) not in bad and (y, z) not in bad)
            assert 2 * middle >= left
            walks = sum(a[z] * common[x, z] * common[y, z] for z in U)
            assert walks * 2 * 128**2 * total**6 >= left * rho**4
            size = sum(len(nbr[x] & nbr[z]) * len(nbr[y] & nbr[z]) for z in U)
            assert walks**2 <= size * squared(a) ** 3
            counts["endpoint pairs"] += 1
        counts["instances"] += 1
    return dict(counts)


def grid_tests(rng):
    cases = Counter()
    for _ in range(200):
        points = {
            (rng.randrange(7), rng.randrange(7)) for _ in range(rng.randrange(4, 11))
        }
        noncollinear = any(
            (x2 - x1) * (y3 - y1) != (x3 - x1) * (y2 - y1)
            for (x1, y1), (x2, y2), (x3, y3) in combinations(points, 3)
        )
        if not noncollinear:
            continue
        sums = {(0, 0)}
        for m in range(1, 8):
            sums = {(x + u, y + v) for x, y in sums for u, v in points}
            if m >= 4:
                assert len(sums) >= comb(m - 1, 2) * (len(points) - 2)
                cases["planar"] += 1
    for q in range(1, 17):
        G = (2**271 + 57) * q
        for a, b in product(range(1, 15), repeat=2):
            if gcd(a, b) > 1:
                continue
            h = (G * a, G * b)
            assert gcd(*h) == G
            for u, z in ((1, 1), (3, 7), (11, 9)):
                v = G * (a * u + b * z) // q
                # The explicit collinear lifts corresponding to a multiple iq.
                w = F(a * u + b * z, a * a + b * b)
                for i in range(-5, 6):
                    assert (i * q) * v == h[0] * i * u + h[1] * i * z
                    assert (i * q) * v == (h[0] * a + h[1] * b) * i * w
                g = G // gcd(G, q)
                assert v % g == 0 and 1 <= v // g <= q * v // G
                cases["grid"] += 1
    return dict(cases)


def quotients():
    counts = Counter()
    for t in range(1, 9):
        for c in range(2 * t + 1, 4 * t + 1):
            # Directions G(1,1,c). At scale t the short relations are
            # multiples of (1,-1,0). At scale ceil(c/2) the rank drops.
            G = 2**271 + 57
            s = (c + 1) // 2
            assert s > t and s + (c // 2) - c == 0
            box = range(-t, t + 1)
            fibers = Counter(G * (x + y + c * z) for x, y, z in product(box, repeat=3))
            assert len(fibers) >= (t + 1) ** 2
            assert max(fibers.values()) * len(fibers) <= (4 * t + 1) ** 3
            # pi0(x,y,z) = ((x+y)/2,(x+y)/2,z). Work in (x+y,z).
            cells = {}
            for n, z in product(range(-3 * t, 3 * t + 1), range(-2 * t, 2 * t + 1)):
                if n * n + 2 * z * z > 8 * t * t:
                    continue
                x, y = n // 2, n - n // 2
                key = (x // (t + 1), y // (t + 1), z // (t + 1))
                value = G * (n + c * z)
                cell = cells.setdefault(key, set())
                assert value not in cell
                cell.add(value)
                assert len(cell) <= len(fibers)
                counts["first quotient"] += 1
            # pi(x,y,z) = m(1,1,c)/(2+c^2). Lift every point in B(t).
            radius = isqrt(t * t * (2 + c * c))
            images = set()
            for m in range(-radius, radius + 1):
                z = (2 * m + c) // (2 * c)
                n = m - c * z
                x, y = n // 2, n - n // 2
                assert max(abs(x), abs(y), abs(z)) <= 2 * s
                assert n + c * z == m and (n, z) not in images
                images.add((n, z))
                counts["second quotient"] += 1
            counts["rank drops"] += 1
    print("Lattice lifts", dict(counts))


def relations():
    counts = Counter()
    huge = 2**131 + 51
    for h in ((1, 2, 3), (-2, 2, 5), (huge, 2 * huge, 7), (huge, -huge + 1, 1)):
        w = dict(zip(h, (1, 3, 4)))
        total = sum(w.values())
        for t in (1, 2):
            r = products(w, t)
            mass = 2 * t * total
            assert sum(r.values()) == mass
            powers = [Counter({0: 1}), r]
            second = squared(r)
            energy = squared(convolution(r, r))
            for j in range(2, 6):
                a = convolution(powers[-1], r)
                powers.append(a)
                peak = max(a.values())
                assert peak <= mass ** (j - 2) * second
                if j == 3:
                    assert peak**2 <= energy * second
                if j >= 4:
                    assert peak <= mass ** (j - 4) * energy
                counts["convolution powers"] += 1
            for k in range(3, 5):
                # Enumerate signed coefficients including zeros. Compare
                # the weighted count by exact support with convolution.
                actual = Counter()
                for row in product(h, repeat=k):
                    weight = prod(w[x] for x in row)
                    for coeff in product(range(-t, t + 1), repeat=k):
                        if any(coeff) and sum(a * v for a, v in zip(coeff, row)) == 0:
                            actual[sum(a != 0 for a in coeff)] += weight
                assert actual[1] == 0
                for j in range(2, k + 1):
                    assert actual[j] == comb(k, j) * total ** (k - j) * powers[j][0]
                    counts["support checks"] += 1
    for k in (3, 4, 5):
        for row in combinations(range(1, 11), k):
            length = max(row)
            A = 1
            while A ** (k - 1) < 2 * k * length:
                A += 1
            assert (A + 1) ** k > k * A * length + 1
            labels = {}
            for coeff in product(range(A + 1), repeat=k):
                label = sum(x * a for x, a in zip(row, coeff))
                if label in labels:
                    diff = tuple(a - b for a, b in zip(coeff, labels[label]))
                    assert any(diff) and max(map(abs, diff)) <= A
                    assert sum(x * a for x, a in zip(row, diff)) == 0
                    break
                labels[label] = coeff
            else:
                raise AssertionError("missing grid relation")
            counts["grid tuples"] += 1
    for n in range(3, 41):
        P = lcm(*range(1, n + 1))
        for i, j in combinations(range(1, n + 1), 2):
            assert i * (P // i) == j * (P // j)
        # At length n any grid meeting the example has P/g <= n^2.
        for d in range(1, n * n + 1):
            if P % d:
                continue
            step = P // d
            members = {
                i
                for i in range(1, n + 1)
                if (P // i) % step == 0 and P // i <= step * n
            }
            assert members == {i for i in range(1, n + 1) if d % i == 0 and d // i <= n}
            counts["reciprocal grids"] += 1
    print("Short relations", dict(counts))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    rand = Random(20261217)
    margins()
    print("Product moments", product_tests(rand))
    print("Small difference sets", d_r_c_tests(rand))
    print("Geometric checks", grid_tests(rand))
    quotients()
    relations()
