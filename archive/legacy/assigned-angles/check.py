"""Exact arithmetic tests for the assigned-angle arguments. Python 3.10+."""

from collections import Counter
from itertools import product
from math import gcd, lcm


def peaks():
    """Difference denominators, congruence restrictions and fiber size."""
    pairs = classes = 0
    for q, r in product(range(1, 36), repeat=2):
        g = gcd(q, r)
        q0, r0 = q // g, r // g
        l = lcm(q, r)
        diff = Counter()
        for a, b in product(range(q), range(r)):
            raw = a * r0 - b * q0
            diff[raw % l] += 1
            if gcd(a, q) != 1 or gcd(b, r) != 1:
                continue
            d = gcd(raw, l)
            assert g % d == 0 and gcd(d, q0 * r0) == 1
            den = l // d
            assert den == (g // d) * q0 * r0
            assert (a * r0) % d == (b * q0) % d
            assert (a * r0 * pow(q0, -1, d)) % d == b % d
            pairs += 1
        assert len(diff) == l
        assert set(diff.values()) == {g}
        classes += l
    print("Reduced difference pairs", pairs, "difference fibers", classes)


def dual():
    """All numerator lifts, with and without exact coincidences."""
    systems = nonzero = 0
    for q, r in product(range(1, 17), repeat=2):
        l = lcm(q, r)
        for m, n in product(range(1, 7), repeat=2):
            counts = Counter(
                (a * m * (l // q) - b * n * (l // r)) % l
                for a, b in product(range(q), range(r))
            )
            size = lcm(q // gcd(q, m), r // gcd(r, n))
            assert len(counts) == size
            assert set(counts.values()) == {q * r // size}

            for t in (1, 2, 5, 10, 17):
                close = sum(
                    w for x, w in counts.items() if x and min(x, l - x) * t <= l
                )
                assert close * t <= 2 * q * r
                nonzero += close
            systems += 1
    print("Dual systems", systems, "nonzero pairs with cutoffs", nonzero)


def gauss_lifts():
    """Residue histograms in primitive lifting, including conductor one."""
    count = lost = 0
    for f in (1, 3, 5, 7, 11):
        for b in range(1, 13):
            modulus = f * b
            residues = {a * a % f for a in range(1, f)}

            def chi(a, f=f, residues=residues):
                if f == 1:
                    return 1
                return 0 if a % f == 0 else 1 if a % f in residues else -1

            for v in range(1, modulus + 1):
                hist = Counter()
                for w in range(modulus):
                    hist[(w * v) % modulus] += chi(w)
                if v % b == 0:
                    small = Counter()
                    for a in range(f):
                        small[(a * v) % modulus] += b * chi(a)
                    assert hist == small
                else:
                    period = modulus // (b // gcd(v, b))
                    assert all(
                        hist[t] == hist[(t + period) % modulus] for t in range(modulus)
                    )
                    lost += 1
                count += 1
    print("Lifted Gauss tests", count, "vanishing by fibers", lost)


def paths():
    """Check the exact branch exclusions when primes repeat in reverse."""
    states = {(1, 1, 0, ())}
    tested = removed = 0
    for _ in range(3):
        new = set()
        for a0, b0, c0, history in states:
            assert gcd(a0, b0, c0) == 1
            for p, q in product((2, 3, 5, 7), repeat=2):
                if a0 * b0 % p == 0:
                    continue
                a, b = a0 * p, b0 * q
                for j in range(q):
                    c = p * c0 - b0 * j
                    forbidden = (
                        a % q == 0
                        and b0 % q != 0
                        and j == (p * c0 * pow(b0, -1, q)) % q
                    )
                    assert (gcd(a, b, c) > 1) == forbidden
                    tested += 1
                    if forbidden:
                        removed += 1
                        continue
                    for left, right in history:
                        assert gcd(right, a // left) == 1
                    new.add((a, b, c, history + ((a, b),)))
        states = new
    print(
        "Prime path branches",
        tested,
        "excluded",
        removed,
        "retained states after three steps",
        len(states),
    )


def endpoint():
    """Check the integrated cancellation at every matching frequency."""
    checked = mixed = 0
    for p in (2, 3, 5, 7):
        for x, y, z in product(range(1, 9), repeat=3):
            for m, n in product(range(1, 10), range(-9, 10)):
                if m % p != 0 or n == 0:
                    continue
                k = -(x * m + y * n)
                if k % z or k == 0:
                    continue
                r = k // z
                assert m * x + n * y + r * z == 0
                v1 = n * y % p == 0
                v2 = r * z % p == 0

                assert (not (v1 and v2)) == ((not v1) and (not v2))
                mixed += int((n % p == 0) != (r % p == 0))
                checked += 1
    assert mixed
    print(
        "Trilinear frequency identities",
        checked,
        "with unequal multiplier divisibility",
        mixed,
    )


if __name__ == "__main__":
    peaks()
    dual()
    gauss_lifts()
    paths()
    endpoint()
