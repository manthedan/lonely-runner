"""Finite tests for the simultaneous recurrence argument."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd


def support(scores, u):
    return max(u * a + (1 - u) * b for a, b in scores)


def two_labels(scores):
    """Compute the best worst-label success with two labels in two ways."""
    probes = {Q(0), Q(1)}
    lower = max(min(a, b) for a, b in scores)
    for (a, b), (c, d) in product(scores, repeat=2):
        # Crossing on a segment between two success vectors.
        denom = (a - b) - (c - d)
        if denom:
            t = Q(d - c, denom)
            if 0 <= t <= 1:
                assert t * a + (1 - t) * c == t * b + (1 - t) * d
                lower = max(lower, t * a + (1 - t) * c)
            # Crossing of the two support lines.
            u = Q(d - b, denom)
            if 0 <= u <= 1:
                probes.add(u)
    assert lower == min(support(scores, u) for u in probes)
    return lower


def mixtures():
    # Two children with conditional success counts out of three per label.
    vectors = tuple(product(range(4), repeat=2))
    totals = [0, 0, 0, 0]
    for a, b in product(vectors, repeat=2):
        scores = (a, b)
        gain = two_labels(scores) > max(min(pair) for pair in scores)
        totals[0] += 1
        totals[1] += gain
        child = (a[::-1], b[::-1])
        assert two_labels(child) == two_labels(scores)
        for paired in (child, child[::-1]):
            combined = tuple((x + z, y + w) for (x, y), (z, w) in zip(scores, paired))
            for step in range(7):
                u = Q(step, 6)
                s, t = support(scores, u), support(paired, u)
                r = support(combined, u)
                assert r**2 <= (s + t) ** 2 <= 2 * (s**2 + t**2)
                if r**2 == 2 * (s**2 + t**2):
                    totals[3] += 1
                    assert r == 2 * s == 2 * t
                totals[2] += 1
    print("mixtures, strict gains, support checks, equalities", *totals)


def errors():
    """Equal true labels on translated pairs force the rule kernel."""
    totals = Counter()
    for p in (2, 3, 5, 7):
        positions = tuple(product(range(p), repeat=2))
        for a, b in positions:
            if not (a or b):
                continue

            def guess(v, a=a, b=b, p=p):
                x, y = v
                return (a * x + b * y) % p

            # A balanced label assignment on a finite translated orbit.
            labels = {v: (v[0] + v[1] ** 2) % p for v in positions}
            wrong = {v: int(labels[v] != guess(v)) for v in positions}
            count = [
                sum(wrong[v] for v in positions if labels[v] == j) for j in range(p)
            ]
            for h in positions:
                if h == (0, 0):
                    continue
                moved = {v: ((v[0] + h[0]) % p, (v[1] + h[1]) % p) for v in positions}
                hits = Counter(
                    labels[v] for v in positions if labels[v] == labels[moved[v]]
                )
                if guess(h):
                    for j in range(p):
                        assert hits[j] <= 2 * count[j]
                        totals["individual"] += 1
                else:
                    assert p * p - sum(hits.values()) <= 2 * sum(count)
                    totals["whole"] += 1
    print(
        "individual and whole-label error bounds", totals["individual"], totals["whole"]
    )


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def rectangles():
    """Horizontal shifts v_i, vertical positions z_i, common line Q(1,0)."""
    grid = tuple(product(range(3), range(2)))
    shifts = (-2, -1, 1, 2)
    n = flat = full = nonconstant = 0
    for roots in product(grid, repeat=3):
        if len(set(roots)) < 3:
            continue
        for offsets in product(shifts, repeat=3):
            n += 1
            translated = tuple((x + s, y) for (x, y), s in zip(roots, offsets))
            if len(set(translated)) < 3:
                continue

            def gap(array, i, j):
                return tuple(x - y for x, y in zip(array[i], array[j]))

            if any(
                det(gap(roots, i, j), gap(translated, i, j))
                for i, j in ((0, 1), (1, 2), (2, 0))
            ):
                continue
            if len({y for _, y in roots}) == 1:
                flat += 1
                nonconstant += len(set(offsets)) != 1
            else:
                full += 1
                assert len(set(offsets)) == 1
    assert nonconstant
    print(
        "rectangles, contained, nonconstant contained, outside",
        n,
        flat,
        nonconstant,
        full,
    )


def span():
    """A common kernel for two given independent vectors requires p|det."""
    count = exceptional = 0
    grid = tuple(product(range(-3, 4), repeat=2))
    for a, b in product(grid, repeat=2):
        if not det(a, b):
            continue
        for p in (2, 3, 5, 7, 11, 13, 17, 19):

            def test(x, y, a=a, b=b, p=p):
                return all((v[0] * x + v[1] * y) % p == 0 for v in (a, b))

            caught = any(test(1, j) for j in range(p)) or test(0, 1)
            assert caught == (det(a, b) % p == 0)
            count += 1
            exceptional += caught
    print("span tests and exceptional primes", count, exceptional)


def index():
    """On W with B a unit square, (11) rescales a rank-two kernel lattice."""
    checks = strict = 0
    for d in range(2, 18):
        for a, b in product(range(d), repeat=2):
            # A basis for {x,y : ax+by=0 mod d}, scaled by 1/d.
            w = d // gcd(a, d)
            h = next(y for y in range(1, d + 1) if (b * y) % gcd(a, d) == 0)
            t = next(x for x in range(d) if (a * x + b * h) % d == 0)
            basis = ((Q(w, d), 0), (Q(t, d), Q(h, d)))
            ratio = det(*basis) / Q(1, d * d)
            residues = sum(
                (a * x + b * y) % d == 0 for x, y in product(range(d), repeat=2)
            )
            assert ratio == Q(d * d, residues) == d // gcd(a, b, d)
            assert (ratio == 1) == (a == b == 0)
            checks += 1
            strict += ratio > 1
    print("kernel indices and strict increases", checks, strict)


if __name__ == "__main__":
    mixtures()
    errors()
    rectangles()
    span()
    index()
