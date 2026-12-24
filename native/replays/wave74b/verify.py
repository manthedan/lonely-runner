"""Wave 74B. Compress long shell intervals by their endpoint phases.
The integer pivot search adapts Wave 73B. Only checked inequalities count.
"""

from concurrent.futures import ProcessPoolExecutor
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


ratios = [
    (3, 5, 4),
    (9, 14, 3),
    (2, 3, 2),
    (7, 10, 4),
    (5, 7, 3),
    (5, 6, 2),
    (11, 12, 2),
    (13, 14, 3),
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


def rational_rows(data, n, x, y, terminal=False, j=9, d=12, f=4, cap=6):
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
            mid -= lo * lo * t * (pow2(-d) - pow2(j - n))
        vals.append(mid)
        for i in range(d, f, -1):
            z, w = late(i)
            vals.append(
                shell(z, w, s == i) - (lo * lo * t * pow2(-i) if terminal else 0)
            )
        if not terminal:
            vals.append(
                frac_up(*late(f)) - F(s <= f, 2) - lo * lo * t * (F(1, 2) - pow2(-f))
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
        vals[-1] -= lo * lo * big * (pow2(-d) - pow2(j - n))
        vals.extend(F(1, 2) - lo * lo * big * pow2(-i) for i in range(d, 1, -1))
    else:
        vals.extend([F(1, 2)] * (d - f) + [1 - lo * lo * big * (F(1, 2) - pow2(-f))])
    add(rows, vals)
    return infeas(rows)


def top(h, x, y, f, G=11, j=3, a=3, cap=6):
    # Initial binary tree for z. Only one gap is needed here.
    rows = []
    lo = 1 - pow2(-15)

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
            upper(h - f) - F(s + h <= f, 2) - lo * lo * t * (F(1, 2) - pow2(-f))
        )
        add(rows, vals)

    check(h <= 14 and 3 <= f <= h + 1 and 15 - G > a, "initial ranges")
    for r in range(-G, cap + 1):
        row(pow2(r), 15 + r)
    for s in range(f - h, a + 2):
        row(F(0), s)
        row(pow2(-G - 1), s)
    big = pow2(cap + 1)
    add(
        rows,
        [F(1, 2)] * j
        + [1]
        + [F(1, 2)] * (h - f + a)
        + [1 - lo * lo * big * (F(1, 2) - pow2(-f))],
    )
    return infeas(rows)


def twin(h, rho, x, y, terminal=False, j=3, a=3, f=4, cap=6, G=10, J=5, d=8, cut=None):
    # alpha=1-z/U, z=rho+eta/2^h, x<eta<y
    if terminal:
        f = 1
    z0 = rho + min(0, x) * pow2(-h)
    z1 = rho + max(0, y) * pow2(-h)
    check(h > J + d and 0 < z0 < z1 <= 1, "limits")
    rows = []
    lo = 1 - pow2(-15)

    def front(t, s):
        vals = [
            shell(lo * t * (1 << i), t * (1 << i), i > 0 and t * (1 << i) == 1)
            for i in range(j)
        ]

        def phase(i):
            v = min(1, pow2(s + i))
            return v - z1 * t * pow2(i), v - z0 * t * pow2(i)

        vals.append(
            frac_up(lo * t * (1 << j), t * (1 << j))
            - frac_low(*phase(-a))
            - F(t * (1 << j) <= 1 and s > a, 2)
        )
        for i in range(-a, J):
            vals.append(shell(*phase(i), s + i == 0))
        vals.append(frac_up(*phase(J)))
        vals[0] = z1 * t if t >= 1 else -lo * pow2(s)
        return vals

    def back(t, q):
        def late(i):
            v = -rho * pow2(q - i)
            return v - y * t * pow2(-i), v - x * t * pow2(-i)

        vals = [-frac_low(*late(d))]
        for i in range(d, f, -1):
            vals.append(shell(*late(i)) - (lo * lo * t * pow2(-i) if terminal else 0))
        if not terminal:
            vals.append(frac_up(*late(f)) - lo * lo * t * (F(1, 2) - pow2(-f)))
        return vals

    def both(v, w):
        add(rows, v[:-1] + [v[-1] + w[0]] + w[1:])

    check(
        15 - G > a and G > J and d <= 10 and G + 1 == 15 - a - 1 and f < d, "two gaps"
    )
    for r in range(-G, cap + 1):
        for q in range(h + r, max(h + r, d) + 2, 1 if rho == 1 else 2):
            both(front(pow2(r), 15 + r), back(pow2(r), q))
    T = pow2(-G - 1)

    def tiny(s):
        T = min(pow2(-G - 1), pow2(s - 15)) if s is not None else 0

        def e(i):
            return min(1, pow2(s + i)) if s is not None else 0

        vals = [0] * j + [
            T * (1 << j) - e(-a) + T * pow2(-a) - F(s is not None and s > a, 2)
        ]
        for i in range(-a, J):
            vals.append(
                T * pow2(i) - e(i) + int(e(i) == 1) - F(s is not None and s + i == 0, 2)
            )
        vals[0] = -lo * pow2(s) if s is not None else 0
        return vals + [e(J)]

    small = [tiny(s) for s in [None] + list(range(-J - 1, a + 2))]
    for m in range(f if not terminal else 2, d + 1):

        def e(i):
            return min(1, pow2(m - i))

        vs = [-e(d) + pow2(m - d - 15)]
        for i in range(d, f, -1):
            vs.append(int(e(i) == 1) - e(i) + pow2(m - i - 15) - F(m == i, 2))
        if not terminal:
            vs.append(e(f) - F(m <= f, 2))
        for v in small[:2]:
            both(v, vs)
    for q in range(0, d + 2):

        def bounds(i):
            if q == 0:
                return -pow2(-i), 0
            v = -rho * pow2(q - i)
            return v - max(y, 0) * T * pow2(-i), v - min(x, 0) * T * pow2(-i)

        vs = [-frac_low(*bounds(d))]
        vs.extend(shell(*bounds(i)) for i in range(d, f, -1))
        if not terminal:
            vs.append(frac_up(*bounds(f)))
        for k, v in enumerate(small):
            if cut is not None and k >= 2 and q < d and (k - 2 - J + cut > q):
                continue
            both(v, [vs[0] - F(k <= 2, 2)] + vs[1:])
    big = pow2(cap + 1)
    vals = [F(1, 2)] * j + [1] + [F(1, 2)] * (a + J) + [1]
    vals[0] = big
    if terminal:
        vals.extend(F(1, 2) - lo * lo * big * pow2(-i) for i in range(d, 1, -1))
    else:
        vals.extend([F(1, 2)] * (d - f) + [1 - lo * lo * big * (F(1, 2) - pow2(-f))])
    add(rows, vals)
    return infeas(rows)


def rational(k):
    data = ratios[k]
    a, b, p = data
    g = (b & -b).bit_length() - 1
    check((1 << p) % (b >> g) == 1, "period")
    queue = [(32, v) for v in range(-20 * b + 1, 19 * b) if ((a << 32) + v) % b == 0]
    visited = set()
    live = set()
    while queue:
        n, v = queue.pop()
        if (n, v) in visited:
            continue
        visited.add((n, v))
        check(abs(v) <= 50 * b, "unexpected state")
        if any(rational_rows(data, n, F(v, b), F(v + b, b), f=f) for f in (4, 5, 3, 6)):
            continue
        live.add((n, v))
        for w in (2 * v, 2 * v + b):
            queue.append((32 + (n - 31) % p, w))
    check(len(live) == (8, 6, 10, 7, 10, 20, 7, 9)[k], "state count")
    count = 0
    exceptional = []
    for n, v in sorted(live):
        mods = {(-b * pow(2, n + p * i, a)) % a for i in range(a)}
        # D*alpha is between -v-b and -v and alpha > 1/2.
        limit = 2 * (abs(v) + b)
        for D in range(-limit, limit + 1):
            if D % a not in mods:
                continue
            x = F(-D * a, b * b)
            y = F(-(D << n) * a, b * ((b << n) + D))
            if y * b <= v or x * b >= v + b:
                continue
            count += 1
            if (a, b, D) in ((2, 3, 2), (5, 6, 9)):
                exceptional.append((n, D))
            else:
                check(rational_rows(data, n, x, y, True), (a, b, n, v, D))
    check(
        exceptional == {2: [(32, 2), (33, 2)], 5: [(32, 9)]}.get(k, []),
        ("exceptional cases", k, exceptional),
    )
    return (a, b, len(live), count)


def initial():
    cells = [1]
    for h in range(2, 15):
        cells = [
            i
            for v in cells
            for i in (2 * v, 2 * v + 1)
            if not any(
                top(h, F(i, 1 << h), F(i + 1, 1 << h), f)
                for f in (4, 5, 3)
                if h >= f - 1
            )
        ]
    check(cells == [10921, 10922, 10923, 10924, 10925, 16381, 16382, 16383], cells)
    for v in cells:
        for i in (2 * v, 2 * v + 1):
            check(-6 <= i - (2 << 15) // 3 <= 6 or 1 <= (1 << 15) - i <= 24, "base")
    return cells


def top_state(state):
    h, rho, i = state
    x = i - (rho * (1 << h)) % 1
    if (rho == 1 and i >= -24) or (rho != 1 and abs(i) <= 6):
        if rho == 1 and i in (-1, -3):
            for j in range(4):
                cut = (1 if i == -1 else 2) if j == 3 else 0
                check(
                    twin(h, rho, x + F(j, 4), x + F(j + 1, 4), True, cut=cut),
                    (state, j),
                )
        else:
            check(twin(h, rho, x, x + 1, True), state)
        return 1
    div = 4 if rho == 1 and i in (-44, -46, -47) else 1
    d, J = (10, 4) if rho == 1 and i == -44 else (8, 5)
    for j in range(div):
        check(
            any(
                twin(h, rho, x + F(j, div), x + F(j + 1, div), d=d, J=J, f=f)
                for f in (3, 4, 5, 2, 6)
            ),
            (state, j),
        )
    return 0


def controls():
    check(oracle.exact_L(range(1, 17))[0] == F(1, 17), "equality control")
    speeds = [*range(1, 16), 18, 20]
    levels = [(v & -v).bit_length() - 1 for v in speeds]
    top = max(levels)
    check(len(speeds) == 17 and sum(top - level <= 2 for level in levels) == 9,
          "strict three-level majority")
    check(oracle.exact_L(speeds)[0] == F(1, 16), "majority clearance")
    # Cross-check the exceptional polynomial certificate against exact rounding.
    for n in (32, 36, 40):
        B = 1 << n
        M = (6 * B + 9) // 5
        alpha = F(B, M)
        ls = [1, 4, B // 32, B // 16, B // 4]
        y = [B + 320, B - 64, (6 * B + 384) // 5, (B + 704) // 5, B + 320]
        W = sum(v * l for l, v in zip(ls, y))
        check(10 * W == (3 * B + 2) * (B + 320), "mass")
        C = F(B * W, M - 1)
        check(C == F(5 * W - B - 320, 6) and alpha * W + F(sum(y), 32) < C, "threshold")
        tight = []
        for r in range(2 - n, 4):
            t = pow2(r)
            score = sum(
                v * (round(alpha * t * l) - F(l > 1 and l * t == 1, 2))
                for l, v in zip(ls, y)
            )
            check(score <= C * t, ("cost", n, r))
            if score == C * t:
                tight.append(r)
        check(tight == [3 - n, 5 - n, -1, 0, 1], tight)


def main():
    controls()
    states = [(15, F(1), -i) for i in range(1, 49)]
    for h in (15, 16):
        offset = (2 << h) // 3 - 2 * ((2 << (h - 1)) // 3)
        children = {2 * i + j - offset for i in range(-6, 7) for j in (0, 1)}
        check(set(range(-6, 7)) <= children, "central cells")
        states.extend((h, F(2, 3), i) for i in sorted(children))
    with ProcessPoolExecutor(max_workers=10) as pool:
        start = pool.submit(initial)
        jobs = [pool.submit(rational, k) for k in range(len(ratios))]
        tests = [pool.submit(top_state, s) for s in states]
        print("near-one depth 14", start.result(), flush=True)
        print(
            "centers, live states, terminal tests",
            [j.result() for j in jobs],
            flush=True,
        )
        print(
            "near-one states", len(states), "terminal", sum(j.result() for j in tests)
        )
    print("Wave 74B passed")


if __name__ == "__main__":
    main()
