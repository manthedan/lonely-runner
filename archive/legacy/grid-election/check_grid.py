"""Finite arithmetic examples for changes of winning intervals on a grid."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, lcm, prod
from random import Random


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def squarefree_divisors(primes):
    result = [1]
    for p in primes:
        result += [p * d for d in result]
    return result


def powers(n):
    remaining = n
    result = {}
    for p in range(2, n + 1):
        if remaining == 1:
            break
        while remaining % p == 0:
            result[p] = result.get(p, 0) + 1
            remaining //= p
    return result


def phi(n):
    answer = n
    for p in powers(n):
        answer -= answer // p
    return answer


def bound(b, q):
    return sum(min(q, gcd(i, b)) for i in range(b)) * Fraction(1, b * q)


def arithmetic():
    """Use a rational multiplicative weight for the prime moment identities."""
    checks = 0
    for b in range(1, 211):
        ds = divisors(b)
        for q in range(1, 24):
            raw = bound(b, q)
            formula = sum(phi(b // d) * min(d, q) for d in ds) * Fraction(1, b * q)
            majorant = sum(Fraction(1, max(d, q)) for d in ds)
            assert raw == formula <= majorant
            assert raw**2 * q <= sum(gcd(z, b) for z in range(b)) * Fraction(1, b)
            checks += 1
        moment = Fraction(0)
        for z in range(b):
            term = prod(Fraction(p + 1, 2) ** a for p, a in powers(gcd(b, z)).items())
            moment += Fraction(term, b)
        exact = limit = Fraction(1)
        for p, a in powers(b).items():
            w = Fraction(p + 1, 2)
            exact *= 1 + sum((w**j - w ** (j - 1)) / p**j for j in range(1, a + 1))
            limit *= 1 + (w - 1) / (p - w)
        assert moment == exact <= limit
    expansions = 0
    for x in (18, 37, 65, 123, 210):
        h = {b: sum(Fraction(1, d) for d in divisors(b)) for b in range(1, x + 1)}
        for k in range(1, 7):
            increments = {}
            for b in range(1, x + 1):
                increments[b] = prod(
                    h[p**a] ** k - h[p ** (a - 1)] ** k for p, a in powers(b).items()
                )
                assert increments[b] >= 0
                assert sum(increments[d] for d in divisors(b)) == h[b] ** k
                expansions += 1
            raw = sum(v**k for v in h.values())
            assert raw == sum((x // d) * v for d, v in increments.items())
            upper = Fraction(1)
            for p in range(2, x + 1):
                if not prime(p):
                    continue
                j = 1
                total = Fraction(1)
                while p**j <= x:
                    assert h[p**j] <= h[p] ** j
                    total += (h[p**j] ** k - 1) / p**j
                    j += 1
                upper *= total
            assert raw <= x * upper
    return checks, expansions


def winners(labels, denominator):
    owners = {}
    for v in sorted(labels, reverse=True):
        for i in range(v):
            owners[(denominator // v) * i] = v
    return owners


def charging():
    rng = Random(318)
    seen = 0
    outside = 0
    for g in range(1, 18):
        for _ in range(40):
            grid = {a * g for a in rng.sample(range(1, 11), 5)}
            deleted = set(rng.sample(range(1, 55), 11)) - grid
            other = set(rng.sample(range(1, 60), 8)) - grid - deleted
            labels = grid | deleted | other
            period = lcm(*labels)
            previous = winners(labels, period)
            current = winners(grid | other, period)
            loss = Fraction(0)
            for z, v in current.items():
                w = previous[z]
                if w == v:
                    continue
                assert w in deleted and w < v
                if v not in grid:
                    outside += 1
                    continue
                b, q = w // gcd(g, w), g // gcd(g, w)
                n = z // (period // w)
                assert n * (v // g) % b == 0
                assert Fraction(w, v) <= min(1, Fraction(gcd(n, b), q))
                loss += Fraction(1, v)
                seen += 1
            rhs = sum(
                bound(w // gcd(w, g), g // gcd(w, g)) for w in deleted if w < max(grid)
            )
            assert loss <= rhs
    return seen, outside


def primorial_cases():
    cases = checks = 0
    for k in range(3, 8):
        ps = (2, 3, 5, 7, 11, 13, 17)[:k]
        b = prod(ps)
        for r in range(1, 1 + k // 2):
            ds = [prod(t) for t in combinations(ps, k - r)]
            top = max(b // d for d in ds)
            qs = [n for n in range(top + 1, 2 * top + 80) if prime(n)][:4]
            g = prod(qs)
            before = [g * d for d in ds] + [g * b // q for q in qs]
            assert len(qs) == 4
            for d in ds:
                speed = g * d
                count = 0
                for divisor in squarefree_divisors(qs):
                    denom = speed // divisor
                    assert [e for e in ds if g * e % denom == 0] == [d]
                    previous = min(w for w in before if w % denom == 0)
                    assert (previous < speed) == (divisor > 1)
                    count += (
                        (previous < speed)
                        * phi(d)
                        * prod(q - 1 for q in qs if divisor % q)
                    )
                    checks += 1
                assert count == phi(d) * (g - prod(q - 1 for q in qs))
            cases += 1
    return cases, checks


def band(n):
    return 1 << (n.bit_length() - 1)


def exchanges(m, k):
    """Compressed prime families, including full bands within the chosen Q pool."""
    pool = (101, 109, 127, 157, 173, 197)
    extras = (2, 17, 19)
    primes = defaultdict(set)
    witnesses = []
    zero = set()
    for picked in combinations(pool, k):
        for old in extras:
            c = prod(picked) * old
            zero.add(c)
            for r in extras:
                if (old == 2) == (r == 2):
                    continue
                for remove in combinations(picked, m):
                    factor = prod(remove)
                    q = (2 * factor + r - 1) // r
                    for _ in range(2):
                        while not prime(q):
                            q += 1
                        assert 8 * factor <= 4 * q * r < 9 * factor
                        primes[band(q)].add(q)
                        witnesses.append((c, factor, r, q))
                        q += 1
    qs = set().union(*primes.values())
    assert not (qs & (set(pool) | set(extras)))
    assert all(prime(n) for n in (*pool, *extras))
    common = prod((*pool, *extras))
    other_parts = [prod(t) * 2 * r for t in combinations(pool, k - m) for r in (17, 19)]
    checks = blocks = 0
    for scale in {band(c) for c in zero}:
        retained = {c for c in zero if band(c) == scale}
        one = set()
        counts = Counter()
        for part in other_parts:
            for block in primes.values():
                if any(scale <= part * q < 5 * scale for q in block):
                    one.update(part * q for q in block)
                    counts.update(block)
                    blocks += 1
        assert all(scale <= 2 * c and c < 10 * scale for c in one)
        for block in primes.values():
            assert len({counts[q] for q in block}) == 1
        assert sum(counts.values()) == len(one)
        for c, factor, r, q in witnesses:
            if c not in retained:
                continue
            new = c // factor * r * q
            assert new in one and new > c
            assert c * r * q % new == 0
            assert {a for a in retained if c * r * q % a == 0} == {c}
            assert (common * q) % new == 0
            assert q // gcd((common * q) // new, q) == q
            checks += 1
    return checks, blocks


def main():
    print("Gcd identities and prime-power expansions:", *arithmetic())
    print("Charged centers and changes on other labels:", *charging())
    print("Primorial lists and denominator tests:", *primorial_cases())
    tests = [exchanges(m, k) for m in (2, 3) for k in range(m, 6)]
    print("Exchange witnesses and retained prime bands:", *map(sum, zip(*tests)))


if __name__ == "__main__":
    main()
