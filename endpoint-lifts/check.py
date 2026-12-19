"""Small exact arithmetic checks for the endpoint cut and tensor formulas."""

from collections import Counter
from functools import cache
from itertools import product
from math import gcd, lcm


@cache
def units(m):
    return tuple(x for x in range(m) if gcd(x, m) == 1)


@cache
def divisors(m):
    return tuple(d for d in range(1, m + 1) if m % d == 0)


def split(A, t):
    """t0 has only primes dividing A, t1 only primes coprime to A."""
    d = 1
    while (g := gcd(t, A)) > 1:
        t //= g
        d *= g
    return d, t


def verify_dilation():
    """Divisibility, CRT lifts and exact phase equality in Cut Section 2."""
    count = 0
    for d in range(1, 66):
        for g, k in product(divisors(d), repeat=2):
            h = gcd(d, g * k)
            Q, J = d // h, g * k // h
            assert gcd(Q, J) == 1
            assert (d // g) % Q == (d // k) % Q == 0
            E = (d // k) // Q
            assert g % E == 0
            for m in range(1, d + 1):
                assert (gcd(m, d // k) == 1) == (gcd(m, Q) == gcd(m, E) == 1)
                count += 1
            for A in divisors(Q):
                B = Q // A
                if gcd(A, B) != 1:
                    continue
                r, s = pow(B, -1, A), pow(A, -1, B)
                for u in range(d):
                    assert (J * u * (B * r + A * s) * h - u * g * k) % d == 0
                    count += 1
    return count


def verify_factorization():
    """Cut (10) before specializing the two characters at their unit residues."""
    count = exceptional = 0
    for A, t in product(range(2, 18), range(1, 13)):
        d, h = split(A, t)
        C = A * d
        assert gcd(C, h) == 1 and d * h == t
        for beta in units(A * t)[:4]:
            reduced = {}
            for n in range(A * t):
                direct = []
                for j in range(t):
                    w = beta * n + j * A
                    if gcd(w, A * t) != 1:
                        continue
                    assert gcd(n, A) == 1
                    # Strip xi(n) and the additive phase of beta*n.
                    a = (w * pow(n, -1, C)) % C
                    b = w % h
                    z = (w - beta * n) % (A * t)
                    assert a == (beta + j * A * pow(n, -1, d)) % C
                    direct.append((a, b, z))
                if gcd(n, A) == 1:
                    key = n % t
                    reduced.setdefault(key, direct)
                    assert reduced[key] == direct
                    if gcd(n, h) > 1 and direct:
                        exceptional += 1
                else:
                    assert not direct
                count += 1
    # Nonunits of h must be considered too when selecting the bounded factor.
    assert exceptional > 0
    return count, exceptional


def test_values(q):
    return [((z * z + 3 * z + 5) % 13) - 6 if gcd(z, q) == 1 else 0 for z in range(q)]


def verify_completion():
    """Twisted complete averages in Cut Section 3 as phase histograms."""
    count = 0
    for A, B in product(range(2, 11), repeat=2):
        if gcd(A, B) != 1:
            continue
        Q = A * B
        a, b = pow(B, -1, A), pow(A, -1, B)
        X, Y = test_values(A), test_values(B)
        for p, q in product(units(Q)[-3:], repeat=2):
            u = [X[p * r % A] * X[q * r % A] for r in range(A)]
            v = [Y[p * s % B] * Y[q * s % B] for s in range(B)]
            for h in range(-7, 11):
                lhs, rhs = [0] * Q, [0] * Q
                for w in range(Q):
                    lhs[h * w % Q] += u[a * w % A] * v[b * w % B]
                for r, s in product(range(A), range(B)):
                    rhs[(h * r * B + h * s * A) % Q] += u[r] * v[s]
                assert lhs == rhs
                count += 1
    return count


def gaussian_mult(u, v):
    a, b = u
    c, d = v
    return a * c - b * d, a * d + b * c


def conj(u):
    return u[0], -u[1]


def gaussian_sum(values):
    x, y = 0, 0
    for a, b in values:
        x += a
        y += b
    return x, y


def verify_duality():
    count = changed = 0
    for A, B in product(range(2, 22), repeat=2):
        if gcd(A, B) != 1:
            continue
        K = [
            [
                ((r + 3 * s) % 7 - 3, (2 * r * s) % 11 - 5)
                if gcd(r, A) == gcd(s, B) == 1
                else (0, 0)
                for s in range(B)
            ]
            for r in range(A)
        ]
        Y = [(y, 2 * y) for y in test_values(B)]
        clipped = [v if abs(v[0]) <= 2 else (0, 0) for v in Y]

        def apply(y, K=K):
            return [
                gaussian_sum(gaussian_mult(k, z) for k, z in zip(row, y)) for row in K
            ]

        def form(x, y, K=K, A=A, B=B):
            return gaussian_sum(
                gaussian_mult(gaussian_mult(x[r], K[r][s]), y[s])
                for r, s in product(range(A), range(B))
            )

        KY = apply(Y)
        X = list(map(conj, KY))
        assert form(X, Y) == (sum(a * a + b * b for a, b in KY), 0)
        T = [(a % 3 - 1, b % 5 - 2) for a, b in KY]
        value = gaussian_sum(gaussian_mult(x, conj(z)) for x, z in zip(X, T))
        assert value == conj(form(T, Y))
        if value != conj(form(T, clipped)):
            changed += 1
        count += 1
    assert changed > 0
    return count, changed


def verify_preimages():
    """The conditional lift count and the spacing estimate in Tensor (6)."""
    count = 0
    for a, b in product(range(1, 42), repeat=2):
        l = lcm(a, b)
        d, e = l // a, l // b
        lifts = Counter((k % d, k % e) for k in range(l))
        assert len(lifts) == d * e
        assert set(lifts.values()) == {gcd(a, b)}
        for denominator in range(1, 42):
            g = gcd(denominator, d)
            q = denominator // g
            hist = Counter(((d // g) * u) % q for u in units(denominator))
            assert set(hist) == set(units(q)) and max(hist.values()) <= g
            count += 1
        diff = Counter((r * d - s * e) % l for r, s in product(units(a), units(b)))
        assert max(diff.values()) <= gcd(a, b)
        for u in range(1, 14):
            pairs = sum(
                weight
                for h, weight in diff.items()
                if h and 27 * min(h, l - h) <= u * l
            )
            assert 27 * pairs <= 2 * a * b * u
            count += 1
    return count


if __name__ == "__main__":
    for fn in (
        verify_dilation,
        verify_factorization,
        verify_completion,
        verify_duality,
        verify_preimages,
    ):
        print(fn.__name__, fn())
