"""Exact tests for the horizontal character, basis indices and Fourier weights."""

from itertools import product
from math import gcd, prod
from random import Random


def area(u, v):
    return u[0] * v[1] - u[1] * v[0]


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def det(matrix):
    if not matrix:
        return 1
    return sum(
        (-1) ** i * x * det([row[:i] + row[i + 1 :] for row in matrix[1:]])
        for i, x in enumerate(matrix[0])
    )


def combine(columns, j):
    return tuple(dot(k, j) for k in zip(*columns, strict=True))


def check_basis(C, numerator, delta, kernel):
    d = len(C)
    chi = [numerator(c) for c in C]
    d0 = gcd(delta, *chi)
    q = delta // d0
    # Enumerate the congruence kernel modulo q before using its predicted index.
    cells = [
        j for j in product(range(q), repeat=d) if numerator(combine(C, j)) % delta == 0
    ]
    assert len(cells) * q == q**d
    for j in cells:
        r = combine(C, j)
        assert dot(j, chi) % delta == 0
        assert kernel(r)
    # Find a triangular basis by the smallest positive entry in each position.
    basis = []
    for i in range(d):
        best = min(
            (j for j in cells if j[i] and not any(j[i + 1 :])),
            key=lambda j: j[i],
            default=tuple(q if k == i else 0 for k in range(d)),
        )
        basis.append(best)
    assert det(basis) == q
    tests = 0
    for i in range(d):
        for j in cells:
            new = basis[:i] + [j] + basis[i + 1 :]
            index = abs(det(new))
            assert index % q == 0
            generates = index != 0 and all(
                det(new[:k] + [basis[i]] + new[k + 1 :]) % index == 0 for k in range(d)
            )
            assert generates == (q < 2 * index < 3 * q)
            tests += 1
    return tests


def check_fejer(C, lengths):
    """Compute the constant Fourier coefficient of a product exactly."""
    freq = {(0, 0): 1}
    for v, s in zip(C, lengths, strict=True):
        nxt = {}
        for (x, y), n in freq.items():
            for i in range(1 - s, s):
                key = x + i * v[0], y + i * v[1]
                nxt[key] = nxt.get(key, 0) + n * (s - abs(i))
        freq = nxt
    relation = any(
        any(j) and combine(C, j) == (0, 0)
        for j in product(*(range(1 - s, s) for s in lengths))
    )
    assert (freq[0, 0] == prod(lengths)) == (not relation)
    return int(relation)


def trial(rng, d):
    def point():
        return tuple(rng.randint(-3, 3) for _ in range(2))

    u, v, w = point(), point(), point()
    m = [rng.randint(-10, 10) for _ in range(3)]
    delta = abs(area(u, v))
    minors = area(v, w), area(w, u), area(u, v)
    level = dot(m, minors)
    if not level or not all(minors):
        return None
    D = gcd(*minors)
    assert level % D == 0

    def coords(b):
        return area(b, v), area(u, b)

    def numerator(b):
        return dot(m[:2], coords(b))

    quotient = {
        tuple(x % delta for x in coords(b)) for b in product(range(delta), repeat=2)
    }
    assert len(quotient) == delta
    ker = [r for r in quotient if dot(m[:2], r) % delta == 0]
    order = delta // gcd(delta, numerator(w))
    assert order * gcd(delta // D, level // D) == delta // D
    assert order * len(ker) <= delta and len(ker) <= abs(level)

    def kernel(b):
        return all(len(ker) * a % delta == 0 for a in coords(b))

    C = [point() for _ in range(d)]
    tests = check_basis(C, numerator, delta, kernel)
    witness = check_fejer(C, [rng.randint(2, 5) for _ in range(d)])
    return tests, witness


def main():
    rng = Random(113355)
    total = tests = witness = 0
    for d in range(1, 4):
        for _ in range(300):
            result = trial(rng, d)
            if result is not None:
                total += 1
                tests += result[0]
                witness += result[1]
    print(f"{total} character and lattice tests, {tests} basis replacements")
    print(f"{total} Fourier constants, {witness} with a short relation")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    main()
