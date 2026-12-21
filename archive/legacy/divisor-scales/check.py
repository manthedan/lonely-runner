"""Exact checks for Prime gaps force many different scales of divisors."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod


def val(n, r):
    assert n
    e = 0
    while n % r == 0:
        e += 1
        n //= r
    return e


def transport():
    tested = squares = active = unequal = 0
    for x, y, z, w in product(range(1, 21), repeat=4):
        gi = gcd(x, y, z)
        gj = gcd(x, y, w)
        a = gi // gcd(gi, gj)
        ui = gcd(x, y) // gi
        uj = gcd(x, y) // gj
        assert a == uj // gcd(ui, uj)
        if a == 1:
            continue
        for r in (2, 3, 5, 7, 11, 13, 17, 19):
            if a % r:
                continue
            assert val(w, r) == val(gj, r)
            drop = val(z, r) - val(w, r)
            assert drop == val(z // gi, r) + val(a, r)
            # Numerators of z and w sharing their rational center.
            for n in range(1, z + 1):
                if n * w % z:
                    continue
                tested += 1
                assert val(n, r) >= drop
                if gcd(n, z) % (r * r) == 0:
                    squares += 1
                    continue
                assert val(z, r) == val(gi, r)
                assert val(a, r) == 1
                assert n % r == 0
                assert x % r == 0
                for nx in range(1, 5):
                    if nx % r == 0:
                        continue
                    assert (x * n - z * nx) // gcd(x, z) % r != 0
                    active += 1
                    unequal += val(x, r) > val(z, r)
    assert min(squares, unequal) > 0
    print(
        "transport, squares, unit tests, strictly higher",
        tested,
        squares,
        active,
        unequal,
    )


def bucket(n):
    return n.bit_length() - 1


def lists():
    primes = [2, 3, 5, 7, 11, 13]
    residual = allowed = checked = 0
    for a, b, c, d in product(range(4), repeat=4):
        # The first two primes are small, the next two are omitted.
        # The last two enter the short products. Either omitted prime
        # can also supply the distinguished power.
        exponents = (a, b, c, d, b, c)
        values = {}
        for powers in product(*(range(e + 1) for e in exponents)):
            n = prod(p**e for p, e in zip(primes, powers))
            values[powers] = n
        for k in (1, 2, 3, 4, 5):
            dset = {
                bucket(n) for e, n in values.items() if sum(e) <= k and not any(e[:4])
            }
            residual += len(dset)
            for l in (2, 3):
                allowed += 1
                for e, n in values.items():
                    if sum(e) > k or e[5 - l]:
                        continue
                    small = prod(primes[i] ** e[i] for i in (0, 1))
                    extra = primes[l] ** e[l]
                    code = bucket(n // (small * extra))
                    assert code in dset
                    assert (extra << code) <= n < ((extra * 3**k) << (code + 1))
                    checked += 1
    print("residual buckets, lists, shifts", residual, allowed, checked)


def reciprocal():
    primes = (2, 3, 5, 7, 11, 13, 17)
    den = prod(primes)
    masks = []
    for n in range(len(primes) + 1):
        for batch in combinations(primes, n):
            m = prod(batch)
            ways = prod(p - 1 for p in primes if p not in batch)
            masks.append((batch, m, ways))
    assert sum(row[2] for row in masks) == den
    trials = sure = qtop = mtop = 0

    direct = {}
    averaged = {}
    for q in primes:
        for a in range(4):
            for batch, m, _ in masks:
                if q in batch or len(batch) > 3:
                    continue
                trials += 1
                top = max((q,) + batch)
                code = bucket(q ** (1 + a) * m)
                key = (top, code)
                averaged[key] = averaged.get(key, 0) + Fraction(1, q * m)
                count = sum(w for _, g, w in masks if g % m == 0)
                assert count * m == den
                if q == top:
                    other = m
                    power = a + 1
                    qtop += 1
                else:
                    other = q ** (1 + a) * (m // top)
                    power = 1
                    mtop += 1
                assert 2**code <= other * top**power < 2 ** (code + 1)

            for active, _, weight in masks:
                if q in active:
                    available = tuple(v for v in active if v != q)
                else:
                    available = active
                for n in range(4):
                    for subset in combinations(available, n):
                        top = max((q,) + subset)
                        key = (top, bucket(q ** (1 + a) * prod(subset)))
                        direct[key] = direct.get(key, 0) + Fraction(weight, den * q)
                        sure += 1
    assert direct == averaged
    print(
        "products, activated, q largest, other largest, cells",
        trials,
        sure,
        qtop,
        mtop,
        len(direct),
    )


if __name__ == "__main__":
    transport()
    lists()
    reciprocal()
