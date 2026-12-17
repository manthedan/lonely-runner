"""Elementary rational checks in spectrum.md."""

from fractions import Fraction as Q
from math import factorial


def coefficient():
    F = Q(7, 50)
    u = Q(3, 13)
    a = Q(1, 9 * 49)
    b = Q(4, 9 * 49)
    c = Q(2, 3 * 49) - F / 6
    d = Q(1, 49) - Q(1, 36)
    assert c < 0 and d < 0 and b + 2 * c * u + 3 * d * u**2 > 0
    assert a + u * (b + u * (c + u * d)) < Q(".00376")
    D = F * 13**2 / 12
    assert Q(1, 9) + 4 / (81 * (D - Q(2, 3))) < Q(".15")
    assert sum(Q(1, p**2) for p in (13, 19, 31, 37, 43, 61)) + Q(
        1, 6 * 61
    ) < Q(".0141")
    assert Q(".00376") + Q(".15") * Q(".0141") < Q(1, 27) - 2 * F / 9


lo, hi = Q("3.1415926"), Q("3.1415927")


def trig(x, sine):
    # For 0 <= x <= 1, bound sin(pi*x) or cos(pi*x)
    # using the partial sums ending at k = 9 and k = 10.
    assert 0 <= x <= 1
    lower, upper = 0, 0
    for k in range(11):
        j = 2 * k + int(sine)
        a = (lo * x) ** j / factorial(j)
        b = (hi * x) ** j / factorial(j)
        if k < 10:
            lower += -b if k % 2 else a
        upper += -a if k % 2 else b
    return lower, upper


def lines():
    assert trig(Q(1, 13), True)[0] * 13 / hi > Q(".99")
    for m, slope, intercept, point in [
        (1, "-.70", ".751", ".746817"),
        (1, "-.36", ".520", ".617223"),
        (34, "-33", "33.06", ".922608"),
        (34, "-20", "22.76", ".700177"),
        (34, "12", "5.51", ".385182"),
        (34, "29", ".58", ".174817"),
    ]:
        a, b, t = map(Q, (slope, intercept, point))
        c, C = trig(t, False)
        s = trig(t, True)[1] / lo
        assert m * (s - c * t) < b
        assert m * (s + C * (1 - t)) < b + a
    assert 2 * Q(".751") + Q(".520") + 8 * Q(".17") - 7 * Q("1.04") / 3 < Q(
        ".97"
    )
    assert (
        sum(map(Q, ("33.06", "22.76", "5.51", ".58"))) - Q(378, 13)
    ) / 34 < Q(".97")
    assert 7 * Q(".99") * Q(".14") > Q(".97")
    assert 2 * trig(Q(3, 7), True)[1] < 5 * trig(Q(1, 7), True)[0]


def weighted_sum():
    # The long combination in Section 5, expressed as lhs minus rhs.
    d = [0] * 8
    g = [0] * 8
    b = Q(0)
    for weight, triples in [
        (3, ("711", "612", "522")),
        (7, ("117", "126", "225")),
        (1, ("414",)),
        (2, ("423",)),
        (22, ("144",)),
        (29, ("234",)),
        (5, ("324",)),
    ]:
        for triple in triples:
            i, j, k = map(int, triple)
            assert i + j + k == 9
            for row, level, cutoff in [(g, i, 3), (d, j, 4), (d, k, 4)]:
                low = level > cutoff
                row[level] += weight * (12 if low else 1)
                if low:
                    b -= weight * Q(11, 13)
            b -= weight * Q(15, 13)
    for i in range(1, 8):
        g[i] += 31 * (i == 3) - 36
        d[i] += 31 * (i == 3) + 36 - 86
    b += -31 * Q(2, 3) - 36 * Q(22, 39) + 86 * Q(7, 3)
    assert g == [0] * 8
    assert d == [0, -33, -20, 12, 29, 34, 34, 34]
    assert b == Q(378, 13)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    coefficient()
    lines()
    weighted_sum()
    print("All arithmetic checks passed.")
