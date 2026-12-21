"""Exact finite-coset tests of the projections and the exterior overlaps."""

from itertools import product


def signature(mask):
    # Bounded non-additive test, zero at empty marks.
    return (3 * mask + mask.bit_count() ** 2) % 17


def projections(p):
    checks = sectors = norms = 0
    # lambda runs through p^-2 Z_p / p Z_p.
    # After division of a root by p it runs through p^-3 Z_p / Z_p.
    for levels in product((-1, 0, 1), repeat=3):
        for retained in range(1, 8):
            mask = sum(
                1 << i for i, v in enumerate(levels) if v == 0 and (retained >> i) & 1
            )
            f = signature(mask)
            before = after = 0
            for x in range(p**3):
                # Apply the coset average to the original argument.
                ordinary = f * int(x % (p**2) == 0)
                total = sum(f for j in range(p) if (x + p * j) % (p**2) == 0)
                assert total == f * int(x % p == 0)
                if total != ordinary:
                    assert x % p == 0 and x % (p**2) != 0
                    sectors += 1
                before += ordinary**2
                after += total**2

                # l P_l f_l at the dilated argument equals f_l.
                shifted = sum(f for j in range(p) if (x + p * p * j) % (p**3) == 0)
                assert shifted == ordinary
                checks += 1
            assert p * before == after
            norms += 1
    return checks, sectors, norms


def intersections():
    checks = witnesses = 0
    # A root is described by its two valuation differences from d_p,d_q.
    # Both common coordinates have valuation -1 after centering.
    tags = list(product(range(-1, 3), repeat=2))
    for cluster in product(tags, repeat=3):
        left = [(a, b) for a, b in cluster if a == 0 and b - 1 >= 0]
        right = [(a, b) for a, b in cluster if b == 0 and a - 1 >= 0]
        if left and right:
            assert all(b > 0 for a, b in left)
            assert all(a > 0 for a, b in right)
            # Distinct roots must witness the two exteriors.
            assert len(left) + len(right) <= 3
            witnesses += 1
        checks += 1
    return checks, witnesses


if __name__ == "__main__":
    totals = [projections(p) for p in (2, 3, 5, 7)]
    print(
        "coset tests, exterior cases, norm identities",
        *map(sum, zip(*totals, strict=True)),
    )
    print("clusters, double exteriors", *intersections())
