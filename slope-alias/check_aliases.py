"""Small exact tests for the alias equation, cyclic fibers and exponents."""

from itertools import product
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("run with assertions enabled")


def denominator_data(c):
    m = lcm(*c)
    Q = [m // lcm(*c[:i], *c[i + 1 :]) for i in range(4)]
    excess = 1
    loss = 1
    for i, v in enumerate(c):
        q = Q[i]
        assert v % q == 0 and gcd(m // v, q) == 1
        assert all((m // u) % q == 0 for j, u in enumerate(c) if j != i)
        excess *= v
        loss *= v // q
    excess //= m
    assert loss <= excess * excess
    assert all(v // q <= excess for v, q in zip(c, Q))
    return m, Q


def alias_checks():
    # C, D, beta, beta_star.  The first coordinate gives the cyclic index.
    systems = (
        (7, 1, 1, 1),
        (12, 2, 4, 2),
        (18, 3, 6, 6),
        (20, 2, 4, 2),
        (30, 2, 6, 3),
        (48, 3, 12, 4),
        (40, 1, 4, 4),
    )
    count = nonzero = repeated = nonunit = 0
    for C, D, b, t in systems:
        R = C // D
        assert R % t == b % t == 0
        # Generate one role by reducing u/s, with s=t j' and j' a unit.
        data = []
        for i in range(4):
            choices = []
            for a0, jp in product(range(1, 9), range(1, 10)):
                if gcd(jp, R // t) > 1:
                    continue
                u = (-1) ** i * a0
                s = t * jp
                rep = gcd(s, u)
                a, c = u // rep, s // rep
                x = (D * (a0 + i - 3), (-1) ** (i + a0) * jp)
                lam = ((b // t) * u * (x[0] // D) * pow(jp, -1, R // t)) % (R // t)
                lam += (a0 % t) * (R // t)
                assert (c * lam - b * a * (x[0] // D)) % (R // t) == 0
                choices.append((a, c, x, lam, rep))
            data.append(choices)
        for index in range(6000):
            # A fixed deterministic walk through the tuple space.
            tag = pow(11, index + 1, 2147483647)
            chosen = []
            for i in range(4):
                tag, idx = divmod(tag, len(data[i]))
                chosen.append(data[i][idx])
            a, c, x, lam, reps = zip(*chosen)
            m, Q = denominator_data(c)
            m0 = lcm(*c[:3])
            t4 = c[3] // gcd(c[3], m0)
            assert m == m0 * t4 and t4 == Q[3]
            kc = gcd(*c)
            for k in range(1, kc + 1):
                if kc % k or gcd(k, C // b) > 1:
                    continue
                r = (k * sum(lam) + R // 2) % R - R // 2
                z = [
                    sum((m // c[i]) * a[i] * x[i][l] for i in range(4))
                    for l in range(2)
                ]
                # v0=(D,2), P=[[C,0],[3,1]].
                y = [b * t * w - t * (m // k) * r * v for w, v in zip(z, (D, 2))]
                assert y[0] % C == 0
                j = y[0] // C, y[1] - 3 * (y[0] // C)
                image = C * j[0], 3 * j[0] + j[1]
                assert tuple(y) == image
                for i in range(3):
                    q = Q[i]
                    assert gcd(C, q) <= D * t
                    assert gcd(m0 // c[i], q) == 1
                    for p in range(2):
                        assert (z[p] - (m // c[i]) * a[i] * x[i][p]) % q == 0
                        assert (
                            image[p] - b * t * (m0 // c[i]) * t4 * a[i] * x[i][p]
                        ) % q == 0
                count += 1
                nonzero += j != (0, 0)
                repeated += max(reps) > 1
                nonunit += any(gcd(C, q) > 1 for q in Q[:3])
    print(
        "character tuples",
        count,
        "nonzero",
        nonzero,
        "repeated",
        repeated,
        "nonunit",
        nonunit,
    )


def fibers():
    count = occupied = 0
    for d in (2, 3):
        for q in range(1, 10):
            all_j = list(product(range(q), repeat=d))
            for C in range(1, 13):

                def image(j, C=C, q=q, d=d):
                    return (C * j[0] % q,) + tuple(
                        (j[i] + 2 * j[i - 1]) % q for i in range(1, d)
                    )

                table = {j: image(j) for j in all_j}
                assert sum(not any(v) for v in table.values()) == gcd(C, q)
                for w in product((-1, 0, 1), repeat=d):
                    if not any(w[1:]):
                        continue
                    multiples = {tuple(a * z % q for z in w) for a in range(q)}
                    group = {j for j in all_j if table[j] in multiples}
                    assert len(group) <= q * gcd(C, q)
                    projections = [len({j[:l] for j in group}) for l in range(d + 1)]
                    sizes = []
                    for i in range(d):
                        s, t = projections[i : i + 2]
                        assert t % s == 0
                        sizes.append(t // s)
                    for J in (1, max(1, q // 2), q + 1):
                        actual = 0
                        for j in group:
                            n = 1
                            for v in j:
                                n *= (J - v) // q - (-J - 1 - v) // q
                            actual += n
                        initial = q**d
                        bound = 1
                        for n in sizes:
                            bound *= q + 2 * J * n
                        assert (
                            actual * initial
                            <= bound
                            <= initial + len(group) * ((q + 2 * J) ** d - initial)
                        )
                        count += 1
                        occupied += actual > 1
    print("cyclic boxes", count, "multiple lifts", occupied)


if __name__ == "__main__":
    alias_checks()
    fibers()
