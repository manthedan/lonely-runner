"""Small prime powers, nested hit covers and the integral test ideals."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd

if not __debug__:
    raise RuntimeError("Assertions required.")


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def generated(points, q):
    if not points:
        return {(0,) * 4}
    L = {(0,) * 4}
    for point in points:
        L = {
            tuple((x + c * y) % q for x, y in zip(prev, point))
            for prev in L
            for c in range(q)
        }
    return L


def nested(q):
    # Projective representatives in the two rank-two alphabets.
    lines = [(1, i) for i in range(q)] + [(i, 1) for i in range(q) if gcd(i, q) > 1]
    cols = [a + b for a, b in product(lines, repeat=2)]
    # Insert scalar multiples changing one of the two blocks, so the
    # generated module cannot in general be found from a single hit.
    sample = [
        (1, 0, 1, 0),
        (0, 1, 0, 1),
        (1, 0, -1 % q, 0),
        (1, 1, 1, 1),
        (1, 0, 2 % q, 0),
        (0, 1, 0, -1 % q),
        (1, 0, 1, 0),
        (1, 1, -1 % q, -1 % q),
    ]
    rows = cols
    all_targets = set(cols + sample)

    def hit(r, c):
        return dot(r[:2], c[:2]) % q == 0 and dot(r[2:], c[2:]) % q == 0

    count = 0
    for size in range(1, len(sample) + 1):
        prefixes = {}
        for row in rows:
            points = tuple(c for c in sample[:size] if hit(row, c))
            mod = generated(points, q)
            assert all(hit(row, x) for x in mod)
            assert any(
                generated(xx, q) == mod
                for j in range(3)
                for xx in combinations(points, j)
            )
            assert (
                sum(
                    x not in generated(points[:i] + points[i + 1 :], q)
                    for i, x in enumerate(points)
                )
                <= 2
            )
            trace = tuple(c for c in sample[:size] if c in mod)
            assert points == trace
            old = generated(tuple(c for c in sample[: size // 2] if c in mod), q)
            assert old <= mod
            assert prefixes.setdefault(frozenset(mod), old) == old
            diff = mod - old
            assert all(hit(row, c) for c in all_targets & diff)
            count += 1
        assert len(prefixes) <= 1 + size + comb(size, 2)
    return count


def powers():
    # Rows orthogonal to random columns in dimensions two and three.
    trials = 0
    for q in (4, 8, 9):
        vectors = [
            (1, 0, 1, 0, 0),
            (0, 1, 0, 1, 0),
            (1, 1, 0, 0, 1),
            (1, 2, 1, 2, 3),
            (1, 0, 2, 1, 0),
        ]
        for A, B in [
            ((1, 0), (1, 0, 0)),
            ((1, -1), (1, -1, 0)),
            ((1, 1), (1, 1, 1)),
            ((2, -1), (1, 1, -1)),
        ]:
            good = [
                c for c in vectors if not dot(A, c[:2]) % q and not dot(B, c[2:]) % q
            ]
            m = len(vectors)
            for k in range(1, 6):
                total = 0
                for positions in product(range(m), repeat=k):
                    base = [vectors[i] for i in positions[:-1] if vectors[i] in good]
                    last = vectors[positions[-1]]
                    if last not in good:
                        continue
                    relations = {
                        tuple(
                            sum(c * v[i] for c, v in zip(coeffs, base)) % q
                            for i in range(5)
                        )
                        for coeffs in product(range(q), repeat=len(base))
                    }
                    total += tuple(x % q for x in last) not in relations
                assert F(total, m**k) <= F(3, k)
                trials += 1
    return trials


def congruence():
    # These are homogeneous terms after separate changes of variables.
    checked = 0
    for p, a, L in product((2, 3, 5), (1, 2), (1, 2, 3, 4)):
        q = p**a
        mod = q**L
        for u, v in product(range(L + 2), repeat=2):
            for a0, b0 in product(range(-3, 4), repeat=2):
                coefficient = mod if u + v < L else 1
                term = coefficient * (a0 * q) ** u * (b0 * q) ** v
                assert term % mod == 0
                checked += 1
    return checked


def main():
    print("Module covers", sum(nested(q) for q in [4, 8, 9]))
    print("Leave-one-out tests", powers())
    print("Congruence checks", congruence())


if __name__ == "__main__":
    main()
