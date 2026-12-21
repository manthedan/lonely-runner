"""Finite checks of the sweep and the common dilation of the mesh."""

from fractions import Fraction as F
from itertools import product


def averaged_count(d, w, eta):
    """Integral of the number of nonzero levels, divided by interval length."""
    d = abs(d)
    if not d:
        return 2 * int(w)
    total = F()
    for level in range(-int(w), 1 + int(d * (1 + eta) + w)):
        if level:
            low = max(1, (level - w) / d)
            high = min(1 + eta, (level + w) / d)
            total += max(0, high - low)
    return total / eta


def sweep():
    cases = small = large = switched = 0
    for numerator in range(-80, 81):
        d = F(numerator, 15)
        for denom in (1, 2, 4, 9, 25):
            eta = F(1, denom)
            for j in (1, 2, 3, 6, 9, 10, 11, 12, 13, 14, 17, 23, 25, 47):
                w = F(j, 24)
                cost = averaged_count(d, w, eta)
                if w >= F(1, 2):
                    assert cost <= 1 + 2 * w <= 4 * w
                    large += 1
                else:
                    if cost:
                        assert abs(d) >= F(1, 4)
                        assert cost <= (2 + eta * abs(d)) * 2 * w / (eta * abs(d))
                    assert cost <= 18 * w / eta
                    small += 1
                cases += 1
                switched += cost.denominator != 1
    print("averaged windows, narrow, wide, fractional", cases, small, large, switched)


def mesh():
    from itertools import combinations_with_replacement

    jmax = 4
    patterns = [
        tuple(int(a <= t <= b) for t in range(jmax + 1))
        for a in range(jmax + 1)
        for b in range(a, jmax + 1)
    ]
    patterns.append((0,) * (jmax + 1))
    all_hits = list(product((False, True), patterns))
    cases = covered = charged = triggers = gap = 0
    for sample in combinations_with_replacement(all_hits, 4):
        x = sum(g and h[0] != h[-1] for g, h in sample)
        common = sum(h[0] and h[-1] for g, h in sample)
        misses = sum(not any(h[t] for g, h in sample) for t in range(jmax + 1))
        final = {i for i, (_, h) in enumerate(sample) if h[-1] and not h[0]}
        G = {i for i, (g, _) in enumerate(sample) if g}
        B = outside = transient = 0
        pairs = set()
        for j in range(1, jmax + 1):
            left = {
                i for i, (_, h) in enumerate(sample) if h[0] and h[j - 1] and not h[j]
            }
            right = {i for i, (_, h) in enumerate(sample) if not h[0] and h[j]}
            star = right & final
            fleeting = (right - star) & G
            assert not left & right and not left & final and not fleeting & final
            counted = set(product(left & G, star & G))
            assert not counted & pairs
            pairs.update(counted)
            B += len(counted)
            outside += len(left) * len(right) - len(left & G) * len(right & G)
            transient += len(left & G) * len(fleeting) * len(final)

        # The pointwise inequality used before integrating the triple charge.
        C = max(B, int(not common))
        assert 4 * B <= x * x and C <= B + misses + outside + transient
        cases += 1
        covered += not misses
        gap += not common and not misses
        triggers += bool(transient)
        if C > B + misses + outside:
            charged += 1
    assert charged > 0
    print(
        "mesh patterns, covered, no common, transient, necessary",
        cases,
        covered,
        gap,
        triggers,
        charged,
    )


def price():
    s = F(1, 3)
    J = 10**7
    p = F(1, 10**16)
    upper = -F(1, 10**4) + 7 * (5 * s * s / (2 * J) + (J + 1) * p)
    lower = -42 * p - F(28, 10**8)
    assert upper < -F(9, 10**5) < -F(1, 10**6) < lower
    print("price bounds", upper, lower)


if __name__ == "__main__":
    sweep()
    mesh()
    price()
