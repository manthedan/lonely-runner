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
    for k in range(3, 8):
        for _ in range(126):
            F = rng.sample(primes, 2 * k + 1)
            p0 = F[0]
            p = p0 * rng.randrange(1, 8)
            r0, q0 = F[1 : k + 1], F[k + 1 :]
            r = [a * rng.randrange(1, 8) for a in r0]
            q = [a * rng.randrange(1, 8) for a in q0]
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
                    if (vals[i] + rr[i]).numerator % r0[i]:
                        assert vals[-1].denominator % r0[i] == 0
                        missed += 1
                    if (vals[i + 1] + qq[i]).numerator % q0[i]:
                        assert vals[0].denominator % q0[i] == 0
                        missed += 1
                    assignments += 2
            count += 1
    return count, steps, assignments, missed


def simultaneous():
    count = distinct = 0
    Q = 997
    for p0 in (11, 13, 17, 19):
        for q0 in (23, 29, 31):
            for g in (1, 2, 3, 5):
                p, q = p0 * g, q0 * g
                for x in range(1, Q, 11):
                    I, y, Ip, yp, J, j, v = edge(x, p, q, Q)
                    for d in (1, 7, 8):
                        z = Fraction(v, Q) + Fraction(p0 * q0, d)
                        f = (z + J) / q
                        fp = (z + j) / p
                        assert mod(f, p0) == (-I) % p0
                        assert mod(fp, q0) == (-Ip) % q0
                        assert (f + I) / p == (fp + Ip) / q
                        assert (f + I) / p == Fraction(x, Q) + Fraction(1, d * g * g)
                        assert gcd(p, ((f + I) / p).denominator) <= g
                        assert mod(z, p0) == (-j) % p0 and mod(z, q0) == (-J) % q0
                        count += 1
                        distinct += int(f != Fraction(y, Q) and fp != Fraction(yp, Q))
    return count, distinct


def endpoint():
    rng = Random(831)
    count = 0
    for e in (13, 17, 29, 31, 37):
        for d in (1, 2, 4, 6):
            P = 11 * d
            for length in range(1, 8):
                for _ in range(9):
                    ns = [1]
                    shifts = [Fraction(rng.randrange(1, 100), 7)]
                    A = B = 1
                    for _ in range(length):
                        choices = [a for a in range(11, 22) if gcd(a, e) == 1]
                        a, b = rng.choices(choices, k=2)
                        na = ns[-1]
                        nb = a * na * pow(b, -1, e) % e
                        assert (a * na - b * nb) % e == 0
                        ns.append(nb)
                        v = Fraction(a * d, P) * shifts[-1] + rng.randrange(-1, 2)
                        shifts.append(Fraction(P, b * d) * (v + rng.randrange(-1, 2)))
                        A *= a
                        B *= b
                    assert (A * ns[0] - B * ns[-1]) % e == 0
                    assert (
                        abs(A * shifts[0] - B * shifts[-1]) <= 2 * length * 21**length
                    )
                    count += 1
    return count


def margins():
    high = low = 0
    for k in range(3, 31):
        for beta in (Fraction(1, 10 * k), Fraction(999999, 1000000 * (2 * k + 2))):
            a = Fraction(4 * k - 7, 2)
            for T in (0, beta / 2, beta):
                zeta = max(0, beta - 2 * T)
                for sigma in (0, zeta, T):
                    rho = max(zeta, sigma)
                    delta = rho if sigma > zeta else 0
                    R = 2 + a - 2 * T
                    for theta in (delta, rho):
                        low += int(delta == 0)
                        high += int(delta > 0)
                        E = R + 1 - theta + k * (2 + theta - T)
                        B = R - rho - delta + k * (2 + rho - delta)

                        g = 1 + 2 * rho
                        for eta in (E - B, 1 + rho):
                            m = E - 2 * (R - rho - delta) - eta
                            assert eta >= 1 - k * T + (k + 1) * delta - (k - 1) * (
                                rho - theta
                            )
                            assert (
                                m + eta
                                == 2 * k
                                - 1
                                - a
                                - (k - 2) * T
                                + 2 * (rho + delta)
                                + (k - 1) * theta
                            )
                            u = eta - rho
                            assert 2 * u > g and m > 3 * (g - u)
                            eps = (m - 3 * (g - u)) / 10
                            degree = g - u + eps
                            b0 = m - degree - eps
                            assert m > 3 * degree + eps and b0 > g - u and 2 * b0 > m
                            assert eta > (g + rho) / 2 and u > T
                        prescribed = (
                            1 + R + 2 - delta + 2 * (1 - T) + (k - 2) * (2 + theta - T)
                        )
                        assert E - prescribed == theta + delta
    return high, low


if __name__ == "__main__":
    print("Paths", *paths())
    print("Two bins", *simultaneous())
    print("Fixed denominator", endpoint())
    print("Scale choices", *margins())
