"""Finite lift laws. All probabilities below are exact fractions."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import pairwise, product
from math import gcd
from random import Random


def factors(n):
    out = {}
    p = 2
    while n > 1:
        if n % p == 0:
            d = 1
            while n % p == 0:
                n //= p
                d *= p
            out[p] = d
        p += 1
    return out


def ppart(n, p):
    assert n > 0
    out = 1
    while n % p == 0:
        n //= p
        out *= p
    return out


def common_lengths(S, R, N):
    def lengths(labels):
        out = defaultdict(F)
        for v in labels:
            for n in range(v):
                z = F(n, v)
                out[z] = max(out[z], F(2, N * v))
        return out

    a, b = lengths(S), lengths(R)
    return sum((min(a[z], b[z]) for z in a), F())


def cells(V, Q, N):
    ends = {F(), F(1)}
    for v in V:
        for n in range(v):
            for sign in (-1, 1):
                ends.add(F(Q * (N * n + sign), N * v) % 1)
    points = sorted(ends)
    for lo, hi in pairwise(points):
        yield (lo + hi) / 2, hi - lo


def interval(v, x, j, Q, N):
    a = v * (x.numerator + j * x.denominator)
    b = Q * x.denominator
    n = (2 * a + b) // (2 * b)
    return n if abs(a - b * n) * N < b else None


def masked_miss(hits, masks):
    return all(gcd(v, n) not in masks[v] for v, n in hits.items())


def check_case(Q, S, R, N, reverse, counts):
    V = S | R
    factors_q = factors(Q)
    primes = sorted(factors_q, reverse=reverse)
    defects = {w: Q // gcd(Q, w) for w in R}
    owner = {w: next(p for p in primes if d % p == 0) for w, d in defects.items()}
    delta = max(F(sum(d % p == 0 for d in defects.values()), N) for p in primes)
    tau1 = sum((F(1, N * p) for p in owner.values()), F())
    b = F(len(R), N)
    common = common_lengths(S, R, N)

    masks = [
        {
            v: {
                d
                for d in range(1, v + 1)
                if v % d == 0 and all(w >= v or w % (v // d) != 0 for w in V)
            }
            for v in S
        },
        {v: {d for d in range(1, v + 1) if v % d == 0 and d % 2 == 0} for v in S},
    ]
    total = [defaultdict(F) for _ in masks]
    for x, weight in cells(V, Q, N):
        counts["cells"] += 1
        counts["lifts"] += Q
        hits = [
            {v: n for v in S if (n := interval(v, x, j, Q, N)) is not None}
            for j in range(Q)
        ]
        bad = [{w for w in R if interval(w, x, j, Q, N) is not None} for j in range(Q)]
        K = len(hits[0])
        assert all(a.keys() == hits[0].keys() for a in hits)
        marked = {}
        for p in primes:
            request = {
                j
                for j in range(Q)
                if any(n % (p * ppart(v // Q, p)) == 0 for v, n in hits[j].items())
            }
            assert len(request) * p <= K * Q
            assert all(
                (j in request) == (j % factors_q[p] in request) for j in range(Q)
            )
            marked[p] = request
        raw = {j for j in range(Q) if not bad[j]}
        clean = {
            j
            for j in range(Q)
            if not any(
                all(j not in marked[p] for p in primes if defects[w] % p == 0)
                for w in bad[j]
            )
        }
        assert raw <= clean
        for kind, mask in enumerate(masks):
            Fset = {j for j in range(Q) if masked_miss(hits[j], mask)}
            accum = total[kind]
            accum["s"] += weight * F(len(Fset), Q)
            accum["miss"] += weight * F(len(raw & Fset), Q)
            if kind == 0:
                assert len(clean & Fset) * Q >= len(Fset) * len(clean)
                if len(clean & Fset) * Q > len(Fset) * len(clean):
                    counts["strict_association"] += 1
            survivors = set(range(Q))
            exposed = 1

            for p in reversed(primes):
                B = {j for j in survivors if any(owner[w] == p for w in bad[j])}
                if B:
                    for offset in {j % exposed for j in B}:
                        cell = set(range(offset, Q, exposed))
                        assert cell <= survivors
                        active = B & cell
                        u = max(
                            F(),
                            len(Fset & active)
                            - F(len(cell & Fset) * len(active), len(cell)),
                        )
                        charge = F(len(active & marked[p]))
                        if kind:
                            charge += len(active) * min(F(1), F(K, p))
                        assert u <= charge
                        accum["error"] += weight * u / Q
                        accum["charge"] += weight * charge / Q
                        counts["deficits"] += 1
                        if u > 0:
                            counts["positive"] += 1
                survivors -= B
                exposed *= factors_q[p]
            assert survivors == raw
    for kind, accum in enumerate(total):
        extra = accum["charge"] - common - 4 * tau1
        assert extra <= 0 or (kind and extra**2 <= 4 * tau1)
        assert accum["error"] <= accum["charge"]
        # log(2)>0.693147 and exp(-x)<=(1+x/64)^(-64) at x>=0.
        # This upper rational approximation to the main term and a lower
        # bound on the digit error make the check slightly more demanding.
        s = accum["s"]
        if s:
            loglo = F(693147, 10**6)
            main = s / (1 + 4 * loglo * b / (64 * s)) ** 64
            rhs = main - 8 * loglo * b * delta - accum["error"]
            assert accum["miss"] >= rhs
            counts["positive_lower_bound"] += rhs > 0
    counts["cases"] += 1


def main():
    rng = Random(16943)
    counts = defaultdict(int)
    for Q, reverse in product((2, 3, 4, 6, 10, 12, 15, 18, 30, 36), (False, True)):
        choices = [v for v in range(1, 2 * Q + 5) if v % Q]
        for i in range(8):
            S = {Q * x for x in rng.sample([1, 2, 3, 4], 2)}
            R = set(rng.sample(choices, min(4, len(choices))))
            check_case(Q, S, R, [6, 9, 15, 24][i % 4], reverse, counts)
    print("Cases, cells and lifts:", counts["cases"], counts["cells"], counts["lifts"])
    print(
        "Strict associations, digit deficits and positive deficits:",
        counts["strict_association"],
        counts["deficits"],
        counts["positive"],
    )
    print("Positive lower bounds:", counts["positive_lower_bound"])


if __name__ == "__main__":
    main()
