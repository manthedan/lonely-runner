"""Finite checks for the valuation and deletion calculations."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import gcd


def valuation(v, p):
    assert v > 0
    j = 0
    while v % p == 0:
        j += 1
        v //= p
    return j


def mark(n, v, M):
    g = gcd(n, v)
    return g, (n // g) % M


def check_marks():
    regular = 0
    exceptional = 0
    boundary = 0
    for p, M in product((2, 3, 5), (1, 2, 3, 6, 10)):
        for c, r in product((1, 2), (1, 2)):
            for u in range(1, 10):
                if u % p == 0:
                    continue
                v = u * p ** (c + r)
                cut = p**r
                step = M * (v // p**c)
                for n in range(M * v):
                    a = mark(n, v, M)
                    for j in (-2, -1, 1, 3):
                        b = mark(n + j * step, v, M)
                        if n % cut:
                            regular += 1
                            assert a == b
                        else:
                            exceptional += 1
                            if n % (p * cut) and a != b:
                                boundary += 1
    # The exceptional cutoff must include some exact valuations r.
    assert boundary > 0
    print("Shifted numerators", regular, exceptional, boundary)


def check_levels():
    equal = 0
    for v, w, M in product(range(1, 49), range(1, 49), (1, 4, 9)):
        g = gcd(v, w)
        for p in (2, 3, 5, 7):
            b = valuation(w, p) - valuation(v, p)
            if b <= 0:
                continue
            for k in range(g * M):
                n = k * w // g
                assert n % p**b == 0
                assert n * v == k * v // g * w
                equal += 1
    print("Common-level numerators", equal)


def blocks(sizes):
    levels = set(range(len(sizes)))
    cap = max(sizes)
    current = []
    mass = 0
    result = []
    for j, size in enumerate(sizes):
        if size:
            current.append(j)
            mass += size
            if mass >= cap:
                result.append(current)
                mass = 0
                current = []
    if current:
        result.append(current)
    assert levels == set().union(*result) | {i for i in levels if not sizes[i]}
    return result


def check_neighborhoods():
    checked = 0
    for sizes in product(range(4), repeat=7):
        M = max(sizes)
        if not M:
            continue
        S = sum(sizes)
        B = blocks(sizes)
        assert M * (len(B) - 1) <= S
        masses = [sum(sizes[j] for j in block) for block in B]
        assert sum(masses) == S
        assert sum(m * m for m in masses) <= 2 * M * S
        for b in range(1, 5):
            for block in B:
                j = max(block)
                mass = sum(sizes[j + 1 : j + 2 * b])
                assert mass <= (2 * b - 1) * M
                checked += 1
    print("Block neighborhoods", checked)


def check_replacement():
    # Use every test into {-1,1} on the needed range.
    # Check the pointwise subtraction that is averaged in the proof.
    tests = 0
    for f in product((-1, 1), repeat=8):
        for x, y, t in product(range(4), range(3), range(3)):
            base = f[y + t]
            d = f[y + t + 1] - base
            d0 = f[t + 1] - f[t]
            assert abs(f[x + y + t] - base - (x > 0) * d) <= x * (x - 1)
            assert abs((x > 0) * (d - d0)) <= 4 * x * y
            tests += 1
    print("First differences", tests)


def centers(V):
    widths = defaultdict(Fraction)
    for v in V:
        for n in range(v):
            x = Fraction(n, v)
            widths[x] = max(widths[x], Fraction(1, v))
    return widths


def mean(w):
    return sum(w.values(), Fraction(0))


def check_slow():
    checks = 0
    for S in combinations(range(1, 7), 2):
        slow = centers(S)
        for H in combinations(range(7, 15), 2):
            high = centers(H)
            for L in combinations([x for x in range(7, 15) if x not in H], 2):
                other = centers(L)
                top = centers(H + L)
                assert all(z in other or z in high for z in top)
                before = mean(top) - mean(other)
                after = mean(centers(S + H + L)) - mean(centers(S + L))
                lost = sum(top.get(z, 0) - other.get(z, 0) for z in slow)
                assert before - after == lost
                assert 0 <= lost <= Fraction(max(S), min(H + L)) * mean(slow)
                checks += 1
    print("Slow and fast elections", checks)


if __name__ == "__main__":
    check_marks()
    check_levels()
    check_neighborhoods()
    check_replacement()
    check_slow()
