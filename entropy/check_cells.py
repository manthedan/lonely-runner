"""Finite p-adic coordinates under shear, rescaling and changes of denominator."""

from fractions import Fraction as F
from itertools import product


def residue(value, p, level):
    modulus = p**level
    assert value.denominator % p
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def verify():
    ratios = shifts = children = 0
    for p in (2, 3, 5, 7):
        for r, j in product(range(3), repeat=2):
            # lambda belongs to p^{-j} Z_p, with the first
            # three digits specified after multiplication by p^j.
            for k in range(p**3):
                q = F(k, p**j)
                columns = []
                for v in (1, p + 1, 2 * p + 1):
                    u = p**r * v
                    a = u * q
                    observed = residue((a * p**j) / (p**r), p, 3)
                    recovered = observed * pow(v, -1, p**3) % (p**3)
                    assert recovered == k
                    assert residue(p**j * (p * a / u), p, 3) == p * k % (p**3)
                    ratios += 1
                    columns.append((u, a))
                for displacement in (-2, 1, p + 3):
                    transformed = {
                        residue(p**j * (a + F(displacement, p**j) * u) / u, p, 3)
                        for u, a in columns
                    }
                    assert transformed == {(k + displacement) % (p**3)}
                    shifts += 1
                # Difference in normalized residues controls
                # simultaneous membership in a finer ball.
                coarse = k % (p * p)
                leaves = {coarse + (p * p) * h for h in range(p)}
                assert k in leaves and len(leaves) == p
                children += len(leaves)
    print(
        f"{ratios} finite ratios, {shifts} common shears, {children} refined ball incidences"
    )


def separated():
    checked = 0
    for p in (2, 3, 5, 7):
        for m_low, level, denominator in product(range(3), range(1, 5), range(4)):
            m_high = m_low + level + denominator
            for u in range(1, 2 * p + 1):
                for b in (-5, -1, 1, 3):
                    step = F(b, p ** (denominator + m_low))
                    assert step * p**m_low * u == F(b * u, p**denominator)
                    assert residue(step * p**m_high * u, p, level) == 0
                    checked += 1
    print(f"{checked} shears fixing higher valuation residues")


if __name__ == "__main__":
    verify()
    separated()
