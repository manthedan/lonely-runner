"""Exact finite checks of the variable-scale and structural comparisons."""

from itertools import product
from math import gcd, lcm, prod

if not __debug__:
    raise RuntimeError("Enable assertions.")


def relative(step, v):
    return step // gcd(step, v)


def divisors(n):
    return [v for v in range(1, n + 1) if n % v == 0]


def denominator_changes():
    count = 0
    for step in range(1, 321):
        candidates = divisors(step)
        for v in range(1, 97):
            d = relative(step, v)
            for q in candidates:
                dq = relative(q, v)
                assert d % dq == 0
                assert ((step // q) * dq) % d == 0
                count += 1
            for b in range(1, 31):
                assert (b % d == 0) == (v % relative(step, b) == 0)
                count += 1
    return count


def sampling():
    count = 0
    for step in range(2, 769):
        powers = []
        for p in divisors(step)[1:]:
            if len(divisors(p)) != 2:
                continue
            u = p
            while step % u == 0:
                powers.append((p, u))
                u *= p
        assert prod(p for p, _ in powers) == step
        for v in range(1, 201):
            failed = [(p, relative(u, v)) for p, u in powers if v % u]
            assert prod(p for p, _ in failed) == relative(step, v)
            for k in range(2, 7):
                shorts = prod(p for p, d in failed if d < k * k)
                assert shorts <= (k * k) ** (k * k)
                count += 1
    return count


def lifts():
    """Recover the full lattice layer from one fiber in each direction."""
    count = 0
    length = 3
    indices = list(product(range(-length, length + 1), repeat=2))
    for offset, b, c in product(range(1, 9), repeat=3):
        rows = [(x, y, offset + b * x + c * y) for x, y in indices]
        for step in range(1, 30):
            for bound in range(1, 6):
                near = [
                    (x, y, v)
                    for x, y, v in rows
                    if v > 0 and relative(step, v) <= bound
                ]
                if len(near) < 3:
                    continue
                maximum = max(v for x, y, v in near)
                d = relative(step, near[0][2])
                for i, slope in enumerate((b, c)):
                    fibers = {}
                    for row in near:
                        fibers.setdefault(row[1 - i], []).append(row)
                    fiber = max(fibers.values(), key=len)
                    if len(fiber) < 2:
                        break
                    first, last = fiber[0], fiber[-1]
                    span = last[i] - first[i]
                    q = fiber[1][i] - first[i]
                    dl = lcm(relative(step, first[2]), relative(step, fiber[1][2]))
                    d = lcm(d, q * dl)
                    assert d * slope % step == 0
                    assert slope * span <= maximum
                else:
                    assert step % relative(step, d) == 0
                    assert d * offset % step == 0
                    assert all(v % relative(step, d) == 0 for _, _, v in rows)
                    assert all(abs(v) <= maximum * (1 + 4 * length) for _, _, v in rows)
                    count += 1
    return count


def deletion(n):
    """Bound avoidance gained by every simultaneous deletion by original winners."""
    count = 0
    cells = n * lcm(*range(1, n + 1))
    hits = {0: 0}
    winner_cells = {}
    for v in range(1, n + 1):
        width = cells // (n * v)
        step = width * n
        block = (1 << width) - 1
        key = 1 << (v - 1)
        hits[key] = sum(
            (block << (j * step)) | (block << ((j + 1) * step - width))
            for j in range(v)
        )
        winner_cells[key] = [j * step for j in range(v)]
    for mask in range(1, 1 << n):
        key = mask & -mask
        hits[mask] = hits[key] | hits[mask ^ key]
        used = set()
        bound = {}
        for v in range(1, n + 1):
            key = 1 << (v - 1)
            if key & mask:
                old = len(used)
                used.update(winner_cells[key])
                bound[key] = 2 * (cells // (v * n)) * (len(used) - old)
        delset = mask
        while delset:
            allowed = sum(c for key, c in bound.items() if key & delset)
            assert (hits[mask] ^ hits[mask ^ delset]).bit_count() <= allowed
            count += 1
            delset = (delset - 1) & mask
    return count


if __name__ == "__main__":
    print("Denominator changes", denominator_changes())
    print("Prime sampling tests", sampling())
    print("Full layer lifts", lifts())
    print("Simultaneous deletions", deletion(10))
