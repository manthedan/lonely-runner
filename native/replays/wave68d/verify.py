"""Wave 68D. Integer replay of the two half starts at seven.
The dyadic digit masks and packed joins extend the Wave 58E replay.
"""

from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import gcd


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def center(x, m):
    return min(x % m, -x % m)


def keys(size):
    for tail in combinations_with_replacement(range(1, 9), size - 1):
        t = (1,) + tail
        odd = sum(w % 2 for w in t)
        if (
            sum(w != 8 for w in t) >= 4
            and odd >= 2
            and (odd >= 4 or 2 in t or 6 in t)
            and all(t <= tuple(sorted(center(r * w, 16) for w in t)) for r in (3, 5, 7))
        ):
            yield t


@lru_cache(None)
def cells(w):
    return [
        sum(1 << i for i in range(16) if 2 <= (i * w + b) % 16 < 14) for b in range(16)
    ]


def misses(t):
    # Keep every missed box with the first phase in [0,1/16].
    first, *middle, e, f = map(cells, t)
    pairs = [a & b for a in e for b in f]
    forbid = [
        ~sum(1 << k for k, m in enumerate(pairs) if m >> i & 1) for i in range(16)
    ]
    for labels in product(range(16), repeat=len(middle)):
        live = first[0]
        for col, b in zip(middle, labels):
            live &= col[b]
        possible = (1 << 256) - 1
        while live and possible:
            possible &= forbid[(live & -live).bit_length() - 1]
            live &= live - 1
        while possible:
            yield labels + divmod((possible & -possible).bit_length() - 1, 16)
            possible &= possible - 1


def movers(t, count):
    seen = set()
    for j in combinations(range(len(t)), count):
        k = tuple(t[i] for i in j)
        if k in seen:
            continue
        seen.add(k)
        odd = sum(x % 2 for x in t)
        if count == 2 and odd <= 3 and all(x % 2 for x in k):
            continue
        yield j


