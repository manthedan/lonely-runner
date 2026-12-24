"""Exact four-level replay. Dictionaries and phase bounds adapted from Waves 73B and 74B."""

from fractions import Fraction as F
from pathlib import Path
import sys

try:
    import oracle
except ModuleNotFoundError:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    import oracle


def check(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def infeas(rows):
    # Pivots only propose certificates. Check each against the original rows.
    original = [r[:] for r in rows]
    basis = list(range(len(rows[0]) - 1, len(rows[0]) - 1 + len(rows)))
    free = list(range(len(rows[0]) - 1))
    cost = [-1] * len(free) + [0]
    den = 1
    for step in range(512):
        if min(cost[:-1]) >= 0:
            return False
        i = cost.index(min(cost[:-1]))
        choices = [
            (F(r[-1], r[i]), basis[k], k) for k, r in enumerate(rows) if r[i] > 0
        ]
        if not choices:
            return False
        j = min(choices)[2]
        a = rows[j]
        pivot = a[i]

        def transform(r):
            z = [(v * pivot - u * r[i]) // den for v, u in zip(r, a)]
            z[i] = -r[i]
            return z

        cost = transform(cost)
        rows = [transform(r) for r in rows]
        rows[j] = a
        a[i] = den
        free[i], basis[j] = basis[j], free[i]
        den = pivot
        if cost[-1] > den:
            y = [
                rows[basis.index(k)][-1] if k in basis else 0 for k in range(len(free))
            ]
            check(
                min(y) >= 0
                and all(
                    sum(w * (entry - r[-1]) for w, entry in zip(y, r)) < 0
                    for r in original
                ),
                "prefix separation",
            )
            return True
    return False


def survives(a, h, cap=6, j0=5):
    # Scale each row by 2*d*t, with dyadic parameter t/u. Add the scale
    # to each coefficient for the dictionary and remove it on verification.
    d = 1 << h
    j = h - j0
    rows = []
    for r in range(-j, cap + 1):
        t = 1 << max(0, r)
        u = 1 << max(0, -r)
        row = []
        for i in range(j):
            l = 1 << i
            v = ((2 * (a + 1) * l * t - 1 + d * u) // (2 * d * u)) * u
            row.append(
                min((2 * v - u * (i > 0 and l * t == u)) * d - 2 * a * l * t, d * u)
            )
        row.append(
            min(
                2 * d * u,
                2 * ((a + 1) * (1 << j) * t - d * u * ((a * (1 << j) * t) // (d * u)))
                - d * u * (r <= -j),
            )
            - (5 * a * a * t * (d - 2 * (1 << j)) // (4 * d * d))
        )
        rows.append([x + 2 * d * t for x in row] + [2 * d * t])
    t = 1 << (cap + 1)
    rows.append(
        [2 * t * d + d] * j
        + [
            2 * t * d + 2 * d - 5 * a * a * t * (d - 2 * (1 << j)) // (4 * d * d),
            2 * t * d,
        ]
    )
    return not infeas(rows)


def weights(b, n, m, cap):
    shells = [1 << j for j in range(b.bit_length() - 3)]
    # Dictionary rows are common-denominator numerators with RHS last.
    rows = []
    for j in range(1 - len(shells), cap + 1):
        t, d = 1 << max(j, 0), 1 << max(-j, 0)
        row = [
            d
            * (2 * ((4 * b * l * t + n * d) // (2 * n * d)) - int(l > 1 and l * t == d))
            for l in shells
        ]
        rows.append(row + [2 * t])
    rows.append([4 * b * l * (2 << cap) + n for l in shells] + [2 * n * (2 << cap)])
    basis = list(range(len(shells), len(shells) + len(rows)))
    free = list(range(len(shells)))
    cost = [-l for l in shells] + [0]
    den = 1
    for step in range(512):
        if min(cost[:-1]) >= 0 or b * cost[-1] * 2 > 2 * m * den:
            break
        i = cost.index(min(cost[:-1]))
        j = min((F(r[-1], r[i]), basis[k], k) for k, r in enumerate(rows) if r[i] > 0)[
            2
        ]
        a = rows[j]
        pivot = a[i]

        def transform(r):
            z = [(v * pivot - u * r[i]) // den for v, u in zip(r, a)]
            z[i] = -r[i]
            return z

        cost = transform(cost)
        rows = [transform(r) for r in rows]
        rows[j] = a
        a[i] = den
        free[i], basis[j] = basis[j], free[i]
        den = pivot
    vals = [rows[basis.index(i)][-1] if i in basis else 0 for i in range(len(shells))]
    return shells, vals, den


def certify(b, n, m):
    cap = 6
    ls, y, den = weights(b, n, m, cap)
    check(den > 0 and min(y) >= 0, "weight signs")
    mass = sum(l * v for l, v in zip(ls, y))
    check(4 * b * mass * (2 << cap) + n * sum(y) <= 2 * n * (2 << cap) * den, "tail")
    delta = 2 * b * mass - 2 * m * den
    if delta < 0:
        return False
    exact = {l for l, v in zip(ls, y) if v > 0}
    for j in range(1 - len(ls), cap + 1):
        num, div = 1 << max(j, 0), 1 << max(-j, 0)
        cost = 0
        for l, v in zip(ls, y):
            rounded = (4 * b * l * num + n * div) // (2 * n * div)
            cost += v * div * (2 * rounded - int(l > 1 and l * num == div))
        check(cost <= 2 * num * den, "finite column")
        if cost == 2 * num * den and div > 1:
            exact.discard(div)
    return delta > 0 or len(exact) >= 2


def children(a, h):
    offsets = (5, 4, 6, 3) if h <= 14 else (4, 5)
    return [
        x
        for i in a
        for x in (2 * i, 2 * i + 1)
        if all(survives(x, h, 6, k) for k in offsets if k < h)
    ]


def pow2(i):
    return F(1 << max(i, 0), 1 << max(-i, 0))


def add(rows, row):
    # Upper rounding, then a positive shift for the pivot search.
    rr = [-((-v * (1 << 48)) // 1) for v in row]
    b = max(map(abs, rr)) + 1
    rows.append([v + b for v in rr] + [b])


def shell(z, w, entry=False):
    return min(F(1, 2), -((-F(1, 2) - w) // 1) - 1 - z) - F(entry, 2)


def frac_up(z, w):
    return min(1, w - z // 1)


def frac_low(z, w):
    return max(0, z + ((-w) // 1) + 1)


def rational_rows(data, n, x, y, terminal=False, j=7, d=8, f=4, cap=6):
    a, b, p = data
    g = (b & -b).bit_length() - 1
    rho = F(a, b)
    lo = rho + min(x, 0) * pow2(-n)
    hi = rho + max(y, 0) * pow2(-n)
    check(j + d < n and lo > F(1, 2) and hi < 1, "range")
    if terminal:
        f = 1
    rows = []

    def frac_low(z, w):
        return max(0, z + ((-w) // 1) + 1) if not terminal else max(0, z - w // 1)

    def shell(z, w, entry):
        return min(
            F(1, 2),
            ((w + F(1, 2)) // 1 if terminal else -((-F(1, 2) - w) // 1) - 1) - z,
        ) - F(entry, 2)

    def row(t, s):
        # t is actual dyadic parameter or endpoint; s represents n+r
        vals = [
            shell(lo * t * (1 << i), hi * t * (1 << i), i > 0 and t * (1 << i) == 1)
            for i in range(j)
        ]

        def late(i):
            v = rho * pow2(s - i)
            return v + x * t * pow2(-i), v + y * t * pow2(-i)

        l = 1 << j
        mid = (
            frac_up(lo * t * l, hi * t * l)
            - frac_low(*late(d))
            - F(t * l <= 1 and s > d, 2)
        )
        if terminal:
            mid -= F(5, 4) * lo * lo * t * (pow2(-d) - pow2(j - n))
        vals.append(mid)
        for i in range(d, f, -1):
            z, w = late(i)
            vals.append(
                shell(z, w, s == i)
                - (F(5, 4) * lo * lo * t * pow2(-i) if terminal else 0)
            )
        if not terminal:
            vals.append(
                frac_up(*late(f))
                - F(s <= f, 2)
                - F(5, 4) * lo * lo * t * (F(1, 2) - pow2(-f))
            )
        add(rows, vals)

    for r in range(-j, cap + 1):
        row(pow2(r), n + r)
    check(max(abs(x), abs(y)) * pow2(-j - 1 - f) < F(1, 2 * b), "small phase")
    for s in range(f if not terminal else 2, d + max(1, g) + p):
        row(F(0), s)
        row(pow2(-j - 1), s)
    big = pow2(cap + 1)
    vals = [F(1, 2)] * j + [1]
    if terminal:
        vals[-1] -= F(5, 4) * lo * lo * big * (pow2(-d) - pow2(j - n))
        vals.extend(
            F(1, 2) - F(5, 4) * lo * lo * big * pow2(-i) for i in range(d, 1, -1)
        )
    else:
        vals.extend(
            [F(1, 2)] * (d - f) + [1 - F(5, 4) * lo * lo * big * (F(1, 2) - pow2(-f))]
        )
    add(rows, vals)
    return infeas(rows)


def top(h, x, y, f, G=5, j=3, a=3, cap=6):
    # Initial binary tree for z. Only one gap is needed here.
    rows = []
    lo = 1 - pow2(-9)

    def row(t, s):
        vals = [
            shell(lo * t * (1 << i), t * (1 << i), i > 0 and t * (1 << i) == 1)
            for i in range(j)
        ]

        def phase(i):
            v = min(1, pow2(s + i))
            return v - y * t * pow2(i), v - x * t * pow2(i)

        def upper(i):
            if not t:
                return min(1, pow2(s + i))
            return frac_up(*phase(i))

        def lower(i):
            if not t:
                return min(1, pow2(s + i))
            return frac_low(*phase(i))

        mid = (
            frac_up(lo * t * (1 << j), t * (1 << j))
            - lower(-a)
            - F(t * (1 << j) <= 1 and s > a, 2)
        )
        vals.append(mid)
        for i in range(-a, h - f):
            if not t:
                e = min(1, pow2(s + i))
                v = int(e == 1) - e - F(s + i == 0, 2)
            else:
                v = shell(*phase(i), s + i == 0)
            vals.append(v)
        vals.append(
            upper(h - f)
            - F(s + h <= f, 2)
            - F(5, 4) * lo * lo * t * (F(1, 2) - pow2(-f))
        )
        add(rows, vals)

    check(h <= 6 and 3 <= f <= h + 1 and 9 - G > a, "initial ranges")
    for r in range(-G, cap + 1):
        row(pow2(r), 9 + r)
    for s in range(f - h, a + 2):
        row(F(0), s)
        row(pow2(-G - 1), s)
    big = pow2(cap + 1)
    add(
        rows,
        [F(1, 2)] * j
        + [1]
        + [F(1, 2)] * (h - f + a)
        + [1 - F(5, 4) * lo * lo * big * (F(1, 2) - pow2(-f))],
    )
    return infeas(rows)


def prefixes():
    cells = list(range(16, 32))
    tested = 0
    for h in range(3, 17):
        d = 1 << h
        if h >= 6:
            cells = children(cells, h)
        b = 2 * d
        for x in cells if h >= 6 else range(d // 2, d):
            for n in range(4 * d * d // (x + 1) + 1, 4 * d * d // x + 1):
                if n >= 4 * b or n <= 2 * b + 8 or n in (41, 42, 73):
                    continue
                check(certify(b, n, (n - 5) // 2), ("terminal", b, n))
                tested += 1
    check(tested == 1691, tested)
    print("finite terminals", tested, "prefixes", cells)
    check(len(cells) == 27, "prefix count")
    for x in cells:
        check(x >= 65536 - 128 or 43688 <= x <= 43690 or 54609 <= x <= 54613, x)
    return cells


def phase_states(cells, a, b):
    data = a, b, 2
    stack = [(16, b * x - (a << 16)) for x in cells if abs(b * x - (a << 16)) < 8 * b]
    seen = set()
    keep = []
    count = 0
    exceptional = []
    while stack:
        n, v = stack.pop()
        if (n, v) in seen:
            continue
        seen.add((n, v))
        check(abs(v) < 20 * b and ((a << n) + v) % b == 0, "state")
        x = F(v, b)
        if any(rational_rows(data, n, x, x + 1, f=f) for f in (4, 5, 3, 6)):
            continue
        keep.append((n, v))
        stack.extend((33 - n, z) for z in (2 * v, 2 * v + b))
        residues = {(-4 * b * pow(2, n + 2 * i, a)) % a for i in range(a)}
        bound = 8 * (abs(v) + b)
        for e in range(-bound, bound + 1):
            if e % a not in residues:
                continue
            u = F(-e * a, 4 * b * b)
            w = F(-e * (a << n), b * ((4 * b << n) + e))
            if w <= x or u >= x + 1:
                continue
            count += 1
            if not rational_rows(data, n, u, w, True):
                check(a == 2 and e in (10, 12), (data, n, v, e))
                exceptional.append((n, e))
    result = len(keep), count, sorted(exceptional)
    check(result == {2: (6, 54, [(16, 10), (16, 12)]), 5: (10, 115, [])}[a], result)
    print("periodic", data, result)


def edge_tree():
    cells = [1]
    counts = []
    for h in range(2, 7):
        cells = [
            x
            for i in cells
            for x in (2 * i, 2 * i + 1)
            if not any(
                top(h, F(x, 1 << h), F(x + 1, 1 << h), f)
                for f in (4, 5, 3, 6)
                if f <= h + 1
            )
        ]
        counts.append(len(cells))
    check(counts == [2, 4, 6, 2, 0], counts)
    print("near one", counts)


def finite():
    # These are undecided by this certificate, not examples of covers.
    counts = []
    for h in range(4, 12):
        b = 1 << h
        missed = [
            n - 2 * b
            for n in range(2 * b + 4, 4 * b)
            if not certify(b, n, (n - 2) // 2)
        ]
        counts.append(len(missed))
        print("B, unexcluded offsets", b, missed)
    check(counts == [10, 15, 12, 18, 16, 18, 12, 18], counts)


def paths():
    # e is the log of 5/7 up to sign modulo 8B.
    e = 0
    for h in range(38):
        b = 1 << h
        if (7 * pow(3, e, 8 * b)) % (8 * b) not in (5, 8 * b - 5):
            e += b
        check(7 * pow(3, e, 8 * b) % (8 * b) in (5, 8 * b - 5), "lift")
        if 11 <= h < 27:
            check(
                any(
                    3 * (8 * abs(j * e % (2 * b) - b) + 1600 * j) < 4 * b - 6
                    for j in range(1, 501)
                ),
                ("short path", h),
            )
        if 27 <= h < 37:
            check(
                any(
                    4 * (24 * abs(j * e % (2 * b) - b) + 120000 * j) < b
                    for j in range(1, 10001)
                ),
                ("long path", h),
            )
    u = min(abs((e * j + b) % (2 * b) - b) for j in range(1, 257))
    check(
        u == 763611043
        and F(24, 257) + 120000 * 256 * (F(1, u) + F(1, 2 * b)) < F(1, 4),
        u,
    )
    print("path floor", u)


def grid():
    # The lower bounds are uniform for B >= 2^27, or 2^11 in the last two rows.
    for n, h, L in [
        (5, 27, F(3, 8)),
        (6, 27, F(49, 100)),
        (7, 11, F(3, 8)),
        (8, 11, F(46, 100)),
    ]:
        b = 1 << h
        s = F(n, 2)
        alpha = F(2 * b, 2 * b + n)
        x = s * alpha / 8
        scales = [1, 2] if n <= 6 else [1]
        for t in (2, 4, 8):
            check(sum(round(x * F(t, q)) for q in scales) >= t * L, (n, t))
        check(sum(x * F(1, q) for q in scales) - F(len(scales), 32) >= L, "large loss")
        check(sum(F((n - 2) // 2, 8 * q) for q in scales) <= L * F(6, 7), "S")
        y = s * alpha / 4
        check(8 * y > 4 and 2 * y > 1 and 4 * y > (3 if n == 8 else 2), "small grid")
        check(
            y * (1 - F(4, b)) - F(1, 16 if n == 5 else 8)
            >= (F(3, 4) if n == 8 else F(5, 8) if n == 7 else F(1, 2)),
            "grid",
        )
    b = 1 << 27
    # Combined exception bound for both Farey tests, squared to avoid square roots.
    check((48**2) * 22 * (b // 4) < (F(b, 90) - 500) ** 2, "Farey")
    check(F(2, 3) * (F(1, 4) - F(7, 90)) >= F(3, 4) * F(16, 120), "two grids")
    check(F(3, 32) - (F(1, 32) + F(1, b)) * F(23, 10) > F(23, 1200), "many lifts")
    for a, d, k in ((1, 0, 1600), (3, 120, 120000)):
        check(
            2 * (44 * 8 * a + (32 + 3 * 32 + 6 * 16) * (2 * a + d)) <= k, "elimination"
        )


def projection():
    """Check each column of the three projected equations by direct residue counts."""
    b = 128
    n = 2 * b + 8
    index = {}
    for z in range(2 * b):
        v = pow(3, z, 8 * b)
        index[min(v, 8 * b - v)] = z
    check(len(index) == 2 * b, "unit quotient")
    for t in (1, 2, 4):
        u = pow(3, -(b + 11), 32 * b * t)
        previous = [0] * b
        for l in (1, 2, 4):
            q = 4 * b * t * l
            # At t=l=1 each class modulo 4B has two lifts modulo 8B.
            values = [0] * (2 * b)
            for a in range(1, max(q, 8 * b) // 2, 2):
                if min(a * u % q, -a * u % q) * n < q:
                    z = index[min(a % (8 * b), -a % (8 * b))]
                    values[z] += 1
            signed = [((-1) ** z) * (values[z] - values[z + b]) for z in range(b)]
            first = 0 if l == 1 or (l, t) == (2, 1) else l * t // 2
            last = 0 if l * t == 1 else l * t
            expected = [0] * b
            for j in range(first, last):
                z = (b + 11 + index[2 * j + 1]) % (2 * b)
                expected[z % b] += (-1) ** z * (1 if z < b else -1)
            check(
                [x - y for x, y in zip(signed, previous)] == expected,
                ("projection", l, t),
            )
            previous = signed


def controls():
    check(oracle.exact_L(range(1, 33))[0] == F(1, 33), "consecutive")
    # Directed covers at the ends of the two-shell range.
    for n in (42, 63):
        z = (
            list(range(0, 17, 2)) + list(range(17, 32, 2))
            if n == 42
            else list(range(32))
        )
        odds = [pow(3, -j, 128) for j in z]
        v = odds + [32 * (2 * i + 1) for i in range(n - 1 - len(z))]
        for q in (64, 128):
            check(
                all(
                    any(n * min(a * u % q, -a * u % q) < q for u in odds)
                    for a in range(1, q, 2)
                ),
                ("cover", n, q),
            )
        check(oracle.exact_p_N(v, n) > 0, "continuous control")
    check(certify(16, 63, 31), "sharp upper endpoint")
    # Check the digit identity and shell counts on concrete outsider data.
    for n in (73, 87, 111, 127):
        b = 32
        alpha = F(2 * b, n)
        for r in range(-2, 5):
            t = pow2(r)
            odd = 1
            for l in (1, 2, 4):
                q = int(4 * b * l * t)
                hits = sum(
                    n * min(a * odd % q, -a * odd % q) < q for a in range(1, q, 2)
                )
                z = alpha * l * t
                check(
                    hits == 2 * round(z) and round(z) - z == z % 1 - (2 * z) % 1,
                    "digit",
                )
                check(int(2 * (z % 1)) == 2 * (z % 1) - (2 * z) % 1, "carry")


if __name__ == "__main__":
    controls()
    projection()
    grid()
    paths()
    cells = prefixes()
    phase_states(cells, 2, 3)
    phase_states(cells, 5, 6)
    edge_tree()
    finite()
    print("Wave 75B passed")
