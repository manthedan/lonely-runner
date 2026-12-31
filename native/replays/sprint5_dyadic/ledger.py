from math import lcm


def check(test, *msg):
    if not test:
        raise ValueError(msg)


class Model:
    def __init__(self, n, t):
        self.n = n
        self.m = 9 * n // 4
        m = self.m
        self.t = t
        self.lb = [int(r % 2 and t <= j < 2 * n) for r in range(4) for j in range(m)]
        self.rows = []
        self.c = [1] * len(self.lb)
        self.base()

    def f(self, i, r):
        return (r % 4) * self.m + i

    def g(self, i, r, a=1):
        if i >= self.m:
            return []
        check(i >= 0, i, r)
        return [(self.f(i, r), a)]

    def par(self, i, r, a=1):
        return self.g(i, r, a) + self.g(i, r + 2, a)

    def new(self):
        self.lb.append(0)
        self.c.append(0)
        return len(self.lb) - 1

    def row(self, terms, w):
        self.rows.append((w, terms))

    def base(self):
        n = self.n
        m = self.m
        # P1 doubling, tripling, S3, strong projection
        for i in range(n):
            for r in range(2):
                L = self.par(i, r) + self.g(2 * i, 2 * r) + self.g(2 * i + 1, 2 * r)
                if i < 3 * n // 8 or i >= 3 * n // 4:
                    self.row(L, 2)
                else:
                    for j in range(1 - r, 2):
                        for z in range(3 * n - i, 3 * n + 1, 2):
                            T = (
                                [(a, b * 2) for a, b in L]
                                + self.par(z - 2 * i - 2, j)
                                + self.par(z - 2 * i - 1, j)
                                + self.par(z - i - 1, j + r, 2)
                            )
                            self.row(T, 4)
                        for v in range(m - i, 3 * n - 2 * i - 1):
                            self.row(L + self.par(v, j), 2)
                if n // 2 <= i < 3 * n // 4:
                    T = [(a, b * 3) for a, b in L]
                    for v in range(3 * i, 3 * i + 3):
                        T += self.par(v, r, 3)
                    for v in range(4 * i, 4 * i + 4):
                        T += self.g(v, 0, 3)
                    self.row(T, 6)
        # P2/S1, x in (0,3/4)
        for i in range(3 * n // 4):
            for j in range(n, 2 * n + 1):
                for s in (-2, 2, 1):
                    if not n <= j + s <= 2 * n:
                        continue
                    if j >= n + i and j + s >= n + i + 1:
                        forms = [(1, 0), (1, 1), (1, -1), (2, 0), (2, -1), (2, 1)]
                    elif (
                        j <= n + i
                        and j + s <= n + i + 1
                        and j + i <= 2 * n
                        and j + s + i + 1 <= 2 * n
                    ):
                        forms = [(1, 0), (1, 1), (2, 0), (2, 1), (2, 2)]
                        if max(2 * j + i, 2 * (j + s) + i + 1) > 3 * n:
                            forms.append((1, 2))
                    else:
                        continue
                    if any(a * s + b == 0 for a, b in forms):
                        continue
                    den = lcm(*(abs(a * s + b) for a, b in forms))
                    for p in range(4):
                        for r in range(4):
                            if not (p | r) % 2:
                                continue
                            terms = self.g(i, p, den)
                            for a, b in forms:
                                l, h = sorted(
                                    (a * j + b * i, a * (j + s) + b * (i + 1))
                                )
                                for v in range(l, min(m, h)):
                                    terms += self.g(
                                        v, a * r + b * p, a * den // (h - l)
                                    )
                            self.row(terms, den)

    def pivot(self, i, p, kind):
        # First or last gap d=i+theta in class p mod 4.
        n = self.n
        m = self.m
        theta = self.new()
        parts = {}

        def clip(v, r, sgn):
            check(sgn in [-1, 1] and v >= 0, sgn, v)
            if v >= m:
                return []
            idx = self.f(v, r)
            key = (idx, sgn)
            if key not in parts:
                u = self.new()
                parts[key] = u
                self.row([(idx, 1), (u, -1)], 0)
                self.row([(theta, 1), (u, -1)], 0)
                self.row([(u, 1), (idx, -1), (theta, -1)], -1)
            return [(parts[key], 1)]

        def shift(r, l, h, sgn, c):
            terms = []
            check(l >= 0, l, h)
            for v in range(l, h):
                terms += self.g(v, r, c)
            if sgn == 1:
                terms += [(w, -c) for w, _ in clip(l, r, 1)]
                terms += [(w, c) for w, _ in clip(h, r, 1)]
            if sgn == -1:
                terms += [(w, c) for w, _ in clip(l - 1, r, -1)]
                terms += [(w, -c) for w, _ in clip(h - 1, r, -1)]
            return terms

        if kind == "first":
            self.row(self.g(i, p) + [(theta, -1)], 0)
        if kind == "last":
            self.row(self.g(i, p) + [(theta, 1)], 1)
        if i < n:
            for j in range(n, 2 * n):
                for r in range(4):
                    if not (p | r) % 2:
                        continue
                    L = self.g(j, r)
                    L += shift(r - p, j - i, j - i + 1, -1, 1) + shift(
                        r + p, j + i, j + i + 1, 1, 1
                    )
                    L += shift(2 * r - p, 2 * j - i, 2 * j - i + 2, -1, 1) + shift(
                        2 * r + p, 2 * j + i, 2 * j + i + 2, 1, 1
                    )
                    L += shift(2 * r, 2 * j, 2 * j + 2, 0, 1)
                    if 3 * j - i - 1 < m:
                        L += shift(3 * r - p, 3 * j - i, 3 * j - i + 3, -1, 1)
                    self.row(L, 1)
                    if j >= n + i or j + i + 2 > 2 * n:
                        continue
                    L = self.g(j, r)
                    L += shift(r + p, j + i, j + i + 1, 1, 1)
                    L += shift(2 * r + p, 2 * j + i, 2 * j + i + 2, 1, 1)
                    L += shift(2 * r, 2 * j, 2 * j + 2, 0, 1)
                    L += shift(2 * r + 2 * p, 2 * j + 2 * i, 2 * j + 2 * i + 4, 0, 1)
                    if 2 * j + i + 3 > 3 * n:
                        L += shift(r + 2 * p, j + 2 * i, j + 2 * i + 3, 0, 1)
                    self.row(L, 1)
        if i >= 9 * n // 8:
            # inverse h: h, q-h,q+h,2q-h (3q-h beyond if h<q and 2q>C)
            for j in range(i):
                for r in range(4):
                    if not (p | r) % 2:
                        continue
                    L = (
                        self.g(j, r)
                        + shift(p - r, i - j - 1, i - j, 1, 1)
                        + shift(p + r, i + j, i + j + 1, 1, 1)
                    )
                    if 2 * i - j - 1 < m:
                        L += shift(2 * p - r, 2 * i - j - 1, 2 * i - j + 2, 0, 1)
                    self.row(L, 1)

    def support(self):
        n = self.n
        m = self.m
        t = self.t
        for i in range(3 * n // 8, 3 * n // 4):
            for r in range(2):
                if t > 3 * n // 2 and m - i <= t - 1 and 3 * n - 2 * i - 2 >= t:
                    self.row(
                        self.par(i, r)
                        + self.g(2 * i, 2 * r)
                        + self.g(2 * i + 1, 2 * r),
                        2,
                    )
        # trimmed P2 for all subintervals, center in (0,length/2)
        for l in range(9 * n // 8, 2 * n):
            for h in range(l + 1, 2 * n + 1):
                w = h - l
                if w > 2 and w % 2:
                    continue
                for r in range(4):
                    L = []
                    K = []
                    J = []
                    for j in range(l, h):
                        L += self.g(j, r) + self.par(j, 1 - r % 2)
                        K += self.g(j, r) + self.par(j, 1)
                        J += self.g(j, r, 2) + self.par(j, 1)
                    O = []
                    E = []
                    for j in range((w + 1) // 2):
                        O += self.par(j, 1)
                        E += self.par(j, 0)
                    self.row(L + O, w)
                    if r % 2:
                        self.row(K + E, w)
                        self.row(J + [(v, 2 * a) for v, a in E], 2 * w)

    def boundary(self, t):
        if t <= self.n * 3 // 2:
            return
        u = len(self.lb)
        self.pivot(t - 1, 1, "last")
        self.row(self.g(t - 1, 3) + [(u, 1)], 1)

    def lifting(self):
        n = self.n
        m = self.m
        t = self.t
        B = [[self.new() for v in range(m)] for i in range(4)]

        def doubled(v, p, c=1):
            if v >= m:
                return []
            return [(B[p % 4][v], c)]

        for v in range(m):
            for p in range(2):
                L = doubled(v, p) + doubled(v, p + 2) + self.g(v, 2 * p, -2)
                self.row(L, 0)
                self.row([(j, -a) for j, a in L], 0)
        for i in range(n):
            for p in range(4):
                L = self.g(i, p, 2) + doubled(2 * i, p) + doubled(2 * i + 1, p)
                if (
                    i < 3 * n // 8
                    or i >= 3 * n // 4
                    or (t > 3 * n // 2 and m - i <= t - 1 and 3 * n - 2 * i - 2 >= t)
                ):
                    self.row(L, 2)
                else:
                    for r in range(4):
                        if not (p | r) % 2:
                            continue
                        for z in range(3 * n - i, 3 * n + 1, 3):
                            self.row(
                                L
                                + self.g(z - 2 * i - 2, r)
                                + self.g(z - 2 * i - 1, r)
                                + self.g(z - i - 1, r + p, 2),
                                2,
                            )
                        for v in range(m - i, 3 * n - 2 * i - 1, 2):
                            self.row(L + self.g(v, r, 2), 2)
                if n // 2 <= i < 3 * n // 4:
                    T = [(a, 3 * b) for a, b in L]
                    for v in range(3 * i, 3 * i + 3):
                        T += self.g(v, 3 * p, 6)
                    for v in range(4 * i, 4 * i + 4):
                        T += doubled(v, 2 * p, 3)
                    self.row(T, 6)

    def evenpoint(self, i, p):
        u = len(self.lb)
        self.pivot(i - 1, p, "last")
        self.row(self.g(i - 1, 2 - p) + [(u, 1)], 1)
        self.row(
            [(self.f(j, r), 1) for r in (1, 3) for j in range(self.m)] + [(u, -1)],
            i - 1,
        )
