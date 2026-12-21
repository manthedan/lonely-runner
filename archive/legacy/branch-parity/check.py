"""Exact arithmetic checks for the auxiliary graph and denominator argument."""

from fractions import Fraction
from math import gcd, prod
from random import Random


def mod(x, p):
    assert x.denominator % p
    return x.numerator * pow(x.denominator, -1, p) % p


def edge(x, p, label, Q):
    I, y = divmod(p * x, Q)
    Ip, yp = divmod(label * x, Q)
    J, v = divmod(label * y, Q)
    j, v2 = divmod(p * yp, Q)
    assert v == v2 and label * I + J == p * Ip + j
    return I, y, Ip, yp, J, j, v


def paths():
    rng = Random(20261220)
    primes = [11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79]
    Q = 1009
    count = steps = assignments = missed = 0
    for n in range(3, 15):
        k, b = (n + 1) // 2, n % 2
        for _ in range(126):
            F = rng.sample(primes, 2 * k + 1)
            p0 = F[0]
            p = p0 * rng.randrange(1, 8)
            r0, q0 = F[1 : k + 1], F[k + 1 :]
            r = [a * rng.randrange(1, 8) for a in r0]
            q = [a * rng.randrange(1, 8) for a in q0]
            if b:
                r[0] = 1
            yp = rng.randrange(1, Q)
            j, v = divmod(p * yp, Q)
            cc = [-j]
            vv = [v]
            rr = []
            qq = []
            carries = []

            for i in range(k):
                x = yp * pow(r[i], -1, Q) % Q
                il, y, ir, yl, jr, jl, vl = edge(x, p, r[i], Q)
                if b and i == 0:
                    assert (
                        x == yp and y == vv[0] and il == -cc[0] and jr == 0 and ir == 0
                    )
                assert yl == yp and jl == -cc[-1] and vl == vv[-1]
                assert il == p * x // Q and y == p * x % Q and ir == r[i] * x // Q
                ii, yy, it, yp, jq, j, v = edge(x, p, q[i], Q)
                assert y == yy and ii == il
                assert it == q[i] * x // Q
                rr.append(jr)
                qq.append(jq)
                C = q[i] * jr - r[i] * jq
                assert (-j * r[i] - q[i] * cc[-1] - C) % p0 == 0
                assert r[i] * v == q[i] * vl + C * Q
                cc.append(-j)
                vv.append(v)
                carries.append(C)
                steps += 1
            A = prod(q)
            B = prod(r)
            C = sum(
                prod(r[:i]) * prod(q[i + 1 :]) * carry
                for i, carry in enumerate(carries)
            )
            assert A * vv[0] - B * vv[-1] + C * Q == 0
            d = gcd(A, B, C)
            assert (A * cc[0] - B * cc[-1] + C) // d % p0 == 0 and d % p0
            tail = C
            for i in range(k):
                if i or not b:
                    assert tail * pow(prod(q[i:]), -1, r0[i]) % r0[i] == rr[i] % r0[i]
                assert tail % r[i] == carries[i] * prod(q[i + 1 :]) % r[i]
                tail = (tail - carries[i] * prod(q[i + 1 :])) // r[i]
            assert tail == 0
            for h in [1, *q0, *r0]:
                vals = [Fraction(vv[0], Q) + Fraction(p0, h)]
                for i in range(k):
                    vals.append(q[i] * (vals[-1] + rr[i]) / r[i] - qq[i])
                assert A * vals[0] - B * vals[-1] + C == 0

                for j, z in enumerate(vals):
                    assert mod(z, p0) == cc[j] % p0
                for i in range(k):
                    if (i or not b) and (vals[i] + rr[i]).numerator % r0[i]:
                        assert vals[-1].denominator % r0[i] == 0
                        missed += 1
                    if (vals[i + 1] + qq[i]).numerator % q0[i]:
                        assert vals[0].denominator % q0[i] == 0
                        missed += 1
                    assignments += 2 - int(i == 0 and b)
            count += 1
    return count, steps, assignments, missed


