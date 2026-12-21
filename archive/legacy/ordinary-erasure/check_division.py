"""Check ordinary q-division with repeated roots and actual quotient lifts."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd


def valuation(x, prime):
    if x == 0:
        return None
    exponent = 0
    while x % prime == 0:
        exponent += 1
        x //= prime
    return exponent


def integers_in_interval(left, right):
    return range(
        -(-left.numerator // left.denominator), right.numerator // right.denominator + 1
    )


def observations(speeds, t, beta, radius):
    groups = defaultdict(list)
    for v in speeds:
        for n in integers_in_interval(v * (t - radius), v * (t + radius)):
            groups[t - F(n, v)].append((v, v * beta - n))
    return dict(groups)


def check_division():
    cases = observations_count = dropped = partial = 0
    for speeds, t, beta, radius, q in product(
        [(2, 3, 4, 6, 12), (5, 10, 15, 30), (1, 9, 16, 25)],
        [F(0), F(3, 7), F(11, 13)],
        range(-3, 7),
        [F(1, 4), F(3, 5)],
        [2, 3, 5, 7],
    ):
        rows = observations(speeds, t, beta, radius)
        r = -beta % q
        divided = observations(speeds, (t + r) / q, (beta + r) // q, radius / q)
        projected = {}
        for s, old in rows.items():
            new = [(v, a // q) for v, a in old if a % q == 0]
            if not new:
                dropped += 1
                continue
            partial += int(len(new) < len(old))
            observations_count += len(new)
            projected[s / q] = new
            for v, a in new:
                for prime in [2, 3, 5, 7]:
                    x, y = valuation(a, prime), valuation(q * a, prime)
                    assert x is y is None or x + int(prime == q) == y
                for modulus in [12, 35, 60]:
                    shift = -((beta + r) // q) % modulus
                    n = v * ((beta + r) // q) - a
                    assert gcd(n + v * shift, modulus) == gcd(a, modulus)
        assert projected == divided
        cases += 1
    assert partial and dropped
    print(
        f"{cases} divisions, {observations_count} surviving roots, "
        f"{dropped} empty times, {partial} partial clusters"
    )


def check_masks():
    cases = crossings = 0
    for v, scale, d, copies, horizon in product(
        [1, 2, 5, 6, 12], [2, 17, 64], [2, 6, 10, 12, 15], [1, 3], [F(2, 3), F(7, 4)]
    ):

        def intervals(g, d=d, horizon=horizon):
            return [(-horizon, horizon)] if (d // g + g) % 3 != 0 else []

        volume = (
            sum(right - left for a in range(d) for left, right in intervals(gcd(a, d)))
            / d
        )
        length = d * copies
        measured = F(0)
        for n in integers_in_interval(
            -v * horizon / scale, v * (length + horizon / scale)
        ):
            for left, right in intervals(gcd(n, d)):
                low = max(F(0), F(n, v) + left / scale)
                high = min(F(length), F(n, v) + right / scale)
                if high > low:
                    measured += high - low
                    crossings += 1
        assert measured / length == F(v, scale) * volume
        cases += 1
    print(f"{cases} mask integrals, {crossings} positive interval intersections")


if __name__ == "__main__":
    check_division()
    check_masks()
