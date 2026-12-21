"""Exact sample checks of successive denominator choices in dimension two."""

from itertools import permutations, product
from math import gcd, lcm


def finite_moduli():
    tuples = positions = wedges = 0
    for cs in product(range(1, 13), repeat=4):
        m = lcm(*cs)
        qs = [m // lcm(*cs[:i], *cs[i + 1 :]) for i in range(4)]
        base = m // product_of(qs)
        k = gcd(*cs)
        assert base % k == 0
        for i, c in enumerate(cs):
            assert c % qs[i] == base % (c // qs[i]) == 0
        a = [1 + (i + 1) * c for i, c in enumerate(cs)]
        x = [(c + 2 * i, (-1) ** i * (i + 1)) for i, c in enumerate(cs)]
        parallel = sum(cs) % 8 == 0
        if parallel:
            x = [(i + 1, 2 * (i + 1)) for i in range(4)]
        z = tuple(
            sum((m // cs[i]) * a[i] * x[i][l] for i in range(4)) for l in range(2)
        )
        y = (6 * z[0] - 2 * (m // k), 6 * z[1] + (-4 if parallel else 4) * (m // k))
        assert y != (0, 0)
        tuples += 1
        for order in permutations(range(4)):
            rem = m
            residual = list(z)
            paid = 1
            for t, i in enumerate(order[:-1]):
                nxt = lcm(*(cs[j] for j in order[t + 1 :]))
                seq = rem // nxt
                assert seq % qs[i] == cs[i] % seq == 0
                assert gcd(seq, rem // cs[i]) == 1
                for l in range(2):
                    val = (m // cs[i]) * a[i] * x[i][l]
                    assert (y[l] - 6 * val) % qs[i] == 0
                    assert residual[l] % (m // rem) == 0
                    residual[l] -= val
                    assert residual[l] % (m // nxt) == 0
                det = y[0] * x[i][1] - y[1] * x[i][0]
                assert det % qs[i] == 0
                if parallel:
                    assert det == 0
                wedges += bool(det)
                g = gcd(seq, *x[i])
                assert base * gcd(*y) % g == 0
                positions += 1
                rem = nxt
                paid *= seq
            assert paid * cs[order[-1]] == m
    print(
        f"Denominators {tuples}, sequential positions {positions}, nonzero determinants {wedges}"
    )


def product_of(values):
    answer = 1
    for value in values:
        answer *= value
    return answer


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    finite_moduli()
