"""Check unequal endpoint terms and the path charge for changing tags."""

from collections import Counter, defaultdict
from itertools import product
from math import gcd, prod
from typing import NamedTuple

X = 97


class Edge(NamedTuple):
    y: int
    z: int
    f: int
    b: int
    c: int
    d: int
    w: int

    def g(self, small):
        return (2, 3)[self.y % 2] * ((5, 7)[(self.d % 3) - 1] if small else 1)

    def u(self, small):
        return (11, 13)[self.z % 2] * (1 if small else (17, 19)[self.z % 2])

    def tag(self, small):
        return self.d if small else 1

    def h(self, small, odd):
        return self.b // (self.g(small) * (self.f if odd else 1))

    def pair(self, small):
        return self.c // self.tag(small)


def build():
    for y in range(1, X):
        for parity, f, r, s, t in product(
            (0, 1), (1, 23), (29, 31), (37, 41), (43, 47)
        ):
            u1 = (11, 13)[parity]
            d = (17, 19)[parity] * t
            b = (2, 3)[y % 2] * (5, 7)[(d % 3) - 1] * f * r
            c = u1 * s * d
            z = b * y * pow(c, -1, X) % X
            if z % 2 == parity:
                yield Edge(y, z, f, b, c, d, 1 + (y + z + s + r) % 4)


edges = list(build())
adj = defaultdict(list)
cap = Counter()
for a in edges:
    for small in (False, True):
        adj["y", a.y, a.tag(small)].append(a)
    adj["z", a.z, a.f].append(a)
    adj["z", a.z, None].append(a)

    assert gcd(a.b, a.c) == 1
    for side, label, value in (("y", a.y, a.c), ("z", a.z, a.b)):
        # Full coefficient cost controls every divisor up to a factor
        # computed explicitly by summing over distinct multiples.
        for n in range(1, 1 + int(value**0.5)):
            if value % n == 0:
                cap[side, label, n] += n * a.w
                if n * n != value:
                    cap[side, label, value // n] += value // n * a.w
bound = max(cap.values())
print("edges", len(edges), "opposite bound", bound)


def extend(first, odd):
    # At y the two edges use the same c-tag. Omit one block, then
    # two blocks on the even walk, and in reverse order on the odd.
    for second in (
        adj["y", first.y, first.tag(True)] if not odd else adj["z", first.z, first.f]
    ):
        if odd:
            for third in adj["y", second.y, 1]:
                for fourth in adj["z", third.z, third.f]:
                    for fifth in adj["y", fourth.y, fourth.d]:
                        yield first, second, third, fourth, fifth
        else:
            for third in adj["z", second.z, None]:
                for fourth in adj["y", third.y, 1]:
                    yield first, second, third, fourth


def even(a, b, c, d):
    p = (
        b.h(True, False)
        * d.h(False, False)
        * (a.pair(True) // a.u(True))
        * (c.c // b.u(True))
    )
    qparts = (
        a.h(True, False),
        b.pair(True) // b.u(True),
        c.h(False, False),
        d.c // d.u(False),
    )
    q = prod(qparts)
    assert (p * a.u(True) * a.z - q * d.u(False) * d.z) % X == 0
    return p, q, (a.z, d.z, qparts, d.u(False)), q * d.u(False) * a.d


def odd(a, b, c, d, e):
    p = a.g(False) * e.f * a.h(False, True) * c.h(False, True) * e.h(True, True)
    p *= b.c // a.u(False)
    p *= d.pair(True) // c.u(True)
    qparts = (
        a.c // a.u(False),
        b.h(False, True),
        c.c // c.u(True),
        d.h(True, True),
        e.pair(True),
    )
    q = prod(qparts)
    assert (p * a.y - q * e.z) % X == 0
    return p, q, (a.y, qparts), q * a.f * c.f * d.d


for fn in (even, odd):
    count = good = 0
    charge = Counter()
    for start in edges[:3]:
        for path in extend(start, fn == odd):
            p, q, key, cost = fn(*path)
            charge[key] += cost * prod(edge.w for edge in path)
            count += 1
            good += gcd(p, q) == 1
    assert count and good
    assert max(charge.values()) <= bound ** (4 + (fn == odd))
    print(fn.__name__, "paths", count, "coprime", good, "charges", len(charge))
