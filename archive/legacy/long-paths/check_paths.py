"""Finite checks for factor removal, alternating paths and popular differences."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import gcd, prod
from random import Random


def divisors(n):
    return [j for j in range(1, abs(n) + 1) if n % j == 0]


def relation(x, y, z):
    for a in range(1, 8):
        for b in range(-7, 8):
            if b == 0 or a * x + b * y == 0 or (a * x + b * y) % z:
                continue
            c = -(a * x + b * y) // z
            if abs(c) <= 7 and gcd(a, b, c) == 1:
                return a, b, c
    return None


def edges():
    graph = defaultdict(list)
    count = 0
    for x in range(2, 45):
        for y in range(1, 23):
            for z in range(1, 23):
                if len({x, y, z}) < 3:
                    continue
                abc = relation(x, y, z)
                if abc is None:
                    continue
                a, b, c = abc
                g = gcd(x, y, z)
                u, v, w = (gcd(y, z) // g, gcd(x, z) // g, gcd(x, y) // g)
                assert gcd(u, v) == gcd(u, w) == gcd(v, w) == 1
                assert a % u == b % v == c % w == 0
                A, B, C = a // u, b // v, c // w
                X, Y, Z = x // (g * v * w), y // (g * u * w), z // (g * u * v)
                assert A * X + B * Y + C * Z == 0
                assert x == X * g * v * w and y == Y * g * u * w and z == Z * g * u * v
                m, n = x // gcd(x, y), x // gcd(x, z)
                assert gcd(m, n) == X and m == X * v and n == X * w
                assert gcd(B, C) in divisors(X)
                count += 1
                for f in divisors(B):
                    for h in divisors(C):
                        for orient, l, r, s, t, i, j, old, new in (
                            (0, y, z, B // f, C // h, f, h, Y, Z),
                            (1, z, y, C // h, B // f, h, f, Z, Y),
                        ):
                            rhs = -s * i * old
                            d = gcd(t, X)
                            assert rhs % d == 0
                            residue = (rhs // d) * pow(t // d, -1, X // d) % (X // d)
                            assert j * new % (X // d) == residue
                            assert j in divisors(j * new)
                            graph[(x, orient, l, i)].append(
                                ((x, 1 - orient, r, j), s, t)
                            )
    return graph, count


def check_path(graph, start, length, generator):
    x, _, y, f = start
    path = [start]
    top = []
    bottom = []
    common = 1
    previous = 1
    expected_modulus = x // gcd(x, y)
    loss = 1
    for i in range(length):
        key, s, t = generator.choice(graph[path[-1]])
        left, right = path[-1][2], key[2]
        g = gcd(x, left, right)
        loss *= gcd(x, right) // g
        path.append(key)
        expected_modulus = gcd(expected_modulus, x // gcd(x, right))
        assert x // gcd(x, y) <= loss * expected_modulus
        top.append(s)
        bottom.append(t)
        common *= gcd(s, t) * gcd(s, previous) * gcd(t, previous)
        previous *= s * t
    S, T = prod(top), prod(bottom)
    assert common % gcd(S, T) == 0
    inner = prod(k[3] for k in path[1:-1])
    m = expected_modulus // gcd(expected_modulus, inner)
    z, h = path[-1][2:]
    assert (S * f * (y // gcd(x, y)) - T * h * (z // gcd(x, z))) % m == 0
    return m > 1, length


def check_graph(points):
    n = len(points)
    diffs = Counter(x - y for x in points for y in points)
    energy = sum(r * r for r in diffs.values())
    rho = Fraction(energy, 2 * n**3)
    allowed = {s for s, c in diffs.items() if c >= rho * n}
    graph = {x: {y for y in points if x - y in allowed} for x in points}
    assert sum(map(len, graph.values())) >= rho * n * n
    cutoff = rho * rho * n / 100
    bad = {(x, y) for x in points for y in points if len(graph[x] & graph[y]) < cutoff}

    def score(a):
        return len(a) ** 2 - 50 * sum((x, y) in bad for x in a for y in a)

    A = max(graph.values(), key=score)
    assert score(A) >= rho * rho * n * n / 2
    U = {x for x in A if 4 * sum((x, y) in bad for y in A) <= len(A)}
    assert 10 * len(U) >= 9 * len(A)
    assert all(
        2 * sum((x, z) not in bad and (y, z) not in bad for z in A) >= len(A)
        for x in U
        for y in U
    )
    walk_count = len({x - y for x in U for y in U}) * len(A) * cutoff**2 / 2
    assert walk_count <= len(allowed) ** 4


def main():
    graph, count = edges()
    seed = Random(70247)
    keys = sorted(graph)
    paths = 20000
    nontrivial = total = 0
    for _ in range(paths):
        congruence, length = check_path(
            graph, seed.choice(keys), 2 * seed.randint(1, 6), seed
        )
        nontrivial += congruence
        total += length
    assert nontrivial > 2000
    graphs = 0
    for j in range(1, 11):
        for A in combinations(range(10), j):
            check_graph(A)
            graphs += 1
    print(
        f"{count} normalized relations, {paths} paths ({total} steps), "
        f"{nontrivial} nontrivial moduli, {graphs} difference graphs"
    )


if __name__ == "__main__":
    main()
