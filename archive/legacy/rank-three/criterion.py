"""Check the signed-lift sufficient condition in small.md on small intervals."""

from math import comb


def signed_binomial(x, k):
    return comb(x, k) if x >= 0 else (-1) ** k * comb(k - x - 1, k)


def exam(p, q, a, b):
    roots = []
    for u in range(p):
        forbidden = [(x - u) // p for x in range(a, b + 1) if x % p == u and x % q != 0]
        assert len(forbidden) < q
        forbidden += [1] * (q - 1 - len(forbidden))
        roots.append(forbidden)
    for t in range(a, b + 1):
        u, v = t % p, t // p
        assert signed_binomial(t, p) % p == v % p
        result = 1
        for root in roots[u]:
            result = result * (v - root) % p
        if t % q:
            assert result == 0
        if t == 0:
            assert result != 0


count = 0
for p in (3, 5, 7, 11, 13):
    for q in range(2, p):
        for a in range(1 - p * q, 1):
            for b in range(a + p * q):
                exam(p, q, a, b)
                count += 1
print("Signed intervals checked:", count)
