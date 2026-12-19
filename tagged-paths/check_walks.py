"""Check the tagged congruence, the reversal law, and the product charge."""

from collections import Counter, defaultdict
from math import gcd, prod

X = 23


def vertex(side, label, tag):
    specified = ((3, 11), (7, 17))[side][label % 2]
    return side, label, tag, specified


def edges():
    for y in range(1, X):
        for fy in (1, 7):
            left = vertex(0, y, fy)
            for z in range(1, X):
                for fz in (1, 3):
                    right = vertex(1, z, fz)
                    for ry in (2, 13):
                        for rz in (5, 19):
                            b = fz * left[3] * ry
                            c = fy * right[3] * rz
                            if (b * y - c * z) % X:
                                continue
                            assert gcd(b, c) == 1
                            weight = (y + z + fy + ry) % 5 + 1
                            yield left, right, ry, -rz, weight


adj = defaultdict(list)
degree = Counter()
cap = Counter()


def insert(l, r, u, v, w):
    degree[l] += w
    adj[l].append((r, u, v, w))
    coefficient = l[2] * r[3] * abs(v)
    n = 1
    while n * n <= coefficient:
        if coefficient % n == 0:
            cap[l[:2], n] += n * w
            d = coefficient // n
            if d != n:
                cap[l[:2], d] += d * w
        n += 1


for l, r, u, v, w in edges():
    insert(l, r, u, v, w)
    insert(r, l, v, u, w)
bound = max(cap.values())
assert sum(degree[l] for l in adj if l[0] == 0) == sum(
    degree[r] for r in adj if r[0] == 1
)
print("edges", sum(map(len, adj.values())) // 2)


def paths(start, length):
    if not length:
        yield (start,), (), (), ()
        return
    for end, u, v, w in adj[start]:
        for vertices, us, vs, ws in paths(end, length - 1):
            yield (start,) + vertices, (u,) + us, (v,) + vs, (w,) + ws


def audit(length):
    count = good = 0
    charge = Counter()
    for start in adj:
        if start[0] or (length == 5 and start[1] > 2):
            continue
        for vertices, us, vs, ws in paths(start, length):
            end = vertices[-1]
            assert end[0] == 1
            p = start[3] * end[2] * prod(us)
            q = start[2] * end[3] * prod(vs)
            assert (p * start[1] + q * end[1]) % X == 0
            common = gcd(p, q)
            assert ((p // common) * start[1] + (q // common) * end[1]) % X == 0
            count += 1
            good += common == 1
            # Verify cancellation of internal degrees for the two orientations.
            forward = prod(degree[t] for t in vertices[:-1])
            backward = prod(degree[t] for t in vertices[1:])
            assert forward * degree[end] == backward * degree[start]
            key = (start[1], start[2], end[3], vs)
            charge[key] += abs(q) * prod(ws) * prod(t[2] for t in vertices[1:-1])
    assert count and good
    assert max(charge.values()) <= bound**length
    print("length", length, "paths", count, "coprime", good, "charges", len(charge))


for length in (1, 3, 5):
    audit(length)
