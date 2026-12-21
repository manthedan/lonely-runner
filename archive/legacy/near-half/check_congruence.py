"""Discrete character checks and the three return thresholds."""

from fractions import Fraction as F
from itertools import product


def verify_thresholds():
    # log(3/2) > 2t with t = ((3/2)-1)/((3/2)+1) = 1/5.
    assert 2 * F(1, 5) == F(".4")
    delta = F(0)
    for j in (11, 8, 7):
        p = F(".094") + F(".4") * delta + delta**2 / 2
        assert p > F(1, j)
        print(f"times {j}, lower bound on hole measure {p} > 1/{j}")
        delta = F(j - 1, j * j)
        assert delta == F(1, j) * (1 - F(1, j))
    assert (1 + delta) / 2 == F(55, 98)


def verify_characters():
    cases = nonzero = 0
    for g, v, w in product((11, 15, 23, 25, 29, 33), range(1, 19), range(1, 19)):
        h = 2
        if any(
            (a * v + b * w) % g == 0
            for a, b in product(range(-h, h + 1), repeat=2)
            if a or b
        ):
            continue
        # A product of translated squared geometric sums of length h+1.
        # Count its zero-frequency terms on the lifts by direct enumeration.
        terms = 0
        for i, j, k, l in product(range(h + 1), repeat=4):
            if (v * (i - j) + w * (k - l)) % g == 0:
                assert i == j and k == l
                terms += 1
            else:
                nonzero += 1
        assert terms == (h + 1) ** 2
        cases += 1
    assert cases > 0
    print(f"nonresonant label pairs {cases}, vanished characters {nonzero}")


if __name__ == "__main__":
    verify_thresholds()
    verify_characters()
