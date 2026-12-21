"""Exact consistency checks for the capped convolution theorem."""
from itertools import combinations_with_replacement
from math import comb, prod
from random import Random


def open_interval(Q, a, b, t):
    u, v = sorted((a % Q, b % Q))
    x = t % Q
    start = t - x
    for l, r in ((u, v), (u + v, Q), (0, u + v - Q)):
        if l < x < r:
            return start + l, start + r
    return None


def interval(n, p, a, b, t):
    Q = n // p
    while Q > 1:
        pair = open_interval(Q, a, b, t)
        if pair:
            return Q, *pair
        Q //= p
    return None


def minimum(n, p, a, b, t):
    if t <= a + b - n:
        return n * t
    gap = interval(n, p, a, b, t)
    if gap:
        _, l, r = gap
        return (a + b - l - r) * t + l * r
    return t * (a + b - t)


def construct(n, p, a, b, t):
    gap = interval(n, p, a, b, t)
    if t <= a + b - n or not gap:
        return range(a), range(b)
    Q, _l, _r = gap
    step = n // Q
    swap = a % Q > b % Q
    if swap:
        a, b = b, a
    u, v = a % Q, b % Q

    def points(size, left):
        h, rest = divmod(size, Q)
        for i in range(h + 1):
            partial = i == (0 if left else h)
            for j in range(rest if partial else Q):
                yield i + step * j

    same_end = u < t % Q < v
    A, B = list(points(a, True)), list(points(b, same_end))
    return (B, A) if swap else (A, B)


def convolution(n, A, B):
    # Multiply indicator polynomials in base 2**bits. Each coefficient
    # is at most min(len(A),len(B)), so no digit carries are possible.
    bits = min(len(A), len(B)).bit_length()
    x = sum(1 << (bits*a) for a in A)
    y = sum(1 << (bits*b) for b in B)
    low = (1 << (bits*n))-1
    z = x*y
    z = (z & low) + (z >> (bits*n))
    mask = (1 << bits)-1
    return [(z >> (bits*i)) & mask for i in range(n)]


def direct_convolution(n, A, B):
    counts = [0] * n
    for a in A:
        for b in B:
            counts[(a+b) % n] += 1
    return counts


def score(counts, t):
    return sum(min(t, v) for v in counts)


def determinant(a, b, t):
    k, m = a - t, b - t
    # Cancel k! term by term before forming the two large products:
    # (k+m+i)! i! / ((k+i)! (m+i)!) = C(k+m+i,k) / C(k+i,k).
    num = prod(comb(k+m+i, k) for i in range(t))
    den = prod(comb(k+i, k) for i in range(t))
    result, rem = divmod(num, den)
    assert rem == 0
    return result


def check(n, p, a, b, t):
    predicted = minimum(n, p, a, b, t)
    A, B = construct(n, p, a, b, t)
    assert len(set(A)) == len(A) == a and len(set(B)) == len(B) == b
    assert min(A) >= 0 and min(B) >= 0 and max(A) < n and max(B) < n
    assert score(convolution(n, A, B), t) == predicted
    if t >= a+b-n:
        gap = interval(n, p, a, b, t)
        assert bool(gap) == (determinant(a, b, t) % p == 0)
        if gap:
            Q, l, r = gap
            assert max(0, a+b-n) <= l < t < r <= min(a, b)
            assert not interval(n, p, a, b, l)
            assert not interval(n, p, a, b, r)
            assert (a+b-l-r) % Q == 0


def search(n, p):
    # Independent translations put zero in both sets. Swap the sets freely.
    sets = []
    seen = set()
    for mask in range(1, 1 << n, 2):
        if mask not in seen:
            A = [i for i in range(n) if mask >> i & 1]
            sets.append(A)
            seen.update(sum(1 << ((i-j) % n) for i in A) for j in A)
    assert len(seen) == 1 << (n-1)
    best = {}
    for A, B in combinations_with_replacement(sets, 2):
        a, b = sorted((len(A), len(B)))
        counts = direct_convolution(n, A, B)
        hist = [0] * (a+1)
        for z in counts:
            hist[z] += 1
        live, total = n, 0
        for t in range(1, a+1):
            live -= hist[t-1]
            total += live
            key = a, b, t
            if total < best.get(key, n*n+1):
                best[key] = total
    assert len(best) == comb(n+2, 3)
    for key, value in best.items():
        assert value == minimum(n, p, *key), (n, key, value)
    print(n, "cyclic, all", len(best), "positive parameter triples")


def main():
    assert minimum(25, 5, 10, 12, 6) == 95
    assert minimum(25, 5, 12, 12, 6) == 108
    assert minimum(25, 5, 4, 4, 1) == 5
    cases = 0
    for p in (2, 3, 5, 7, 11):
        n = p
        while n <= 50:
            if n <= 11:
                search(n, p)
            for a in range(1, n+1):
                for b in range(a, n+1):
                    for t in range(a+1):
                        check(n, p, a, b, t)
                        cases += 1
            n *= p
    rng = Random(17501)
    for p, e in ((2, 7), (3, 5), (5, 3), (7, 3), (11, 2)):
        n = p**e
        for _ in range(200):
            a, b = rng.randint(1, n), rng.randint(1, n)
            check(n, p, a, b, rng.randint(0, min(a, b)))
            cases += 1
    print(cases, "construction checks with determinant tests in range")


if __name__ == "__main__":
    main()
