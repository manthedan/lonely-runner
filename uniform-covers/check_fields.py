"""Exact weighted Segre tensors for x=[1:theta], theta^r=2, r=2,3,4.

Write zeta for exp(2 pi i/r). Each entry in the ordered tensor has
the same form theta^e zeta^f as every term of its weighted orbit sum.
Cyclotomic arithmetic uses coefficient pairs in 1,zeta. Reconstruction
checks the tensor product Fourier inversion polynomial by polynomial.
"""

from itertools import permutations, product

ROOTS = {
    2: ((1, 0), (-1, 0)),
    3: ((1, 0), (0, 1), (-1, -1)),
    4: ((1, 0), (0, 1), (-1, 0), (0, -1)),
}


def phase(indices, powers):
    return sum(a * b for a, b in zip(indices, powers, strict=True))


def rational_entry(r, orderings, degrees, scale):
    """Factor out the common theta power, then evaluate the root sum."""
    root_sum = [0, 0]
    for order in orderings:
        p = (phase(order, degrees) + scale * sum(order)) % r
        a, b = ROOTS[r][p]
        root_sum[0] += a
        root_sum[1] += b
    assert root_sum[1] == 0
    power = sum(degrees) + r * scale
    assert power % r == 0 or not root_sum[0]
    return root_sum[0] * 2 ** (power // r)


def check(r):
    indices = tuple(range(r))
    orderings = tuple(permutations(indices))
    norm = 2 * (-1) ** (r + 1)
    blocks = nonzero = reconstructed = 0
    # The roots of T^r-2 are zeta^j theta, indexed by j=0,...,r-1.
    for alpha in product(range(2), repeat=r):
        # At coordinate alpha, the desired ordered entry is
        # theta^sum(alpha) * zeta^phase(indices,alpha).
        restored = [0, 0]
        for m in product(indices, repeat=r):
            degrees = tuple(a + b for a, b in zip(alpha, m, strict=True))
            value = rational_entry(r, orderings, degrees, 0)
            scaled = rational_entry(r, orderings, degrees, 1)
            assert scaled == norm * value
            blocks += 1
            if value:
                nonzero += 1
                # Inverse weight r^(-r) theta^(-sum m) zeta^(-<id,m>).
                # Accumulate r^r times the inverse, factored by theta^sum(alpha).
                quotient, rem = divmod(value, 2 ** (sum(degrees) // r))
                assert rem == 0
                a, b = ROOTS[r][(-phase(indices, m)) % r]
                restored[0] += quotient * a
                restored[1] += quotient * b
        target = ROOTS[r][phase(indices, alpha) % r]
        assert tuple(restored) == tuple(r**r * t for t in target)
        reconstructed += 1
    print(
        f"degree {r}: {blocks} rational entries with norm test, "
        f"{nonzero} nonzero, {reconstructed} reconstructed"
    )


if __name__ == "__main__":
    for degree in ROOTS:
        check(degree)
