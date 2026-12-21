"""Small exact tests of the arithmetic and the original-winner comparison."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def matches():
    total = zero = 0
    for a, b, w, d in product(range(1, 10), range(1, 10), range(1, 24), range(1, 6)):
        if w % d:
            continue
        g = gcd(a, b)
        A, B = a // g, b // g
        c = gcd(g * d, w)
        wp = w // c
        alpha, delta = B // gcd(B, wp), A // gcd(A, wp)
        H = (A * B) // (alpha * delta)
        assert wp % H == 0
        z = wp // H
        assert gcd(z, alpha * delta) == 1
        L = lcm(a, b)
        for i, j in product(range(-5, 6), repeat=2):
            n1, n2 = a * i, b * j
            m = n1 + n2
            if m == 0 or m % (w // d):
                continue
            k = m * d // w
            assert k * c % (g * d) == 0
            ell = k * c // (g * d)
            assert n1 * alpha % L == n2 * delta % L == 0
            r, s = n1 * alpha // L, n2 * delta // L
            assert delta * r + alpha * s == ell * z
            total += 1
            zero += int(r * s == 0)
    return total, zero


def lattices():
    full = lines = narrow = 0
    width = 5
    for q, z, zp in product(range(1, 14), range(1, 13), range(1, 13)):
        if gcd(q, z * zp) != 1:
            continue
        grid = [
            (a, b)
            for a, b in product(range(-width, width + 1), repeat=2)
            if (a * z - b * zp) % q == 0
        ]
        for strips in (0, 1, 2, 5, 90):
            pts = [(a, b) for a, b in grid if abs(a * z - b * zp) <= strips * q]
            primitive = {(a // d, b // d) for a, b in pts if (d := gcd(a, b))}
            if len(primitive) <= 2:
                lines += 1
                assert all(a * d == b * c for (a, b), (c, d) in combinations(pts, 2))
                continue
            full += 1
            # Number of vertices minus two is at most twice area / determinant.
            assert (len(pts) - 2) * q <= 8 * width**2
            assert (len(pts) - 2) * max(z, zp) <= 8 * width * strips
            narrow += int(strips * q < width * max(z, zp))
    return full, lines, narrow


def transfer():
    total = 0
    for c, v, S, s in product(range(1, 9), range(1, 21), range(1, 14), range(1, 12)):
        t = s // gcd(s, c)
        assert t // gcd(v, t) == s // gcd(c * v, s)
        a = v // gcd(v, S)
        e = S // gcd(v, S)
        h = lcm(S, t)
        assert h // gcd(h, v) <= e * (t // gcd(t, v))
        for d in range(1, v + 1):
            if v % d:
                continue
            D = e * d * 3
            w = D * a // e
            assert w % d == 0 and w * S == D * v
            assert (h // S) // gcd(h // S, w) == h // gcd(h, D * v)
            assert D * ((h // S) // gcd(h // S, w)) >= h // gcd(h, v)
            total += 1
    return total


def election():
    total = credited = 0
    for speeds in combinations(range(1, 12), 4):
        centers = {}
        for v in speeds:
            for n in range(v):
                centers.setdefault(Fraction(n, v), []).append(v)
        for a, b in combinations(speeds, 2):
            common = sum(1 for src in centers.values() if a in src and b in src)
            assert common == gcd(a, b)
        # Each part receives credit from its smallest speed only.
        for part in product(range(3), repeat=4):
            where = dict(zip(speeds, part))
            core = {
                min(group)
                for i in (1, 2)
                if (group := [v for v in speeds if where[v] == i])
            }
            charge = own = outside = Fraction()
            loss = sum(
                (
                    Fraction(gcd(a, b), max(a, b))
                    for a, b in combinations(speeds, 2)
                    if where[a] != where[b]
                ),
                Fraction(),
            )
            for src in centers.values():
                v = src[0]
                if not any(w in core and w <= 2 * v for w in src):
                    charge += Fraction(1, v)
                elif not where[v]:
                    credited += 1
                if not where[v]:
                    outside += Fraction(1, v)
                sub = [w for w in src if where[w] == 1]
                if sub and not any(w in core and w <= 2 * sub[0] for w in sub):
                    own += Fraction(1, sub[0])
            assert outside <= charge + 2 * loss
            assert own <= charge + 3 * loss
            total += 1
    return total, credited


if __name__ == "__main__":
    print("Matches and zero summands", *matches())
    print("Rank two, lines and narrow rank two", *lattices())
    print("Scale changes", transfer())
    print("Partitions and exterior credits", *election())