def multiplicities():
    # At each original bin y, use several rows differing by 1/p.
    total = distinct = 0
    for Q in (89, 97):
        for p0 in (5, 7, 11):
            for g in (1, 2, 3):
                p = p0 * g
                for q in (13, 17):
                    for y in range(1, Q, 7):
                        classes = {}
                        for I in range(p):
                            x = y + I * Q
                            J, v = divmod(q * y, Q)
                            Ip, r = divmod(q * x, p * Q)
                            j, vr = divmod(r, Q)
                            assert v == vr and q * I + J == p * Ip + j
                            assert (-I * q - J) % p0 == (-j) % p0
                            classes.setdefault(j % p0, []).append(I)
                            total += 1
                        assert len(classes) == p0
                        assert all(len(entries) == g for entries in classes.values())
                        distinct += len(classes)
    return total, distinct


def margins():
    low = high = odd = even = 0
    for n in range(3, 31):
        k, b = (n + 1) // 2, n % 2
        L = max(k + 1 - b, 2 * k - 2)
        hn = Fraction(n * (n - 2) - L, 3 * n - 1)
        assert hn > 0 and hn < L
        if n == 4:
            assert hn == Fraction(5, 11)
        if n == 5:
            assert hn == Fraction(11, 14)
        assert n - 2 - (3 - Fraction(1, n)) * hn - L * Fraction(1, n) == 0
        for beta in (Fraction(1, 10 * n), Fraction(999999, 1000000 * n)):
            a = (3 - beta) * hn
            for T in (0, beta / 3, beta / 2, beta):
                zeta = max(0, beta - 2 * T)
                for sigma in (0, zeta, T):
                    rho = max(zeta, sigma)
                    delta = rho if sigma > zeta else 0
                    R = 2 + a - 2 * T
                    for theta in (delta, rho):
                        low += int(delta == 0)
                        high += int(delta > 0)
                        odd += b
                        even += 1 - b
                        E = R + 1 - theta - b * (1 - T) + k * (2 + theta - T)
                        E0 = R - rho - delta - b * (1 - delta) + k * (2 + rho - delta)
                        g = 1 + b * T + (2 - b) * rho
                        w = min(T, rho)
                        for eta in (E - E0, 1 + w):
                            m = E - 2 * R + (2 - b) * (rho + delta) - eta
                            assert (
                                eta
                                >= 1
                                - (k - b) * T
                                - (k - 1) * (rho - theta)
                                + (k + 1 - b) * delta
                            )
                            assert m + eta == n - 1 - a - (k - b - 2) * T + (
                                k - 1
                            ) * theta + (2 - b) * (rho + delta)
                            u = eta - w
                            assert 2 * u - g >= 1 - n * beta > 0
                            assert m - 2 * (g - u) >= n - 2 - a - L * beta > 0
                            assert 2 * eta > g + w
                            eps = (m - 2 * (g - u)) / 10
                            degree = g - u + eps
                            b0 = m - degree - eps
                            assert m > 2 * degree + eps and b0 > g - u and 2 * b0 > m
                            assert (
                                1 + rho - eta < 1 - T and 2 * (1 + rho - eta) < 1 + rho
                            )
                            if b:
                                assert 1 + T - eta < 1 - T and 2 * (1 + T - eta) < 1 + T
                            ambiguous = (
                                -rho + 2 * (1 + rho - eta) + 1 + (1 - b) * rho + b * T
                            )
                            assert ambiguous == 2 + g - 2 * eta < 2
                        prescribed = (
                            1
                            + R
                            + 2
                            - delta
                            + (2 - b) * (1 - T)
                            + (k - 2) * (2 + theta - T)
                        )
                        assert E - prescribed == theta + delta
                        if theta == 0:
                            paths_per_edge = 1 + (2 - b) * (1 - T) + (k - 2) * (2 - T)
                            assert paths_per_edge + R + 2 == E
    return odd, even, high, low


if __name__ == "__main__":
    print("Paths", *paths())
    print("Multiplicities", *multiplicities())
    print("Margins", *margins())
