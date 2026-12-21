"""Check the two-shift inequalities in exact integer and rational arithmetic."""

from fractions import Fraction as Q
from itertools import combinations_with_replacement, pairwise, product
from math import comb

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

CERTIFICATES = """
3/2 17/10 0 4/25 1/5 2/5
13487116 -12354854 -8354854 -13487119 -2794708 4111294 7222588 10754013 1662442 1611294 -4000000 0 0 -14692411 0 0 0 -10692411 -2852894 -321256 -684879 -107662 0 -407561 0 -6312 0 0 0 0 0 0 0 0 0 0 0 0 558469
9387879 -10520147 -6395147 -9387882 -7899991 3263705 7527411 7609394 7769422 1388705 -4125000 0 0 -5612892 0 0 0 -1487892 -1890454 -1524928 -837500 -1111981 0 -128125 -788640 -390924 0 0 0 0 0 0 0 0 0 0 0 0 441532
0 -1132265 0 1260485 0 -430647 0 0 0 0 0 0 0 0 0 0 0 0

17/10 19/10 0 4/25 1/5 2/5
16036908 -14225838 -10225838 -16036911 -3622147 4707382 8414764 12456848 1811073 2207382 -4000000 0 0 -16414765 0 0 0 -12414765 -3278484 -301846 -674539 0 0 -409909 0 0 0 0 0 0 0 0 0 0 0 0 0 0 650923
4963087 -6774163 -3774163 -4963090 -3679699 2292617 5585235 4148470 4516472 792617 -3000000 0 0 -4283391 0 0 0 -1283391 -1044156 -842413 -622771 -1069310 0 -57888 -491875 -319310 0 0 0 0 0 0 0 0 0 0 0 0 349078
0 -1811073 0 1301846 0 0 0 0 0 0 0 0 0 0 0 0 0 0

19/10 2 0 4/25 1/5 2/5
13257301 -12776339 -8776339 -13257304 -3143761 4582253 8164507 10154495 2662795 2082253 -4000000 4184368 0 -14113543 0 0 0 -10113543 -2577248 -686512 -2552596 -485426 0 -300856 -262665 -28886 0 0 0 0 0 0 -298884 0 0 0 0 0 683679
4742694 -5223662 -3223662 -4742697 -3435783 1917746 3835492 3594557 3916748 917746 -2000000 2611830 0 -3306914 0 0 0 -1306914 -856403 -958375 -1476312 -611831 0 -80898 -597433 -301449 0 -305916 0 0 305915 0 -208411 0 0 0 0 0 316322
0 -480966 130865 680258 -730720 0 0 0 0 -62439 0 0 0 0 0 0 0 0

3/2 2 4/25 19/40 1/8 11/40
-2 -3688904 0 0 3726018 1502989 2083752 2764572 -37115 -802576 -3688904 0 -2502894 -7414923 0 0 -266145 -3726019 -788229 0 -1116397 0 0 -591956 -1200688 -366313 0 0 0 0 0 0 0 0 0 0 0 0 252596
19798602 -16109701 -12000000 -19798605 -14904075 5446661 9916247 13539586 11215170 3802575 -4109701 12000000 5630995 -9004231 0 0 0 -4894531 -3414200 -2794514 -6389158 -3128102 0 -135647 -662323 -310241 0 -3593006 -1979503 -1979503 1772397 3959005 -319163 0 0 -41841 0 0 747405
0 3688904 1605151 2642121 2782029 3540445 0 0 419141 0 -795531 0 -14904074 -3583068 -1165724 -12613 -910303 0

3/2 9/5 19/40 5/9 1/8 11/40
11709921 -12270312 -5683480 -11709924 -346927 3945288 6243868 11709923 346926 475226 -6586832 5123091 0 -17949829 0 0 0 -11362997 -3030069 -173464 -4413430 -260195 0 -861353 0 0 0 -365936 0 0 -274452 0 0 0 0 0 0 0 453043
14760882 -14200496 -8904844 -14760885 -3122338 4348873 8344454 11574676 3122337 2524773 -5295653 9465231 839443 -16934200 0 0 0 -11638547 -2724886 -520390 -5880892 -1549106 0 -962268 -848966 -95907 0 -3439994 -439994 -439994 2021287 879986 -266344 0 0 -651451 0 0 546958
0 560389 0 1207416 900893 -2081558 0 560389 -709662 -1091895 0 0 0 368575 -2914038 -1163215 1075068 1285913

9/5 19/10 19/40 5/9 1/8 11/40
9946206 -9187589 -7061040 -7375069 -2571141 2782697 4856545 6616447 1812519 1364998 -2126549 4489899 0 -6930477 0 0 0 -4803928 -1497128 -296146 -2285405 -79022 0 -357947 -181592 -41527 0 -263396 0 0 -263396 0 -57312 0 0 0 0 0 337180
8970651 -9729275 -4702678 -11541795 1028456 3946518 6907171 8728211 -269836 1635001 -5026598 7273817 -2204495 -17596848 0 0 -128558 -12570251 -2445987 -89526 -4906109 0 0 -220560 -341876 0 0 -2920572 0 0 1999928 0 -259027 0 0 0 0 0 662821
0 -758621 1445874 2943448 1504083 568554 -2571140 0 0 -548063 378887 0 0 745899 -1431786 -1891895 -1003423 -153288

19/10 2 19/40 5/9 1/8 11/40
1832581 -3294750 -1081461 -1832584 139035 1628241 2518719 2858082 1323130 152715 -2213290 1081460 -284779 -4184909 0 0 -243695 -1971620 -1191575 -844225 -1863719 -1152481 0 -187555 -274212 0 0 -152716 0 0 0 0 -11798 0 0 0 0 0 218098
15675572 -14213409 -10672619 -15675575 -6857530 4748798 9235359 11191062 5395363 2847284 -3540790 10672618 1964401 -12358835 0 0 0 -8818045 -2455959 -835399 -5431348 -527144 0 -271460 -927689 -305526 0 -2847285 -502286 -502286 1119847 1004571 -222315 0 0 -913977 0 0 781903
0 1462166 24907 -409195 -2958129 -4837784 0 0 0 -1414 1741013 0 -139036 -1462166 -750217 1531691 3995949 0
"""

