"""Integer checks for common dilation of the axis and a presentation."""

from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def check():
    cases = labels = pairs = 0
    for G in range(1, 34):
        for D in range(1, 23):
            for L in (4, 5, 16, 17, 39, 101):
                for extra in (1, 3, 10, 12, 17**42):
                    omega = lcm(G, D) * extra
                    C = omega * (L + 1) // G
                    r = gcd(C, omega // D)
                    c = C // r
                    assert (L + 1) * D % c == 0
                    assert c * G == omega * (L + 1) // r
                    for x, y in ((0, 1), (2, -1), (1, 3), (5, -2)):
                        z = omega * (L * x + (L + 1) * y) // D
                        assert z % r == 0
                        for v in (1, 6, 15, 28, 39):
                            assert (C * v) % r == 0
                            assert G // gcd(G, v) == (c * G) // gcd(c * G, c * v)
                            assert C * v // r == c * v
                            labels += 1
                            for m, n in ((1, 2), (0, 0), (c * v, z // r), (6, 3)):
                                assert ((C * v) * n == z * m) == (
                                    (c * v) * n == (z // r) * m
                                )
                                pairs += 1
                    cases += 1
    print(
        f"common dilations {cases:,}, labels {labels:,}, center comparisons {pairs:,}"
    )


if __name__ == "__main__":
    check()
