"""Exact tests of the time caps, endpoint arithmetic and valuation cuts."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import pairwise, permutations, product
from math import gcd, prod


def require(ok, state=None):
    if not ok:
        raise AssertionError(state)


def mixed():
    segments = mixed_count = peak = examples = 0
    for N, K, labels in (
        (19, 7, list(range(2, 26, 2)) + list(range(245, 259, 2))),
        (12, 4, [6, 21, 42, 63, 84, 105, 106, 109, 115, 119, 120, 140]),
        (15, 5, [210, 20, 45, 96, 108, 150, 100, 153, 25, 50, 75, 175, 200, 225, 240]),
    ):
        require(len(labels) <= N)
        events = defaultdict(list)
        for v in labels:
            for n in range(v + 1):
                events[max(F(N * n - 1, N * v), 0)].append((v, n))
                events[min(F(N * n + 1, N * v), 1)].append((v, None))
        points = sorted(events)
        hits = {}
        merged = defaultdict(F)
        for t, u in pairwise(points):
            for v, n in events[t]:
                if n is None:
                    del hits[v]
                else:
                    hits[v] = n
            segments += 1
            centers = {v: F(n, v) % 1 for v, n in hits.items()}
            selected = {}
            for v in sorted(hits, reverse=True):
                selected[centers[v]] = v
            X = len(selected)
            if X < 3:
                continue
            totals = defaultdict(F)
            for x, y, z in permutations(hits, 3):
                row = (x, y, z)
                if len({centers[v] for v in row}) < 3:
                    continue
                bad = [i for i, v in enumerate(row) if selected[centers[v]] != v]
                if len(bad) > 1:
                    continue
                pat = bad[0] if bad else -1
                if bad and gcd(row[pat], hits[row[pat]]) > K:
                    continue
                score = min(F(2 if bad else 8, X - 2), 1)
                mixed_count += bool(bad)
                G = gcd(x, y, z)
                A = tuple(
                    (a * hits[b] - b * hits[a]) // G
                    for a, b in ((y, z), (z, x), (x, y))
                )
                coeff = tuple(a // gcd(*A) for a in A)
                require(sum(a * v for a, v in zip(coeff, row)) == 0)
                require(sum(a * hits[v] for a, v in zip(coeff, row)) == 0)
                for i, j, l in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
                    v, w = row[i], row[j]
                    d = abs(v * hits[w] - w * hits[v]) // gcd(v, w)
                    ul = gcd(v, w) // G
                    require(coeff[l] % ul == 0 and d == abs(coeff[l] // ul) * gcd(*A))
                    key = pat, l, v, w, d
                    totals[key] += score
            for key, mass in totals.items():
                pat, l, v, w, d = key
                cap = 8 if pat == -1 else 2 * K if pat == l else 2
                require(mass <= cap)
                if pat == l:
                    peak = max(peak, mass)
                merged[key] += mass * (u - t)
        for (pat, l, v, w, d), mass in merged.items():
            R = F(max(v, w), N * gcd(v, w))
            cap = 8 if pat == -1 else 2 * K if pat == l else 2
            require(1 <= d <= 2 * R and mass <= 4 * cap / (N**2 * R))
            examples += 1
    require(peak > 2)
    print(
        f"{segments} exact time cells, {mixed_count} mixed hits, {examples} displacement charges, RR mixed peak {peak}"
    )


def val(n, p):
    i = 0
    while n % p == 0:
        n //= p
        i += 1
    return i


def divisors(n):
    n = abs(n)
    return [d for d in range(1, n + 1) if n % d == 0]


def paths():
    D, Q = 720, 2**281 * 3**117 * 1009
    x = D * Q
    left = [(3, 2), (5, 4), (-8, 1), (4, 9), (7, 12)]
    right = [(2, 5), (6, 1), (-1, 17), (-4, 15), (7, 25)]
    edges = defaultdict(list)
    loads = defaultdict(F)
    vertices = set()
    patterns = set()
    for i, (a, b) in enumerate(left):
        for j, (s, t) in enumerate(right):
            y, z = a * D + b * Q, s * D + t * Q
            A = a * t - s * b, D * s, -D * a
            A = tuple(e // gcd(*A) for e in A)
            require(all(A) and sum(c * v for c, v in zip(A, (x, y, z))) == 0)
            G = gcd(x, y, z)
            U = gcd(y, z) // G, gcd(x, z) // G, gcd(x, y) // G
            patterns.add(U)
            _ap, bp, cp = (e // u for e, u in zip(A, U))
            X = x // (G * U[1] * U[2])
            require(X % gcd(bp, cp) == 0)
            require((bp * (y // gcd(x, y)) + cp * (z // gcd(x, z))) % X == 0)
            Fy = gcd(bp, 3 if j == 2 else 6)
            Fz = gcd(cp, 4 if i == 2 else 6)
            weight = F(1 + ((i + 2 * j) % 4), 4 * max(map(abs, A)))
            for start, end, B, C in [
                ((y, Fy), (z, Fz), bp, cp),
                ((z, Fz), (y, Fy), cp, bp),
            ]:
                vertices.add(start)
                edges[start].append((end, B // start[1], C // end[1], weight))
                for d in divisors(C):
                    loads[start[0], d] += weight
    modulus = gcd(*(x // gcd(x, v) for v, _ in vertices))
    cap = max(d * mass for (_, d), mass in loads.items())
    require(len(patterns) > 1 and len(vertices) > len(left) + len(right))
    npaths = lists = collisions = nonunit = 0

    def twisted(c):
        return c[1] * (c[0] // gcd(c[0], x))

    for start in vertices:
        state = {(start, (), 1, 1): F(1)}
        for step in range(6):
            new = defaultdict(F)
            for (cur, history, S, inner), wt in state.items():
                for nxt, depart, arrive, mass in edges[cur]:
                    new[
                        nxt,
                        history + (arrive,),
                        S * depart,
                        inner * (cur[1] if step else 1),
                    ] += wt * mass
            state = new
        aggregated = defaultdict(F)
        ratios = defaultdict(set)
        for (end, history, S, inner), mass in state.items():
            R = prod(history)
            aggregated[history] += mass
            ratios[end].add(F(S, R))
            require(inner * (S * twisted(start) - R * twisted(end)) % modulus == 0)
            nonunit += gcd(inner * start[1], modulus) > 1
        require(all(len(rs) == 1 for rs in ratios.values()))
        for history, mass in aggregated.items():
            require(mass * abs(prod(history)) <= cap**6)
        npaths += len(state)
        lists += len(aggregated)
        collisions += len(state) - len(aggregated)
    require(nonunit and collisions)
    print(
        f"{npaths} six-step states, {lists} distinct arrival lists, {collisions} collisions, {nonunit} nonunit products"
    )


def valuation_cuts():
    xs = [8, 75, 147, 243, 110]
    ys = [10, 14, 99, 169]
    zs = [45, 70, 81]
    roles = (xs, ys, zs)
    N = max(map(len, roles))
    triples = []
    projections = defaultdict(F)
    degrees = defaultdict(F)
    vertices = [(i, v) for i, row in enumerate(roles) for v in row]
    pos = {key: i for i, key in enumerate(vertices)}
    for x, y, z in product(xs, ys, zs):
        s, t = 1 + (x * y + z) % 3, 2 + (x + y + 3 * z) % 2
        A = s * z, t * z, -(s * x + t * y)
        A = tuple(e // gcd(*A) for e in A)
        row = x, y, z
        mass = F(6 + (x + y + z) % 2, 28)
        mask = sum(1 << pos[i, v] for i, v in enumerate(row))
        U = tuple(gcd(row[i - 2], row[i - 1]) // gcd(*row) for i in range(3))
        B = tuple(a // u for a, u in zip(A, U))
        triples.append((row, A, U, mass, mask))
        for i, v in enumerate(row):
            j, l = (i + 1) % 3, (i + 2) % 3
            projections[i, row[j], row[l]] += mass
            degrees[i, v] += mass
            require((A[j] * row[j] + A[l] * row[l]) % B[i] == 0)
            require(-(A[j] * row[j] + A[l] * row[l]) // (B[i] * U[i]) == v)
            require(
                gcd(A[j], A[l]) == gcd(gcd(B[j], v) * gcd(B[l], v), gcd(A[j], A[l]))
            )
    require(all(m > 1 if i == 0 else m <= 1 for (i, _, _), m in projections.items()))
    M = sum(t[3] for t in triples)
    n = len(vertices)
    delta = min(
        sum(mass for *_, mass, mask in triples if 0 < mask & cut < mask)
        / (N * min(cut.bit_count(), n - cut.bit_count()))
        for cut in range(1, 2**n - 1)
    )
    require(delta > 0 and all(delta * N <= d <= N for d in degrees.values()))
    for (i, v, w), mass in projections.items():
        if i:
            require(
                mass * M * delta**2 <= degrees[(i + 1) % 3, v] * degrees[(i + 2) % 3, w]
            )
    count = equal = distinct = support = 0
    for p in (2, 3, 5, 7, 11, 13):
        med = next(
            r
            for r in range(20)
            if 2 * sum(d for (_, v), d in degrees.items() if val(v, p) <= r) >= 3 * M
        )
        for k in range(2 + max(val(v, p) for _, v in vertices)):
            low = sum(d for (_, v), d in degrees.items() if val(v, p) < k) / (3 * M)
            crossed = (
                sum(
                    m
                    for row, _, _, m, _ in triples
                    if 0 < sum(val(v, p) < k for v in row) < 3
                )
                / M
            )
            require(crossed >= 3 * delta * min(low, 1 - low))
            first = second = F()
            for i, j, l in permutations(range(3)):
                good = defaultdict(F)
                group = defaultdict(list)
                for row, A, U, m, _ in triples:
                    if val(row[i], p) < k <= val(row[j], p):
                        good[row[i]] += m
                        group[row[i], row[l]].append((A, m))
                linear = sum(good.values()) / M
                jensen = sum(c * c / degrees[i, x] for x, c in good.items()) / M
                paired = F()
                for (v, w), completions in group.items():
                    for (A, m), (B, t) in product(completions, repeat=2):
                        determinant = A[i] * B[l] - B[i] * A[l]
                        require(determinant % p == 0)
                        equal += determinant == 0
                        distinct += determinant != 0
                        pairmass = projections[j, v, w] or projections[j, w, v]
                        paired += m * t / (M * pairmass)
                require(paired >= jensen)
                first += linear
                second += jensen
            require(first == 2 * crossed and second * 6 * low >= first**2)
            count += 1
        for row, A, U, m, _ in triples:
            levels = tuple(val(x, p) for x in row)
            for i, j, l in permutations(range(3)):
                require(val(U[i], p) == max(0, min(levels[j], levels[l]) - levels[i]))
                if U[i] % p == 0 and levels[i] >= med:
                    require(min(levels[j], levels[l]) > med)
                if min(levels[i], levels[j]) > med and levels[l] <= med:
                    require(U[l] % p == 0)
                support += 1
    require(equal and distinct)
    print(
        f"{2**n - 2} nontrivial cuts, {count} threshold tests, {equal} equal and {distinct} distinct slopes, {support} support tests"
    )


if __name__ == "__main__":
    mixed()
    paths()
    valuation_cuts()
