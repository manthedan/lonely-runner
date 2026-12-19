"""Exact finite checks for the two-color inequality in turnover.md.

Run python3 -IB check_turnover.py with assertions enabled.
"""

from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import prod

if not __debug__:
    raise RuntimeError("Enable assertions.")


# A repeated letter encodes a falling factorial in that coordinate.
POLY = {
    "": 1536,
    "a": -1536,
    "b": -1236,
    "d": -1536,
    "e": -1236,
    "aa": 540,
    "ab": 1218,
    "ad": 1240,
    "ae": 1236,
    "bb": 177,
    "bd": 1236,
    "be": 330,
    "aaa": -78,
    "aab": -303,
    "aad": -320,
    "aae": -312,
    "abb": -159,
    "abd": -763,
    "abe": -312,
    "add": -38,
    "ade": -176,
    "aee": -100,
    "bbb": -9,
    "bbd": -177,
    "bbe": -18,
    "bdd": -33,
    "bde": -1,
    "bee": -3,
}

BOUNDS = {"a": 8, "b": 14, "d": 19, "e": 55}
CAP = 2000


def evaluate(x):
    answer = 0
    for term, coeff in POLY.items():
        for i, letter in enumerate(term):
            coeff *= x[letter] - term[:i].count(letter)
        answer += coeff
    return answer


def difference(letter, n):
    out = {}
    for term, coeff in POLY.items():
        j = term.count(letter)
        if not j:
            continue
        coeff *= j * prod(n - i for i in range(j - 1))
        remaining = term.replace(letter, "")
        out[remaining] = out.get(remaining, 0) + coeff
    return out


def check_cutoffs():
    for letter, cutoff in BOUNDS.items():
        v0, v1, v2 = [difference(letter, cutoff + j) for j in range(3)]
        assert all(
            v0[key] <= 0
            and v1[key] <= v0[key]
            and v2[key] - v1[key] <= v1[key] - v0[key]
            for key in v0
        )
    print("Nonpositive differences beyond the four cutoffs")


def check_integer_pairs():
    peak, tested, states = 0, 0, 0
    for a in range(BOUNDS["a"] + 1):
        for d in range(BOUNDS["d"] + 1):
            best = {}
            for b, e in product(range(BOUNDS["b"] + 1), range(BOUNDS["e"] + 1)):
                val = evaluate({"a": a, "b": b, "d": d, "e": e})
                states += 1
                peak = max(val, peak)
                if a + b + d + e == 0:
                    continue
                u = b + e
                best[u] = max(best.get(u, val), val)
            for u, v in combinations_with_replacement(best, 2):
                assert best[u] + best[v] <= 600 * u * v
                tested += 1
    assert peak == 2526
    print("States", states, "maximum", peak, "pairs of maxima", tested)


def check_cap():
    extensions = {}
    for term, coeff in POLY.items():
        if len(term) == 2:
            for letter in "abde":
                k = "".join(sorted(term + letter))
                extensions[k] = extensions.get(k, 0) + coeff
    assert set(extensions) == {k for k in POLY if len(k) == 3}
    assert all(extensions[k] <= -CAP * POLY[k] for k in extensions)
    assert max(Q(v, -POLY[k]) for k, v in extensions.items()) == 1566
    assert 1536 - 1236 * (CAP + 3) < -2526
    assert sum(-POLY[k] for k in extensions) == 2802
    print("Cubic extensions", len(extensions), "largest ratio 1566")


def expected(M, t, q):
    h = Q(8, 25)
    x = {"a": M - t - h + q, "b": h - q, "d": t - q, "e": q}
    value = sum(c * prod(x[j] for j in term) for term, c in POLY.items())
    return value - 300 * h**2 + x["b"] * x["d"] * x["e"]


def power_coefficients(values):
    # Exact interpolation of a polynomial of degree at most three at 0,1,2,3.
    c0, c1, c2, c3 = values
    p3 = (c3 - 3 * c2 + 3 * c1 - c0) / 6
    p2 = (c2 - 2 * c1 + c0) / 2 - 3 * p3
    return c0, c1 - c0 - p2 - p3, p2, p3


def check_parameters():
    for t, q in product(map(Q, range(4)), repeat=2):
        _, m1, m2, m3 = power_coefficients([expected(M, t, q) for M in range(4)])
        assert 3 * m3 == -234
        assert 2 * m2 == 154 * q - 172 * t + Q(25896, 25)
        assert m1 == (
            -184 * q**2
            - 131 * q * t
            - Q(3478, 25) * q
            + 368 * t**2
            + Q(824, 5) * t
            - Q(918768, 625)
        )
    for q in map(Q, range(4)):
        _, t1, t2, t3 = power_coefficients([expected(2, t, q) for t in range(4)])
        assert 3 * t3 == -612 and 2 * t2 == 98 * q + Q(2744, 25)
        assert t1 == 284 * q**2 - 236 * q - Q(34008, 625)
    coeffs = power_coefficients([expected(2, Q(4, 7), u + Q(1, 8)) for u in range(4)])
    assert coeffs == (Q(15976231, 109760000), Q(244877, 280000), Q(323037, 1400), -135)
    h, end = Q(8, 25), Q(4, 7)
    assert -234 * 4 + Q(25896, 25) * 2 - Q(918768, 625) + 308 * h + 368 * end**2 < 0
    assert 284 * h + 98 * end < 236
    assert Q(2744, 25) ** 2 < 4 * 612 * Q(34008, 625)
    assert coeffs[2] - 135 * (h - Q(1, 8)) > 200
    assert coeffs[0] - coeffs[1] ** 2 / 800 > Q(14, 100)
    assert Q(14, 100) - h**2 * end / 4 - 2802 * Q(1, 1000000) > Q(12, 100)
    print("Exact cubic interpolation and a final margin above 0.12")


if __name__ == "__main__":
    check_cutoffs()
    check_integer_pairs()
    check_cap()
    check_parameters()
