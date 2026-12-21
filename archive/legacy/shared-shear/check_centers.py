"""All simultaneous marks, ordinary gains and original winners."""

from itertools import pairwise, product
from math import gcd, lcm

SLOW = (1, 2)
FAST = (3, 4, 6, 8, 9, 10, 12, 15)
V = SLOW + FAST
N = len(V) + 1
D = N * lcm(*V)
GROUPS = {}
for v in V:
    for j in range(v):
        GROUPS.setdefault(D * j // v, set()).add(v)
RADII = {v: D // (N * v) for v in V}
ENDS = sorted(
    {0, D}
    | {
        (z + sign * RADII[v]) % D
        for z, vs in GROUPS.items()
        for v in vs
        for sign in (-1, 1)
    }
)


def width(vs):
    return 2 * RADII[min(vs)] if vs else 0


def mass(vs):
    return sum(width(vs & group) for group in GROUPS.values())


def cells():
    for a, b in pairwise(ENDS):
        mid2 = a + b
        hits = {}
        for z, vs in GROUPS.items():
            dist2 = min((mid2 - 2 * z) % (2 * D), (2 * z - mid2) % (2 * D))
            picked = {v for v in vs if dist2 < 2 * RADII[v]}
            if picked:
                assert min(vs) in picked
                hits[z] = picked
        yield b - a, hits


CELLS = tuple(cells())


def check(H):
    L = set(FAST) - H
    R = L | set(SLOW)
    gain = mass(set(V)) - mass(R)
    fast_gain = mass(set(FAST)) - mass(L)
    assert gain <= fast_gain <= mass(H)
    assert (fast_gain - gain) * min(H) <= max(SLOW) * mass(set(SLOW))
    measured = old_miss = new_miss = 0
    for length, hits in CELLS:
        measured += length * sum(not (R & picked) for picked in hits.values())
        if all(min(picked) in H for picked in hits.values()):
            old_miss += length
            assert not any(picked.intersection(SLOW) for picked in hits.values())
            assert all(picked & H for picked in hits.values() if picked & L)
        if not any(picked & R for picked in hits.values()):
            new_miss += length
    assert measured == gain
    assert old_miss >= new_miss
    return gain < mass(H), gain < fast_gain, new_miss < old_miss


def lifted(d):
    M = d**2
    labels = shared = 0
    H = (3, 8, 10, 15)
    for v in H:
        for n in range(M * v):
            g = gcd(n, v)
            b = v // g
            residue = n // g % M
            seen = {w: -(w // b) * residue % M for w in FAST if w % b == 0}
            direct = {w: -(n * w // v) % M for w in FAST if n * w % v == 0}
            assert seen == direct
            if v == min(set(H) & set(seen)):
                labels += len(seen)
                shared += bool(set(seen) - set(H))
    return labels, shared


def permutations():
    tested = 0
    for p, q, k in product((2, 3, 5), (2, 3, 5, 7, 11, 13), range(1, 5)):
        if p == q:
            continue
        m = p**k
        image = [i * pow(q, -1, m) % m for i in range(m)]
        assert sorted(image) == list(range(m))
        for i, target in enumerate(image):
            assert q * target % m == i
            assert {image[j] for j in range(m) if j != i} == set(range(m)) - {target}
            tested += 1
    return tested


trials = [
    check({v for i, v in enumerate(FAST) if mask & (1 << i)})
    for mask in range(1, (1 << len(FAST)) - 1)
]
print("partitions, cells", len(trials), len(CELLS) * len(trials))
print("strict gain, strict slow loss, strict change of miss", *map(sum, zip(*trials)))
print("mark labels, shared times", *map(sum, zip(*(lifted(d) for d in range(1, 8)))))
print("child omissions", permutations())
