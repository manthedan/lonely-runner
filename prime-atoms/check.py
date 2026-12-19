"""Finite diagnostics for prime-atoms. Run with assertions enabled."""

from collections import Counter
from itertools import product
from math import prod


def check_residues():
    """Exact Bernoulli projections, including nonuniform root frequencies."""
    masks = projections = 0
    for primes in [(2, 3), (2, 5), (3, 5)]:
        size = prod(primes)
        for bits in product((0, 1), repeat=size):
            masks += 1
            mass = sum(bits)
            captured = 0
            for p in primes:
                row = [sum(bits[i::p]) for i in range(p)]
                # Scaled by size squared, this is the squared norm.
                energy = p * sum(x * x for x in row) - mass**2
                assert energy == sum(
                    bits[i] * (p * row[i % p] - mass) for i in range(size)
                )
                assert sum(row) == mass
                captured += energy
                projections += 1
            assert 0 <= captured <= mass * (size - mass)
    print(f"Residues: {masks:,} indicators, {projections:,} projections")


def check_classes():
    """Two different endpoint weights and all cyclic positions."""
    tests = 0
    for size in range(1, 9):
        for colors in product(range(3), repeat=size):
            left = [1 + (i * 3 + 1) % 7 for i in range(size)]
            right = [1 + (i * 5 + 2) % 4 for i in range(size)]
            pairing = sum(
                left[i] * right[(i + t) % size]
                for i in range(size)
                for t in range(size)
                if colors[i] == colors[(i + t) % size]
            )
            weights = [
                [sum(v[i] for i in range(size) if colors[i] == c) for c in range(3)]
                for v in (left, right)
            ]
            assert pairing == sum(a * b for a, b in zip(*weights))
            assert pairing <= sum(left) * max(weights[1])
            tests += 1
    print(f"Classes: {tests:,} weighted cyclic averages")


def check_cocycles():
    """Periodic integer cocycles. Compare the two collision counts."""
    walks = comparisons = 0
    for n in range(1, 10):
        for increments in product((-1, 2), repeat=n):
            walks += 1
            prefix = [0]
            for x in increments * 2:
                prefix.append(prefix[-1] + x)
            # z(i,t) includes deterministic first coordinate t.
            displacement = [
                [prefix[i + t] - prefix[i] for t in range(n)] for i in range(n)
            ]
            lhs = sum(
                sum(r * r for r in Counter(column).values())
                for column in zip(*displacement)
            )
            rhs = 0
            for i, j in product(range(n), repeat=2):
                d = (j - i) % n
                for t in range(n):
                    delta = displacement[i][t] - displacement[j][t]
                    assert delta == displacement[i][d] - displacement[(i + t) % n][d]
                    comparisons += 1
                    rhs += int(delta == 0)
            assert lhs == rhs
    print(f"Cocycles: {walks:,} walks, {comparisons:,} comparisons")


def check_tubes():
    """L is the first coordinate. Use slopes a/q and a short vector h."""
    cases = shifts = 0
    repeats = 5
    for r, p, q in product(range(1, 5), (7, 13, 31), (19, 23)):
        for a in product(range(-1, 2), repeat=r - 1):
            for extra in (0, 1):
                h = (q + extra, *a)

                # Max norm on the hidden directions.
                def width(v, q=q, a=a):
                    return max([0] + [abs(q * x - v[0] * z) for x, z in zip(v[1:], a)])

                def color(v, p=p, h=h):
                    return (
                        sum(
                            (i + 1) * (h[0] * x - v[0] * z)
                            for i, (x, z) in enumerate(zip(v[1:], h[1:]))
                        )
                        % p
                    )

                assert repeats * width(h) <= q
                selected = {}
                for t in range(-p, p + 1):
                    centers = [t * z // q for z in a]
                    for offset in product((-1, 0, 1), repeat=r - 1):
                        v = (t, *(x + y for x, y in zip(centers, offset)))
                        if width(v) <= q:
                            selected[color(v)] = v
                tube = set()
                for label, v in selected.items():
                    for j in range(1, repeats + 1):
                        u = tuple(x + j * y for x, y in zip(v, h))
                        assert color(u) == label
                        assert width(u) <= 2 * q
                        assert u not in tube
                        tube.add(u)
                        shifts += 1
                assert len(tube) == len(selected) * repeats
                assert len(tube) <= (2 * p + 1 + repeats * h[0]) * 5 ** (r - 1)
                cases += 1
    print(f"Tubes: {cases:,} choices, {shifts:,} distinct shifts")


def check_transfer():
    """Test the nonnegative Fourier inequality by counting quadruples."""
    inequalities = identities = 0
    for n in range(2, 11):
        for mask in product(range(2), repeat=n):
            support = [r for r, bit in enumerate(mask) if bit]
            pairs = Counter((x - y) % n for x, y in product(support, repeat=2))
            # Ordered pairs of equal differences give the squared autocorrelation.
            mass = sum(t * t for t in pairs.values())
            for d in range(2, n + 1):
                if n % d:
                    continue
                restricted = sum(t * t for v, t in pairs.items() if v % d == 0)
                assert mass <= d * restricted
                inequalities += 1
                # For a fixed difference of the pair origins, the ordered
                # second endpoints contribute one more pair in that fiber.
                gram = 0
                for gap in range(n):
                    joint = Counter(x % d for x in support if mask[(x + gap) % n])
                    gram += sum(t * t for t in joint.values())
                assert gram == restricted
                identities += 1
    print(f"Transfer: {inequalities:,} inequalities, {identities:,} identities")


if __name__ == "__main__":
    check_residues()
    check_classes()
    check_cocycles()
    check_tubes()
    check_transfer()
