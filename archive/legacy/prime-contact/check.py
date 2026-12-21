"""Exact finite tests for contacts, prime branches and cyclic extensions."""

from fractions import Fraction
from itertools import product
from math import gcd


def reduced_line(v, p):
    unit = next(x for x in v if x % p)
    return tuple((x * pow(unit, -1, p)) % p for x in v)


def rational_rank(rows):
    basis = {}
    for row in rows:
        t = [Fraction(x) for x in row]
        for j, x in enumerate(t):
            if x:
                if j in basis:
                    t = [a - x * b for a, b in zip(t, basis[j])]
                else:
                    basis[j] = [a / x for a in t]
                    break
    return len(basis)


def extensions():
    cases = candidates = primitive = deficient = 0
    for r in (2, 3):
        for q in (2, 3, 5, 7):
            lines = {reduced_line(x, q) for x in product(range(q), repeat=r) if any(x)}
            assert len(lines) * (q - 1) == q**r - 1
            for b in product(range(q), repeat=r - 1):
                # H has basis rows (q,0) and (-b_i,e_i). Enumerate q*w in H.
                for radius in range(1, q + 1):
                    hits, minimal, rows = set(), set(), []
                    for v in product(range(1 - radius, radius), repeat=r):
                        if not any(v) or sum(x * x for x in v) >= radius**2:
                            continue
                        n = v[0] + sum(i * j for i, j in zip(b, v[1:]))
                        if n % q:
                            continue
                        a = (n // q, *v[1:])
                        rows.append(a)
                        if all(x % q == 0 for x in a):
                            continue
                        line = reduced_line(a, q)
                        hits.add(line)
                        candidates += 1
                        if gcd(*a) == 1:
                            minimal.add(line)
                            primitive += 1
                        else:
                            assert line == reduced_line(
                                tuple(x // gcd(*a) for x in a), q
                            )
                    assert hits == minimal <= lines
                    if rational_rank(rows) < r:
                        assert q * len(hits) <= len(lines)
                        deficient += 1
                    cases += 1
    print("extensions", cases, candidates, primitive, deficient)


def branches():
    total = choices = 0
    for p, q in product((2, 3, 5, 7, 11), repeat=2):
        if p == q:
            continue
        # One parent period, times given by indices and finite marks by 'mark'.
        for step in (0, 1, p, q, p + q, p * q):
            mark = [(step * i + i * i) % (p * q) for i in range(45)]
            selected, available = set(), set()
            for i, a in enumerate(mark):
                for j, b in enumerate(mark[:i]):
                    take = a % q == b % q and (a - b) // q % p == 0
                    seen = a % p == b % p and (a - b) // p % q == 0
                    assert take == seen
                    if take and 2 <= i - j <= 15:
                        source_gap = Fraction(i - j, q)
                        target_gap = Fraction(i - j, p)
                        assert source_gap * q == target_gap * p
                        selected.add(i)
                    if a % p == b % p and i - j <= 15:
                        available.add(i)
                    total += 1
            assert selected <= available
            choices += len(selected)
    print("branches", total, choices)


def contacts():
    cases = roots = cutoffs = 0
    a, delta, period = 40, 10, 160
    for digits in product((0, 40, 60, 80), repeat=7):
        if not any(digits):
            continue
        data = [(21 * i, length // 2) for i, length in enumerate(digits) if length]
        starts = [(s - h) % period for s, h in data]
        ends = [(s + h) % period for s, h in data]
        assert len(set(starts)) == len(starts)
        n = len(starts)
        z = 0
        for u, v in zip(starts, ends):
            z |= ((1 << v) - (1 << u)) % ((1 << period) - 1)
        covered = z.bit_count()
        gap = period - covered
        overlap = sum(digits) - covered
        failures = []
        near = []
        for i, ((s, _), left) in enumerate(zip(data, starts)):
            t0 = a
            prev = period
            for j, ((t, _), right) in enumerate(zip(data, ends)):
                if i == j:
                    continue
                offset = (right - left + delta) % period - delta
                t0 = min(t0, max(0, offset))
                if offset < a:
                    assert 0 < (s - t) % period <= 80 + delta
                prev = min(prev, (s - t) % period)
            failures.append(t0)
            near.append(prev)
        # Integer endpoints make the rate functions constant on each unit cell.
        direct = integrated = 0
        for t in range(a):
            bad = sum(t < t0 for t0 in failures)
            direct += max(0, delta * bad - gap)
            integrated += bad
        assert direct <= delta * overlap
        assert integrated == sum(failures)
        for d in range(a // 2):
            assert sum(x <= d for x in near) * (a - 2 * d) <= overlap
            cutoffs += 1
        roots += n
        cases += 1
    print("contacts", cases, roots, cutoffs)


def inequality():
    low = Fraction(29715, 100000)
    high = Fraction(29716, 100000)
    assert 2 * low * (1 + low) ** 2 < 1 < 2 * high * (1 + high) ** 2
    assert ((1 - low) ** 2 + low**2) / 4 < Fraction(146, 1000)
    cases = accepted = 0
    for i, j in product(range(1, 301), range(151)):
        z = Fraction(i, 200)
        v = Fraction(j, 200)
        if z > 1 + v:
            continue
        cases += 1
        if z <= v:
            area = 0
        elif z - v >= z**2:
            area = z - v - z**2 / 2
        else:
            area = (1 - v / z) ** 2 / 2
        if area <= v:
            assert v >= low * z / (1 + v)
            accepted += 1
    print("inequality", cases, accepted)


if __name__ == "__main__":
    extensions()
    branches()
    contacts()
    inequality()
