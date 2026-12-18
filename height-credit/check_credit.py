"""Finite checks for the strip estimates and the enlarged election."""

from fractions import Fraction as Q
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Enable assertions for the checks")


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def angles(q):
    for d in range(1, q + 1):
        for a in range(d):
            if gcd(a, d) == 1:
                yield Q(a, d)


def basis(A, rho, alpha):
    def transform(w):
        a, t = w
        return Q(a, A), (a * alpha - t) / rho

    def norm(w):
        return max(map(abs, transform(w)))

    # A vertical vector has length at least 1/rho.
    candidates = [(a, round(a * alpha)) for a in range(1, int(A / rho) + 1)]
    u = min(candidates, key=norm)
    length = norm(u)
    assert length < 1 / rho and gcd(*u) == 1
    v_first = (-pow(u[1], -1, u[0])) % u[0]
    v = (v_first, (1 + v_first * u[1]) // u[0])
    idx = max([0, 1], key=lambda j: abs(transform(u)[j]))
    shift = round(transform(v)[idx] / transform(u)[idx])
    v = tuple(a - shift * b for a, b in zip(v, u, strict=True))
    assert abs(transform(v)[idx]) <= length / 2
    assert det(u, v) == 1 and norm(v) >= length
    assert A * rho * length**2 <= 2
    return u, v, length


def strips():
    count = vectors = off = 0
    for alpha in angles(13):
        for rho in [Q(1, 3), Q(1, 9), Q(2, 11)]:
            for A in [1, Q(5, 2), 7, 11]:
                u, v, length = basis(A, rho, alpha)
                for T in [2, 5, 8]:
                    X = 3 * T / length
                    Y = 2 * A * rho * length * T
                    assert Y <= 4 * X / 3 and X * Y == 6 * A * rho * T**2
                    count += 1

                    for a in range(1, int(A * T) + 1):
                        j = int(a * alpha)
                        for t in range(j - int(rho * T), j + int(rho * T) + 2):
                            if abs(a * alpha - t) > rho * T:
                                continue
                            w = a, t
                            x, y = det(w, v), det(u, w)
                            assert abs(x) <= X and abs(y) <= Y
                            assert a == u[0] * x + v[0] * y
                            assert (y == 0) == (Q(t, a) == Q(u[1], u[0]))
                            vectors += 1
                            off += y != 0
    print(f"{count:,} strips, {vectors:,} vectors, {off:,} off the shortest line")


def products():
    primes = 2, 3, 5, 7, 11
    systems = entries = 0
    # Clear product denominators using p for each coefficient c_p=1/p.
    for u in range(1, 25):
        for v in range(-5, 6):
            if gcd(u, v) > 1:
                continue
            for X, Y in [(6, 2), (12, 9), (14, 18)]:
                exceptional = [p for p in primes if u % p == 0]
                ordinary = [p for p in primes if u % p != 0]
                norm_y = prod(exceptional)
                norm_x = prod(ordinary)
                total_y = total = 0
                bound_x = 2 * X * prod(1 + p * p for p in ordinary)
                bound_x += norm_x * prod(1 + p for p in ordinary)
                bound_y = 2 * Y * prod(1 + p * p for p in exceptional)
                for y in range(-Y, Y + 1):
                    if not y:
                        continue
                    fy = prod(p + (y % p == 0) for p in exceptional)
                    total_y += fy
                    total_x = 0
                    for x in range(-X, X + 1):
                        a = x * u + y * v
                        fx = prod(p + (a % p == 0) for p in ordinary)
                        assert fx * fy == prod(p + (a % p == 0) for p in primes)
                        total_x += fx
                        entries += 1
                    assert total_x * norm_x <= bound_x
                    total += fy * total_x
                assert total_y * norm_y <= bound_y
                assert total * norm_y * norm_x <= bound_y * bound_x
                systems += 1
    print(f"{systems:,} divisibility products, {entries:,} lattice pairs")


def elections():
    counts = [0, 0, 0]
    systems = centers = adjoined = 0
    for G in [6, 12, 18, 30]:
        L, B, rho = 2, G + 2, Q(3, 16)
        for b in [1, 2, 3]:
            A = Q(b * L * B, G)
            V = [v for v in range(3, b * L * B + 6) if (v * v + v) % 11 != 2]
            e = {v: G // gcd(G, v) for v in V}
            a = {v: v // gcd(G, v) for v in V}
            U0 = {v for v in V if v <= L * B and e[v] <= L}
            groups = {d: [v for v in V if v % d == 0] for d in range(1, max(V) + 1)}
            phi = {d: sum(gcd(n, d) == 1 for n in range(d)) for d in groups}
            # Compare numerator enumeration to the count by reduced denominators.
            tail = {}
            for w in V:
                tail[w] = sum(gcd(n, a[w]) ** 8 > e[w] ** 3 for n in range(w))
                assert tail[w] == sum(
                    phi[d]
                    for d in groups
                    if w % d == 0 and gcd(w // d, a[w]) ** 8 > e[w] ** 3
                )

            for theta in angles(15):
                u, v, length = basis(A, rho, G * theta)
                r = Q(u[1], G * u[0])
                S = {w for w in V if abs(w * theta - round(w * theta)) <= rho}
                T = {w for w in S if w * r == round(w * theta)}
                U = U0 | T
                adjoined += len(T - U0)
                outside = {w for w in S - T if w <= b * L * B}
                small = {w for w in outside if e[w] <= L**2}
                assert len(small) <= 108 * A * rho * L**6
                for w in outside:
                    point = (a[w], e[w] * round(w * theta))
                    assert det(u, point) != 0
                    assert abs(det(u, point)) <= 2 * A * rho * length * e[w]

                # We work in units of 2/N. Each d represents phi[d] centers.
                orig = sub = Q(0)
                extra = [Q(0)] * 3
                for d, rows in groups.items():
                    if not rows:
                        continue
                    centers += phi[d]
                    seen = [w for w in rows if w in S and w <= b * rows[0]]
                    if not seen:
                        orig += Q(phi[d], rows[0])
                    v = next((w for w in rows if w in U), None)
                    if v is None or any(w in T and w <= b * v for w in rows):
                        continue
                    cost = Q(phi[d], v)
                    sub += cost
                    if not seen:
                        continue
                    assert v in U0
                    w = seen[0]
                    assert w in outside and w <= b * v
                    if e[w] <= L**2:
                        group = 0
                    elif w**4 * L <= v**4:
                        group = 1
                    else:
                        group = 2
                        q = d // gcd(G, d)
                        for z in (w, v):
                            assert a[z] == q * gcd(z // d, a[z])
                        assert gcd(w // d, a[w]) ** 8 > e[w] ** 3
                    counts[group] += phi[d]
                    extra[group] += cost
                assert sub <= orig + sum(extra)
                assert extra[0] <= b * len(small)
                assert L * extra[1] ** 4 <= len(V) ** 4
                assert extra[2] <= b * sum(Q(tail[w], w) for w in outside - small)
                systems += 1
    assert all(counts)
    print(f"{systems:,} elections, {centers:,} centers, {adjoined:,} added speeds")
    print("newly charged centers by case", *counts)


if __name__ == "__main__":
    strips()
    products()
    elections()
