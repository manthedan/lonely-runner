"""Small integer tests for the auxiliary-prime and graph arguments."""

from collections import Counter, defaultdict
from itertools import permutations, product
from math import gcd


def restricted_pairs():
    systems = paired = diagonal = 0
    for b, c, t in [(3, 10, 7), (2, 15, -2), (5, 12, 6), (7, 18, 2)]:
        for prime in [2, 3, 5, 7, 11]:
            if gcd(b * c, prime) != 1:
                continue
            for h in range(1, c + 1):
                if c % h:
                    continue
                mod = c // h
                xs = [x for x in range(-31, 32) if gcd(t + b * x, c) == h]
                u = {x: (t + b * x) // h % mod for x in xs}
                assert all(gcd(y, mod) == 1 for y in u.values())
                for x, y in permutations(xs, 2):
                    same = (x - y) % (c * prime) == 0
                    assert same == (u[x] == u[y] and (x - y) % prime == 0)
                scales = [p for p in range(1, 13) if gcd(p, prime * mod) == 1]
                profiles = {}
                for p in scales:
                    inv = pow(p, -1, mod)
                    profile = Counter(
                        ((x - y) // (prime * p), u[x] * inv % mod, u[y] * inv % mod)
                        for x, y in permutations(xs, 2)
                        if (x - y) % (prime * p) == 0
                    )
                    profiles[p] = profile
                    assert all(
                        profile[-w, s, r] == n for (w, r, s), n in profile.items()
                    )

                for p, q in product(scales, repeat=2):
                    if gcd(p, q) != 1:
                        continue
                    original = Counter()
                    projected = Counter()
                    companions = {}
                    for x, y in product(xs, repeat=2):
                        num = q * (t + b * x) - p * (t + b * y)
                        assert (num % c == 0) == ((q * u[x] - p * u[y]) % mod == 0)
                        if num % c:
                            continue
                        key = num // c
                        original[key] += 1
                        cell = key, x % prime
                        projected[cell] += 1
                        assert companions.setdefault(cell, y % prime) == y % prime
                    unrestricted = sum(n**2 for n in original.values())
                    count = sum(n**2 for n in projected.values())
                    assert unrestricted <= prime * count
                    overlaps = sum(
                        n * profiles[q][key] for key, n in profiles[p].items()
                    )
                    assert count == overlaps + sum(original.values())
                    systems += 1
                    paired += overlaps
                    diagonal += sum(original.values())

    # If p=prime then q(x1-x2)=p(y1-y2) no longer transfers the congruence.
    for prime in [2, 3, 5, 7, 11]:
        p, q = prime, 1
        x1, x2, y1, y2 = prime, 0, 1, 0
        assert q * (x1 - x2) == p * (y1 - y2)
        assert (x1 - x2) % prime == 0 and (y1 - y2) % prime != 0
    assert paired and diagonal
    print("restricted systems", systems, "paired", paired, "diagonal", diagonal)


def common_step():
    total = [0, 0]
    for mod, prime in [(5, 7), (7, 5), (25, 11), (35, 13)]:
        for rank in [1, 2]:
            groups = defaultdict(lambda: defaultdict(list))
            for a in range(2 * mod + 1, 2 * mod + 40):
                if gcd(a, mod) > 1:
                    continue
                for r in range(1, 13):
                    if rank == 1:
                        if a % r:
                            continue
                        p = a + 2 * mod, a - 2 * mod, a // r, a // r
                        w = 1, 1, -r, -r
                        start = 3 * a
                    else:
                        p = a, a + mod, a + mod * (r + 1), a + mod * r
                        w = 1, -1, 1, -1
                        start = 2 * a
                    assert sum(j * k for j, k in zip(w, p)) == 0
                    for tick in range(prime):
                        xs = [mod * tick + prime * start]
                        for j, k in zip(w, p):
                            xs.append(xs[-1] - prime * j * k)
                        assert xs[0] == xs[-1] and len(set(xs)) == 4
                        assert all(gcd(x, mod) == 1 for x in xs)
                        types = tuple(
                            (j, x * pow(k, -1, mod) % mod, y * pow(k, -1, mod) % mod)
                            for j, k, x, y in zip(w, p, xs, xs[1:])
                        )
                        assert all(
                            (types[i][2] * p[i] - types[j][1] * p[j]) % mod == 0
                            for i in range(4)
                            for j in [(i + 1) % 4]
                        )
                        if rank == 1:
                            step = gcd(p[2], p[3])
                            assert (
                                p[2] == p[3] and (xs[0] - xs[2]) % (prime * step) == 0
                            )
                            tag = step
                        else:
                            step = abs(w[2])
                            tag = 0
                        key = types[:2], p[:2], tag
                        groups[key][xs[0] % prime].append((xs, step))
                        total[rank - 1] += 1
            for classes in groups.values():
                assert len(classes) == prime
                assert len({s for group in classes.values() for _, s in group}) == 1
                for group in classes.values():
                    triples = {tuple(xs[:3]) for xs, _ in group}
                    assert len(triples) == 1
                    assert all((xs[3] - xs[2]) % (prime * s) == 0 for xs, s in group)
                    if rank == 2:
                        assert len({xs[3] for xs, _ in group}) == 12
    print("projection ranks 1 and 2", *total)


def differences():
    total = graphs = 0
    for points in [range(11), [0, 3, 4, 6, 11, 12, 13, 16, 24, 40, 60]]:
        for steps in [(2, 3), (2, 5, 7), (3, 5, 11, 13)]:
            for high in range(1, 9):
                ds = {s * j for s in steps for j in range(1, high + 1)}
                edges = {(x, y) for x, y in product(points, repeat=2) if y - x in ds}
                capacities = Counter()
                for (x, y), (u, v) in product(edges, repeat=2):
                    if (u, y) not in edges or (x, v) not in edges:
                        continue
                    key = y - x, v - u, y - u, v - x
                    assert key[0] + key[1] == key[2] + key[3]
                    capacities[key] += 1
                sums = Counter(x + y for x, y in product(ds, repeat=2))
                energy = sum(n**2 for n in sums.values())
                assert max(capacities.values(), default=0) <= len(points)
                walks = sum(capacities.values())
                assert len(edges) ** 4 <= len(points) ** 4 * walks
                assert walks <= len(points) * energy
                graphs += 1
                total += walks
    print("graphs", graphs, "walks", total)


if __name__ == "__main__":
    restricted_pairs()
    common_step()
    differences()
