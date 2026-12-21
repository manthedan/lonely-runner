"""Finite arithmetic checks for Relative Digits. Run with assertions enabled."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd


def branches():
    tested = images = saturated = positive = 0
    for r, s in [(3, 2), (5, 2), (5, 3), (7, 3)]:
        for e, f in product(range(3), repeat=2):
            R, S = r**e, s**f
            if R * S > 90:
                continue
            x = R * S * (1 + r * s)
            M = R * S * s * 2
            counts = Counter()
            # Use one fixed numerator at each input time m/M.
            for m in range(M):
                n = (x * m + M // 2) // M
                k0 = (-n * pow(x // R, -1, r)) % r
                for i, l in product(range(R), range(S)):
                    k = k0 + r * i
                    a = s * (m + k * (M // R)) + l * r * (M // S)
                    b, tout = divmod(a, r * M)
                    num, rem = divmod(s * (n + k * (x // R)), r)
                    assert rem == 0
                    out = num + l * (x // S) - b * x
                    assert (out + b * x - l * (x // S)) % s == 0
                    assert (tout * x - out * r * M) == s * (x * m - n * M)
                    if f == 0:
                        assert b % s == (-out * pow(x, -1, s)) % s
                    else:
                        assert l % s == (out * pow(x // S, -1, s)) % s
                    counts[tout, out] += 1
                    tested += 1
            assert max(counts.values()) <= R * S
            images += len(counts)
            saturated += sum(k == R * S for k in counts.values())
            if e * f:
                positive += sum(counts.values())
    assert saturated > 0 and positive > 0
    print(
        "inverse branches, outputs, full fibers, both levels positive",
        tested,
        images,
        saturated,
        positive,
    )


def disps(V, n):
    return tuple(
        (V[i] * n[j] - V[j] * n[i]) // gcd(V[i], V[j])
        for i, j in combinations(range(3), 2)
    )


def triples():
    tried = good = changes = nontrivial = 0
    for r, s in ((5, 2), (7, 3), (7, 5), (11, 7)):
        for e, f in product(range(3), repeat=2):
            R, S = r**e, s**f
            V = [R * S * m for m in (1, r * s + 1, 2 * r * s + 1)]
            for d in (-1, 1):
                for h in (0, 1, 3):
                    n = [
                        d * (v // (R * S)) + r * s * (i * i + h)
                        for i, v in enumerate(V)
                    ]
                    D = disps(V, n)
                    assert all(c and c % r == 0 for c in D)
                    k0 = (-d * pow(S, -1, r)) % r
                    failures = 0
                    for i, l in product(range(R), range(S)):
                        k = k0 + r * i
                        a = [z + k * (v // R) for z, v in zip(n, V)]
                        assert all(z % r == 0 for z in a)
                        out = [s * (z // r) + l * (v // S) for z, v in zip(a, V)]
                        D2 = disps(V, out)
                        assert all(
                            c * s == c2 * r and c2 % s == 0 for c, c2 in zip(D, D2)
                        )
                        tried += 1
                        if any((e and z % r == 0) or (f and z % s == 0) for z in out):
                            failures += 1
                            continue
                        good += 1
                        for v, z, z2 in zip(V, n, out):
                            assert gcd(v, z) == gcd(v, z2)
                            changes += int(z != z2)
                            nontrivial += int(gcd(v, z) > 1)
                    assert failures * r * s <= 3 * (r + s) * R * S
    assert 0 < good < tried and nontrivial
    print(
        "triple lifts, retained, changed numerators, nonunit gcds",
        tried,
        good,
        changes,
        nontrivial,
    )


def fast():
    samples = witnesses = wide = wrapped = 0
    for Q, B, m in product((1, 2), (2, 5), (2, 3, 4)):
        N, T = 7, 1
        if m < Q:
            continue
        tau = F(1, N * B * m)
        v = B * m * m
        freq = counter = 0
        # Distinct denominator rows at this one speed.
        for j in range(47):
            t = F(j, 47)
            a = t - tau
            b = t + tau
            projected = raw = 0
            for n in range(-v, 2 * v + 1):
                u = F(n, v)
                w = F(T, N * Q * v)
                raw += max(0, min(u + w, b) - max(u - w, a))
                if abs(t - u) <= 2 * tau:
                    projected += w / tau
                    counter += 1
                    wrapped += int(n < 0 or n >= v)
                samples += 1
            assert raw <= 2 * tau * projected
            if raw:
                freq += 1
        witnesses += freq
        wide += counter
    print(
        "fast interval checks, nonempty, wide hits, lifted hits",
        samples,
        witnesses,
        wide,
        wrapped,
    )


def boxes():
    worked = compressed = proper = collisions = 0
    for f, u, b, Y, r in product((2, 3, 5), (1, 2, 4), (-4, 1), (1, 7), (0, 1, 2, 3)):
        # a=-1, c=fu, G=1, common pair factor u
        X = f * 961 + b * Y
        x, y, z, c = u * X, u * Y, 961, f * u
        assert gcd(X, Y) == 1 and x == b * y + c * z
        assert gcd(x, y) // gcd(x, y, z) == u
        H = max(c, abs(b))
        W = 5
        T = X // W
        # Twice the generators. All L_i=1, all coefficients +1 or -1.
        B = W * (r + 1)
        P = [1, 2, 3][:r]
        P = [2 * z - sum((-1) ** i * p for i, p in enumerate(P))] + P
        groups = {}
        for j in range(T):
            k = (j * pow(Y, -1, X)) % X
            box = tuple((k * p % (2 * x)) * B // (2 * x) for p in P)
            groups.setdefault(box, []).append((j, k))
        S = max(groups.values(), key=len)
        assert len(groups) <= B ** (r + 1)
        if len(S) >= H:
            compressed += 1
        periodic = []
        values = Counter()
        for j, k in S:
            rem = [k * p % (2 * x) for p in P]
            delta = rem[0] + sum((-1) ** i * p for i, p in enumerate(rem[1:]))
            periodic.append(delta)
            assert (2 * k * z - delta) % (2 * x) == 0
            val = -k + b * ((k * Y - j) // X) + c * ((2 * k * z - delta) // (2 * x))
            values[val] += 1
        assert W * (max(periodic) - min(periodic)) <= 2 * x
        K = 1 + H * ((T - 1) * W + X) // (X * W)
        assert len(values) <= K
        residues = Counter(j % f for j, k in S)
        agree = sum(n * n for n in values.values())
        matches = sum(n * n for n in residues.values())
        assert len(S) ** 2 <= K * agree <= K * matches
        worked += 1
        proper += len(residues) > 1
        collisions += agree - len(S)
    assert compressed and proper and collisions
    print(
        "boxes, large classes, several residues, off-diagonal equalities",
        worked,
        compressed,
        proper,
        collisions,
    )


if __name__ == "__main__":
    branches()
    triples()
    fast()
    boxes()
