"""Exact checks for approximate common periods. Run python3 -IB check.py."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, factorial, gcd, lcm, prod
from random import Random


def check_congruences(count):
    # A shared rational slope r/s and shared projected center j/(q_v v)
    # induce consistent tests m modulo q_v in transfer.md section 4.
    for s in range(2, 50):
        for c in [F(2, 3), F(3, 5), F(1, 7), F(4), F(5, 6)]:
            r = s + 1
            tests = []
            for speed in range(1, 61):
                g = gcd(speed, s)
                q, rv = s // g, r * (speed // g)
                j = c * q * speed
                if j.denominator != 1 or q == 1:
                    continue
                assert F(rv, q * speed) == F(r, s)
                assert gcd(q, rv) == gcd(q, (s * c).denominator) == 1
                m = (-int(j) * pow(rv, -1, q)) % q
                assert ((s * c + m * r).numerator % q) == 0
                tests.append((q, m))
            m0 = next((m for m in range(s) if all(m % q == a for q, a in tests)), None)
            assert m0 is not None
            count["projected congruences"] += len(tests)

    mod = lcm(5, 7, 11, 13)
    # Test finite heavy-center conditioning by exhaustive residue counts.
    heavy = [(5 * 7, 2), (7 * 13, 2), (5 * 11, 3), (11 * 13, 3)]
    survivors = [m for m in range(mod) if all(m % q != a for q, a in heavy)]
    for d in (5, 7, 11, 13, 5 * 7, 7 * 11, 5 * 13):
        delta = sum(F(2, p) for p in (5, 7, 11, 13) if d % p == 0)
        assert delta < 1
        hist = Counter(m % d for m in survivors)
        for residue in range(d):
            assert hist[residue] * d * (1 - delta) <= len(survivors)
            count["conditional residue bounds"] += 1


def check_alignments(count):
    """Check the lift, the merge at a fixed denominator and the CRT probability."""
    rng = Random(17390)
    for s in (2, 3, 6, 8, 10, 12, 21, 30, 35, 42):
        r0 = 2 * s - 1
        speeds = sorted(set(rng.sample(range(1, 61), 13)) | {1, 2, 3, s, 2 * s})
        data = {v: (v // gcd(v, s), s // gcd(v, s)) for v in speeds}

        def winner(v, m, speeds=speeds):
            return not any((w * m) % v == 0 for w in speeds if w < v)

        def projected(v, z, data=data, speeds=speeds):
            return not any(
                k < v and data[k][1] == data[v][1] and (z * data[k][0]).denominator == 1
                for k in speeds
            )

        for v, w in combinations_with_replacement(speeds, 2):
            a, q = data[v]
            b, p = data[w]
            g = gcd(p, q)
            for j in (-7, -2, 1, 3, 4, 6, 14):
                raw = []
                for m in range(v):
                    num = (m * s + j * r0 * v) * w
                    n, remainder = divmod(num, v * s)
                    if not remainder:
                        raw.append((m, n))
                assert len(raw) == (gcd(v, w) if (lcm(v, w) * j) % s == 0 else 0)
                actual = {(m, n) for m, n in raw if winner(v, m) and winner(w, n)}
                lifted = set()
                eligible = set()
                for i in range(gcd(a, b)):
                    z = F(i, gcd(a, b))
                    ia, ib = int(z * a), int(z * b)
                    kept = projected(v, z) and projected(w, z)
                    allowed = 0
                    for y in range(s):
                        m, rm = divmod(ia + a * y, q)
                        n, rn = divmod(ib + b * (y + j * r0), p)
                        if not rm and not rn:
                            allowed += 1
                            lifted.add((m, n))
                            if kept:
                                eligible.add((m, n))
                    assert allowed == (s * g // (q * p) if j % g == 0 else 0)
                    count["aligned center laws"] += 1
                assert lifted == set(raw) and actual <= eligible <= lifted
                count["lift comparisons"] += 1
                count["strict merges"] += actual != lifted
    for size, g, d in product(range(1, 13), range(1, 48), range(1, 20)):
        nonzero = sum(
            1
            for m, n in product(range(size), repeat=2)
            if m != n and (m - n) * d % g == 0
        )
        assert nonzero * g <= 2 * d * size**2
        count["nonzero shift bounds"] += 1


def check_sieve(count):
    # For any observed digits, sum the majorants of all their
    # admissible subpatterns, including the overflow decision.
    for k in range(2, 18, 2):
        for x in range(40):
            total = comb(x, k + 1)
            for i in range(min(x, k) + 1):
                trunc = sum((-1) ** j * comb(x - i, j) for j in range(k + 1))
                assert 0 <= trunc - int(i == x) <= comb(x - i, k + 1)
                total += comb(x, i) * trunc
                count["pattern bounds"] += 1
            assert total >= 1 and (x > k or total == 1)
            assert total <= 3**x + 2**x
    # Here the external modulus can exceed the largest heavy
    # modulus. The weighted measure never has such a prescription.
    for d in (1, 2, 5, 11, 25, 55, 77, 121):
        rules = ((6, 1), (10, 1), (15, 2))
        base = lcm(d, *(q for q, _ in rules))
        # Track signs for the exact inclusion-exclusion identity.
        for c in range(d):
            tot = 0
            for m in range(c, base, d):
                tot += all(m % q != a for q, a in rules)
            for H in (13, 211, 819):
                observed = sum(
                    all(m % q != a for q, a in rules) for m in range(c, H, d)
                )
                size = 0
                ideal = F(0)
                for k in range(len(rules) + 1):
                    for subset in combinations(rules, k):
                        mod = lcm(d, *(q for q, _ in subset))
                        residues = [
                            m
                            for m in range(c, mod, d)
                            if all(m % q == a for q, a in subset)
                        ]
                        assert len(residues) <= 1
                        if residues:
                            size += (-1) ** k * len(range(residues[0], H, mod))
                            ideal += F((-1) ** k, mod)
                assert size == observed and ideal == F(tot, base)
                assert abs(F(size, H) - ideal) <= F(2 ** len(rules), H)
                count["external prescriptions"] += 1
    for primes in ((3, 5, 7, 11), (5, 7, 11, 13, 17)):
        probs = [F(2, p) for p in primes]
        for k in (1, 2, 3, 4):
            exact = sum(prod(s) for s in combinations(probs, k))
            assert exact <= sum(probs) ** k / factorial(k)
            count["factorial moments"] += 1


def check_common_grid(count):
    # Test the conditional bookkeeping of (4) and (5) on small
    # lists. The surviving-size hypothesis is supplied here.
    rng = Random(80191)
    for _ in range(2500):
        m = rng.randrange(2, 9)
        e = rng.randrange(1, 8)
        j = rng.randrange(3, 6)
        M = e**j * rng.randrange(1, 6)
        Q = rng.randrange(1, 300)
        cut = Q // gcd(Q, e ** (j - 1))
        U = [cut * v for v in rng.sample(range(1, 60), m)]
        assert m * Q * e <= M * max(U)
        for v in U:
            r = F(rng.randrange(-Q, Q + 1), Q * e)
            assert (v * M * r).denominator == 1
            count["simultaneous multiples"] += 1


def main():
    count = Counter()
    check_congruences(count)
    check_alignments(count)
    check_sieve(count)
    check_common_grid(count)
    assert min(count.values()) > 0
    print("All exact return checks passed.")
    for k, n in sorted(count.items()):
        print(k, n)


if __name__ == "__main__":
    main()
