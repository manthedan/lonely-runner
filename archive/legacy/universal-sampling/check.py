"""Direct checks of the interval comparison on small cyclic groups."""

from functools import cache
from itertools import combinations
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("run with assertions enabled")


def units(n):
    return [d for d in range(1, n) if gcd(d, n) == 1]


def representatives(n, scale):
    seen = set()
    for m in range(1, 1 << n):
        if m in seen:
            continue
        a = tuple(j for j in range(n) if m >> j & 1)
        yield a
        for d in units(n) if scale else [1]:
            x = sum(1 << (i*d % n) for i in a)
            for j in range(n):
                seen.add(((x << j) & ((1 << n)-1)) | (x >> (n-j)))


def even(n, a):
    for h in range(2, n):
        if n % h:
            continue
        v = [0]*h
        for i in a:
            v[i % h] += 1
        if max(v)-min(v) > 1:
            return False
    return True


def prime(n):
    return n > 1 and all(n % j for j in range(2, isqrt(n)+1))


@cache
def root(n):
    p = n+1
    while not prime(p) or p < 10000:
        p += n
    z = next(g for g in range(2, p) if pow(g, n, p) == 1
             and all(pow(g, n//d, p) != 1 for d in range(2, n+1) if n % d == 0))
    return z, p


def invertible(m, p):
    for col in range(len(m)):
        i = next((r for r in range(col, len(m)) if m[r][col]), None)
        if i is None:
            return False
        m[i], m[col] = m[col], m[i]
        inv = pow(m[col][col], -1, p)
        for j in range(col+1, len(m)):
            c = m[j][col]*inv % p
            m[j] = [(x-c*y) % p for x, y in zip(m[j], m[col])]
    return True


def certified(n, a):
    # A positive answer certifies every complex minor by reduction. A
    # negative answer at this single prime need not decide universality.
    if 2*len(a) > n:
        a = tuple(x for x in range(n) if x not in a)
    z, p = root(n)
    return all(invertible([[pow(z, i*j, p) for j in cols] for i in a], p)
               for cols in combinations(range(n), len(a)))


def partial_sums(v):
    total = 0
    for x in sorted(v, reverse=True):
        total += x
        yield total


def convolution(n, a, b):
    c = [0]*n
    for x in a:
        for y in b:
            c[(x+y) % n] += 1
    return c


@cache
def standard(n, r, s):
    return list(partial_sums(convolution(n, range(r), range(s))))


def check(n):
    bs = list(representatives(n, False))
    prime_power = sum(n % p == 0 and prime(p) for p in range(2, n+1)) == 1
    count = 0
    for a in representatives(n, True):
        if not (even(n, a) if prime_power else certified(n, a)):
            continue
        for b in bs:
            w = list(partial_sums(convolution(n, a, b)))
            ref = standard(n, len(a), len(b))
            assert all(x <= y for x, y in zip(w, ref)) and w[-1] == ref[-1]
            count += 1
    print("Order", n, "pair comparisons", count)
    return count


def multi():
    # Arbitrary first input, followed by two independently chosen
    # universal sets. Translation of any input preserves the comparison.
    count = 0
    for n in [4, 5, 7, 8, 9]:
        bs = list(representatives(n, False))
        good = [a for a in bs if even(n, a)]
        for a in representatives(n, True):
            for b in good:
                v = convolution(n, a, b)
                f = convolution(n, range(len(a)), range(len(b)))
                for c in good:
                    w = list(partial_sums(sum(v[(z-i) % n] for i in c) for z in range(n)))
                    ref = list(partial_sums(sum(f[(z-i) % n] for i in range(len(c))) for z in range(n)))
                    assert all(x <= y for x, y in zip(w, ref)) and w[-1] == ref[-1]
                    count += 1
    print("Three-set comparisons", count)


if __name__ == "__main__":
    print("Two-set comparisons", sum(check(n) for n in [*range(2, 13), 16]))
    multi()
