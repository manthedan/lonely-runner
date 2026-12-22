"""Wave 58E. Exact dyadic masks for zero and one half start at seven."""

from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import gcd, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def center(x, m):
    return min(x % m, -x % m)


def canonical(t, m, h):
    stationary = t[: len(t) - h]
    return min(
        tuple(sorted(center(r * w, m) for w in stationary))
        + ((center(r * t[-1], m),) if h else ())
        for a in set(stationary)
        if a % 2
        for r in [pow(a, -1, m)]
    )


@lru_cache(None)
def points(m, h):
    return [
        sum(
            1 << i
            for i in range(m // 2 + 1)
            if center(i * w + h * (m // 2), m) >= m // 8
        )
        for w in range(m // 2 + 1)
    ]


def initial(m, h):
    g, f = points(m, 0), points(m, 1)
    out = set()
    # Reserve the last stationary slot for m/2.
    for tail in combinations_with_replacement(range(1, m // 2 + 1), 5 - h):
        if sum(x % 2 for x in tail) < 1 - h:
            continue
        t = (1,) + tail + (m // 2,)
        live = g[1] & g[m // 2]
        for w in tail:
            live &= g[w]
        if not h:
            if not live:
                out.add(canonical(t, m, h))
        else:
            for j in range(m // 2 + 1):
                if not live & f[j] and sum(x % 2 for x in t) + j % 2 >= 2:
                    out.add(canonical(t + (j,), m, h))
    return out


def lift(rows, m, h):
    g, f = points(2 * m, 0), points(2 * m, 1)
    out = set()
    for t in rows:
        for tail in product(*[{w, m - w} for w in t[1:]]):
            live = g[1]
            for w in tail[: 6 - h]:
                live &= g[w]
            if h:
                live &= f[tail[-1]]
            if not live:
                out.add(canonical((1,) + tail, 2 * m, h))
    return out


def grids():
    for m, h in [(8, 1)] + list(product((16, 32), range(2))):
        rows = initial(m, h)
        counts = [len(rows)]
        while rows and m < 512:
            rows = lift(rows, m, h)
            m *= 2
            counts.append(len(rows))
        check(not rows, (m, h, len(rows)))
        print("terminal modulus, half count, failures", m, h, counts)


def keys(size):
    for tail in combinations_with_replacement(range(1, 9), size - 1):
        t = (1,) + tail
        odd = sum(w % 2 for w in t)
        if (
            odd >= 2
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


def movers(t):
    return [-1] + [t.index(w) for w in sorted(set(t))]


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
        m &= power(w, b, k == j, n)
        if not m:
            return False
    return True


def four():
    for t in keys(4):
        for j in movers(t):
            n = 3 if (t, j) == ((1, 1, 1, 3), 3) else 2
            for x in misses(t):
                for d in product(range(4), repeat=4):
                    z = tuple(4 * u + v for u, v in zip((0,) + x, d))
                    check(passes(t, j, z, n), (t, j, z, n))


def heavy_pairs():
    # Mode 0 has a light mover, 1 has none, 2 has a heavy mover.
    for mode in range(3):
        n = 3 if mode == 0 else 5
        for a, b in product(range(1, 33), repeat=2):
            if a == b or gcd(a, b) != 1:
                continue

            def works(i):
                for u, h in ((a, 0), (b, int(mode == 2))):
                    if any(
                        center(k * u * i + 480 * h, 960) < 120 for k in (1, 2, 4, n)
                    ):
                        return False
                    if (a, b) != (3, 1) and center(u * i + 480 * (1 - h), 960) < 120:
                        return False
                return True

            check(any(works(i) for i in range(960)), (mode, a, b))


def pack(x):
    return sum(v << (8 * i) for i, v in enumerate(x))


EXTRA = (3, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15)


@lru_cache(None)
def bundle(w, moved):
    return [
        sum(power(w, x, moved, n) << (16 * k) for k, n in enumerate(EXTRA))
        for x in range(64)
    ]


def paths(t, removed=False):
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
    for j in movers(t):
        if removed and j >= 0 and t[j] == 8:
            continue
        h = 0 if j < 0 else (4 * p & low) if j == 0 else 4 << (8 * (j - 1))
        ties = [
            8 * i
            for i in range(size - 1)
            if t[i + 1] == t[i + 2] and j not in (i + 1, i + 2)
        ]
        layers = [[], []]
        if size == 5:
            first, second, third, fourth, fifth, sixth = [
                bundle(w, k == j) for k, w in enumerate(t)
            ]
        for x in boxes:
            if any((x >> i & 15) > (x >> (i + 8) & 15) for i in ties):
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
                        if any((z >> i & 63) > (z >> (i + 8) & 63) for i in ties):
                            continue
                        layers[a].append(tuple(z >> (8 * i) & 63 for i in range(size)))
        yield j, layers


def companions(size):
    total = count = remaining = triple = 0
    for t in keys(size):
        if size == 6 and 8 in t:
            continue
        count += 1
        for j, layers in paths(t):
            total += sum(map(len, layers))
            groups = [
                [i - 1 for i in range(1, size) if t[i] == w and i != j] for w in set(t)
            ]

            def key(x):
                y = list(x)
                for group in groups:
                    if len(group) > 1:
                        for i, b in zip(group, sorted(x[i] for i in group)):
                            y[i] = b
                return tuple(y)

            left = []
            for a in range(1 if size == 6 else 2):
                targets = {key(tuple(b % 32 for b in x)) for x in layers[1 - a]}
                for x in layers[a]:
                    partner = tuple((2 * w - 1 - b) % 32 for w, b in zip(t[1:], x))
                    if key(partner) in targets:
                        if size == 5:
                            check(
                                passes(t, j, (a,) + x, 5 if j == -1 else 3),
                                (t, j, a, x),
                            )
                        else:
                            left.append(x)
            remaining += len(left)
            targets = {key(tuple(b % 16 for b in x)) for x in left}
            last = []
            for x in left:
                partner = tuple((w - 1 - b) % 16 for w, b in zip(t[1:], x))
                if key(partner) in targets:
                    last.append(x)
            triple += len(last)
            final = {key(x) for x in last}
            for x in last:
                for d in product(range(3), repeat=5):
                    y = tuple((3 * b + k) % 64 for b, k in zip(x, d))
                    check(key(y) not in final, (t, j, x, y))
    print(
        "light rows, slope keys, paths, second reflection, tripling",
        size,
        count,
        total,
        remaining,
        triple,
    )


def finish_eighth(t, j, z, other):
    # Small orders. Enumerate numerators of signed phases including the start.
    for D in (256, 512):
        unit = D // 64
        for r in range(1, 16, 2):
            cols = [
                [
                    u
                    for u in range(b * unit, (b + 1) * unit + 1)
                    if (u - r * w) % 16 == 0
                ]
                for b, w in zip(z, t)
            ]
            for U in product(*cols):
                check(
                    any(
                        all(
                            center(n * u + (1 - n) * (D // 2) * (k == j), D) >= D // 8
                            for k, u in enumerate(U)
                        )
                        for n in range(1, D)
                        if n % 8
                    ),
                    (t, j, D, U),
                )

    def good(y):
        for n in range(1, 64):
            if n % 8 == 0:
                continue
            live = 65535
            for k, (w, b) in enumerate(zip(t, y)):
                left = n * b + (1 - n) * 64 * (k == j)
                for u in range(left // 8, (left + n - 1) // 8 + 1):
                    live &= cells(w)[u % 16]
                if not live:
                    break
            if live:
                return True
        return False

    for d in product(range(2), repeat=6):
        y = tuple(2 * b + c for b, c in zip(z, d))
        if y[-1] in (23, 40, 87, 104):
            r = tuple(2 * b + 1 - c for b, c in zip(other, d))
            check(good(y) or good(r), (t, j, y, r))


def eighth():
    tests = EXTRA
    total = refined = 0
    for t in keys(5):
        full = t + (8,)
        for j, layers in paths(t, removed=True):
            for mover in [j, 5] if j == -1 else [j]:
                for a, layer in enumerate(layers):
                    for x, b in product(layer, (10, 11, 20, 21, 42, 43, 52, 53)):
                        z = (a,) + x + (b,)
                        if any(passes(full, mover, z, n) for n in tests):
                            continue
                        total += 1
                        for bits in product(range(2), repeat=5):
                            other = (1 - a,) + tuple(
                                (2 * w - 1 - u) % 32 + 32 * k
                                for w, u, k in zip(full[1:], z[1:], bits)
                            )
                            if not any(
                                passes(full, mover, other, n) for n in (1, 2, 4) + tests
                            ):
                                refined += 1
                                finish_eighth(full, mover, z, other)
    print("eighth companion tests, refinements", total, refined)


def delay_example(m, u, v, a, b, p):
    q = m * p
    M = lcm(*range(1, p))
    R = q * M
    slot = m * M % q
    V = {}
    for i in range(1, q):
        if i % p:
            j = (i - 1) % m + 1
            w = j + m * M * ((i - j) * pow(m * M, -1, p) % p)
            if i == slot:
                w = m * M
            V[i] = w + (0 if i % p == 1 else R * (q + i % p))
        else:
            V[i] = i + (0 if i in (u * p, v * p) else 8 * R)
    special = (
        ([3 * q // 4] if u == 2 else [3 * q // 2])
        if m == 4
        else [2 * q // 3, 5 * q // 2]
    )
    for w in special:
        V[w % q] = w + 8 * R
    fixed = [w for i, w in V.items() if i not in (u * p, v * p)]
    z = min(w for w in fixed if w % p == 0)
    check(V[1] == 1 and all(w % q == i for i, w in V.items()), (q, "residues"))
    for i in range(1, p):
        group = [V[k] for k in range(i, q, p)]
        check(8 * (max(group) - min(group)) <= z, (q, i))
    if p < 20:
        for h in range(2, p):
            for r in range(q * h):
                if gcd(r, h) == 1:
                    check(any(center(w * r, q * h) < h for w in fixed), (q, h, r))
    D = 2 * q * z
    for r in range(1, p):
        t = 2 * m * r * z + 3
        if all(center(t * w, D) >= 2 * z for w in fixed) and all(
            center(t * V[i * p] + c * (D // m), D) >= 4 * z for i, c in [(u, a), (v, b)]
        ):
            return r
    raise ValueError((q, m, u, v))


def exceptional():
    q = 2000
    bound = (
        Fraction(9, 10)
        + 3 * (Fraction(2, q) + Fraction(4, q - 1))
        + 2 * (Fraction(4, q) + Fraction(48, q - 12))
    )
    check(bound < 1, bound)
    rows = [(4, 2, 1, 2, 2), (4, 1, 3, 1, 1), (6, 1, 5, 1, 1), (6, 2, 1, 2, -1)]
    for p in (5, 7, 11, 601):
        check(all(p % d for d in range(2, p)), p)
        print("exceptional", p, [delay_example(*row, p) for row in rows])


if __name__ == "__main__":
    check(oracle.exact_L(range(1, 8))[0] == Fraction(1, 8), "consecutive")
    exceptional()
    grids()
    four()
    heavy_pairs()
    companions(5)
    eighth()
    companions(6)
    print("Wave 58E passed")
