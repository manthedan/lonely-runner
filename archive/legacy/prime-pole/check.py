"""Exact checks of the single-pole tests and selection rules."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd


def pden(value, p):
    denominator = value.denominator
    out = 1
    while denominator % p == 0:
        out *= p
        denominator //= p
    return out


def scales():
    success = failure = 0
    for p in (2, 3, 5):
        for length in range(1, 5):
            for draws in product((2, 3, 5, 7), repeat=length):
                for mark in (0, -17, 2 * 3 * 5 * 7, 2**7 * 5**3, 3**3 * 7**2):
                    label = F(mark)
                    d = u = 1
                    retained = True
                    for q in draws:
                        if q == p:
                            step = p
                        else:
                            step = 1
                            while step < q * q:
                                step *= p
                            assert step // p < q * q <= step
                            if label.numerator % q:
                                retained = False
                            label /= q
                            d *= q
                        label *= step
                        u *= step
                    assert label == F(mark * u, d)
                    assert gcd(d, u) == 1 and d**2 <= u <= p**length * d**2
                    assert retained == (mark % d == 0)
                    if retained:
                        success += 1
                    else:
                        failure += 1
    print("Retained and rejected pole products", success, failure)


def rounding():
    gates = covered = extra = 0
    for p, k, d in product((2, 3, 5), range(4), (1, 2, 3, 5, 7)):
        if gcd(p, d) > 1:
            continue
        for u in range(5):
            for a in range(-4, 5):
                z = F(a, p**u)
                for l in (-2, 0, 7):
                    y = z + l
                    assert pden(z, p) == pden(y, p)
                    assert (pden(z, p) <= p**k) == (pden(y * p**k / d, p) == 1)
                    gates += 1
        r = F(d, p**k)
        n = 32
        delta = F(1, 2**16)
        assert 2 * delta / r <= F(1, n)
        for ell, s, t, l, b in product(
            (F(1, 3), F(7, 5)),
            (F(-2, 3), F(2, 5)),
            (F(-4), F(1, 7)),
            (F(1, p**2), F(-1, p)),
            (-1, 1),
        ):
            for shift in (F(-1, 3), F(-1, n), 0, F(1, n), F(5, n)):
                sy = s + r * (t + b * (ell / 2 + shift))
                origin = l + (sy - l) // 1
                bar = origin + delta * ((sy - origin) // delta)
                assert bar == origin + (delta * 2) * (
                    (sy - origin) // (delta * 2)
                ) or bar - delta == origin + (delta * 2) * (
                    (sy - origin) // (delta * 2)
                )
                u = delta * (s // delta)
                true = abs((sy - s) / r - t)
                passed = abs((bar - u) / r - t) <= F(ell * n // 1, 2 * n) + F(3, n)
                if true <= ell / 2:
                    assert passed
                    covered += 1
                elif passed:
                    assert true <= ell / 2 + F(4, n)
                    extra += 1
    print("Gates, covered and extra", gates, covered, extra)


def inversion():
    averages = identities = 0
    for theta in (F(1, 9), F(3, 8), F(1)):
        for a, b in product(range(5), repeat=2):
            m = {
                (i, j): comb(a, i)
                * comb(b, j)
                * theta ** (i + j)
                * (1 - theta) ** (a + b - i - j)
                for i, j in product(range(a + 1), range(b + 1))
            }
            for u, v in ((F(1, 4), F(2, 5)), (F(2, 3), F(1, 3))):
                assert (
                    sum(w * u**i * v**j for (i, j), w in m.items())
                    == (1 - theta + theta * u) ** a * (1 - theta + theta * v) ** b
                )
                averages += 1
            for k in range(1, 6):
                assert sum(
                    w
                    * comb(j, k - 1)
                    * (theta - 1) ** (i + j - k + 1)
                    / theta ** (i + j)
                    for (i, j), w in m.items()
                    if j >= k - 1
                ) == int(a == 0 and b == k - 1)
                identities += 1
    print("Averages and tier inversions", averages, identities)


def bits(n):
    return (1 << i for i in range(n))


def levels(edges, active):
    selected = {}
    for size in range(1, active.bit_count() + 1):
        for edge in edges:
            contributors = edge & active
            if contributors.bit_count() != size:
                continue
            if any(i & contributors and level < size for i, level in selected.items()):
                continue
            for i in bits(4):
                if i & contributors:
                    selected[i] = size
    return selected


def hypergraphs():
    total = removed = checked = tagged = 0
    for size in range(1, 6):
        for edges in combinations(range(1, 16), size):
            total += 1
            active = 15
            while True:
                selected = levels(edges, active)
                core = sum(selected)
                assert all(edge & core for edge in edges)
                if core == active:
                    break
                assert core.bit_count() < active.bit_count()
                active = core
                removed += 1
            for i, level in selected.items():
                witnesses = [
                    e & active
                    for e in edges
                    if e & i
                    and (e & active).bit_count() == level
                    and all(j & e == 0 or r == level for j, r in selected.items())
                ]
                assert witnesses
                lose = active - i
                if all(e & lose for e in edges):
                    new = levels(edges, lose)
                    assert any(new.get(j) != r for j, r in selected.items() if j != i)
                    tagged += 1
                checked += 1
    print(
        "Hypergraphs, core steps, witnesses and tag changes",
        total,
        removed,
        checked,
        tagged,
    )


if __name__ == "__main__":
    scales()
    rounding()
    inversion()
    hypergraphs()