@lru_cache(None)
def power(w, b, moved, n):
    left = n * b + (1 - n) * 32 * moved
    m = 65535
    for u in range(left // 4, (left + n - 1) // 4 + 1):
        m &= cells(w)[u % 16]
    return m


def passes(t, j, x, n):
    m = 65535
    for k, (w, b) in enumerate(zip(t, x)):
        m &= power(w, b, k in j, n)
        if not m:
            return False
    return True


def pack(x):
    return sum(v << (8 * i) for i, v in enumerate(x))


EXTRA = (3, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15)


@lru_cache(None)
def bundle(w, moved):
    return [
        sum(power(w, x, moved, n) << (16 * k) for k, n in enumerate(EXTRA))
        for x in range(64)
    ]


def paths(t, counts):
    # Each byte stores a label for one non-anchor phase.
    size = len(t) - 1
    unit = pack([1] * size)
    low = 7 * unit
    p = pack(t[1:])
    boxes = [pack(x) for x in misses(t)]
    table = [{}, {}]
    for a in (0, 1):
        for x in boxes:
            y = (x + a * p) & (15 * unit)
            table[a].setdefault((y >> 1) & low, []).append(y & unit)
    for j in (j for count in counts for j in movers(t, count)):
        h = 0
        for u in j:
            h ^= (4 * p & low) if u == 0 else 4 << (8 * (u - 1))
        # Within identical non-anchor rows keep only sorted labels.
        ties = sum(
            128 << (8 * i)
            for i in range(size - 1)
            if t[i + 1] == t[i + 2] and (i + 1 in j) == (i + 2 in j)
        )
        layers = [[], []]
        if size == 5:
            first, second, third, fourth, fifth, sixth = [
                bundle(w, k in j) for k, w in enumerate(t)
            ]
        for x in boxes:
            if ties & ~(128 * unit + (x >> 8) - x):
                continue
            for b in table[0].get((x ^ h) & low, ()):
                y = 2 * x + b
                key = (y ^ h) & low
                for a in (0, 1):
                    for c in table[a].get(key, ()):
                        z = 2 * y + c
                        if size == 5 and (
                            first[a]
                            & second[z & 63]
                            & third[z >> 8 & 63]
                            & fourth[z >> 16 & 63]
                            & fifth[z >> 24 & 63]
                            & sixth[z >> 32 & 63]
                        ):
                            continue
                        if ties & ~(128 * unit + (z >> 8) - z):
                            continue
                        layers[a].append(z)
        yield j, layers


def unpack(x, n):
    return tuple((x >> (8 * i)) & 63 for i in range(n))


def four():
    checked = 0
    for t in keys(4):
        for count in (0, 1, 2):
            for j in movers(t, count):
                n = 3 if (t, j) == ((1, 1, 1, 3), (3,)) else 2
                for x in misses(t):
                    for d in product(range(4), repeat=4):
                        z = tuple(4 * u + v for u, v in zip((0,) + x, d))
                        check(passes(t, j, z, n), (t, j, z))
                        checked += 1
    check(checked == 32768, checked)
    print("Four light boxes", checked)


def groups(t, j):
    return [
        i for i in range(1, len(t) - 1) if t[i] == t[i + 1] and (i in j) == (i + 1 in j)
    ]


def reflect(t, j, left, right, m):
    # Compare only reduced labels, sorting them again within tied blocks.
    n = len(t) - 1
    unit = pack([1] * n)
    mask = unit * (m - 1)
    offset = pack([64 + (m // 16) * w - 1 for w in t[1:]])
    swaps = groups(t, j)
    if not swaps:
        targets = {z & mask for z in right}
        return [z for z in left if (offset - z) & mask in targets]
    # Padding avoids borrows even at m=16.
    blocks = []
    for i in swaps:
        if blocks and blocks[-1][1] == i:
            blocks[-1] = (blocks[-1][0], i + 1)
        else:
            blocks.append((i - 1, i + 1))

    def key(z):
        x = bytearray((z & mask).to_bytes(n, "little"))
        for a, b in blocks:
            x[a:b] = sorted(x[a:b])
        return bytes(x)

    targets = {key(z) for z in right}
    return [z for z in left if key(offset - z) in targets]


def five_check(t, j, layers):
    total = 0
    for a in (0, 1):
        for z in reflect(t, j, layers[a], layers[1 - a], 32):
            x = (a,) + unpack(z, 4)
            if not passes(t, j, x, 3):
                check(
                    t[:2] == (1, 1)
                    and t[2] != 1
                    and 0 in j
                    and 1 not in j
                    and len(j) == 2
                    and 31 <= x[1] - a <= 33,
                    (t, j, x),
                )
                total += 1
    return total


@lru_cache(None)
def full_mask(w, moved, b):
    return bundle(w, moved)[b] | sum(
        power(w, b, moved, n) << (16 * (k + len(EXTRA)))
        for k, n in enumerate((1, 2, 4))
    )


def eighth(t, j, layers):
    # Add a slope eight. Remove a mover first when available.
    if len(j) == 2 and any(t[i] == 8 for i in j):
        return 0
    full = t + (8,)
    if len(j) == 1:
        j = j + (5,)
    B = [bundle(w, i in j) for i, w in enumerate(full)]
    last = [(b, B[5][b]) for b in (10, 11, 20, 21, 42, 43, 52, 53)]
    total = 0
    for a, layer in enumerate(layers):
        for z in layer:
            live = (
                B[0][a]
                & B[1][z & 63]
                & B[2][z >> 8 & 63]
                & B[3][z >> 16 & 63]
                & B[4][z >> 24 & 63]
            )
            for b, m in last:
                if live & m:
                    continue
                x = (a,) + unpack(z, 4) + (b,)
                choices = []
                for i in range(1, 6):
                    u = (2 * full[i] - 1 - x[i]) % 32
                    choices.append(
                        (
                            full_mask(full[i], i in j, u),
                            full_mask(full[i], i in j, u + 32),
                        )
                    )
                base = full_mask(1, 0 in j, 1 - a)
                for c, d, e, f, g in product(*choices):
                    if not (base & c & d & e & f & g):
                        check(
                            t[:2] == (1, 1)
                            and t[2] != 1
                            and 0 in j
                            and 1 not in j
                            and 31 <= x[1] - a <= 33,
                            (full, j, x),
                        )
                        total += 1
    if total:
        collapse(full, j)
    return total


def collapse(t, j):
    # At the new base the first two phases agree, including their starts.
    out = []
    for x in misses((1,) + t[2:]):
        for a in (0, 1):
            for bits in product(range(2), repeat=4):
                y = tuple(2 * u + v for u, v in zip(x, bits))
                z = (a, a) + tuple(2 * u for u in y)
                if passes(t, j, z, 2):
                    continue
                for low in product(range(2), repeat=4):
                    z = (a, a) + tuple(2 * u + v for u, v in zip(y, low))
                    if not passes(t, j, z, 4) and not passes(t, j, z, 3):
                        out.append(z)
    targets = {(x[0],) + tuple(v % 32 for v in x[2:]) for x in out}
    for x in out:
        partner = (1 - x[0],) + tuple(
            (2 * w - 1 - v) % 32 for w, v in zip(t[2:], x[2:])
        )
        check(partner not in targets, (t, j, x))


def expand(t, j, boxes):
    # Undo every tie ordering before using fixed-coordinate projections.
    rows = {(0,) + unpack(z, 5) for z in boxes}
    for _ in range(5):
        for i in groups(t, j):
            rows |= {x[:i] + (x[i + 1], x[i]) + x[i + 2 :] for x in rows}
    return rows


@lru_cache(None)
def directions():
    def generate(n, budget):
        if n == 0:
            yield ()
            return
        for a in range(-budget, budget + 1):
            for tail in generate(n - 1, budget - abs(a)):
                yield (a,) + tail

    return sorted(
        (c for c in generate(6, 4) if c > (0,) * 6), key=lambda c: sum(map(abs, c))
    )


def projection(t, j, boxes):
    rows = expand(t, j, boxes)
    for c in directions():
        if sum(a * w for a, w in zip(c, t)) % 16:
            continue
        lo = sum(min(0, a) for a in c)
        d = sum(map(abs, c))
        starts = {x: (lo + sum(a * b for a, b in zip(c, x))) % 32 for x in rows}
        P = set(starts.values())
        # A missed open unit cell excludes all orders above 32.
        cells_hit = {(p + i) % 32 for p in P for i in range(d)}
        cells_hit |= {31 - u for u in cells_hit}
        if len(cells_hit) == 32:
            continue
        points = {(p + i) % 32 for p in P for i in range(1, d)}
        points |= {-u % 32 for u in points}
        keep = points & {0}
        for r in (1, 2, 4, 8, 16):
            grid = set(range(r, 32, 2 * r))
            if grid <= points:
                keep |= grid
        possible = {(u - i) % 32 for u in keep for i in range(1, d)}
        rows = {x for x, p in starts.items() if p in possible}
        if not rows:
            return
    check(False, (t, j, len(rows)))


def light_cases():
    for b, h, n in product((10, 11, 20, 21, 42, 43, 52, 53), (False, True), (1, 2, 4)):
        check(power(8, b, h, n) == 65535, (b, h, n))
    four()
    five = removed = 0
    for t in keys(5):
        for j, layers in paths(t, (1, 2)):
            five += five_check(t, j, layers)
            removed += eighth(t, j, layers)
    check((five, removed) == (812, 10508), (five, removed))
    print("Five light exceptions and slope-eight pairs", five, removed, flush=True)
    eliminated = merged = 0
    for t in keys(6):
        if 8 in t:
            continue
        for j, layers in paths(t, (2,)):
            left = reflect(t, j, *layers, 32)
            last = reflect(t, j, left, left, 16)
            if not last:
                continue
            if (
                t[:2] == (1, 1)
                and t[2] != 1
                and 0 in j
                and 1 not in j
                and all(31 <= z & 63 <= 33 for z in last)
            ):
                collapse(t, j)
                merged += 1
            else:
                projection(t, j, last)
                eliminated += 1
    check((eliminated, merged) == (5, 23), (eliminated, merged))
    print(
        "Six light patterns eliminated by projection and collision", eliminated, merged
    )


def mixed_pair():
    # Stationary a is the multiple of 64. The mover can flip on reflection
    # only if the reduced stationary speed is divisible by four.
    def good(i, h, flip):
        return all(center(n * i + 480 * h, 960) >= 120 for n in (1, 2, 3, 4)) and (
            not flip or center(i + 480 * (1 - h), 960) >= 120
        )

    stationary = {i for i in range(960) if good(i, 0, False)}
    moving = {i for i in range(960) if good(i, 1, True)}
    check(
        set(range(120, 151)) <= stationary and set(range(300, 331)) <= moving,
        "mixed intervals",
    )
    for l, h in ((120, 0), (300, 1)):
        for n in (1, 2, 3, 4):
            check(120 <= (n * l + 480 * h) % 960 <= 840 - 30 * n, (l, h, n))
    for a, b in product(range(1, 32), repeat=2):
        if a != b and gcd(a, b) == 1:
            check(
                any(
                    a * i % 960 in stationary and good(b * i % 960, 1, a % 4 == 0)
                    for i in range(960)
                ),
                (a, b),
            )


def stationary_pair():
    # Lists of closed intervals in units of 1/96, omitting isolated points.
    pieces = (
        ((12, 21), (27, 28), (36, 42), (54, 60), (68, 69), (75, 84)),
        ((12, 21), (27, 28), (68, 69), (75, 84)),
    )
    for flip, intervals in enumerate(pieces):
        for l, r in intervals:
            for n in (1, 2, 3, 4):
                check(12 <= n * l % 96 <= 84 - n * (r - l), (l, r, n))
            if flip:
                check(r <= 36 or l >= 60, (l, r))

    @lru_cache(None)
    def counts(flip, b):
        # Number of grid points (j+theta)/b in the given union.
        # ceil(br/96-theta)-ceil(bl/96-theta) on each open theta cell.
        return [
            sum(
                (b * r - i + 95) // 96 - (b * l - i + 95) // 96 for l, r in pieces[flip]
            )
            for i in range(96)
        ]

    exception = []
    for a in range(1, 865):
        for b in range(1, 865 // a + 1):
            if a == b or gcd(a, b) != 1:
                continue
            flip = int(b % 4 == 0)
            volume = sum(u * v for u, v in zip(counts(flip, b), counts(0, a)))
            if volume > 6 * a * b:
                continue
            exception.append((a, b))
            den = 96 * a * b

            def inside(i, m, step):
                return any(l * step <= i % (96 * step) < r * step for l, r in pieces[m])

            starts = [i for i in range(den) if inside(i, flip, b) and inside(i, 0, a)]
            check(len(starts) == volume > 0, (a, b, volume))
            for d in range(1, 6 * a * b + 1):
                check(any(center(i * d, den) > 3 * a * b for i in starts), (a, b, d))
    check(len(exception) == 12, exception)
    print("Heavy pair exceptions", exception)


if __name__ == "__main__":
    mixed_pair()
    stationary_pair()
    light_cases()