REV = 0, 2, 1, 3, 5, 4
ORDERS = [
    u
    for degree in range(4)
    for u in combinations_with_replacement(range(6), degree)
    if (degree < 3 or min(u) < 3 <= max(u)) and u <= tuple(sorted(REV[i] for i in u))
]
K = 7
UNIT = [tuple(int(i == j) for i in range(6)) for j in range(6)]
ZERO = (0,) * 6


def cube(n):
    return n * (n - 1) * (n - 2)


def polynomial(row, values, means):
    """Twice the symmetrized polynomial, using falling factorials or powers."""
    result = 0
    for q, u in zip(row[:-1], ORDERS, strict=True):
        if q:
            for idx in (range(6), REV):
                term = q
                for j, i in enumerate(u):
                    term *= values[idx[i]] - (0 if means else u[:j].count(i))
                result += term
    return result


def add(x, y):
    return tuple(i + j for i, j in zip(x, y, strict=True))


def difference(poly, x, indices):
    if not indices:
        return poly(x)
    i, *tail = indices
    return difference(poly, add(x, UNIT[i]), tail) - difference(poly, x, tail)


def grid(poly):
    """At fixed a,b,c-b the polynomial is quadratic in the last three coordinates."""
    side = range(K + 2)
    values = []
    for abc in product(side, repeat=3):

        def v(d, e, f, abc=abc):
            return poly(abc + (d, e, f))

        h = v(0, 0, 0)
        d1, e1, f1 = v(1, 0, 0) - h, v(0, 1, 0) - h, v(0, 0, 1) - h
        dd = v(2, 0, 0) - 2 * d1 - h
        ee = v(0, 2, 0) - 2 * e1 - h
        ff = v(0, 0, 2) - 2 * f1 - h
        de = v(1, 1, 0) - d1 - e1 - h
        df = v(1, 0, 1) - d1 - f1 - h
        ef = v(0, 1, 1) - e1 - f1 - h
        for d, e in product(side, repeat=2):
            z = h + d * d1 + e * e1 + d * e * de + comb(d, 2) * dd + comb(e, 2) * ee
            slope = f1 + d * df + e * ef
            values.extend(z + f * slope + comb(f, 2) * ff for f in side)
    return values


