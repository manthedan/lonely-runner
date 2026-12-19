"""Exact finite checks for three-grid mixing and selected weakened hypotheses."""

from collections import Counter
from functools import cache
from itertools import product
from math import gcd, lcm, prod


@cache
def primes(n):
    return tuple(
        p for p in range(2, n + 1) if n % p == 0 and all(p % d for d in range(2, p))
    )


@cache
def divisors(n):
    return tuple(t for t in range(1, n + 1) if n % t == 0)


@cache
def ramanujan(q, delta):
    return sum(fact * mobius(q // fact) for fact in divisors(gcd(q, delta)))


def mobius(n):
    ps = primes(n)
    return (-1) ** len(ps) if prod(ps) == n else 0


def shift_numerator(A, q, delta):
    """Sum over r mod A of xi(r) conjugate(xi(r+delta)), primitive conductor q."""
    s = prod(p for p in primes(A) if q % p)
    return (
        (A // (q * s))
        * ramanujan(q, delta)
        * prod((p - 2 if delta % p else p - 1) for p in primes(s))
    )


def check_means():
    count = 0
    for A in range(3, 104):
        for q in divisors(A):
            if q == 1 or q % 4 == 2:
                continue
            # The autocorrelation for any unit step equals that for step 1.
            total = 0
            increment = shift_numerator(A, q, 0)
            for K in range(1, 3 * A + 1):
                total += increment
                assert 0 <= total <= 2 * A * K * len(divisors(A)) ** 2
                if K % A == 0:
                    assert total == 0
                increment += 2 * shift_numerator(A, q, K)
                count += 1
    return count


def character(n, A, q):
    if gcd(n, A) != 1:
        return 0
    return prod(1 if pow(n, (p - 1) // 2, p) == 1 else -1 for p in primes(q))


def check_direct():
    count = 0
    for A in range(3, 86):
        for q in divisors(A):
            if q == 1 or q % 2 == 0 or q != prod(primes(q)):
                continue
            vals = [character(r, A, q) for r in range(A)]
            assert sum(vals) == 0
            for delta in range(A):
                observed = sum(vals[r] * vals[(r + delta) % A] for r in range(A))
                assert observed == shift_numerator(A, q, delta)
                count += 1
            for B in [A - 1, A + 1, 2 * A + 1]:
                for K in [1, 2, A // 2, A, A + 1, 2 * A - 1]:
                    observed = sum(
                        sum(vals[(r + B * k) % A] for k in range(K)) ** 2
                        for r in range(A)
                    )
                    predicted = K * shift_numerator(A, q, 0) + 2 * sum(
                        (K - t) * shift_numerator(A, q, t) for t in range(1, K)
                    )
                    assert observed == predicted
                    count += 1
    return count


def split_power(n, A0):
    a = 1
    while (g := gcd(n, A0)) > 1:
        a *= g
        n //= g
    return a, n


def check_crt():
    count = 0
    shared = False
    for a0, b0 in product(range(1, 10), repeat=2):
        if gcd(a0, b0) > 1:
            continue
        d = a0 * b0
        for q in range(1, 10):
            L = d * q
            if gcd(d, q) > 1:
                shared = True
            for g, k in product(divisors(L), repeat=2):
                Q = L // gcd(L, g * k)
                J = g * k // gcd(L, g * k)
                assert gcd(Q, J) == 1 and L * J == Q * g * k
                assert (L // k) % Q == (L // g) % Q == 0
                assert g * Q % (L // k) == 0
                A, B = split_power(Q, a0)
                assert gcd(A, B) == 1 and A * B == Q
                assert q * a0 % A == q * b0 % B == 0
                c = q // 2
                x = [(c + j * q) * J * pow(B, -1, A) % A for j in range(a0)]
                y = [(c + j * q) * J * pow(A, -1, B) % B for j in range(b0)]
                assert set(Counter(x).values()) == {a0 * gcd(q, A) // A}
                assert set(Counter(y).values()) == {b0 * gcd(q, B) // B}
                for j in range(d):
                    assert (c + q * j) * J % Q == (B * x[j % a0] + A * y[j % b0]) % Q
                    count += 1
    assert shared
    return count


def check_conditioning():
    count = 0
    for steps in product(range(1, 22), repeat=3):
        L = lcm(*steps)
        parts = [1, 1, 1]
        for p in primes(L):
            power = p
            while L % (power * p) == 0:
                power *= p
            i = next(i for i, a in enumerate(steps) if a % power == 0)
            parts[i] *= power
        assert prod(parts) == lcm(*parts) == L
        for i, a in enumerate(steps):
            j, k = (i + 1) % 3, (i + 2) % 3
            d = L // a
            A, B = gcd(d, parts[j]), gcd(d, parts[k])
            assert A * B == d and gcd(A, B) == 1
            assert (a // parts[i]) * A * B == parts[j] * parts[k]
            assert gcd(a, steps[j]) * gcd(a, steps[k]) % (a // parts[i]) == 0
            count += 1
    return count


def norm2(v):
    return sum(x * x for x in v)


def check_triangles():
    count = 0
    tensors = list(product([-1, 0, 1], repeat=4))
    signs = list(product([-1, 1], repeat=2))
    for h in tensors:
        cut = max(
            sum(h[2 * j + k] * x[j] * y[k] for j, k in product(range(2), repeat=2))
            for x, y in product(signs, repeat=2)
        )
        for f, g in product(tensors, repeat=2):
            S = sum(
                h[2 * j + k] * f[2 * i + k] * g[2 * i + j]
                for i, j, k in product(range(2), repeat=3)
            )
            assert abs(S) <= 2 * cut
            squares = norm2(h) * norm2(f) * norm2(g)
            assert S * S <= squares
            assert abs(S) ** 3 <= 2 * cut * squares
            count += 1
    return count


def check_weakenings():
    # Dropping the unit-step assumption in the progression estimate.
    A, q, B = 15, 5, 5
    for K in [A, 10 * A, 100 * A]:
        observed = sum(
            sum(character(r + B * k, A, q) for k in range(K)) ** 2 for r in range(A)
        )
        assert 5 * observed > A * K**2
    # Restoring the principal character also prevents decay.
    for K in [A, 10 * A, 100 * A]:
        observed = sum(
            sum(character(r + k, A, 1) for k in range(K)) ** 2 for r in range(A)
        )
        assert 5 * observed > A * K**2
    # Plain reductions without CRT inverses do not split an additive character.
    A, B, n = 5, 7, 3
    assert (B * (n % A) + A * (n % B)) % (A * B) != n
    return 7


if __name__ == "__main__":
    for test in (
        check_means,
        check_direct,
        check_crt,
        check_conditioning,
        check_triangles,
        check_weakenings,
    ):
        print(test.__name__, test())
