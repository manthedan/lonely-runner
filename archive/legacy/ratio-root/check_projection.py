"""Exact checks of the selection and its inverse on small valuation profiles."""

from fractions import Fraction
from itertools import product


def integral_at(x, p):
    return x.denominator % p != 0


def divisible(x, h):
    return x.numerator % h == 0


def eligible(cell, p):
    levels, lam = cell
    return tuple((e, p**e * lam) for e in levels if integral_at(p**e * lam, p))


def main():
    tests = high = added = plateaus = partial = 0
    for p in [2, 3, 5]:
        levels = [(0,), (1,), (2,), (3,), (0, 1, 2), (0, 2), (1, 3), (2, 3)]
        inputs = []
        for choices in levels:
            for i in range(4):
                lam = Fraction(1 + p * i, p**i)
                roots = eligible((choices, lam), p)
                if roots:
                    inputs.append((choices, lam, roots))
        for x, y in product(inputs, repeat=2):
            e = min(x[2][-1][0], y[2][-1][0])
            for power in [1, 2]:
                h = p**power
                for digit in range(h):
                    for choices, lam, narrow in [x, y]:
                        old_lam = h * lam - Fraction(digit, p**e)
                        old = eligible((choices, old_lam), p)
                        assert old[-1][0] == narrow[-1][0]
                        added += int(len(old) > len(narrow))
                        mapped = []
                        for a, v in old:
                            if a < e:
                                continue
                            z = v + digit * p ** (a - e)
                            if divisible(z, h):
                                mapped.append((a, z / h))
                            if a >= e + power and any(d == a for d, _ in narrow):
                                assert divisible(v, h)
                                high += 1
                        assert mapped == [(a, v) for a, v in narrow if a >= e]
                        partial += int(len(mapped) < len(old))
                        if narrow[-1][0] == e:
                            a, v = old[-1]
                            assert a == e
                            assert divisible(v + digit, h)
                            assert not divisible(v + ((digit + 1) % h), h)
                            if digit % p:
                                assert all(
                                    a == e and not divisible(v, p) for a, v in old
                                )
                                plateaus += 1
                        tests += 1
    assert min(added, high, partial, plateaus) > 0
    print("lifted clusters", tests)
    print("new roots", added)
    print("partial selections", partial)
    print("high marks", high)
    print("unit representatives", plateaus)


if __name__ == "__main__":
    main()
