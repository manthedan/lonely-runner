"""Exact finite checks of the divisor, factorization, and dilation identities."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def norm2(c):
    return sum(x * x for x in c.values())


def divisors(n):
    return [k for k in range(1, n + 1) if n % k == 0]


def prime_kernels():
    count = 0
    for p in [2, 3, 5, 7, 11]:
        for i, j in product(range(5), repeat=2):
            # At even exponents and alpha=1, the local form is rational.
            top = 2 * max(i, j)
            value = F()
            for h in range(top + 1):
                weight = F(1, p**h) - (F(1, p ** (h + 1)) if h < top else 0)
                if h >= 2 * i and h >= 2 * j:
                    value += weight * p ** (i + j)
            assert value == F(1, p ** abs(i - j))
            count += 1
        for tup in product(range(4), repeat=4):
            top = 4 * max(tup)
            value = F()
            for h in range(top + 1):
                weight = F(1, p**h) - (F(1, p ** (h + 1)) if h < top else 0)
                if all(h >= 4 * j for j in tup):
                    value += weight * p ** sum(tup)
            assert value == F(1, p ** sum(max(tup) - j for j in tup))
            count += 1
    print("prime kernel identities:", count)


def fourth_moments():
    totals = groups = 0
    for n in [60, 72, 120, 180, 210, 240, 360, 420, 840, 1260, 2520]:
        parts = divisors(n)
        for j in range(n.bit_length()):
            d0 = 2**j
            band = [d for d in parts if d0 <= d < 2 * d0]
            if not band:
                continue
            full = sum(sum(t % d == 0 for d in band) ** 4 for t in range(1, n + 1))
            expected = sum(n // lcm(*tup) for tup in product(band, repeat=4))
            assert full == expected
            totals += len(band) ** 4
            for q0 in [17, 41, 90]:
                values = [x for x in range(q0, 2 * q0) if x % 5 in (0, 1, 3)]
                hits = Counter(sum(q % d == 0 for q in values) for d in band)
                for b in range(q0.bit_length()):
                    p = 2**b
                    use = [
                        d for d in band if p <= sum(q % d == 0 for q in values) < 2 * p
                    ]
                    if not use:
                        continue
                    assert len(use) == sum(hits[a] for a in range(p, 2 * p))
                    left = (p * len(use)) ** 4
                    middle = len(values) ** 3 * sum(
                        sum(q % d == 0 for d in use) ** 4 for q in values
                    )
                    right = len(values) ** 3 * sum(
                        2 * q0 // lcm(*tup) for tup in product(use, repeat=4)
                    )
                    assert left <= middle <= right
                    groups += 1
    print("LCM tuples, frequent-divisor groups:", totals, groups)


def normalize(triple, p0):
    p, t, q = triple
    u, d = F(p, p0).as_integer_ratio()
    out = (u, t * d, q * d)
    assert gcd(*out) == 1
    return out, d


def coefficients(first, second):
    p, t, q = first
    z, w, s = second
    u = p // gcd(p, z)
    v = z // gcd(p, z)
    k = gcd(q, s)
    c = F(v * t - u * w, k).denominator
    assert k % c == 0
    d = k // c
    a, b = v * q // d, u * s // d
    assert a * p * s == b * z * q
    harmonic = F(a * t, q) - F(b * w, s)
    assert harmonic.denominator == 1
    # A smaller collinear solution exists iff the multiplier and harmonic
    # have a common factor.
    assert gcd(a, b, harmonic.numerator) == 1
    return a, b, d, harmonic.numerator


def rational_labels():
    return [
        (p, t, q)
        for q in range(2, 12)
        for p in [-7, -4, -2, 1, 3, 6, 8]
        for t in range(1, q)
        if gcd(p, t, q) == 1 and (p + 3 * t + 2 * q) % 5 <= 1
    ]


def graph():
    triples = rational_labels()
    m = 1000003
    g = m * lcm(*(q for p, t, q in triples))
    labels = [g // (m * q) * (p + m * t) for p, t, q in triples]
    assert len(set(labels)) == len(triples)
    assert all(g // gcd(g, v) > 100000 for v in labels)
    direct = Counter()
    lifted = Counter()
    switched = nonprimitive = edges = 0
    for i, j in product(range(len(labels)), repeat=2):
        v, w = labels[i], labels[j]
        first, second = triples[i], triples[j]
        a, b, d, k = coefficients(first, second)
        assert a * v - b * w == k * g
        nonprimitive += gcd(a, b) > 1
        edges += 1
        for base in (-4, 3, 6):
            s, f = normalize(first, base)
            t, h = normalize(second, base)
            aa, bb, dd, kk = coefficients(s, t)
            assert dd == d * gcd(f, h)
            assert (aa, bb, kk) in [(a, b, k), (-a, -b, -k)]
            switched += dd != d
        if not k:
            continue
        # Dilation applied to the determinant of two product labels.
        r, s = first[0], second[0]
        i0, j0 = r // gcd(r, s), s // gcd(r, s)
        x, y = first[2] // d * v, second[2] // d * w
        for ell in [-3, -2, -1, 1, 2, 3]:
            direct[ell * k * g] += 1
            lifted[ell * (j0 * x - i0 * y)] += 1
    assert direct == lifted and switched and nonprimitive
    print(
        "edges, nonprimitive directions, changed denominators, harmonics:",
        edges,
        nonprimitive,
        switched,
        sum(direct.values()),
    )


def differences(weights):
    c = Counter()
    for i, j in product(weights, repeat=2):
        if i != j:
            c[i - j] += weights[i] * weights[j]
    return c


def slopes(first, second):
    out = Counter()
    a, b = differences(first), differences(second)
    for x, y in product(a, b):
        out[F(y, x)] += a[x] * b[y]
    return out


def sampled_grids():
    first = {1: 3, 2: 1, 5: 2, 8: 1, 13: 1, 21: 4}
    second = {2: 3, 5: 2, 8: 3, 9: 2, 13: 4, 18: 1}
    union = sorted(set(first) | set(second))
    p = max(max(first.values()), max(second.values()))
    weights = [max(first.get(i, 0), second.get(i, 0)) for i in union]
    expected = Counter()
    m3 = mass = 0
    for bits in product([0, 1], repeat=len(union)):
        sample = {}
        prob = 1
        for i, bit, w in zip(union, bits, weights, strict=True):
            if bit:
                sample[i] = 1
                prob *= w
            else:
                prob *= p - w
        if not prob:
            continue
        m3 += prob * len(sample) ** 3
        mass += prob
        for key, n in slopes(sample, sample).items():
            expected[key] += n * prob
    actual = slopes(first, second)
    assert mass == p ** len(union)
    assert all(value * mass <= p**4 * expected[key] for key, value in actual.items())
    assert m3 * p**3 <= mass * (
        sum(weights) ** 3 + 3 * p * sum(weights) ** 2 + p * p * sum(weights)
    )
    print("weighted grid samples, nonzero slopes:", 2 ** len(union), len(actual))


def fractions(z):
    return sorted({F(i, j) for i in range(-z, z + 1) if i for j in range(1, z + 1)})


def slope_ratios():
    jlist = [-6, -4, -2, 1, 2, 3, 5, 6]
    checked = 0
    for z in [1, 3, 5, 8, 11]:
        fracs = fractions(z)
        count = Counter(abs(r / s) for r, s in product(fracs, repeat=2))
        for key, value in count.items():
            x, y = key.as_integer_ratio()
            assert (
                value**2 * x * y
                <= (4 * z * z * len(divisors(x)) * len(divisors(y))) ** 2
            )
            checked += 1
        freq = Counter(r * i / j for r, i, j in product(fracs, jlist, jlist))
        products = Counter(F(i * j, k * l) for i, j, k, l in product(jlist, repeat=4))
        signed = Counter(r / s for r, s in product(fracs, repeat=2))
        assert norm2(freq) == sum(value * signed[r] for r, value in products.items())
    print("reduced slope ratio bounds:", checked)


def shifted(first, second, a, b):
    return Counter(a * x - b * y for x, y in product(first, second))


def determinants():
    left = {1: [-1, 2, 2, 3, 7], 3: [1, 1, 2, 6], -2: [2, 4, 6, 7, 7]}
    right = {2: [1, 3, 3, 9], 4: [3, 3, 5, 7], -3: [5, 7, 7]}
    counts = Counter()
    for i, j in product(left, right):
        counts += shifted(left[i], right[j], j, i)
    ratios = Counter()
    for t, r in product(counts, repeat=2):
        if t * r:
            ratios[F(r, t)] += counts[t] * counts[r]
    checked = 0
    for z in [1, 2, 4, 7]:
        sx = sy = full = 0
        for slope in fractions(z):
            a, b = slope.as_integer_ratio()
            for i, h, j, k in product(left, left, right, right):
                x = shifted(left[i], left[h], a * j, b * k)
                y = shifted(right[j], right[k], a * i, b * h)
                sx += norm2(x)
                sy += norm2(y)
                full += sum(n * y[u] for u, n in x.items())
                checked += 1
        r = sum(ratios[f] for f in fractions(z))
        assert full == r + len(fractions(z)) * counts[0] ** 2
        assert full**2 <= sx * sy
        dilated = Counter()
        for t, n in counts.items():
            if t:
                for k in range(-z, z + 1):
                    if k:
                        dilated[k * t] += n
        exact = sum(
            value * 2 * (z // max(abs(s.numerator), s.denominator))
            for s, value in ratios.items()
        )
        assert norm2(dilated) == exact
    print("determinant Cauchy groups, signed ratios:", checked, len(ratios))


def parameters():
    for k in range(100, 2001):
        theta = F(1, k)
        alpha = 1 - theta
        gamma = F(1, 2) - theta
        qprime = 4 * gamma
        q = qprime / (qprime - 1)
        assert 2 <= q <= F(5, 2)
        assert 3 * qprime / 4 >= F(5, 4)
        assert 4 / q == 4 - 1 / gamma
        assert 3 * gamma >= 1
        assert F(3, 4) - 3 * gamma / 2 >= 0
        assert F(1, 4) - gamma / 2 == theta / 2
        assert 1 - alpha / 4 - 3 * gamma / 2 - theta / 2 == 5 * theta / 4
        assert alpha / 4 - gamma / 2 - theta / 20 == theta / 5
        assert theta / 5 <= F(1, 40)
    assert F(1, 3) + F(1, 8) < F(1, 2)
    print("rational balances:", 1901)


if __name__ == "__main__":
    prime_kernels()
    fourth_moments()
    graph()
    sampled_grids()
    slope_ratios()
    determinants()
    parameters()
