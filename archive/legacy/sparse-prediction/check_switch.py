"""Finite adelic cylinder identities from switch.md §§1–3."""

from fractions import Fraction as F
from itertools import combinations, product
from math import prod

PRIMES = (2, 3, 5, 7)
UNIT = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))


def cylinder_weight(threshold):
    return prod(F(p) ** (-a) for p, a in zip(PRIMES, threshold))


def intersection(*thresholds):
    return tuple(max(column) for column in zip(*thresholds))


def shift(threshold, *increments):
    return tuple(sum(column) for column in zip(threshold, *increments))


def neg(v):
    return tuple(-x for x in v)


def cylinder_measure(*families):
    # A window family is a union of cylinders {v_p(a) >= b_p}.
    # Intersect the unions, using inclusion-exclusion within each.
    def signed(family):
        for size in range(1, len(family) + 1):
            for subset in combinations(family, size):
                yield (-1) ** (size + 1), intersection(*subset)

    total = F()
    for choices in product(*(signed(f) for f in families)):
        signs, bounds = zip(*choices)
        total += prod(signs) * cylinder_weight(intersection(*bounds))
    return total


def translate(family, *deltas):
    return tuple(shift(b, *deltas) for b in family)


def verify():
    n_overlap = n_gain = n_annulus = 0
    for family in [
        ((0, 0, 0, 0),),
        ((-1, 1, 0, 0), (1, -1, 0, 1)),
        ((0, 0, -1, 1), (-1, 0, 1, 1), (1, -1, 0, 0)),
        ((1, 1, 1, -1), (1, 0, -1, 0), (-1, -1, 1, 0)),
    ]:
        mass = cylinder_measure(family)
        for i, p in enumerate(PRIMES):
            pu = translate(family, UNIT[i])
            assert cylinder_measure(pu) == mass / p
            assert cylinder_measure(family, pu) == mass / p
            # Dividing the coordinate by p may drop an eligible root.
            # Use one chamber per lost root for measures with multiplicity.
            for b in family:
                threshold = translate((b,), UNIT[i])
                lost = cylinder_measure(pu, (b,)) - cylinder_measure(pu, threshold)
                gained = cylinder_measure(
                    family, translate((b,), neg(UNIT[i]))
                ) - cylinder_measure(family, (b,))
                assert lost >= 0 and gained == p * lost
                n_gain += 1
            for j, l in enumerate(PRIMES):
                lu = translate(family, UNIT[j])
                ratio = translate(family, UNIT[i], neg(UNIT[j]))
                target = cylinder_measure(family, ratio)
                assert target == l * cylinder_measure(pu, lu)
                n_overlap += 1
                # Check both signs of the annular intersection after a
                # third prime dilation. Each interval [a,b] and its
                # negative contribute equally.
                for k, r in enumerate(PRIMES):
                    a, b = F(2, 3), F(13, 5)
                    support_length = max(
                        F(), min(b * r / p, b * r / l) - max(a * r / p, a * r / l)
                    )
                    source = translate(family, UNIT[k], neg(UNIT[i]))
                    other = translate(family, UNIT[k], neg(UNIT[j]))
                    source_mass = cylinder_measure(source, other)
                    assert source_mass * r == p * target
                    assert 2 * support_length * source_mass <= 2 * (b - a) * target
                    n_annulus += 1
    print(
        f"{n_overlap} cylinder overlaps, {n_gain} root losses and {n_annulus} two-sided annuli"
    )


if __name__ == "__main__":
    verify()
