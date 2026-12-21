"""Exact local tests for ray-colors.  All groups and index boxes are finite."""

from fractions import Fraction as F
from itertools import product
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Use assertions.")


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def cofactors(J):
    if len(J) == 1:
        a, b = J[0]
        return (-b, a)
    (a, b, c), (d, e, f) = J
    return (b * f - c * e, c * d - a * f, a * e - b * d)


def frames():
    tests = rows = unfold = 0
    for d, m in ((1, 2), (1, 3), (2, 2), (2, 3)):
        N = 6
        B = (F(1, 6),) if d == 1 else (F(1, 2), F(1, 3))
        for inc in product(range(-1, 2), repeat=d * (d + 1)):
            J = [
                tuple((i == l) + m * inc[i * (d + 1) + l] for l in range(d + 1))
                for i in range(d)
            ]
            c = cofactors(J)
            if gcd(*c) != 1:
                continue
            X = [tuple(x * a for x in row) for row, a in zip(J, B, strict=True)]
            assert all(N * y == x for x, y in zip(c, cofactors(X), strict=True))
            gram = [[dot(r, s) for r in J] for s in J]
            if d == 1:
                det = gram[0][0]
            else:
                det = gram[0][0] * gram[1][1] - gram[0][1] ** 2
            assert N ** (2 * d) * det == N ** (2 * (d + 1)) * sum(
                v * v for v in cofactors(X)
            )
            sols = [
                tuple((l == d) + m * coeff[l] for l in range(d + 1))
                for coeff in product(range(-3, 4), repeat=d + 1)
                if c[-1] + m * dot(c, coeff) == 1
            ]
            if not sols:
                continue
            n0 = sols[0]
            basis = (*J, n0)
            for n in sols:
                # expand by row replacement in the completed unimodular basis
                delta = tuple(x - y for x, y in zip(n, n0, strict=True))
                coords = []
                for idx in range(d + 1):
                    rows0 = list(basis)
                    rows0[idx] = delta
                    coords.append(dot(cofactors(rows0[:-1]), rows0[-1]))
                assert coords[-1] == 0
                assert all(q % m == 0 for q in coords)
                rows += 1
            tests += 1
            # Check the offset carry under theta -> theta + m*z.
            if tests % 9 == 1:
                H = tuple(m * (i + 1) for i in range(d))
                for x in product(range(4), repeat=d):
                    for z in product(range(-1, 2), repeat=d):
                        theta = tuple(F(u * m, 4) for u in x)
                        moved = tuple(a + m * i for a, i in zip(theta, z, strict=True))
                        assert dot(moved, H) == dot(theta, H) + m * dot(z, H)
                        for col in range(d + 1):
                            v = tuple(r[col] for r in J)
                            assert N * (dot(moved, v) + n0[col]) == N * (
                                dot(theta, v) + n0[col] + m * dot(z, v)
                            )
                        unfold += 1
    print(f"frames {tests}, row completions {rows}, shifted-phase tests {unfold}")


def encoding():
    # Small anisotropic box in two rows, signed radices and a prime scalar group.
    P = 10007
    radix = 101

    def enc(x):
        return (x[0] + radix * x[1]) % P

    inputs = list(product(range(-2, 3), range(-3, 4)))
    values = list(product(range(-7, 8), repeat=2))
    assert len({enc(x) for x in product(range(-30, 31), repeat=2)}) == 61**2
    tests = active = absorbed = 0
    for b in (1, 2, 3):
        for v in ((-3, 0), (0, 2), (1, 2), (-1, 3), (3, -2)):
            residue = 1
            R = {enc(x) for x in values if x[1] % 3 == residue}
            if 0 in v:
                i = 1 if not v[0] else 0
                # The column cutoff is entirely absorbed by the distinguished input.
                lookup = {tuple(v[i] * t for t in u) for u in inputs}
                R = {
                    enc(x)
                    for x in values
                    if x[1] % 3 == residue and tuple(b * t for t in x) in lookup
                }
            field = 0
            if 0 in v:
                for a in range(P):
                    if (a * pow(b, -1, P) * v[i]) % P in R:
                        field += len(inputs)
                absorbed += 1
            else:
                for a, c in product(map(enc, inputs), repeat=2):
                    field += int((pow(b, -1, P) * (a * v[0] + c * v[1])) % P in R)
            ordinary = 0
            for u, w in product(inputs, repeat=2):
                z = tuple(x * v[0] + y * v[1] for x, y in zip(u, w, strict=True))
                ordinary += int(
                    all(t % b == 0 and abs(t) <= 7 * b for t in z)
                    and z[1] // b % 3 == residue
                )
                tests += 1
            assert ordinary == field
            active += field
    print(
        f"encoding tests {tests}, accepted {active}, absorbed column families {absorbed}"
    )


