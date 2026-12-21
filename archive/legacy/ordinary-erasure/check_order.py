"""Check the recovery of divided mark counts from grouped backwards indices."""

from fractions import Fraction as F
from itertools import product
from math import isqrt, log


def valuation(value, prime):
    exponent = 0
    while value % prime == 0:
        exponent += 1
        value //= prime
    return exponent


def run():
    groups = points = survivors = boundary = 0
    for q, phase, cutoff in product(
        (199, 211, 487, 991, 1301, 2347, 4001),
        (F(-1, 4), F(1, 5)),
        (0, 3, 11),
    ):
        # Earlier uncut points have distances j + phase with small periodic offsets.
        records = {}
        direct = {}
        times = {}
        for n in range(1, 2 * q + 1):
            j = n + cutoff
            tick = F(j) + phase + F((13 * j) % 11, 32)
            times[n] = tick / q
            entries = [2 * j + 7, 3 * j + 17, 5 * j + 4, 7 * j + 9, 11 * j + 2]
            direct[n] = sorted(
                (valuation(x // q, 2), valuation(x // q, 3))
                for x in entries
                if x % q == 0
            )
            k = isqrt(n)
            if k * k / log(k + 2) <= q <= k * k * log(k + 2):
                records[n] = sorted(
                    (min(k, valuation(x, 2)), min(k, valuation(x, 3)))
                    for x in entries
                    if x % q == 0
                )
            else:
                records[n] = []
        for k in range(1, isqrt(2 * q) + 1):
            groups += 1
            approx = F(k * k, q)
            for n in range(k * k, min(2 * q + 1, (k + 1) ** 2)):
                points += 1
                if any(F(3, 4) <= z <= F(5, 4) for z in (approx, times[n])):
                    assert abs(approx - times[n]) <= F(2 * k + cutoff + 2, q)
                    assert direct[n] == records[n]
                    survivors += len(direct[n])
                    if bool(direct[n]) and (
                        (F(3, 4) <= approx <= F(5, 4))
                        != (F(3, 4) <= times[n] <= F(5, 4))
                    ):
                        boundary += 1
                        assert any(
                            abs(times[n] - end) <= F(2 * k + cutoff + 2, q)
                            for end in (F(3, 4), F(5, 4))
                        )
    assert boundary and survivors
    print(
        f"{groups} groups, {points} point indices, {survivors} recovered entries, "
        f"{boundary} endpoint exceptions"
    )


if __name__ == "__main__":
    run()
