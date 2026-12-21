"""Finite exact tests of the lattice and collinear lifts in affine-gap.md.

Keep next to check_finite.py and run with Python 3.10 or newer.
"""

from fractions import Fraction
from itertools import combinations, pairwise, product
from pathlib import Path
from random import Random
from runpy import run_path

_checks = run_path(str(Path(__file__).with_name("check_finite.py")))
cross = _checks["cross"]
lattice_interior = _checks["lattice_interior"]


def bezout(a, b):
    x, y, z, w = 1, 0, 0, 1
    while b:
        q = a // b
        a, b = b, a - q * b
        x, z = z, x - q * z
        y, w = w, y - q * w
    return (a, x, y) if a >= 0 else (-a, -x, -y)


def reconstruct(vectors, coeffs):
    return tuple(sum(c * v[k] for c, v in zip(coeffs, vectors)) for k in (0, 1))


def integer_representation(vectors, point):
    """Use Bezout on the full collection of minors, with both signs."""
    n = [0] * len(vectors)
    g = 0
    for i, j in combinations(range(len(vectors)), 2):
        det = cross(vectors[i], vectors[j])
        if not det:
            continue
        g, a, b = bezout(g, det)
        n = [a * t for t in n]
        n[i] += b * cross(point, vectors[j])
        n[j] += b * cross(vectors[i], point)
    assert g > 0 and all(c % g == 0 for c in n)
    result = [c // g for c in n]
    assert reconstruct(vectors, result) == point
    return result


def interior_representation(vectors, point, weights, den):
    """Shrink all coefficient intervals a little, then find a vertex."""
    scale = 4 * den * max(sum(abs(cross(x, y)) for y in vectors) for x in vectors)
    upper = [w * (scale // den) - 1 for w in weights]
    for i, j in combinations(range(len(vectors)), 2):
        det = cross(vectors[i], vectors[j])
        if not det:
            continue
        free = [k for k in range(len(vectors)) if k not in (i, j)]
        for endpoints in product(*((1, upper[k]) for k in free)):
            coeffs = [0] * len(vectors)
            for k, end in zip(free, endpoints):
                coeffs[k] = end
            shift = reconstruct(vectors, coeffs)
            rest = tuple(scale * a - b for a, b in zip(point, shift))
            ni = cross(rest, vectors[j])
            nj = cross(vectors[i], rest)
            if det < 0:
                ni, nj, dd = -ni, -nj, -det
            else:
                dd = det
            if dd <= ni <= upper[i] * dd and dd <= nj <= upper[j] * dd:
                coeffs[i] = Fraction(ni, dd)
                coeffs[j] = Fraction(nj, dd)
                result = [Fraction(c, scale) for c in coeffs]
                assert reconstruct(vectors, result) == point
                assert all(0 < t < Fraction(w, den) for t, w in zip(result, weights))
                return result
    raise AssertionError("no strict coefficients")


def round_below(value, residue, modulus):
    n = value.numerator // value.denominator
    return n - (n - residue) % modulus


def general_lift():
    rng = Random(104729)
    prime = 2**31 - 1
    total = changed_reference = horizontal = 0
    while total < 800:
        d = rng.randrange(1, 9)
        a, b = rng.randrange(2, 5), rng.randrange(2, 5)
        vectors = [(0, d), (rng.randrange(1, 9), d)]
        vectors += [(rng.randrange(10), d) for _ in range(a - 2)]
        vectors += [(rng.randrange(1, 10), -rng.randrange(10)) for _ in range(b)]
        if not any(cross(vectors[a], w) for w in vectors[a + 1 :]):
            continue
        den = rng.randrange(5, 24)

        def composition(length, den=den):
            cuts = [0] + sorted(rng.sample(range(1, den), length - 1)) + [den]
            return [y - x for x, y in pairwise(cuts)]

        weights = composition(a) + composition(b)
        point = lattice_interior(vectors, weights, den)
        assert point is not None
        real = interior_representation(vectors, point, weights, den)
        integers = integer_representation(vectors, point)
        counts = [round_below(prime * t, prime * n, d) for t, n in zip(real, integers)]
        inv = pow(d, -1, prime)
        third_target = (
            -sum(c * v[1] for c, v in zip(counts[a:], vectors[a:])) * inv
        ) % prime
        reference = third_target - sum(counts[1:a])
        changed_reference += (reference - counts[0]) % d != 0
        counts[0] = reference
        assert all(0 < den * c < w * prime for w, c in zip(weights, counts))
        assert reconstruct(vectors, counts)[1] % prime == 0
        low = reconstruct(vectors, counts)[0] * inv % prime
        assert min(low, prime - low) < 100
        # Change two third counts by opposite multiples of d to cross the
        # first correction cut, keeping the exact third count unchanged.
        margin = min(
            min(c, w * prime // den - c) for c, w in zip(counts[:2], weights[:2])
        )
        step = d * (margin // (4 * d))
        delta = step // d * vectors[1][0]
        assert 100 < delta < prime // 2 - 100
        for sign in [-1, 1]:
            varied = counts.copy()
            varied[0] -= sign * step
            varied[1] += sign * step
            assert all(0 < den * c < w * prime for w, c in zip(weights, varied))
            first, second = reconstruct(vectors, varied)
            assert second % prime == 0
            assert (first * inv % prime < prime // 2) == (sign == 1)
        horizontal += any(v[1] == 0 for v in vectors[a:])
        total += 1
    print(
        "lattice cuts",
        total,
        "changed zero-reference residues",
        changed_reference,
        "with horizontal vectors",
        horizontal,
    )


def collinear_lift():
    # Third labels 0,1/b and gamma=1/b give shifted labels 1/b,2/b.
    # Select fractions 1/3 each. Fourth h=1/d, hence h/b=1/(bd).
    # Exclude 3 | d so that the target count r=2/3 is off the fourth grid.
    total = 0
    for p in [10**9 + 7, 2**31 - 1]:
        for b in range(1, 17):
            for j0 in range(b):
                n1 = (p - j0) % b
                n0 = (j0 - n1) % b
                for d in range(1, 26):
                    if d % 3 == 0:
                        continue
                    s = 2 * d // 3
                    k = Fraction(2 * d, 3) - s
                    fourth = round_below(p * k, d * j0 - p * s, b * d)
                    h = fourth * pow(d, -1, p) % p
                    q = (h - j0) * pow(b, -1, p) % p
                    assert 0 < b * q < p - j0 and b * q + j0 == h
                    assert h % b == j0 and abs(3 * h - 2 * p) < 4 * b
                    third1 = round_below(Fraction(p, 3), n1, b)
                    third0 = h - third1
                    assert third0 % b == n0
                    assert 0 < third0 < p // 2 and 0 < third1 < p // 2
                    phase = (third0 + 2 * third1) * pow(b, -1, p) % p
                    assert min(phase, p - phase) < 4
                    total += 1
    print("collinear cuts with prescribed total residues", total)


if __name__ == "__main__":
    general_lift()
    collinear_lift()
