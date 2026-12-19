"""Exact finite tests of pair projections and denominator selection."""

from itertools import combinations, product
from math import gcd, lcm, prod

if not __debug__:
    raise RuntimeError("Enable assertions to run these checks.")


def factors(n):
    p = 2
    while p * p <= n:
        if n % p == 0:
            count = 0
            while n % p == 0:
                n //= p
                count += 1
            yield p, count
        p += 1
    if n > 1:
        yield n, 1


def reduced(v, s):
    return v // gcd(s, v), s // gcd(s, v)


def lifting(s, v):
    c, r = reduced(v, s)
    masks = []
    for h in range(c):
        classes = []
        for j in range(s):
            m, rem = divmod(h + j * c, r)
            if rem:
                continue
            # The first mask requires a primitive numerator. The second
            # takes all earlier labels of two residue classes as blockers.
            win = all(m * u % v for u in range(1, v) if u % 5 in (1, 2))
            classes.append((j, m, (True, gcd(m, v) == 1, win)))
        assert len(classes) * r == s
        assert all(gcd(m, c) == gcd(h, c) for _, m, _ in classes)
        bits = tuple(sum(1 << j for j, m, f in classes if f[k]) for k in range(3))
        masks.append((h, bits))
    return c, r, masks


def p_part(n, p):
    t = 1
    while n % (p * t) == 0:
        t *= p
    return t


def products():
    indices = roots = boosts = total = 0
    for s in range(2, 33):
        rows = [lifting(s, v) for v in range(1, 18)]
        primes = [p for p, _ in factors(s)]
        for v, w in combinations(range(1, len(rows) + 1), 2):
            c, r, first = rows[v - 1]
            d, t, second = rows[w - 1]
            if gcd(r, t) > 1:
                continue
            g = gcd(v, w)
            for (h, a), (k, b) in product(first, second):
                common = a[0] & b[0]
                assert common.bit_count() * r * t == s
                shifts = [j for j in range(s) if (common >> j) & 1]
                displ = {
                    w // g * ((h + c * j) // r) - v // g * ((k + d * j) // t)
                    for j in shifts
                }
                assert len(displ) == 1
                ell = displ.pop()
                if ell == 0:
                    # At a coincident center use an actual election.
                    assert all(
                        w * ((h + c * j) // r) == v * ((k + d * j) // t) for j in shifts
                    )
                    continue
                indices += 1
                bad = []
                for p in primes:
                    pinned = (r * t) % p == 0
                    together = not pinned and any(
                        (h + c * j) % (p * p_part(c, p)) == 0
                        and (k + d * j) % (p * p_part(d, p)) == 0
                        for j in shifts
                    )
                    if together:
                        assert ell % p == 0
                        roots += 1
                    if pinned or together:
                        bad.append(p)
                num = prod(bad)
                den = prod(p - 1 for p in bad)
                for i, j in product(a, b):
                    left = (i & j).bit_count() * s
                    right = i.bit_count() * j.bit_count()
                    assert den * left <= num * right
                    boosts += left > right
                    total += 1
    assert boosts and roots
    print(
        "index pairs, simultaneous roots, mask pairs, strict boosts",
        indices,
        roots,
        total,
        boosts,
    )


def profile():
    profiles = missing = checks = changes = 0
    base = (2, 3, 5)
    for A in combinations(tuple(product(range(3), repeat=3)), 4):
        labels = [prod(p**a for p, a in zip(base, exps)) for exps in A]
        D1 = lcm(*labels)
        for k in (1, 2, 3, 4):
            cuts = tuple(sorted(row, reverse=True)[k - 1] for row in zip(*A))
            D = prod(p**a for p, a in zip(base, cuts))
            residuals = [d // gcd(d, D) for d in labels]
            assert D * lcm(*residuals) == D1
            assert all(sum(e % p == 0 for e in residuals) < k for p in base)
            for v, dv in zip(A, labels):
                assert (
                    prod(dw // gcd(dv, dw) for dw in labels) % ((D // gcd(dv, D)) ** k)
                    == 0
                )
                changes += D1 // dv > 1
                for i in range(3):
                    pairs = sum((v[i] >= z[i]) != (w[i] >= z[i]) for z in A for w in A)
                    if v[i] < cuts[i]:
                        assert 2 * pairs >= k * k
                        missing += 1
                    checks += 1
            profiles += 1
    assert missing and changes
    print(
        "profiles, coordinate cuts, missing exponents, scale changes",
        profiles,
        checks,
        missing,
        changes,
    )


def sampled():
    # Sample each prime independently with probability one half.
    trials = selected = shared = 0
    base = (2, 3, 5, 7, 11, 13, 17, 19)
    gamma = prod(p**3 for p in base)
    D = prod(base)
    labels = [prod(p ** ((i + j) % 4) for j, p in enumerate(base)) for i in range(4)]
    for cap in (1, 2, 4, 8):
        n = 2**cap
        for d, e in product(labels, repeat=2):
            E, F = d // gcd(d, D), e // gcd(e, D)
            common = sum(gcd(E, F) % p == 0 for p in base[:cap])
            count = overlap = 0
            for bits in product((0, 1), repeat=cap):
                s = prod(p**2 for p, take in zip(base, bits) if take)
                c, r = reduced(gamma // d, s)
                _, t = reduced(gamma // e, s)
                assert c == (gamma // s) // gcd(gamma // s, d)
                assert r == d // gcd(gamma // s, d)
                assert E % r == F % t == 0
                count += sum(r % p == 0 for p in base)
                overlap += gcd(r, t) > 1
                trials += 1
            assert 2 * count == n * sum(E % p == 0 for p in base[:cap])
            assert n - overlap == n // (2**common)
            assert 2 * overlap <= n * common
            selected += count
            shared += overlap
    print(
        "samples, selected prime occurrences, shared-prime pairs",
        trials,
        selected,
        shared,
    )


if __name__ == "__main__":
    products()
    profile()
    sampled()