def norms():
    count = 0
    for p in (3, 5, 7):
        for order in (2, 3, 4):
            funcs = [
                [(x * x + j * x + j * j + 19) % 3 - 1 for x in range(p)]
                for j in range(order)
            ]
            # Distinguish x.  Every y+jx form is nonparallel to x.
            for values in product((-1, 1), repeat=p):
                average = F(
                    sum(
                        values[x]
                        * prod(g[(y + j * x) % p] for j, g in enumerate(funcs))
                        for x, y in product(range(p), repeat=2)
                    ),
                    p * p,
                )

                def cubes(arr, l):
                    if l == 0:
                        return sum(arr)
                    return sum(
                        cubes(
                            [arr[x] * arr[(x + h) % len(arr)] for x in range(len(arr))],
                            l - 1,
                        )
                        for h in range(len(arr))
                    )

                bound = F(cubes(values, order), p ** (order + 1))
                assert abs(average) ** (2**order) <= bound
                count += 1
    print(f"exact Cauchy--Schwarz tests {count}")


def congruences():
    shifts = shears = lines = 0
    for p in (2, 3, 5, 7):
        for a, b in product(range(1, 15), repeat=2):
            if gcd(a, b) > 1:
                continue
            for u, v in product(range(p), repeat=2):
                for m in (1, p + 1):
                    num = sum(
                        (u + s * m * a) % p == (v + s * m * b) % p == 0
                        for s in range(p)
                    )
                    assert num == int((a * v - b * u) % p == 0)
                    shifts += 1
        # Two linear coordinates and one layer. A unit horizontal component
        # makes the transported row uniform among rows nonzero on the linear part.
        rows = [r for r in product(range(p), repeat=3) if r[:2] != (0, 0)]
        for u in product(range(p), repeat=3):
            if not any(u):
                continue
            ann = sum(dot(r, u) % p == 0 for r in rows)
            assert ann * p <= len(rows)
            shears += 1
        # Superlattice p-lines must reduce to a fixed primitive column.
        admitted = [(1, a, 0) for a in range(p)] + [(0, 1, 0)]
        for v in product(range(-3, 4), repeat=3):
            if gcd(*v) != 1:
                continue
            n = sum(
                any(
                    all((a - b * s) % p == 0 for a, b in zip(v, u, strict=True))
                    for s in range(1, p)
                )
                for u in admitted
            )
            assert n == int(v[2] % p == 0)
            assert n * p <= len(admitted)
            lines += 1
    print(f"lift congruences {shifts}, shear rows {shears}, line tests {lines}")


def partitions(n):
    if n == 0:
        yield ()
        return
    for x in partitions(n - 1):
        for k in range(2 + max(x, default=-1)):
            yield x + (k,)


def sixth():
    tests = 0
    for prime_labels in partitions(6):
        l = 1 + max(prime_labels)
        for forest in partitions(l):
            blocks = [forest[k] for k in prime_labels]
            if all(blocks.count(v) >= 2 for v in blocks):
                c = 1 + max(forest)
                assert c <= 3
                for n, Q in ((3, 4), (6, 10), (8, 8)):
                    assert n**l <= n**3 * Q ** (l - c)
                tests += 1
    print(f"sixth-moment collision partitions {tests}")


if __name__ == "__main__":
    frames()
    encoding()
    norms()
    congruences()
    sixth()
