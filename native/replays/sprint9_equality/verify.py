"""Exact safe sets of matched lists: the equality theorem of blueprint Steps 2-5."""

import sys
from pathlib import Path
from fractions import Fraction
from itertools import combinations, product
from math import gcd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle


def check(ok, data):
    if not ok:
        raise ValueError(data)


def safe_set(speeds, n):
    """Closed set {x mod 1 : ||v x|| >= 1/n for all v} as (points, intervals).

    Every speed is bad on the open arcs ((kn-1)/(vn), (kn+1)/(vn)). Arcs that only touch
    leave an isolated safe point. The arc around 0 is cut at 0 and 1.
    """
    arcs = []
    for v in speeds:
        for k in range(v + 1):
            arcs.append((Fraction(k * n - 1, v * n), Fraction(k * n + 1, v * n)))
    arcs.sort()
    points, intervals = [], []
    right = arcs[0][1]
    for left, new in arcs[1:]:
        if left > right:
            intervals.append((right, left))
        elif left == right:
            points.append(right)
        if new > right:
            right = new
    check(right > 1, "last arc must pass 1")
    return points, intervals


def matched_lists(n, most):
    """All matched lists at step 1: holes n-d replaced by l(n-d), l>=2, 0<l*d<n/2."""
    options = [(d, l) for d in range(1, n) for l in range(2, n) if 2 * l * d < n]
    by_d = {}
    for d, l in options:
        by_d.setdefault(d, []).append(l)
    for size in range(0, most + 1):
        for ds in combinations(sorted(by_d), size):
            for ls in product(*(by_d[d] for d in ds)):
                yield ds, ls


def build(n, ds, ls):
    holes = {n - d for d in ds}
    speeds = [m for m in range(1, n) if m not in holes] + [l * (n - d) for d, l in zip(ds, ls)]
    check(len(set(speeds)) == n - 1, ("size", n, ds, ls))
    return sorted(speeds)


def audit(n, ds, ls, step=1):
    speeds = [step * v for v in build(n, ds, ls)]
    points, intervals = safe_set(speeds, n)
    length = sum((b - a for a, b in intervals), Fraction(0))
    check(length == oracle.exact_p_N(speeds, n), ("oracle length", n, ds, ls))
    grid = sorted(Fraction(a, step * n) for a in range(1, step * n) if gcd(a, n) == 1)
    for t in grid:
        check(all(oracle.dist_to_int(v * t) >= Fraction(1, n) for v in speeds), ("grid", n, ds, ls, t))
    nonunits = all(gcd(d, n) > 1 for d in ds)
    if nonunits:
        check(points == grid, ("isolated", n, ds, ls))
    if length == 0:
        check(nonunits and points == grid and not intervals, ("zero length", n, ds, ls))
    if not nonunits:
        check(length > 0, ("unit deficit must give length", n, ds, ls))
    return length, len(points), len(grid), nonunits, len(set(points) - set(grid))


def main():
    total = zero = with_length = 0
    for n in range(3, 25):
        for ds, ls in matched_lists(n, 3):
            length, _, _, nonunits, _ = audit(n, ds, ls)
            total += 1
            zero += length == 0
            with_length += nonunits and length > 0
    print("matched lists at step 1, n=3..24, up to 3 replacements:", total)
    print("  zero length:", zero, " all deficits nonunits yet positive length:", with_length)
    for step in (2, 3):
        count = 0
        for n in range(3, 15):
            for ds, ls in matched_lists(n, 2):
                audit(n, ds, ls, step)
                count += 1
        print("matched lists at step", step, "n=3..14, up to 2 replacements:", count)
    for n, ds, ls in ((10, (2,), (2,)), (9, (2,), (2,)), (74, (4, 2), (2, 2)), (74, (2, 3), (2, 2))):
        length, points, grid, nonunits, extra = audit(n, ds, ls)
        print("n=%d deficits=%s multipliers=%s length=%s isolated=%d (off grid %d) reduced grid=%d nonunits=%s"
              % (n, ds, ls, length, points, extra, grid, nonunits))
    for n in range(6, 41, 2):
        speeds = list(range(1, n - 1)) + [2 * (n - 1)]
        points, _ = safe_set(speeds, n)
        check(Fraction(n - 1, 2 * n) in points and gcd(n - 1, 2) == 1, ("double top", n))
    print("even n=6..40, n-1 replaced by 2(n-1) (deficit 1, a unit, 2*1<n/2): extra isolated point (n-1)/(2n)")
    print("Established for the lists enumerated: the reduced grid is safe, it is exactly the set of")
    print("isolated safe points when all deficits are nonunits, a unit deficit gives positive length,")
    print("and zero length gives safe set = reduced grid. Not established: the theorem for other n or")
    print("more replacements, and nothing about the asymptotic matching theorem (Steps 6-8).")


if __name__ == "__main__":
    main()
