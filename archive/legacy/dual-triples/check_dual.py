"""Exact finite checks of the short-frequency count in dual.md."""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import gcd, prod


def centered(x, q):
    return (x + q // 2) % q - q // 2


def at_index(p, x):
    a, b = x
    assert a % p
    return b * pow(a, -1, p) % p


def check_index():
    # For any h modulo Q, each of the Q residue vectors is attained
    # equally often as x varies. Compare every character with the kernel.
    primes = (2, 3, 5)
    q = prod(primes)
    t = (0, 1, -1)
    b = (1, 2, 4)
    cells = defaultdict(list)
    for a, c in product(range(q), repeat=2):
        cells[tuple((c - bi * a) % p for bi, p in zip(b, primes))].append((a, c))
    assert len(cells) == q and all(len(s) == q for s in cells.values())
    characters = set()
    for e in product(*(range(p) for p in primes)):
        terms = [ei * (q // p) for ei, p in zip(e, primes)]
        u = (-sum(bi * z for bi, z in zip(b, terms)) % q, sum(terms) % q)
        v = (
            -sum(i * bi * z for i, bi, z in zip(t, b, terms)) % q,
            sum(i * z for i, z in zip(t, terms)) % q,
        )
        characters.add((u, v))
    assert len(characters) == q and len({a for a, _ in characters}) == q
    total = 0
    for r, s in product(range(q), repeat=2):
        target = tuple(i * (bi * r - s) % p for i, bi, p in zip(t, b, primes))
        for a, c in cells[target]:
            for (u, v), (w, z) in characters:
                assert (u * a + v * c + w * r + z * s) % q == 0
                total += 1
    print("index, kernel points, trivial evaluations", q, q**3, total)


def verify():
    # Lambda = Z^2/S. Store primal coordinates multiplied by S and
    # dual coordinates multiplied by Q/S. Use a wider square than in
    # the proof, 2/9 in the max norm, which still has 4 delta < 1.
    scale = 5
    shell = [
        (a, c)
        for a in range(1, scale + 1)
        for c in range(-scale, scale + 1)
        if 2 * max(a, abs(c)) >= scale and gcd(a, c) == 1
    ]
    primes = (5, 7, 11, 13, 17, 19)
    lines = defaultdict(list)
    for p in primes:
        for pt in shell:
            if pt[0] % p:
                lines[p, at_index(p, pt)].append(pt)
    missing = nontrivial = total = full = coincidences = short = full_short = (
        incidences
    ) = 0
    largest = 0
    for first, second in ((5, 7), (7, 11)):
        pairs = [
            (a, c)
            for a in range(first)
            for c in range(second)
            if len(lines[first, a]) >= 2
            and len(lines[second, c]) >= 2
            and set(lines[first, a]).intersection(lines[second, c])
        ]
        for b1, b2 in pairs[:6]:
            for t2, t3 in ((2, 1), (3, -1), (4, 3), (3, 2)):
                t = (0, t2, t3)
                clusters = defaultdict(dict)
                residues = {}
                offsets = {}
                for p3 in primes:
                    if p3 <= second:
                        continue
                    p = (first, second, p3)
                    q = prod(p)
                    for b3 in range(p3):
                        if len(lines[p3, b3]) < 2:
                            continue
                        b = (b1, b2, b3)
                        first_sum = set()
                        unique = {}
                        for e1, e2, e3 in product(
                            range(first), range(second), range(p3)
                        ):
                            total += 1
                            a1 = e1 * (q // first)
                            a2 = e2 * (q // second)
                            a3 = e3 * (q // p3)
                            u = centered(-a1 * b1 - a2 * b2 - a3 * b3, q)
                            v = centered(a1 + a2 + a3, q)
                            assert (u, v) not in first_sum
                            first_sum.add((u, v))
                            if 9 * scale * max(abs(u), abs(v)) > 2 * q:
                                continue
                            w = centered(-t2 * a2 * b2 - t3 * a3 * b3, q)
                            z = centered(t2 * a2 + t3 * a3, q)
                            if 9 * scale * max(abs(w), abs(z)) <= 4 * q:
                                short += 1
                                full_short += 0 not in (e1, e2, e3)
                            e = (e1, e2, e3)
                            if 0 in e:
                                for k in range(3):
                                    if e[k]:
                                        continue
                                    i, j = [r for r in range(3) if r != k]
                                    a, c = w - t[j] * u, z - t[j] * v
                                    assert (a + b[i] * c) % q == 0
                                    assert (
                                        c - (t[i] - t[j]) * e[i] * (q // p[i])
                                    ) % q == 0
                                    key = k, a, c
                                    assert key not in unique
                                    unique[key] = e
                                    missing += 1
                                    nontrivial += any(e)
                                continue
                            full += 1
                            # Rotated m times S, with both index tests.
                            assert (w - t3 * u) % p3 == (z - t3 * v) % p3 == 0
                            m = (t3 * v - z) // p3, (w - t3 * u) // p3
                            assert (m[1] - b1 * m[0]) % first == 0
                            assert (m[1] - b2 * m[0]) % second == 0
                            assert residues.setdefault(m, (e1, e2)) == (e1, e2)
                            # Keep the point w of section 4 in units of S.
                            x = u + a1 * b1 + a2 * b2
                            y = v - a1 - a2
                            pt = Fraction(x, q), Fraction(y, q)
                            assert pt not in clusters[m]
                            clusters[m][pt] = p3, b3
                            assert pt[1].denominator == p3
                            assert (x + b3 * y) % q == 0
                            for a, c in lines[p3, b3]:
                                n, r = divmod(a * x + c * y, q)
                                assert r == 0 and offsets.setdefault((m, a, c), n) == n
                                incidences += 1
                        assert len(first_sum) == q
                for family in clusters.values():
                    largest = max(largest, len(family))
                    coincidences += len(family) > 1
                    assert len(set(family.values())) == len(family)
    assert nontrivial and full and coincidences and full_short
    print("residues, missing checks, nontrivial missing", total, missing, nontrivial)
    print(
        "full, repeated clusters, largest cluster, incidences",
        full,
        coincidences,
        largest,
        incidences,
    )
    print("in the two test squares, including full", short, full_short)


if __name__ == "__main__":
    check_index()
    verify()
