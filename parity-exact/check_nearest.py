"""Independent exact check of shell.md. Run with --list for all certificates."""

import argparse
from collections import Counter
from hashlib import sha256
from itertools import combinations, product
from math import gcd


def pairing(f, v):
    return f[0] * v[0] + f[1] * v[1] + f[2] * v[2]


def opposite(v):
    return tuple(-x for x in v)


def bits(mask):
    while mask:
        flag = mask & -mask
        yield flag.bit_length() - 1
        mask ^= flag


CORNERS = tuple(product(range(2), repeat=3))
DIRECTIONS = tuple(d for d in product(range(-1, 2), repeat=3) if d > (0, 0, 0))
SHIFTS = tuple(product(range(-3, 3), repeat=3))
# All nonzero primitive normals of infinity norm at most two. This includes
# every facet normal because each two-by-two minor of a ternary pair is bounded by two.
NORMALS = tuple(f for f in product(range(-2, 3), repeat=3) if gcd(*f) == 1)
KERNELS = {
    f: sum(1 << i for i, d in enumerate(DIRECTIONS) if not pairing(f, d))
    for f in NORMALS
}


def shift_levels():
    """Map each possible integer value of a normal to a set of shifts."""
    levels = {}
    for f in NORMALS:
        cells = {}
        for j, t in enumerate(SHIFTS):
            h = pairing(f, t)
            cells[h] = cells.get(h, 0) | (1 << j)
        levels[f] = cells
    return levels


def independent_after_deletion():
    # For six or more ternary rays, a nonspanning deletion has a plane
    # through two independent rays. The bounded normal list detects it.
    return [
        d
        for d in range(1 << len(DIRECTIONS))
        if d.bit_count() >= 6
        and all((d & ~k).bit_count() >= 2 for k in set(KERNELS.values()))
    ]


def site_data(s):
    sites = {CORNERS[i] for i in bits(s)}
    steps = {}
    chords = 0
    for j in bits(s):
        corner = CORNERS[j]
        neighbors = {
            tuple(y - x for x, y in zip(other, corner, strict=True)) for other in sites
        }
        steps[j] = neighbors
        chords |= sum(1 << i for i, d in enumerate(DIRECTIONS) if d in neighbors)

    covers = []
    for f in NORMALS:
        heights = {j: pairing(f, CORNERS[j]) for j in bits(s)}
        peak = max(heights.values())
        if peak == min(heights.values()):
            return None
        options = []
        for j, height in heights.items():
            if height != peak:
                continue
            forbidden = 0
            for i, d in enumerate(DIRECTIONS):
                if (
                    pairing(f, d)
                    and (d if pairing(f, d) > 0 else opposite(d)) not in steps[j]
                ):
                    forbidden |= 1 << i
            if (chords & ~forbidden).bit_count() >= 6:
                options.append((j, forbidden))
        if options:
            covers.append((f, peak, options))
    return chords, covers


def support_rows(s, d, covers):
    covered = 0
    rows = []
    for f, peak, options in covers:
        if (d & KERNELS[f]).bit_count() < 2:
            continue
        selected = sum(1 << j for j, forbidden in options if not d & forbidden)
        if selected:
            covered |= selected
            rows.append((f, peak))
    return rows if covered == s else None


def oriented(d, chamber):
    # A strictly decreasing positive linear form only changes the
    # lexicographic sign of (1,-1,-1) in the second chamber.
    return tuple(
        opposite(v) if chamber and v == (1, -1, -1) else v
        for v in (DIRECTIONS[i] for i in bits(d))
    )


def feasible_shifts(vectors, rows, levels):
    # Project the vertices of the hypersimplex sum(lambda)=3 onto each
    # equation. An interior point gives a strict convex combination of
    # all vertices, so the projection is open unless constant.
    triples = tuple(combinations(range(len(vectors)), 3))
    mask = (1 << len(SHIFTS)) - 1
    for f, peak in rows:
        a = tuple(max(pairing(f, v), 0) for v in vectors)
        values = {a[i] + a[j] + a[k] - peak for i, j, k in triples}
        valid = values if len(values) == 1 else range(min(values) + 1, max(values))
        mask &= sum(levels[f].get(t, 0) for t in valid)
        if not mask:
            break
    return (SHIFTS[i] for i in bits(mask))


