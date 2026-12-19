"""Exact finite checks for prime exchanges. Use Python 3.10+ and assertions."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, prod


def winner(w, a, speeds):
    return all(v >= w or a * v % w for v in speeds)


def lift(p, b, a):
    """Realize the truncated p valuation by translating a modulo b."""
    return next(a + i * b for i in range(p) if gcd(a + i * b, p * b) == gcd(a, b))


def first_masks():
    total = retained = enlarged = scaled = 0
    for p, k in product((2, 3, 5, 7), range(1, 18)):
        bases = [b for b in range(1, 49) if (k * b + k) % 11 < 6]
        competitors = [w for w in range(1, 37) if (w + 3 * k) % 13 < 2]
        speeds = sorted({p * b for b in bases} | set(competitors))
        centers = set()
        for b in bases:
            bits = [winner(p * b, lift(p, b, n), speeds) for n in range(b)]
            for n, keep in enumerate(bits):
                if keep:
                    c = F(n, b)
                    assert c not in centers
                    centers.add(c)
                    retained += 1
                for d in (2, 3, 5, 7, 11):
                    assert bits[d * n % b] <= keep
                    scaled += 1
                for a in range(n, p * b, b):
                    old = winner(p * b, a, speeds)
                    assert keep >= old
                    if keep != old:
                        assert a % p == 0
                        enlarged += 1
                    total += 1
    return total, retained, enlarged, scaled


def transports():
    m = 11
    labels = [1, 2, 5, 6, 7, 10, 17, 21, 24, 35, 43]
    total = failures = same = lost = 0
    for p, q in product((2, 3, 5, 7), repeat=2):
        if p == q:
            continue
        reps = tuple(range(0, p * q * m, m))
        for d, v in product(labels, range(1, 12)):
            if not d % p or gcd(v, p * q) > 1:
                continue
            for ell, n in product(range(0, q * m, m), range(2 * q)):
                source = [r for r in reps if (ell - v * r) % q == 0]
                assert len(source) == p
                if (n * v - ell * d) % q:
                    failures += 1
                    assert all((n - d * r) % q for r in source)
                    continue
                b, a = (d % 8) + 1, n
                t = F(2 * n + 1, 2 * d)
                targets = set()
                for r in source:
                    n0 = (n - d * r) // q
                    new_n = p * n0 + d * r
                    new_a = a + (q - p) * b * r
                    new_l = p * ((ell - v * r) // q) + v * r
                    target = F(p, q) * (t - r) + r
                    assert new_l % m == 0
                    assert len([s for s in reps if (new_l - v * s) % p == 0]) == q
                    assert (new_n * v - new_l * d) % p == 0
                    assert q * b * target - new_a == p * b * t - a
                    assert q * (d * target - new_n) == p * (d * t - n)
                    assert q * (v * target - new_l) == p * (v * t - ell)
                    assert (new_a - a) % b == 0
                    assert (a * d == n * p * b) == (new_a * d == new_n * q * b)
                    same += a * d == n * p * b
                    old = winner(d, n, labels)
                    new = winner(d, new_n, labels)
                    assert old == winner(d, q * n0, labels)
                    assert new == winner(d, n0, labels)
                    assert old <= new
                    lost += new - old
                    targets.add(target % m)
                    total += 1
                assert len(targets) == 1
    return total, failures, same, lost


def concentrations():
    groups = [(2, 3), (5, 7)]
    blocks = {p: s for s in groups for p in s}
    den = prod(blocks)
    H = sum(F(1, p) for p in blocks)
    theta = F(1, 4)
    initial = []
    target = defaultdict(lambda: defaultdict(F))
    weights = defaultdict(list)
    for w in range(1, 131):
        available = [s for s in groups if any(w % p == 0 for p in s)]
        active = sum(F(1, q) for s in available for q in s)
        if active < H * theta:
            continue
        initial.append(w)
        for s in available:
            choices = [p for p in s if not w % p]
            a = H / active / len(choices)
            for p in choices:
                weights[p].append(a)
                for q in s:
                    target[w * q // p][p] += a
    incidence_mass = sum(w / p for c in target.values() for p, w in c.items())
    assert incidence_mass <= 2 * H * len(initial)
    checks = loss = 0
    for u, c in target.items():
        assert max(c.values()) <= 2 / theta
        for d in (1, 13, 30):
            coeff = {p: w if d % p and u % p else w / 2 for p, w in c.items()}
            centered = [
                sum(w * ((n - d * u) % p == 0) for p, w in coeff.items())
                for n in range(den)
            ]
            expected = sum(w / p for p, w in coeff.items())
            assert sum(centered) == den * expected
            var = sum((w - expected) ** 2 for w in centered) / den
            assert var == sum(w * w * (p - 1) / p**2 for p, w in coeff.items())
            checks += len(centered)
    for d in range(1, 40):
        g = [gcd(n, d) <= 3 for n in range(d)]
        for q in blocks:
            delta = F(sum(g[n] - g[q * n % d] for n in range(d)), d)
            tilt = sum(g[n % d] * (1 - q * (n % q == 0)) for n in range(d * q))
            assert delta >= 0 and delta == F(tilt, d * q)
            loss += 1
    for p, s in blocks.items():
        ordered = sorted(weights[p], reverse=True)
        for n in (len(initial), 201):
            block = n // len(s)
            assert sum(ordered[::block]) <= 1 / theta + 2 * len(s) * sum(ordered) / n
    return len(initial), len(target), checks, loss


if __name__ == "__main__":
    print("first masks, winners, gained numerators, monotonicity", *first_masks())
    print("transports, rejected, common centers, coprime-side losses", *transports())
    print("labels, targets, centered summands, numerator losses", *concentrations())
