"""Finite illustrations of the congruence estimates and their application."""

from itertools import combinations, product
from math import gcd, lcm
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def codes():
    rng = Random(998244353)
    words = checks = undecided = 0
    for l in range(1, 13):
        # Rows of a linear map, represented as binary integers.
        size = 16 * l
        rows = [rng.getrandbits(size) for _ in range(l)]
        masks = [0]
        for row in rows:
            masks.extend([m ^ row for m in masks])
        assert len(masks) == 2**l and min(m.bit_count() for m in masks[1:]) >= l
        words += len(masks) - 1
        if l <= 4:
            for erased in combinations(range(size), l - 1):
                bits = sum(1 << i for i in erased)
                assert len({m & ~bits for m in masks}) == 2**l
                checks += 1
    for M in range(2, 130):
        l = (M - 1).bit_length()
        # An interior boundary n/M lies strictly inside exactly one
        # decoding interval unless n/M is itself a mesh endpoint.
        for r in range(1, 6):
            size = 2 ** (r * l)
            cells = {n * size // M for n in range(1, M) if n * size % M}
            assert len(cells) == M - gcd(M, size)
            assert len(cells) * 2 ** ((r - 1) * l) <= size
            if size <= 2**14:
                direct = {
                    x for x in range(size) if x * M // size != ((x + 1) * M - 1) // size
                }
                assert direct == cells
            undecided += len(cells)
    print(
        "Nonzero row combinations",
        words,
        "erasures",
        checks,
        "ambiguous cells",
        undecided,
    )


def next_term(formula, restriction):
    for term in formula:
        if all(restriction[i] in (-1, v) for i, v in term):
            return term
    return ()


def longest(formula, restriction):
    term = next_term(formula, restriction)
    batch = [(j, i, v) for j, (i, v) in enumerate(term) if restriction[i] == -1]
    if not batch:
        return []
    best = []
    for answers in product((0, 1), repeat=len(batch)):
        r = list(restriction)
        for (_, i, _), a in zip(batch, answers):
            r[i] = a
        route = [(batch, answers)] + longest(formula, r)
        if sum(len(b) for b, _ in route) > sum(len(b) for b, _ in best):
            best = route
    return best


def encoding(r, path, depth):
    s = list(r)
    record = []
    for batch, answers in path:
        for h, ((position, i, value), a) in enumerate(zip(batch, answers)):
            s[i] = value
            record.append((position, h + 1 == len(batch), a))
        if len(record) >= depth:
            return tuple(s), tuple(record)
    raise AssertionError("Path too short")


def decoding(formula, encoded):
    s, record = encoded
    r = list(s)
    erased = []
    next_batch = True
    for position, last, answer in record:
        if next_batch:
            term = next_term(formula, r)
            assert all(r[i] == v for i, v in term)
        i, _ = term[position]
        r[i] = answer
        erased.append(i)
        next_batch = last
    for i in erased:
        r[i] = -1
    return tuple(r)


def switching():
    restrictions = deep = 0
    rng = Random(137)
    for n in range(4, 9):
        for w in [2, 3]:
            formula = []
            for _ in range(n):
                term = [(i, rng.randrange(2)) for i in rng.sample(range(n), w)]
                formula.append(term)
            seen = set()
            for r in product((-1, 0, 1), repeat=n):
                path = longest(formula, r)
                length = sum(len(batch) for batch, _ in path)
                for t in range(1, length + 1):
                    image = encoding(r, path, t)
                    assert t <= len(image[1]) < t + w
                    assert decoding(formula, image) == r
                    key = (image, t)
                    assert key not in seen
                    seen.add(key)
                    deep += 1
                restrictions += 1
    print("Partial assignments", restrictions, "recoveries", deep)


def prime_powers(n):
    p = 2
    while n > 1:
        if n % p == 0:
            d = 1
            while n % p == 0:
                n //= p
                d *= p
            yield p, d
        p += 1


def spectral():
    # Energies are scaled by the square of the period.
    rng = Random(225)
    tests = levels = sums = 0
    for A in range(2, 11):
        L = lcm(*range(1, A + 1))
        divisors = [d for d in range(1, L + 1) if L % d == 0]
        for _ in range(12):
            conditions = {(q, rng.randrange(q)) for q in range(2, A + 1)}
            hit = [next((q for q, c in conditions if m % q == c), 0) for m in range(L)]
            h = [int(bool(x)) for x in hit]
            energy = {}
            for d in divisors:
                buckets = [0] * d
                for m, x in enumerate(h):
                    buckets[m % d] += x
                all_energy = d * sum(x * x for x in buckets)
                energy[d] = all_energy - sum(e for k, e in energy.items() if d % k == 0)
                assert energy[d] >= 0
                sums += 1
            assert sum(energy.values()) == L * sum(h)
            for p, power in prime_powers(L):
                step = p
                while step <= power:
                    period = L * step // (power * p)
                    counts = [0] * period
                    for m, x in enumerate(h):
                        counts[m % period] += x
                    changed = sum(
                        L - period * counts[m % period] for m, x in enumerate(h) if x
                    )
                    assert changed == sum(e for d, e in energy.items() if d % step == 0)
                    assert changed <= L * sum(1 for q in hit if q and q % step == 0)
                    step *= p
                    levels += 1
            tests += 1
    print("Congruence systems", tests, "order energies", sums, "digit charges", levels)


if __name__ == "__main__":
    codes()
    switching()
    spectral()