def strict_lower_bound(row, target):
    """Check target > 1 on the zero slice of a row translated by its RHS.

    Project all vertex triples to (row, target-1). At horizontal coordinate
    zero, the two extreme vertical values are attained on vertices or chords.
    Only their signs are needed. A positive value anywhere on that slice and
    nonnegative values everywhere imply strict positivity in relative interior.
    """
    points = {
        (sum(row[i] for i in triple), sum(target[i] for i in triple) - 1)
        for triple in combinations(range(len(row)), 3)
    }
    signs = [y for x, y in points if x == 0]
    signs.extend(
        x2 * y1 - x1 * y2 for x1, y1 in points for x2, y2 in points if x1 < 0 < x2
    )
    assert signs
    return min(signs) >= 0 and max(signs) > 0


def certify(vectors, rows, t):
    assert len(vectors) == 6
    equations = []
    for f, peak in rows:
        rhs = pairing(f, t) + peak
        # sum(lambda)=3, so subtracting rhs from each entry of 3*a
        # puts the row equality at zero.
        row = tuple(3 * max(0, pairing(f, v)) - rhs for v in vectors)
        equations.append((row, f))

    def witness(outer, middle):
        target = tuple(2 * (v == outer) + (v == middle) for v in vectors)
        return next(
            (f for row, f in equations if strict_lower_bound(row, target)), None
        )

    for middle in vectors:
        for a in vectors:
            b = tuple(2 * y - x for x, y in zip(a, middle, strict=True))
            if b not in vectors or b <= a:
                continue
            left = witness(a, middle)
            right = witness(b, middle)
            if left and right:
                return a, middle, b, left, right
    raise AssertionError((vectors, rows, t))


def audit():
    levels = shift_levels()
    directions = independent_after_deletion()
    spanning = Counter()
    bodies = Counter()
    certificates = {}
    for s in range(1 << len(CORNERS)):
        if s.bit_count() < 4:
            continue
        data = site_data(s)
        if data is None:
            continue
        spanning[s.bit_count()] += 1
        chords, covers = data
        for d in directions:
            if d & ~chords:
                continue
            rows = support_rows(s, d, covers)
            if rows is None:
                continue
            bodies[s.bit_count()] += 1
            for chamber in (0, 1):
                vectors = oriented(d, chamber)
                for t in feasible_shifts(vectors, rows, levels):
                    key = (s, d, chamber, t)
                    certificates[key] = certify(vectors, rows, t)
    return spanning, bodies, certificates


def short_rows(key, certificate):
    """Check the simpler normal form 2*l_outer + l_middle + m*l_other = 1+m."""
    s, d, chamber, t = key
    vectors = oriented(d, chamber)
    left, middle, right, first, second = certificate
    others = set()
    multipliers = []
    for v, f in ((left, first), (right, second)):
        rhs = pairing(f, t) + max(pairing(f, CORNERS[j]) for j in bits(s))
        entries = {u: pairing(f, u) for u in vectors if pairing(f, u) > 0}
        outer_entry, middle_entry = entries.pop(v), entries.pop(middle)
        assert outer_entry == 2 and middle_entry == 1
        ((other, m),) = entries.items()
        assert m in (1, 2) and rhs == m + 1
        assert other not in (left, middle, right)
        others.add(other)
        multipliers.append(m)
    assert len(others) == 2
    return multipliers


def main():
    if not __debug__:
        raise SystemExit("Enable Python assertions to run the verification")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--list", action="store_true", help="Print the labelled tuples and witnesses"
    )
    args = parser.parse_args()
    spanning, bodies, certs = audit()
    counts = Counter((s.bit_count(), chamber) for s, _, chamber, _ in certs)
    print("sites spanning bodies chamber0 chamber1")
    for size in range(4, 9):
        print(size, spanning[size], bodies[size], counts[size, 0], counts[size, 1])
    assert len(certs) == 44
    unique = {(s, oriented(d, chamber), t) for s, d, chamber, t in certs}
    print("Distinct oriented configurations", len(unique))
    weights = Counter(m for key, cert in certs.items() for m in short_rows(key, cert))
    print("Short equality rows by multiplier", dict(sorted(weights.items())))
    print(
        "SHA-256 of sorted Python tuple keys",
        sha256(repr(sorted(certs)).encode()).hexdigest(),
    )
    if args.list:
        print(
            "corner mask, direction mask, chamber, shift -> outer, middle, outer, left normal, right normal"
        )
        for key in sorted(certs):
            print(key, "->", certs[key])


if __name__ == "__main__":
    main()
