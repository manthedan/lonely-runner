"""Exact checks for the two-time lower bound on the uncovered fraction."""

from fractions import Fraction

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

CAP = 120
S = Fraction(9, 25)


def pair(n):
    return n * (n - 1)


def triple(n):
    return n * (n - 1) * (n - 2)


def side(x, y):
    """54 times the left-side cost of one endpoint, before capping."""
    return (
        -540
        + 432 * x
        + 540 * y
        - 54 * pair(x)
        - 432 * x * y
        - 189 * pair(y)
        + 2 * triple(x)
        + 54 * pair(x) * y
        + 108 * pair(y) * x
        + 27 * triple(y)
    )


def integers():
    # The capped bound for n >= CAP+3 is increasing here.
    assert -540 + (2 * CAP - 216) * pair(CAP + 3) >= 540
    ncases = pairs = 0
    for y in range(CAP + 3):
        cost = [side(x, y) for x in range(CAP + 3 - y)]
        for x, value in enumerate(cost):
            assert value >= -540
            pairs += 1
            for z, other in enumerate(cost):
                u = x + y + z
                raw = value + other + 216 * x * z
                assert raw == 54 * (
                    (y - 1) * (u - 4) * (u - 5) + (6 - 2 * y) * x * z
                ) + 2 * (triple(x) + triple(z))
                assert raw >= -648 * ((x + y == 0) + (z + y == 0))
                ncases += 1
    print(f"checked {pairs} endpoint costs and {ncases} two-time configurations")


def q(b):
    value = (
        b**3
        - 7 * b**2
        + 20 * b
        - 20
        + 4 * S * (b - 2) ** 2
        + 2 * (b + 1) * S**2
        + 2 * S**3 / 27
    )
    single = (
        -10
        + 8 * S
        + 10 * b
        - S**2
        - 8 * S * b
        - 7 * b**2 / 2
        + S**3 / 27
        + S**2 * b
        + 2 * S * b**2
        + b**3 / 2
    )
    assert value == 2 * single + 4 * S**2
    return value


def bounds():
    eps = Fraction(1, 10**7)
    assert (-14 + 8 * S) ** 2 < 12 * (20 - 16 * S + 2 * S**2)
    assert -q(Fraction(0)) / 24 <= 1 - S
    for radius, target in [
        (Fraction(1), Fraction(309, 10000)),
        (Fraction(1359, 1250), Fraction(28, 10**6)),
    ]:
        bound = -q(2 * radius - S) / 24 - eps
        assert bound > target
        print(f"radius factor {radius} gives {bound} > {target}")


if __name__ == "__main__":
    integers()
    bounds()
