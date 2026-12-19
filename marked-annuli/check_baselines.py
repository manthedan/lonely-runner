"""Elections at high prime powers and the order of the projections."""

from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod
from random import Random


def subsets(xs):
    for n in range(len(xs) + 1):
        yield from combinations(xs, n)


def valuation(w, p):
    n = 0
    while w % p == 0:
        w //= p
        n += 1
    return n


def election_tests():
    rng = Random(19127)
    count = extra = 0
    for _ in range(8):
        W = sorted(
            set(rng.sample(range(1, 241), 90)) | {36, 72, 90, 144, 180, 216, 225}
        )
        for w in W:
            powers = {p: p ** valuation(w, p) for p in (2, 3, 5, 7) if w % p == 0}
            for D in subsets(list(powers)):
                a = prod(D)
                b = prod(powers[p] for p in D)
                if a == b:
                    continue
                r, s = w // a, w // b
                smaller = [v for v in W if v < w]
                reduced = [v // a for v in smaller if v % b == 0]
                inv = pow(s, -1, b)
                for n in range(r):
                    top = (a * n + s * inv * (1 - a * n)) % w
                    assert top % b == 1 and (top - a * n) % s == 0
                    q = w // gcd(w, top)
                    t = r // gcd(r, n)
                    assert any(v % q == 0 for v in smaller) == any(
                        v % t == 0 for v in reduced
                    )
                    count += 1
                    extra += gcd(n, b) > 1
    return count, extra


def check_block(e, W):
    primes = sorted(e)
    powers = {p: p ** (e[p] + 2) for p in primes}
    M = prod(powers.values())
    coords = list(range(M))

    def profile(w):
        return tuple(max(0, valuation(w, p) - e[p]) for p in primes)

    def vectors(j, D):
        b = prod(p ** (e[p] + 1) for p in D)
        a = prod(D)
        eligible = [w for w in W if w % b == 0]
        out = []
        for n in coords:
            w = next((w for w in eligible if (w // a) * n % M == 0), None)
            if w is None or profile(w) != j:
                out.append(0)
                continue
            num = (w // a) * n // M
            ok = all(not k or p in D or num % p for p, k in zip(primes, j))
            out.append((w + 101) * int(ok))
        return out

    def project(f, J):
        for p in primes:
            h = p ** e[p]
            step = M // h
            sums = [F(sum(f[u::step]), h) for u in range(step)]
            new = sums * h
            f = [x - y for x, y in zip(f, new)] if p in J else new
        return f

    def replace_shell(f, D):
        for p in D:
            step = M // powers[p]
            n0 = p
            inv = pow(step, -1, powers[p])
            f = [
                f[(n + step * inv * (n0 - n)) % M] if n % (p * p) == 0 else 0
                for n in coords
            ]
        return f

    checks = 0
    for j in sorted({profile(w) for w in W}):
        high = [p for p, k in zip(primes, j) if k > 0]
        unit = [p for p, k in zip(primes, j) if k == 1]
        base = vectors(j, ())
        pieces = {J: project(base, J) for J in subsets(primes)}
        assert sum(x**2 for f in pieces.values() for x in f) == sum(x**2 for x in base)
        for D in subsets(unit):
            changed = vectors(j, D)
            assert replace_shell(base, D) == changed
            for J, f in pieces.items():
                if set(high).intersection(J):
                    assert not any(f)
                assert replace_shell(f, D) == project(changed, J)
                checks += M
    return checks


def projection_tests():
    rng = Random(18165)
    checks = 0
    for x, y in product(range(3), range(2)):
        e = {2: x, 3: y}
        divisors = sorted(2**u * 3**v for u in range(x + 3) for v in range(y + 3))
        for _ in range(4):
            checks += check_block(e, [w for w in divisors if rng.randrange(3)])
    return checks


if __name__ == "__main__":
    print(*election_tests(), "power comparisons and those with extra divisibility")
    print(projection_tests(), "projected residue comparisons")
