"""Finite three-edge and displacement checks for Python 3.10+."""

from itertools import permutations, product
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def height(i, j):
    return max(i, j) // gcd(i, j)


def determinants():
    # K=1 and z=g(offset+3j). The repeated B values exercise the
    # unchanged higher-column argument without any denominator separation.
    terms = []
    for perm in permutations(range(5)):
        sign = (-1) ** sum(a > b for i, a in enumerate(perm) for b in perm[i + 1 :])
        terms.append((sign, perm))

    def det(rows):
        result = 0
        for sign, perm in terms:
            for i, j in enumerate(perm):
                sign *= rows[i][j]
            result += sign
        return result

    tests = regular = 0
    for x, y, offset in product(range(2, 13), range(2, 13), range(5)):
        g = gcd(x, y)
        M = x // g
        initial, final = [], []
        for j, B in enumerate((1, 1, -2, -2, -2)):
            z = g * (offset + 3 * j)
            A = -B * (z // g) * pow(y // g, -1, M) % M + M * (1 + j * j)
            new = A * y + B * z
            assert new % x == 0
            initial.append([B, B * j, A, 1, j])
            final.append([B, B * j, new, 1, j])
        delta = det(initial)
        assert delta * y == det(final) and delta % M == 0
        tests += 1
        regular += bool(delta)
    assert regular
    print("determinants, nonsingular", tests, regular)


def paths():
    # Restrict parity to ensure both outcomes in the final gcd split.
    edges = walks = reduced = small = 0
    for x in range(3, 13):
        graph = {}
        incoming = {}
        for y, z, b, c in product(range(1, 8), range(1, 8), range(-3, 4), range(-3, 4)):
            if not b * c or c % 2 == 0 or b % 2 != y % 2 or len({x, y, z}) != 3:
                continue
            a, rem = divmod(-b * y - c * z, x)
            if rem or not a or gcd(a, b, c) > 1:
                continue
            assert x % gcd(b, c) == 0
            h = max(abs(a), abs(b), abs(c))
            assert height(x, y) <= 2 * h * min(height(x, z), height(y, z))
            u = gcd(x, z) // gcd(x, y, z)
            assert b % u == 0
            graph.setdefault(y, []).append((z, b, c))
            incoming.setdefault(z, []).append((y, b, c, abs(b) // u))
            edges += 1
        for y, neighbors in graph.items():

            def generate(neighbors=neighbors, incoming=incoming, graph=graph, x=x, y=y):
                for z, b1, c1 in neighbors:
                    for yp, b2, c2, C in incoming[z]:
                        for zp, b3, c3 in graph[yp]:
                            A, B = b1 * c2 * b3, c1 * b2 * c3
                            assert (A * y + B * zp) % x == 0
                            yield A, B, b1, b3, C

            D = 1
            for A, B, *_ in generate():
                D = lcm(D, abs(B) // gcd(A, B))
            for A, B, b1, b3, C in generate():
                assert A * D % B == 0 and b1 * b3 * x * D % C == 0
                residual = C // gcd(C, b1 * x * D)
                assert b3 % residual == 0
                walks += 1
                reduced += residual > 1
                small += C > 1 and residual == 1
    assert reduced and small
    print(
        "edges, three-step paths, nontrivial residuals, full gcd",
        edges,
        walks,
        reduced,
        small,
    )


def vectors():
    systems = nonzero = divided = 0
    for x, y, z in product(range(1, 10), repeat=3):
        g = gcd(x, y, z)
        for u, v, w in product(range(-2, 3), repeat=3):
            systems += 1
            a, b, c = y * w - z * v, z * u - x * w, x * v - y * u
            if a * b * c == 0:
                continue
            d = gcd(a, b, c)
            a, b, c = a // d, b // d, c // d
            assert a * x + b * y + c * z == a * u + b * v + c * w == 0
            assert (
                a % (gcd(y, z) // g)
                == b % (gcd(x, z) // g)
                == c % (gcd(x, y) // g)
                == 0
            )
            nonzero += 1
            divided += d > 1
    print("systems, three nonzero entries, removed gcds", systems, nonzero, divided)


if __name__ == "__main__":
    determinants()
    paths()
    vectors()
