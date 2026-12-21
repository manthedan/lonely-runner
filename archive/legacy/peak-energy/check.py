"""Exact checks for the joint energy and digit arguments."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, factorial, gcd, lcm, prod


def sieve():
    assert 4 * 4**65 * 3**8 < factorial(65)
    assert sum(Fraction(65 + 2 * j, 2**j) for j in range(100)) == 134 - Fraction(
        267, 2**99
    )
    # Reduced even truncations to test nontrivial pointwise remainders.
    blocks = ((2, 3, 5, 7), (11, 13, 17, 19), (23, 29))
    ks = (2, 2, 0)
    polynomials = [{} for _ in range(1 + len(blocks))]
    for i in range(1 + len(blocks)):
        for mask in product((0, 1), repeat=sum(map(len, blocks))):
            omega = []
            div = 1
            rest = mask
            for block in blocks:
                chosen = [
                    p for p, b in zip(block, rest[: len(block)], strict=True) if b
                ]
                div *= prod(chosen)
                omega.append(len(chosen))
                rest = rest[len(block) :]
            if all(
                (w == k + 1 if i == j else w <= k)
                for j, (w, k) in enumerate(zip(omega, ks, strict=True), 1)
            ):
                assert div not in polynomials[i]
                # In the subtracted polynomial the marked factor has no sign.
                polynomials[i][div] = (-1) ** sum(omega)
    keys = [d for poly in polynomials for d in poly]
    assert len(set(keys)) == len(keys)
    counts = Counter()
    for n in range(1, 1001):
        omega = [sum(n % p == 0 for p in block) for block in blocks]
        u = [
            sum((-1) ** j * comb(w, j) for j in range(k + 1))
            for w, k in zip(omega, ks, strict=True)
        ]
        err = [comb(w, k + 1) for w, k in zip(omega, ks, strict=True)]
        rhs = prod(u) - sum(e * prod(u[:i] + u[i + 1 :]) for i, e in enumerate(err))
        assert rhs <= int(sum(omega) == 0)
        assert rhs == sum(
            c for poly in polynomials for d, c in poly.items() if n % d == 0
        )
        counts[rhs] += 1
    print(
        "Sieve",
        len(keys),
        counts[1],
        counts[0],
        sum(t for s, t in counts.items() if s < 0),
    )


def ratios():
    tuples = separated = recovered = 0
    for ms in product(range(1, 23), repeat=3):
        d = gcd(*ms)
        for m in ms:
            assert m // d == lcm(*(m // gcd(m, n) for n in ms))
        tuples += 1
    rough = [d for d in range(23, 101) if gcd(d, 30) == 1]
    for d, j in product(rough, range(1, 6)):
        m = d * j
        assert [D for D in rough if m % D == 0] == [d]
        recovered += 1
        for n in range(1, 201):
            if not n % d:
                continue
            assert max(m, n) // gcd(m, n) >= d // gcd(d, n) > 5
            separated += 1
    print("Ratios", tuples, recovered, separated)


def sumset(A, B):
    return frozenset(a + b for a, b in product(A, B))


def subsets(sequence):
    sequence = tuple(sequence)
    for mask in range(1, 1 << len(sequence)):
        yield frozenset(b for i, b in enumerate(sequence) if mask >> i & 1)


def sums():
    checks = repeats = 0
    for T in subsets(range(7)):
        neg = {-t for t in T}
        U = min(
            subsets(T), key=lambda u, neg=neg: Fraction(len(sumset(u, neg)), len(u))
        )
        un = sumset(U, neg)
        for C in subsets(range(7)):
            assert len(sumset(un, C)) * len(U) <= len(un) * len(sumset(U, C))
            checks += 1
        prev = {0}
        for k in range(1, 7):
            prev = sumset(prev, T)
            assert len(prev) * len(U) ** k <= len(un) ** k * len(U)
            repeats += 1
    print("Growth", checks, repeats)


def energies():
    tuples = records = 0
    for K in range(2, 6):
        sets = (range(1, K + 1), range(2, K + 2), range(1, 2 * K, 2))
        labels = (-2, -1, 1, 2)
        full = Counter()
        for aa in product(labels, repeat=3):
            chosen = Counter(
                sum(a * x for a, x in zip(aa, xx, strict=True)) for xx in product(*sets)
            )
            mass = sum(m * m for m in chosen.values())
            assert mass * len(chosen) >= K**6
            full.update(chosen)
            tuples += 1
            records += sum(chosen.values())
        # Product of three sums over j, each with nonnegative Fourier coefficients.
        direct = Counter({0: 1})
        for V in sets:
            temp = Counter()
            for s, count in direct.items():
                for j, x in product(labels, V):
                    temp[s + j * x] += count
            direct = temp
        assert direct == full
    print("Moments", tuples, records)


def digits():
    boxes = checks = max_load = 0
    for k, I, L in ((2, 3, 2), (3, 2, 2), (2, 3, 3), (2, 4, 2)):
        b = 1 + (L + 1) * (I - 1)
        V = [
            100 + sum(x * b**i for i, x in enumerate(xx))
            for xx in product(range(I), repeat=k)
        ]
        assert len(set(V)) == I**k
        tri = Counter(x + y for x, y in product(V, repeat=2))
        assert sum(m * m for m in tri.values()) == ((2 * I**3 + I) // 3) ** k
        coeff = ((I + L - 1) // L) ** k
        vals = Counter(x + L * y for x, y in product(V, repeat=2))
        assert max(vals.values()) <= coeff
        max_load = max(max_load, max(vals.values()))
        for B in subsets(V):
            assert len(sumset(B, {L * x for x in B})) * coeff >= len(B) ** 2
            checks += 1
        boxes += 1
    print("Digits", boxes, checks, max_load)


if __name__ == "__main__":
    assert __debug__
    sieve()
    ratios()
    sums()
    energies()
    digits()
