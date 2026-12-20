"""Finite identity and scale checks for paths with common auxiliary labels."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations, product
from math import floor, gcd


def intermediate():
    # Exact modular fibers with arbitrary subsets of target cells.
    checked = all_pairs = 0
    for n in range(3, 19):
        for D, A in product(range(2, 5), repeat=2):
            X = n * D * A
            terminal = {j for j in range(n) if (j * j + 2 * j + 5) % 5 < 2}
            continued = defaultdict(set)
            paths = []
            for x, d, a in product(range(X), range(D, 2 * D), range(A, 2 * A)):
                if ((d * a * x % X) // (D * A)) not in terminal:
                    continue
                z = d * x % X // D
                continued[z].add(a)
                paths.append((x, d, a, z))
            scale = 1
            while scale <= A:
                active = {
                    z for z in continued if scale <= len(continued[z]) < 2 * scale
                }
                first = Counter((x, d) for x, d, a, z in paths if z in active)
                assert all(c <= 2 * scale for c in first.values())
                pairs = sum(first.values())
                assert pairs <= len(first) * 2 * scale
                count = Counter(z for z in (d * x % X // D for x, d in first))
                assert len(first) ** 2 <= len(active) * sum(
                    c * c for c in count.values()
                )
                assigned = Counter()
                for z in active:
                    for a in continued[z]:
                        y0 = (a * D * z % X) // (D * A)
                        close = {y0, (y0 + 1) % n, (y0 + 2) % n} & terminal
                        assert close
                        assigned[min(close)] += 1

                assert (len(active) * scale) ** 2 <= len(terminal) * sum(
                    c * c for c in assigned.values()
                )
                checked += 1
                all_pairs += pairs
                scale *= 2
    return checked, all_pairs


def digit(x, p):
    assert x.denominator % p
    return x.numerator * pow(x.denominator, -1, p) % p


def paths():
    trials = missed = matched = records = 0
    index = defaultdict(set)
    labels = (5, 7, 11, 13, 17)
    Q = 257
    for prime, r0, q0, u0, w0 in permutations(labels):
        for g in (1, 2):
            # Pairwise distinct large primes but allow a common small factor.
            p, r, q, u, w = (prime * g, r0 * g, q0 * g, u0 * g, w0 * g)
            for i in (1, 3, 6, 29, 117, 252):
                x1, x2 = (i * u) % Q, (i * q) % Q

                def edge(x, s, p=p, prime=prime):
                    I, y = divmod(p * x, Q)
                    I2, y2 = divmod(s * x, Q)
                    J, v = divmod(s * y, Q)
                    j, v2 = divmod(p * y2, Q)
                    assert v == v2 and s * I + J == p * I2 + j
                    assert digit(Fraction(v, Q), prime) == (-j) % prime
                    return v, J, j, I

                v0, Jr, jr, I1 = edge(x1, r)
                v1, Jq, jq, Iq = edge(x1, q)
                v1b, Ju, ju, Iu = edge(x2, u)
                v2, Jw, jw, I2 = edge(x2, w)
                assert v1 == v1b and jq == ju
                assert Iq == I1 and Iu == I2
                A = q * w
                B = r * u
                C = w * (q * Jr - r * Jq) + r * (w * Ju - u * Jw)
                assert C * pow(w * q, -1, r0) % r0 == Jr % r0
                assert C * pow(-r * u, -1, w0) % w0 == Jw % w0
                assert A * v0 - B * v2 + C * Q == 0

                assert gcd(A, B) == g * g
                d = gcd(A, B, C)
                assert d % prime and ((-A * jr + B * jw + C) // d) % prime == 0
                index[v0, v2, A // d, -B // d, C // d].add((q, w, r, u))
                for h in (1, q0, u0, w0, q0 * w0):
                    z0 = Fraction(v0, Q) + Fraction(prime, h)
                    z1 = q * (z0 + Jr) / r - Jq
                    z2 = w * (z1 + Ju) / u - Jw
                    assert A * z0 - B * z2 + C == 0
                    assert z1 == u * (z2 + Jw) / w - Ju
                    assert digit(z1, prime) == (-jq) % prime
                    for z, J, a, p0 in ((z0, Jq, q, q0), (z2, Ju, u, u0)):
                        if (z1 + J).numerator % p0:
                            assert z.denominator % p0 == 0
                            missed += 1
                        else:
                            matched += 1
                    f = (z1 + Jq) / q
                    assert digit(f, prime) == (-Iq) % prime
                    trials += 1
                records += 1
    for choices in index.values():
        ratios = {Fraction(q * w, r * u) for q, w, r, u in choices}
        assert len(ratios) == 1
    return trials, missed, matched, records, len(index)


def jitter():
    checked = 0
    for x, p, q in product(range(401), range(2, 15), range(2, 15)):
        # Use bottom edges as the representatives. The two products
        # can differ by a coarse cell. The nearest integers still agree.
        X = 11 * 997 * 31

        def point(m, x=x, X=X):
            return Fraction((m * x * 179) % X, X)

        def rounded(m, n):
            return floor(point(m) * n) * Fraction(1, n)

        t = point(1)
        y = rounded(p, 11 * 997)
        yp = rounded(q, 11 * 997)
        v = rounded(p * q, 997)

        I = round(p * t - y)
        Ip = round(q * t - yp)
        J = round(q * y - v)
        j = round(p * yp - v)
        assert q * I + J == p * Ip + j
        checked += 1
    return checked


def thinning():
    # Each block of L possible choices has b working choices
    # for the fixed left vertex. The blocks are independent.
    systems = outcomes = 0
    for L in (2, 3, 4):
        for sizes in product(range(L + 1), repeat=4):
            mean = second = 0
            for choices in product(range(L), repeat=4):
                degree = sum(i < b for i, b in zip(choices, sizes))
                mean += degree
                second += 2**degree
                outcomes += 1
            expected = 1
            for b in sizes:
                expected *= L + b
            assert mean == sum(sizes) * L**3
            assert second == expected
            systems += 1
    return systems, outcomes


def margins():
    count = [0, 0]
    unit = 10**6
    for s in (1, 1000, 100000, 199999, 200000, 200001, 240000, 249999):
        nu = 3 * unit - s
        n = (8 * unit + s - 1) // s
        for mu in range(unit - s // 3, unit + 1, max(1, s // 24)):
            for alpha in (0, mu, unit):
                gamma = nu - mu
                beta = 3 * mu - nu
                chi = alpha + 2 * mu
                cap = max(alpha - mu, beta)
                for t in (0, cap // 2, cap):
                    b = max(2 * t, beta)

                    if b <= s:
                        assert 4 * b < gamma
                        assert chi + 2 * b < 4 * mu
                        assert 2 * b + mu < gamma
                        assert 10 * s + chi < 2 * gamma + 2 * mu
                        count[0] += 1
                        continue
                    assert n * t > chi + Fraction(n * n * s * s, 100 * unit)
                    assert 2 * t > beta
                    T = Fraction(t, mu)
                    a = Fraction(alpha, mu)
                    assert 4 * T < 1 and 4 * T + a < 2
                    ell = 1 - T
                    R = 2 + a - 2 * T
                    for tau in (0, T / 2, T):
                        colored = 1 + R - 2 * tau + 2 * (1 + tau + ell - tau)
                        projected = R - 2 * tau + 2 * (1 + tau + 1 - tau)
                        assert colored - projected == 1 - 2 * T
                        for eta in (1 - 2 * T, 1 - T, Fraction(1)):
                            m = colored - 2 * (R - 2 * tau) - eta
                            assert m == 3 - a + 2 * tau - eta
                            slack = (m - 3 * (1 - eta)) / 10
                            d = 1 - eta + slack
                            b0 = m - d - slack
                            assert eta > Fraction(1, 2) and d > 1 - eta
                            assert m > 3 * d + slack and 2 * b0 > m and b0 > 1 - eta
                            assert 1 - eta < ell - tau
                            count[1] += 1
    return count


if __name__ == "__main__":
    print("Intermediate", *intermediate())
    print("Paths", *paths())
    print("Jitter", jitter())
    print("Thinning", *thinning())
    print("Margins", *margins())
