"""Independent checks of disjoint exchange lifts and projected lattices."""

from itertools import combinations, product
from math import factorial, gcd


def shifts():
    checked = 0
    for q in range(2, 17):
        for m in range(2, min(8, q + 1)):
            b = factorial(m - 1)
            for step in range(q):
                if step * b % q == 0:
                    continue
                assert q // gcd(step, q) >= m
                for k in range(1, m):
                    for extra in combinations(range(1, q), k - 1):
                        values = {0, *extra}
                        shifted = {(v + step) % q for v in values}
                        assert len(values | shifted) > k
                        checked += 1
    return checked


def sections():
    candidates = pairs = additive = 0
    for n, r, q in [(d, 1, t) for d in range(2, 7) for t in range(2, 7)] + [
        (2, 2, 2),
        (2, 2, 3),
        (2, 2, 4),
        (2, 3, 2),
        (3, 2, 2),
    ]:
        vectors = list(product(range(n), repeat=r))
        indices = {v: i for i, v in enumerate(vectors)}
        for carry in product(range(q), repeat=r):
            # Work after passage to G/T. Each coordinate generator has n-fold
            # multiple equal to its prescribed carry in the remaining kernel.
            sums = []
            for u, v in product(vectors, repeat=2):
                total = [a + b for a, b in zip(u, v)]
                result = tuple(t % n for t in total)
                delta = sum(h * (t // n) for h, t in zip(carry, total))
                sums.append((indices[u], indices[v], indices[result], delta))
            opposites = [(i, j, d) for i, j, k, d in sums if k == 0]

            def negative(f, q=q, opposites=opposites):
                return tuple((-f[j] - d) % q for i, j, d in opposites)

            good = 0
            for labels in product(range(q), repeat=len(vectors) - 1):
                f = (0,) + labels
                candidates += 1
                # Pairing against pool one forces both other sections.
                g = negative(f)
                h = negative(f)
                if negative(g) != h:
                    continue
                pairs += 1
                assert f == g == h
                if any((f[i] + g[j] + d - f[k]) % q for i, j, k, d in sums):
                    continue
                additive += 1
                good += 1
                # Any additional exchange paired with a disjoint clean pool
                # admits exactly this lift modulo T.
                for i, j, d in opposites:
                    lifts = [a for a in range(q) if (a + h[j] + d) % q == 0]
                    assert lifts == [f[i]]
            # Independently count homomorphisms by lifting the r generators.
            expected = sum(
                all((n * h + c) % q == 0 for h, c in zip(labels, carry))
                for labels in product(range(q), repeat=r)
            )
            assert good == expected
    return candidates, pairs, additive


def lattices():
    charts = changed = missed = sites = 0
    for n in range(2, 23):
        for q in range(1, 14):
            for h in range(1, q + 1):
                if q % h:
                    continue
                d = q // h
                for a in range(1, n + 1):
                    g = gcd(a, n)
                    for z in {0, 1, d - 1}:
                        # G=C_nq, K of size h in its kernel C_q. Class
                        # representative a+nz, integral column 1, projection
                        # F=id, B=(a). Gamma=(1/g)Z. Test the entire period.
                        lift = a + n * z
                        charts += 1
                        changed += g > 1
                        old = lift % d
                        new = (lift // g) % d
                        missed += old == 0 and new != 0
                        for t in range(n * d):
                            value = t * lift % (n * q)
                            vector_zero = value % n == 0
                            assert vector_zero == (t * g % n == 0)
                            if vector_zero:
                                sites += 1
                                label = value // n
                                point = t * g // n
                                assert point * new % d == label % d
                                assert point * lift % g == 0
                                assert (point * a) % g == 0
    assert missed > 0
    return charts, changed, missed, sites


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions")
    print("strict growth tests", shifts())
    print("sections, opposite pairs, additive lifts", *sections())
    print("charts, larger lattices, missed characters, tested sites", *lattices())
