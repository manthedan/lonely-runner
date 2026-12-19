"""Check key collisions and arithmetic recovery from coefficient divisors."""

from collections import defaultdict
from itertools import permutations
from math import gcd


def tests(x):
    vertices = defaultdict(list)
    primes = (43, 47, 53, 59, 61, 67, 71, 73)
    for y in primes:
        for U in range(1, 26):
            for W in range(1, 26 // U + 1):
                d = gcd(x, W)
                key = (d, (U * y * pow(W // d, -1, x // d)) % (x // d))
                vertices[key].append((y, U, W))
    same = diff = nonunit = nonprim = 0
    inverse = set()
    for (d, _), options in vertices.items():
        for (y, U, W), (z, A, B) in permutations(options, 2):
            C = U * B
            D = A * W
            det = C * y - D * z
            assert det % x == 0
            if y == z:
                # Use an explicit test for the large-modulus condition.
                if max(C, D) < x:
                    assert C == D
                    same += 1
                continue
            if det == 0:
                continue
            signature = (x, y, z, C, D, det // x, U, W)
            assert signature not in inverse
            inverse.add(signature)
            assert C // U == B and D // W == A
            nonunit += int(d > 1)
            nonprim += int(gcd(C, D, det // x) > 1)
            diff += 1
    return len(vertices), same, diff, nonunit, nonprim


if __name__ == "__main__":
    counts = list(map(sum, zip(*(tests(x) for x in (30, 36, 60, 100, 144)))))
    assert min(counts) > 0
    print("keys same different nonunit nonprimitive", *counts)
