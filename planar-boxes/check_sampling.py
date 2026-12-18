"""Exact small examples for progression sampling and Fourier multiplicities."""

from collections import Counter, defaultdict
from itertools import product
from math import gcd


def check_progressions():
    samples = collisions = 0
    for Y, D, primes, I, J in (
        (7, 2, (2, 3), 9, 11),
        (10, 3, (3, 5), 11, 13),
        (11, 5, (5, 7), 13, 17),
    ):
        M = Y // D
        cells = defaultdict(list)
        for b in primes:
            for s in range(-Y, Y + 1):
                if gcd(s, b) != 1:
                    continue
                for i, j in product(range(Y * I), range(Y * J)):
                    # The angle is (i/(YI),j/(YJ)). Fields one and two
                    # are sampled on the original mesh, three and four
                    # on the mesh finer by the block length.
                    cell = (
                        (s * i % (Y * I)) // Y,
                        (s * j % (Y * J)) // Y,
                        M * ((-b * i) % (Y * I)) // Y,
                        M * ((-b * j) % (Y * J)) // Y,
                    )
                    cells[cell].append((s, b, i, j))
                    samples += 1
        for records in cells.values():
            s, b, i, j = records[0]
            by_det = defaultdict(set)
            for sp, bp, _, _ in records:
                a = b * sp - bp * s
                assert abs(a) <= 4 * D * Y
                by_det[a].add((sp, bp))
                for u, n in ((i, Y * I), (j, Y * J)):
                    assert M * min(a * u % n, -a * u % n) <= Y * (M * bp + abs(sp))
            for pairs in by_det.values():
                assert len(pairs) <= 2
                assert len({bp % b for _, bp in pairs}) == 1
            collisions += len(records) - 1
    print(f"progression samples {samples}, common cell comparisons {collisions}")


def check_off_diagonal():
    indexes = 0
    groups = 0
    for I, J, M in ((1, 4, 5), (2, 3, 6), (3, 5, 4)):
        labels = [
            (x, y) for x, y in product(range(-I, I + 1), range(-J, J + 1)) if x * y
        ]
        counts = Counter()
        for (x, y), (xp, yp) in product(labels, repeat=2):
            u, v = x - xp, y - yp
            for j, jp in product(range(1, M + 1), repeat=2):
                a = j - jp
                if not a:
                    continue
                p = j * x - jp * xp
                q = j * y - jp * yp
                assert (p - jp * u, q - jp * v) == (a * x, a * y)
                assert u * q - v * p == a * (x * yp - y * xp)
                counts[u, v, p, q, a] += 1
                indexes += 1
        for (u, v, p, q, a), count in counts.items():
            assert count * abs(a) <= abs(a) + M * gcd(a, u, v)
            if u == v == 0:
                assert p and q and p % a == q % a == 0
            groups += 1
    print(f"off-diagonal indices {indexes}, multiplicity groups {groups}")


def check_local():
    # Check the congruence determining h for fixed b, h' and a nonzero
    # difference. Cases parallel to b are counted separately.
    entries = parallel = 0
    for I, J, Y in ((1, 3, 8), (2, 4, 6), (3, 5, 4)):
        labels = [
            (x, y) for x, y in product(range(-I, I + 1), range(-J, J + 1)) if x * y
        ]
        multipliers = [h for h in range(-Y, Y + 1) if h]
        for x, y in labels:
            for hp in multipliers:
                residues = {}
                step = abs(hp) // gcd(x, y, hp)
                for (u, v), h in product(labels, multipliers):
                    a, b = h * x - hp * u, h * y - hp * v
                    if a == b == 0:
                        continue
                    det = a * y - b * x
                    if not det:
                        assert x * v == u * y
                        parallel += 1
                    else:
                        assert det % hp == 0
                        assert residues.setdefault((a, b), h % step) == h % step
                        entries += 1
    print(f"nonparallel local identities {entries}, parallel {parallel}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    check_progressions()
    check_off_diagonal()
    check_local()
