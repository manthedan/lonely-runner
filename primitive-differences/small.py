"""Finite part of the proof at degrees 15, 21 and 33. Python 3.10+."""
from itertools import combinations
from math import gcd

if not __debug__:
    raise RuntimeError("enable assertions")


def required(q, have_three, have_q, have_primitive):
    """Return triples that must meet a chosen intransitive size."""
    n = 3*q
    for x in range(1, n//3+1):
        for y in range(x, (n-x)//2+1):
            z = n-x-y
            if gcd(x,y,z) != 1:
                continue   # safely ignore these triples
            orders = [(x,y,z), (y,z,x), (z,x,y)]
            if have_primitive and not any(
                1 < a <= n-3 and gcd(a,b*c) == 1 for a,b,c in orders
            ):
                continue   # allow all triples not excluded by Jones
            if any(
                a % size == 0 and b % ((b+c)//size) == 0
                for size, used in [(3,have_three), (q,have_q)] if used
                for a,b,c in orders
            ):
                continue   # one orbit of blocks for a and one for b,c
            yield {min(u,n-u) for u in (x,y,z)}


def check(q):
    n = 3*q
    total = 0
    for mask in range(1,8):
        count = q-2-mask.bit_count()
        if count < 0:
            continue
        forced = list(required(q, mask & 1, mask & 2, mask & 4))
        for choices in combinations(range(1,n//2+1),count):
            total += 1
            assert any(edge.isdisjoint(choices) for edge in forced), (q,mask,choices)
    print(f"q={q} checked {total} choices")


if __name__ == "__main__":
    for q in [5,7,11]:
        check(q)
