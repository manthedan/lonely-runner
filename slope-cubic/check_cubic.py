"""Small integral checks for lifted characters, exact collisions and cubic losses."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("run with assertions enabled")


def eta(x):
    return x[0] + 2 * x[1]


def lifts():
    # B^{-top} has columns (C,0), (-2,1) in the dual coordinates.
    sizes = [(10, 2, 1), (12, 4, 2), (15, 3, 5), (18, 6, 3), (24, 6, 4)]
    characters = triples = nonzero = axial = 0
    for V, g, gamma in sizes:
        C, A = V // gamma, V // g
        assert C * gamma == A * g == V
        for ell in range(1, g + 1):
            if g % ell or gcd(ell, A) > 1:
                continue
            signed = defaultdict(list)
            third = defaultdict(list)
            for u, d, x in product(
                (-2, -1, 1, 2), range(1, 4), product(range(-1, 2), repeat=2)
            ):
                if gcd(d, A) > 1 or x == (0, 0):
                    continue
                p = ell * gamma * eta(x) * u
                for z in range(A):
                    residues = Counter(
                        (gamma * eta(x) * u * r) % V
                        for r in range(0, V, ell)
                        if (r * d - z) % A == 0
                    )
                    # A full coset of roots, with a fixed multiplicity.
                    step = gcd(p * A, V)
                    assert len(residues) * step == V
                    assert max(residues.values()) == min(residues.values())
                    assert len({r % step for r in residues}) == 1
                    if p % g == 0:
                        freq = (p // g * pow(ell * d, -1, A)) % A
                        assert residues == Counter({g * freq * z % V: g // ell})
                    else:
                        assert len(residues) > 1
                    characters += 1
                if p % g == 0:
                    t = Fraction(u, d)
                    item = t.numerator, t.denominator, x
                    third[freq].append(item)
                    if x[1]:
                        signed[freq].append(item)
            for i, j in product(signed, repeat=2):
                for terms in product(signed[i], signed[j], third[(-i - j) % A]):
                    c = [t[1] for t in terms]
                    m = lcm(*c)
                    coeff = [g * (m // b) * a for a, b, _ in terms]
                    y, z = (
                        sum(h * term[2][l] for h, term in zip(coeff, terms))
                        for l in range(2)
                    )
                    assert (y + 2 * z) % C == 0
                    triples += 1
                    if y or z:
                        nonzero += 1
                        axial += int(terms[2][2][1] == 0)
    assert axial and triples > nonzero
    return characters, triples, nonzero, axial


def collisions():
    n = count = 0
    for height, gamma in product((1, 2, 4), (1, 3, 4)):
        ratios = {
            Fraction(a, c)
            for a in range(-2 * height, 2 * height + 1)
            for c in range(1, 2 * gamma * height + 1)
            if a and max(abs(a) * gamma, c) >= gamma * height
        }
        for t, u in product(ratios, repeat=2):
            a, c = t.numerator, t.denominator
            k = u / t
            p, r = k.numerator, k.denominator
            if max(abs(p), r) > 12:
                continue
            alpha, beta = gcd(p, c), gcd(r, a)
            assert p * a == u.numerator * alpha * beta
            assert r * c == u.denominator * alpha * beta
            if abs(p) >= r:
                assert abs(a) * abs(p) <= 2 * height * alpha * beta
            else:
                assert c * r <= 2 * height * gamma * alpha * beta
            n += 1
        points = [x for x in product(range(-7, 8), range(-3, 4)) if x[1] != 0]
        for K in (1, 2, 3):
            directions = {
                (x // gcd(x, y), y // gcd(x, y)) for x, y in points if gcd(x, y) >= K
            }
            assert all(abs(x) * K <= 7 and abs(y) * K <= 3 for x, y in directions)
            count += len(directions)
    return n, count


def exponents():
    # Scale the exponent one to delta. Epsilon/2 equals 1/Delta.
    delta = 10
    tested = axial = 0
    for h in range(1, delta + 1):
        room = 3 * h - 2 * delta - 1
        for alpha in product(range(h + 1), repeat=3):
            largest = max(alpha)
            paid = sum(alpha) - largest
            for omega in range(room - paid + 1):
                B = paid + omega
                e = room - B
                for loss in product(range(omega + 1), repeat=3):
                    if sum(loss) > 2 * omega:
                        continue
                    b = [a + l for a, l in zip(alpha, loss)]
                    if max(b) > h:
                        continue
                    i, j, _ = sorted(range(3), key=b.__getitem__)
                    norms = []
                    for idx in (i, j):
                        s = b[idx]
                        q = h - s
                        assert s <= B and q > e
                        twice = max(
                            e + delta + 2 * s,
                            2 * (e + delta - q + s),
                            2 * (delta + s) - q,
                        )
                        assert twice <= 2 * (delta + s) - (B - s) - 1
                        norms.append(twice)
                    target = 2 * delta + B + largest - 1
                    assert sum(norms) <= 2 * target
                    tested += 1

                    for idx in (i, j):
                        k = max(set(range(3)) - {idx}, key=alpha.__getitem__)
                        updated = B + largest - alpha[k] - b[idx]
                        # Only realizable if the second private loss is nonnegative.
                        if updated < 0:
                            continue
                        assert updated <= B
                        assert e + delta + b[idx] + updated <= target
                        assert e + delta + b[idx] + delta - h + 2 * updated <= target
                        axial += 1
    return tested, axial


if __name__ == "__main__":
    print("lift characters / triples / nonzero / mixed axis", *lifts())
    print("ratio identities / direction tests", *collisions())
    print("rank estimates / axis estimates", *exponents())