def verify_integer(row, table):
    assert row[-1] >= 0

    def poly(x):
        a, b, r, d, e, f = x
        c = b + r
        return row[-1] * (cube(a + b) + cube(a + c)) - polynomial(
            row, (a, b, c, d, e, f), False
        )

    for indices in combinations_with_replacement(range(6), 3):
        assert difference(poly, ZERO, indices) >= 0
    for indices in combinations_with_replacement(range(6), 2):
        at = tuple(K if i in indices else 0 for i in range(6))
        assert difference(poly, at, indices) >= 0
    values = grid(poly)
    stride = [(K + 2) ** (5 - i) for i in range(6)]
    for i in range(6):
        step = stride[i]
        for start in range(K * step, len(values), step * (K + 2)):
            for pos in range(start, start + step):
                assert values[pos + step] >= values[pos]
    count = 0

    def adj(x, y):
        return table[min(x, 5) + 6 * min(y, 2)]

    for a, b, r, d, e, f in product(range(K + 1), repeat=6):
        x = a + b
        y = d + e
        xp = x + r
        yp = d + f
        if x + y and xp + yp:
            pos = (
                a * stride[0]
                + b * stride[1]
                + r * stride[2]
                + d * stride[3]
                + e * stride[4]
                + f
            )
            assert values[pos] >= adj(x, y) + adj(xp, yp), (a, b, r, d, e, f)
            count += 1
    return count


def bernstein(values):
    """Interpolate in the Bernstein basis at equally spaced rational arguments."""
    d = len(values) - 1
    assert d in (2, 3)
    y0, yd = values[0], values[-1]
    if d == 2:
        out = [y0, 2 * values[1] - (y0 + yd) / 2, yd]
    else:
        a = (27 * values[1] - 8 * y0 - yd) / 6
        b = (27 * values[2] - y0 - 8 * yd) / 6
        out = [y0, (2 * a - b) / 3, (2 * b - a) / 3, yd]
    for i, val in enumerate(values):
        assert (
            sum(comb(d, j) * i**j * (d - i) ** (d - j) * v for j, v in enumerate(out))
            == d**d * val
        )
    return out


def parameters(bounds, row1, row2):
    left, right, low, high, s1, s2 = bounds
    assert left < right and low < high and 0 < s1 < s2 < 1

    def expected(row, s, M, t, v):
        u = (t if high <= s else s) * v
        p = s - u
        m = M - t
        U = (2 - t) ** 3 - 6 * (m - 1) * (2 - M)
        return Q(polynomial(row, (m - p, p, p, t - u, u, u), True), 2) - row[-1] * U

    pts = list(product(range(3), range(4), range(4), range(4)))
    coef = {}
    for i, j, k, l in pts:
        M = left + (right - left) * i / 2
        t = low + (high - low) * j / 3
        coef[i, j, k, l] = expected(row1, s1, M, t, Q(k, 3)) + expected(
            row2, s2, M, t, Q(l, 3)
        )
    for axis, dim in enumerate((3, 4, 4, 4)):
        for pt in pts:
            if pt[axis] == 0:
                ids = [pt[:axis] + (k,) + pt[axis + 1 :] for k in range(dim)]
                vals = bernstein([coef[i] for i in ids])
                coef.update(zip(ids, vals, strict=True))
    return min(coef.values())


def read():

    data = []
    for section in CERTIFICATES.strip().split("\n\n"):
        r, a, b, p = section.splitlines()
        ranges = tuple(map(Q, r.split()))
        u, v, table = [tuple(map(int, line.split())) for line in (a, b, p)]
        assert (
            len(ranges) == 6
            and len(u) == len(v) == len(ORDERS) + 1
            and len(table) == 18
        )
        data.append((ranges, u, v, table))
    return data


def main():
    cards = read()
    points = 0
    for i, (bounds, a, b, p) in enumerate(cards, 1):
        margin = parameters(bounds, a, b)
        assert margin > 900
        for row, sign in ((a, 1), (b, -1)):
            points += verify_integer(row, tuple(sign * v for v in p))
        print(f"Region {i}, exact lower bound {margin}", flush=True)
    ms = sorted({Q(3, 2), Q(2)} | {v for p, *_ in cards for v in p[:2]})
    ts = sorted({Q(0), Q(5, 9)} | {v for p, *_ in cards for v in p[2:4]})
    for (l, h), (a, b) in product(pairwise(ms), pairwise(ts)):
        assert any(
            x <= l < h <= y and z <= a < b <= w for (x, y, z, w, _, _), *_ in cards
        )
    print(f"{len(ORDERS)} symmetrized monomials, {points} finite tests")
    n = 2 * len(cards)
    print(
        f"{n * 6 * (K + 2) ** 5} first, {n * 21} second and {n * 56} third differences"
    )
    print(f"{len(cards) * 3 * 4**3} Bernstein coefficients, all rectangles covered")


if __name__ == "__main__":
    main()
