"""Exact local checks for Changing representatives at a hit center."""

from itertools import product
from math import gcd, prod
from random import Random


def val(n, r):
    if n == 0:
        return 100
    e = 0
    while n % r == 0:
        n //= r
        e += 1
    return e


def digit(g, z, n, r):
    return max(0, min(val(g, r), val(n, r) - val(z // g, r)))


def check_covariance():
    rng = Random(109)
    trials = shifts = lost = capped = 0
    for g, z0, _ in product(
        (2, 4, 6, 8, 12, 24, 25, 30, 36, 60, 72, 90), range(1, 10), range(5)
    ):
        z = z0 * g
        n0 = rng.randrange(-z, z + 1)
        labels = {z} | set(rng.choices(range(1, 2 * z + 1), k=30))
        primes = [r for r in (2, 3, 5) if g % r == 0]
        weights = {r: rng.randrange(1, 8) for r in primes}
        K = rng.randrange(1, 9)
        traces = {}
        sum_f = sum_v = sum_fv = sum_d = 0
        for j in range(g):
            n = n0 + z0 * j
            V = tuple(digit(g, z, n, r) for r in primes)
            active = {w for w in labels if (n * w) % z == 0}
            assert traces.setdefault(V, active) == active
            v = sum(w * weights[r] for r, w in zip(primes, V))
            f = min(K, len(active))
            sum_f += f
            sum_v += v
            sum_fv += f * v
            if len(active) <= K:
                for i, r in enumerate(primes):
                    d = max(val(g // gcd(g, w), r) for w in active)
                    assert d <= V[i]
                    sum_d += weights[r] * d
                    lost += d > 0
            else:
                capped += 1
            shifts += 1

        for V, active in traces.items():
            for i, r in enumerate(primes):
                V0 = V[:i] + (0,) + V[i + 1 :]
                assert traces[V0] <= active
                assert all(val(g // gcd(g, w), r) == 0 for w in traces[V0])
        assert sum_d * g <= 2 * (g * sum_fv - sum_f * sum_v)
        trials += 1
    assert min(trials, shifts, lost, capped) > 0
    print("covariance trials, shifts, losses, capped", trials, shifts, lost, capped)


def crt(congruences):
    g = prod(d for d, _ in congruences)
    return sum((g // d) * pow(g // d, -1, d) * a for d, a in congruences) % g


def disp(x, n, y, m):
    return (x * m - y * n) // gcd(x, y)


def check_residues():
    cases = inputs = powers = exceptions = split = 0
    for A, D, t, S, a, si, sj in product(
        (13, 17, 19, 169, 221), (1, 3, 9), (1, 7), (1, 23), range(3), (-1, 1), (-1, 1)
    ):
        p, q = 2, 5
        ui, uj = D, A * q**a
        gamma = ui * uj
        for X in (7, A):
            x, y = X * gamma, gamma
            b = -X - p * q * t
            zi, zj = uj * q * t, ui * p * t
            assert gamma // gcd(gamma, zi) == ui and gamma // gcd(gamma, zj) == uj
            assert x + b * y + ui * p * zi == x + b * y + uj * q * zj == 0
            lc = [(d, -S * pow(p * q * t, -1, d)) for d in (A, D)]
            if a:
                lc.append((q**a, -S * pow(p * t, -1, q**a)))
            l0 = crt(lc)
            Ui, Uj, Uout = si * p * 7, sj * q * 11, p * q

            ni, nj = [], []
            for U in (Ui, Uj, Uout):
                residues = [(d, U * l0) for d in (A, D)]
                if a:
                    residues.append((q**a, U // (q ** val(U, q)) * l0))
                l = crt(residues)
                nx, ny = X * l - S * U, l
                assert disp(x, nx, y, ny) == S * U
                for z, c, prime, branch, Nlist in (
                    (zi, ui * p, p, Ui, ni),
                    (zj, uj * q, q, Uj, nj),
                ):
                    if U not in (branch, Uout):
                        continue
                    assert (nx + b * ny) % c == 0
                    n = -(nx + b * ny) // c
                    Nlist.append(n)
                    common = gcd(S * U, disp(x, nx, z, n), disp(y, ny, z, n))
                    assert common * prime == abs(S * U)
                    inputs += U != Uout
            assert ni[1] * zj == nj[1] * zi
            for u, v, z, Nlist, U, ranges in (
                (ui, uj, zi, ni, Ui, (13, 17, 19)),
                (uj, ui, zj, nj, Uj, (3,)),
            ):
                for r in ranges:
                    if v % r:
                        continue
                    assert val(U * Nlist[1] - Uout * Nlist[0], r) >= val(z, r)
                    assert val(v, r) <= digit(gcd(x, z), z, Nlist[0], r)
                    assert val(z, r) == val(gcd(gamma, z), r)
                    split += val(x, r) > val(z, r)
                    powers += 1
            exceptions += val(uj, q) > digit(gcd(x, zi), zi, ni[0], q)
            cases += 1
    assert min(cases, inputs, powers, exceptions, split) > 0
    print(
        "paired directions, inputs, powers, exceptions, split",
        cases,
        inputs,
        powers,
        exceptions,
        split,
    )


def check_shifts():
    rng = Random(6001)
    states = shifts = good = inverses = rankdrop = high = 0
    for M, D in ((7, 7), (7, 49), (11, 121), (13, 13), (17, 17), (49, 49), (77, 77)):
        for j0 in range(12):
            Z = 90 * M + j0
            if gcd(Z, D) != 1:
                continue
            z = D * Z
            X = (M + 1) * Z // M + 1
            x, y = D * X, D * (X - 2)
            if X * M == (M + 1) * Z:
                continue
            labels = {x, y, z, z // M}
            labels.update(D * (X + i) for i in range(-3, 4))
            labels.update(rng.sample(range(1, 2 * z + 1), 40))
            assert gcd(M + 1, gcd(x, D)) == 1
            K = K1 = 0
            common_y = set()
            qualifying = eligible = 0
            for j in range(D):
                P, Q = M + Z * j, D * Z
                hits = {}
                for w in labels:
                    n = (2 * w * P + Q) // (2 * Q)
                    if 10 * abs(w * P - n * Q) <= Q:
                        hits[w] = n
                assert (
                    hits[x] == M + 1 + X * j
                    and hits[y] == M + 1 + (X - 2) * j
                    and hits[z] == P
                )
                assert disp(x, hits[x], y, hits[y]) == disp(x, M + 1, y, M + 1)
                assert disp(x, hits[x], z, hits[z]) != 0
                if j == 0:
                    common_y = {w for w in hits if w % D == 0}
                    K = len(hits)
                    K1 = len(common_y)
                assert {w for w in hits if w % D == 0} == common_y
                eligible += P % M == 0
                shifts += 1
                if gcd(hits[x] * hits[z], D) > 1:
                    continue

                qualifying += 1
                good += 1
                high += len(hits) > K
                for label, old_n in ((x, M + 1), (z, M)):
                    den = label // gcd(label, hits[label])
                    old_den = label // gcd(label, old_n)
                    assert den % old_den == 0
                    old_rank = sum(w <= label and w % old_den == 0 for w in labels)
                    rank = sum(w <= label and w % den == 0 for w in labels)
                    assert rank <= old_rank <= K
                    rankdrop += rank < old_rank
                assert K1 <= K
                choices = sum((hits[z] - u * Z) % M == 0 for u in range(D))
                assert M * choices == D
                inverses += choices
            assert 2 * qualifying >= D and eligible * M == D
            states += 1
    assert min(states, shifts, good, inverses, rankdrop, high) > 0
    print(
        "shift trials, shifts, good, inverses, rank decreases, extra hits",
        states,
        shifts,
        good,
        inverses,
        rankdrop,
        high,
    )


if __name__ == "__main__":
    check_covariance()
    check_residues()
    check_shifts()
