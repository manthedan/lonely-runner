"""Finite algebra checks for middle.md, sieve.md and entropy.md."""

from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd


def primes_through(n):
    return [p for p in range(2, n + 1) if all(p % d for d in range(2, p))]


def squarefree_patterns(primes):
    for exponents in product(range(3), repeat=len(primes)):
        d = d1 = d2 = 1
        for p, e in zip(primes, exponents):
            d *= p**e
            if e == 2:
                d2 *= p
            if e == 1:
                d1 *= p
        yield d, d1, d2


def bit_max_product(ps, ratio=2):
    ds = sorted([d for d in range(1, 1 + prod(ps)) if prod(ps) % d == 0])
    return max(sum(x <= y <= ratio * x for y in ds) for x in ds)


def prod(data):
    n = 1
    for a in data:
        n *= a
    return n


def orbit_test():
    count = 0
    for p in [2, 3, 5]:
        for p_order in range(3):
            J = p ** (p_order + 1)
            for unit in [1, p + 1]:
                for extra in range(3):
                    v = J * unit * p**extra
                    labels = [v] + [v // d for d in [2, 3, 5, p, p * p] if v % d == 0]
                    for m in range(min(3 * J, v)):
                        winners = sum(
                            all((m + h * (v // J)) * w % v for w in labels[1:])
                            for h in range(J)
                        )
                        assert not winners or winners * p >= J * (p - 1)
                        count += 1
    return count


def harmonic_mark_test():
    count = 0
    primes = [2, 3, 5, 7]
    for alpha in range(1, 51):
        for d, d1, d2 in squarefree_patterns(primes):
            t = gcd(d, alpha)
            for k in range(t, 41, t):
                if any(k % p == 0 and alpha % p == 0 and d % p != 0 for p in primes):
                    continue
                for p in primes:
                    if t % p:
                        continue
                    dstar = d // (p ** (2 if d2 % p == 0 else 1))
                    tstar = gcd(dstar, alpha)
                    h, j = k // tstar, 0
                    while h % p == 0:
                        h //= p
                        j += 1
                    assert j >= 1 and k == tstar * p**j * h
                    assert all(h % q for q in primes if alpha % q == 0 and dstar % q)
                    assert d // t >= dstar // tstar
                    count += 1
    return count


def sieve_weight_test():
    count = 0
    for ps in [primes_through(7), primes_through(11)]:
        d0 = prod(ps)
        for cutoff in [2, 6, 15, 32, 120]:
            ds = [d for d in range(1, cutoff + 1) if d0 % d == 0]
            mu = {d: (-1) ** sum(d % p == 0 for p in ps) for d in ds}
            phi = {d: prod(p - 1 for p in ps if d % p == 0) for d in ds}
            H = sum(Fraction(1, phi[d]) for d in ds)
            yr = {d: Fraction(mu[d], phi[d]) / H for d in ds}
            la = {d: d * sum(mu[r // d] * yr[r] for r in ds if r % d == 0) for d in ds}
            assert la[1] == 1
            assert all(abs(la[d]) <= d for d in ds)
            assert (
                sum(
                    la[d] * la[e] * Fraction(gcd(d, e), d * e)
                    for d, e in product(ds, repeat=2)
                )
                == 1 / H
            )
            count += 1
    return count


def log_divisor_test():
    count = 0
    ps = [2, 3, 5, 7, 11]
    for d, d1, d2 in squarefree_patterns(ps):
        factors = [p for p in ps if d1 % p == 0]
        max_score = bit_max_product(factors)
        for p in factors:
            other = [q for q in factors if q != p]
            assert max_score <= 2 * bit_max_product(other)
        candidates = [i * d2 for i in range(1, d1 + 1) if d1 % i == 0]
        for start in candidates:
            assert sum(start <= x <= 2 * start for x in candidates) <= max_score
            count += 1
    return count


def rank_rational(rows):
    basis = []
    for row in rows:
        row = list(map(Fraction, row))
        for pivot, b in basis:
            factor = row[pivot]
            row = [v - factor * w for v, w in zip(row, b)]
        if any(row):
            i = next(i for i, v in enumerate(row) if v)
            basis.append((i, [v / row[i] for v in row]))
    return len(basis)


def flag_test():
    count = 0
    for b in range(2, 7):
        bits = list(product([0, 1], repeat=b))
        for xi in combinations([-9, -8, -7, -6, -5, 5, 6, 7, 8, 9], b):
            rows = []
            for width in [0, 1, 2]:
                old_rank = rank_rational(rows)
                rows = [
                    eps
                    for eps in bits
                    if abs(sum(a * t for a, t in zip(xi, eps))) <= width
                ]
                r = rank_rational(rows)
                assert old_rank <= r
                assert len(rows) <= min(2**r, comb(b, b // 2))
                count += 1
    return count


def winner_cap_test():
    """Test winner persistence and the cap with other slower speeds present."""
    count = many = failures = 0
    for p, order in product((2, 3, 5, 7), (1, 2)):
        step = p**order
        sparse = [step * i for i in range(1, 16)]
        ambient = sorted(set(sparse + [1, 5, 7, 11, 14, step + 1, 2 * step + 3]))
        for a in range(41):
            # Initial time a/41 with a common phase window of radius 1/3.
            m = {v: (2 * v * a + 41) // 82 for v in sparse}
            hits = {v for v in sparse if 3 * abs(v * a - 41 * m[v]) <= 41}
            shifts = []
            for h in range(step):
                winners = set()
                centers = set()
                for v in hits:
                    n = m[v] + h * (v // step)
                    win = all(n * w % v for w in ambient if w < v)
                    den = v // gcd(n, v)
                    assert win == all(w % den for w in ambient if w < v)
                    if win:
                        winners.add(v)
                        centers.add(Fraction(n % v, v))
                assert len(winners) == len(centers)
                shifts.append(winners)
            possible = set.union(*shifts)
            for v in possible:
                assert p * sum(v in win for win in shifts) >= (p - 1) * step
            for cap in (2, 3, 4):
                if len(possible) > 2 * cap:
                    passes = sum(len(win) <= cap for win in shifts)
                    assert p * passes <= 2 * step
                    many += 1
                count += 1
            failures += sum(len(possible - win) for win in shifts)
    assert many and failures
    return count


def center_test():
    """Reduce shared centers and integrate nonzero displacements exactly."""
    count = 0
    for v, q, j in product(range(1, 19), range(1, 9), range(1, 9)):
        u = q * j
        z, denom = v // gcd(v, q), q // gcd(v, q)
        common = gcd(z, j)
        r = z // common
        assert v % r == 0
        for i in range(gcd(v, u)):
            m, k = i * v // gcd(v, u), i * u // gcd(v, u)
            assert v * k == u * m
            assert k % (j // common) == m % r == 0
            assert r * u * common == v * denom * j
        # Work in units of 1/(7vu), with phase radius 2/7.
        a, b = 2 * u, 2 * v
        overlap = 0
        for i in range(1, 1 + (a + b) // (7 * gcd(v, u))):
            center = 7 * gcd(v, u) * i
            overlap += max(0, min(a, center + b) - max(-a, center - b))
        assert Fraction(2 * gcd(v, u) * overlap, 7 * v * u) <= Fraction(16, 49)
        count += 1
    return count


if __name__ == "__main__":
    for check in [
        orbit_test,
        winner_cap_test,
        center_test,
        harmonic_mark_test,
        sieve_weight_test,
        log_divisor_test,
        flag_test,
    ]:
        print(check.__name__, check())
