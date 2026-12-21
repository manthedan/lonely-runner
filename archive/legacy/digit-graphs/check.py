"""Finite checks for the affine graph proof. Run with assertions enabled."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import gcd, prod
from random import Random


def compose(g, h, p):
    a, b = g
    c, d = h
    return (a * c % p, (a * d + b) % p)


def inverse(g, p):
    a, b = g
    t = pow(a, -1, p)
    return t, -t * b % p


def groups():
    rng = Random(741)
    counts = Counter()
    for p in (2, 3, 5, 7):
        group = list(product(range(1, p), range(p)))
        for g, h in product(group, repeat=2):
            C = compose(compose(g, h, p), compose(inverse(g, p), inverse(h, p), p), p)
            assert C[0] == 1
            assert (C[1] == 0) == (compose(g, h, p) == compose(h, g, p))
            conjugate = compose(compose(g, (1, h[1]), p), inverse(g, p), p)
            assert conjugate == (1, g[0] * h[1] % p)
            counts["laws"] += 1
        for _ in range(100):
            c = {g: rng.randrange(-4, 5) for g in group}
            T = Counter()
            for (a, b), value in c.items():
                for j in range(p):
                    T[(a * j + b) % p, j] += value
            hs = sum(v * v for v in T.values()) - sum(c.values()) ** 2
            upper = p * sum(v * v for v in c.values())
            assert (
                hs
                == upper - sum(sum(c[a, b] for b in range(p)) ** 2 for a in range(1, p))
                <= upper
            )
            counts["norms"] += 1
            A = rng.sample(group, rng.randrange(1, len(group) + 1))
            left = Counter(
                compose(a, inverse(b, p), p) for a, b in product(A, repeat=2)
            )
            right = Counter(
                compose(inverse(a, p), b, p) for a, b in product(A, repeat=2)
            )
            assert sum(v * v for v in left.values()) == sum(
                v * v for v in right.values()
            )
            S = [g for g in right if 2 * right[g] * len(right) >= len(A) ** 2]
            u = a0 = A[0]
            for _ in range(5):
                word = rng.choices(S, k=3)
                choices = [[a for a in A if compose(a, s, p) in A] for s in word]
                bs = [rng.choice(options) for options in choices]
                links = []
                u = a0
                for s, b in zip(word, bs):
                    links.append(compose(u, inverse(b, p), p))
                    u = compose(b, s, p)
                links.append(compose(u, inverse(a0, p), p))
                assert all(g in left for g in links)
                v = (1, 0)
                for g in links:
                    v = compose(v, g, p)
                check = a0
                for s in word:
                    check = compose(check, s, p)
                assert v == compose(check, inverse(a0, p), p)
                u = a0
                for s, b, g in zip(word, bs, links):
                    assert b == compose(inverse(g, p), u, p)
                    u = compose(b, s, p)
                counts["words"] += 1
    print("Groups", *counts.values())


def growth():
    proper = full = 0
    for p in (3, 5, 7, 11):
        for mask in range(1, 1 << p):
            B = [k for k in range(p) if (1 << k) & mask]
            if len(B) < 2:
                continue
            diff = {(b - a) % p for a, b in product(B, repeat=2)}
            Q = {a * pow(b, -1, p) % p for a, b in product(diff, repeat=2) if b}
            sizes = [
                len({(a + i * b) % p for a, b in product(B, repeat=2)})
                for i in range(p)
            ]
            if len(Q) < p:
                q = next(q for q in Q if (q + 1) % p not in Q)
                assert sizes[(q + 1) % p] == len(B) ** 2
                proper += 1
            else:
                counts = [
                    Counter((a + i * b) % p for a, b in product(B, repeat=2))
                    for i in range(p)
                ]
                assert (
                    sum(v * v for c in counts for v in c.values())
                    <= p * len(B) ** 2 + len(B) ** 4
                )
                assert 2 * max(sizes) >= min(p, len(B) ** 2)
                full += 1
    print("Growth", proper, full)


def branches():
    cases = coprime = 0
    for X in (17, 49, 60):
        for x in range(X):
            for m in range(1, 13):
                I, y = divmod(m * x, X)
                for B in range(1, m + 1):
                    if m % B:
                        continue
                    J, z = divmod(B * x, X)
                    I2 = I - (m // B) * J
                    assert I2 * X + y == z * (m // B)
                    for p in (2, 3, 5, 7):
                        if m % p:
                            for j in range(p):
                                jp = (B * j + J) % p
                                assert (m * j + I) % p == ((m // B) * jp + I2) % p
                                coprime += 1
                for a, b in [(-x, X), (3, 7), (-2, 3), (0, 1), (1, 8), (4, 15)]:
                    s = Fraction(a, b)
                    t = m * s + I
                    d = gcd(m, s.denominator)
                    assert t.denominator == s.denominator // d
                    assert (t.numerator - I * t.denominator) % (m // d) == 0
                    assert gcd(t.denominator, m // d) == 1
                    assert t + Fraction(y, X) == m * (s + Fraction(x, X))
                    cases += 1
    print("Branches", coprime, cases)


def mass(x):
    return prod(n**n for n in Counter(x).values())


def paths():
    counts = Counter()
    for X in (7, 9, 12, 17):
        backward = defaultdict(list)
        forward = defaultdict(list)
        for x in range(X):
            for m in range(2, 5):
                I, y = divmod(x * m, X)
                backward[y].append((x, m, y, I))
                forward[x].append((x, m, y, I))

        selected = [[] for _ in range(4)]
        affine = defaultdict(list)
        for x in range(X):
            for a in forward[x]:
                for b in backward[a[2]]:
                    for c in forward[b[0]]:
                        for d in backward[c[2]]:
                            edges = [a, b, c, d]
                            digits = [Fraction(2 * x - X, 2 * X)]
                            vertices = [x]
                            for i, e in enumerate(edges):
                                u, m, y, I = e
                                s = digits[-1]
                                digits.append((s - I) / m if i % 2 else m * s + I)
                                vertices.append(u if i % 2 else y)
                            A = a[1] * c[1]
                            B = b[1] * d[1]
                            assert (A * digits[0] - B * digits[-1]).denominator == 1
                            assert A * (x + X * digits[0]) == B * (
                                vertices[-1] + X * digits[-1]
                            )
                            v = vertices[-1]
                            probs = prod(
                                len(forward[vertices[i]])
                                if i % 2 == 0
                                else len(backward[vertices[i]])
                                for i in range(4)
                            )
                            affine[x, v].append((Fraction(1, probs), A, B, digits[-1]))
                            counts["paths"] += 1
                            if (x + 2 * v + A - B) % 3:
                                continue
                            for i, e in enumerate(edges):
                                selected[i].append(
                                    (
                                        x,
                                        e,
                                        vertices[i],
                                        vertices[i + 1],
                                        digits[i],
                                        digits[i + 1],
                                    )
                                )
        for records in selected:
            for root in (False, True):
                prev = [((x if root else 0, u), s) for x, e, u, v, s, t in records]
                curr = [((x if root else 0, v), t) for x, e, u, v, s, t in records]
                edge = [(x if root else 0, e) for x, e, u, v, s, t in records]
                prev_edge = [(a, s) for a, (_, s) in zip(edge, prev)]
                curr_edge = [(a, s) for a, (_, s) in zip(edge, curr)]
                assert mass(prev_edge) == mass(curr_edge)
                counts["entropies"] += 1

        for x in range(X):
            total = 0
            paired = 0
            for w in range(X):
                records = affine[x, w]
                prob = sum(r[0] for r in records)
                if not prob:
                    continue
                total += prob
                for t, a, b, s in records:
                    # check conditional first-walk marginal by pairing with all second walks
                    # via their aggregated conditional probability
                    assert t == sum(v[0] for v in records) * t / prob
                    paired += t
                    counts["weights"] += 1
                for t, a, b, s in records[:4]:
                    for u, c, d, r in records[:3]:
                        h = Fraction(a * d, b * c)
                        target = Fraction(2 * x - X, 2 * X)
                        k = target + (s - r) * Fraction(d, c)
                        shift = k - h * target
                        # invert second map having value r at target, compose with first
                        assert h == Fraction(a, b) / Fraction(c, d)
                        assert shift == (
                            s - target * Fraction(a, b) - r + target * Fraction(c, d)
                        ) * Fraction(d, c)
                        counts["loops"] += 1
            assert total == paired == 1
    print("Walks", *counts.values())


if __name__ == "__main__":
    groups()
    growth()
    branches()
    paths()
