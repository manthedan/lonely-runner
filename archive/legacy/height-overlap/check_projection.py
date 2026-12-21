"""Check the projection comparison in exact units of 2/N."""

from collections import Counter
from fractions import Fraction as Q
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions for the checks")


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def law(s, A):
    counts = Counter({1: 1})
    for p in divisors(s):
        if len(divisors(p)) != 2:
            continue
        powers = []
        x = 1
        while x < (2 * A) ** 4:
            powers.append(gcd(x, s))
            x *= p
        updated = Counter()
        for d, n in counts.items():
            for y in powers:
                updated[d * y] += n
        counts = updated
    for q in divisors(s):
        if q <= A:
            mass = sum(n for d, n in counts.items() if d % q == 0)
            assert 4 * mass >= 3 * counts.total()
    return counts


def heights(M, speeds, chosen):
    # At center k/M store the integer length M/v for the winner v.
    out = []
    for k in range(M):
        v = next((s for s in speeds if k * s % M == 0), None)
        out.append(M // v if v in chosen else 0)
    return out


def orbit_values(f, g, step):
    M = len(f)
    index = gcd(M, step)
    size = M // index
    square = mixed = overlaps = 0
    for k in range(index):
        u = f[k::index]
        assert all(v == g[k] for v in g[k::index])
        # Integrate the radial profile by its level sets.
        sq = cross = 0
        for level in range(1, max(u) + 1):
            n = sum(a >= level for a in u)
            sq += n * n
            cross += n * (g[k] >= level)
        # The same square by integrating all pairs of translated intervals.
        assert sq == sum(min(a, b) for a in u for b in u)
        square += sq
        mixed += cross
        overlaps += sum(min(a, g[k]) for a in u)
    assert mixed == overlaps
    return Q(square, M * size), Q(mixed, M)


def replay():
    systems = projections = positive = outside = 0
    for c in (2, 3, 4, 6):
        M = 60 * c
        for s in divisors(60)[1:]:
            for n in divisors(c):
                if gcd(n, s) != 1:
                    continue
                r = Q(n, c * s)
                assert (r * c).denominator == s
                step = int(M * r)
                base = [u for u in divisors(60) if (u + s) % 7 != 1]
                U = [c * u for u in base]
                T = [u for u in divisors(M) if (r * u).denominator == 1 and u % c]
                for A in [1, 2, 3, 5]:
                    far = {v for v in U if (r * v).denominator > A}
                    if not far:
                        continue
                    others = sorted(set(U + T) - far)
                    f = heights(M, U, far)
                    divided = heights(60, base, {v // c for v in far})
                    assert f == divided * c
                    g = heights(M, others, set(others))
                    full = sum(min(a, b) for a, b in zip(f, g, strict=True))

                    distribution = law(s, A)
                    expected = energy = mass = Q(0)
                    for d, multiplicity in distribution.items():
                        chosen = [u for u in others if (u * r * d).denominator == 1]
                        witness = heights(M, chosen, set(chosen))
                        sq, mixed = orbit_values(f, witness, step * d)
                        other_sq, _ = orbit_values(divided, [0] * 60, step * d)
                        assert sq == other_sq
                        weight = Q(multiplicity, distribution.total())
                        expected += weight * mixed
                        energy += weight * sq
                        mass += weight * Q(sum(witness), M)
                        projections += 1
                    assert 3 * Q(full, M) <= 4 * expected
                    assert expected**2 <= energy * mass
                    systems += 1
                    positive += int(full > 0)
                    outside += int(bool(T) and full > 0)
    assert outside > 0
    print(f"{systems:,} systems, {projections:,} divisor projections")
    print(
        f"{positive:,} positive overlaps, {outside:,} with additional exterior speeds"
    )


if __name__ == "__main__":
    replay()
