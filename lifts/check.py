"""Independent finite checks for the equality result on partial addition tables."""

from functools import cache
from itertools import combinations, product
from math import gcd

if not __debug__:
    raise RuntimeError("run with assertions enabled")


@cache
def sets(n, size, up_to_translation):
    def canonical(a):
        return all(a <= tuple(sorted((x-y) % n for x in a)) for y in a)
    return [a for a in combinations(range(n), size) if not up_to_translation or canonical(a)]


@cache
def starts(n, a, d):
    if len(a) == n:
        return list(range(n))
    return [s for s in a if all((s+i*d) % n in a for i in range(len(a)))]


def aligned(n, a, b, c):
    # Integer indices in the three intervals sum from zero through 2n-2.
    # Only n-1 occurs without a second layer congruent to it.
    for d in range(1, n):
        if gcd(n, d) != 1:
            continue
        for x, y, z in product(*(starts(n, v, d) for v in (a, b, c))):
            if (x+y+z-d) % n == 0:
                return True
    return False


def freedom(p, n, a, b, c):
    # Solve for all last digits. Variable IDs start at 1, column 0 is constant.
    # Each zero-sum triple gives a linear equation over F_p.
    pivot = {}
    for i, x in enumerate(a, 1):
        for j, y in enumerate(b, len(a)+1):
            z = (-x-y) % n
            if z not in c:
                continue
            k = 1+len(a)+len(b)+c.index(z)
            row = {i: 1, j: 1, k: 1, 0: (x+y+z)//n % p}
            while row:
                col = max(row)
                q = row[col]
                if not col:
                    if q:
                        return -1
                    break
                if col not in pivot:
                    inv = pow(q, -1, p)
                    pivot[col] = [(h, v*inv % p) for h, v in row.items() if v]
                    break
                for h, v in pivot[col]:
                    t = (row.get(h, 0)-q*v) % p
                    if t:
                        row[h] = t
                    else:
                        row.pop(h, None)
    return len(a)+len(b)+len(c)-len(pivot)


def tables(p, n):
    trials = lifted = 0
    for total in [2*n+1, 2*n+2]:
        for i in range(2, n+1):
            for j in range(i, n+1):
                k = total-i-j
                if not j <= k <= n:
                    continue
                for a, b, c in product(sets(n, i, True), sets(n, j, True), sets(n, k, False)):
                    trials += 1
                    d = freedom(p, n, a, b, c)
                    possible = total == 2*n+1 and aligned(n, a, b, c)
                    # At an aligned triple, the two free starting digits and
                    # common difference digit give p^3 distinct solutions.
                    assert d == (3 if possible else -1), (n, a, b, c, d, possible)
                    lifted += int(possible)
    print("Addition tables", n, "checked", trials, "liftable", lifted)


if __name__ == "__main__":
    for prime, order in ((2, 2), (3, 3), (2, 4), (5, 5), (7, 7), (2, 8), (3, 9)):
        tables(prime, order)
