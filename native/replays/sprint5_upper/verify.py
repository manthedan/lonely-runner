"""Replay from the pinned project root. Numerical optimization is not required."""

import json
import sys
from pathlib import Path
from math import gcd
from fractions import Fraction as F
from model import (
    N,
    H,
    M,
    SCALE,
    check,
    init,
    ub,
    rows,
    b,
    names,
    certify,
    restrict,
    sieve,
)

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import (
    CANONICAL_SETS,
    dist_to_int,
    exact_p_N,
    verify_f_kill_mass,
    verify_g2_barrier_exact,
    verify_239_240_exact,
)


def replay():
    init()
    cr = sieve()
    certificates = json.loads(Path(__file__).with_name("duals.json").read_text())
    check(type(certificates) is list and len(certificates) > 1)
    print("grid", N, "rows", len(rows), "columns", len(ub))
    caps = [M] * (3 * N // 2)
    entries = 0
    for step, (i, k, w) in enumerate(certificates):
        check(type(i) is type(k) is int and type(w) is list and w)
        entries += len(w)
        if step + 1 < len(certificates):
            check(0 <= i < 3 * N // 2 and 0 <= k < caps[i])
            cost = certify(i, w)
            check(0 <= cost * M <= k * SCALE, i, k, cost)
            restrict(i, k, cr)
            caps[i] = k
        else:
            check(i == -1 and certify(i, w) == k and 0 <= 200 * k < N * SCALE)
            print("bin cap certificates", step, "total positive multipliers", entries)
            print("sum of odd bin means at most", k, "/", SCALE)
            print("normalized odd mass at most", F(k, N * SCALE), "below 1/200")
    check(2 * 8**2 + 2**2 < 200)
    # The doubled grid must satisfy each constraint including every cap.
    x = [int(name[0] == "OM") for name in names]
    check(len(x) == len(ub) and all(v <= hi for v, hi in zip(x, ub)))
    for j, l in enumerate(rows):
        check(sum(a * x[i] for i, a in l) <= b[j], j)
    print("doubled-grid substitution verified in", len(rows), "rows")


def actual(n, q, x, j=0, ordinary=False):
    check(gcd(x, q) == 1 and q > 0)
    if ordinary:
        check(q < 3 * n and q not in (n, 2 * n) and not j)
    elif j:
        check(q <= n and j in (1, 3))
    else:
        check(n < q <= 2 * n)
    a = pow(-x if j else x, -1, q)
    c, d = (a * j * n + 1, j * n * q) if j else (a, q)
    V = range(1, 9 * n // 4 + 1)
    hits = {v for v in V if n * min(v * c % d, -v * c % d) < d + int(ordinary)}
    if n <= 9:
        check(
            hits
            == {
                v
                for v in V
                if n * dist_to_int(F(v * c, d)) < 1
                or (ordinary and n * dist_to_int(F(v * c, d)) == 1)
            }
        )
    return hits


def families():
    counts = [0] * 7
    for n in range(3, 43):
        Hn = 9 * n // 4
        for x in range(1, n + 1):
            for h in range(n + 1, 2 * n):
                if gcd(x, h) != 1:
                    continue
                if h > n + x:
                    check(
                        actual(n, h, x)
                        <= {x, h, h + x, h - x, 2 * h, 2 * h + x, 2 * h - x},
                        n,
                        h,
                        x,
                        "P",
                    )
                    counts[0] += 1
                if h < n + x and h + x < 2 * n and 2 * h + x != 3 * n:
                    L = {x, h, h + x, 2 * h, 2 * h + x, 2 * h + 2 * x}
                    if 2 * h + x > 3 * n:
                        L.add(h + 2 * x)
                        check(actual(n, h + x, x) <= L, "L upper", n, h, x)
                        counts[1] += 1
                    else:
                        check(
                            actual(n, h - x, x, 1) <= L
                            and actual(n, 2 * h + x, h, ordinary=True) <= L,
                            "L lower",
                            n,
                            h,
                            x,
                        )
                        counts[2] += 1
                if (
                    x % 2 == 0
                    and 2 * h > Hn
                    and n < 2 * (h - x) < 2 * n
                    and 2 * h - x > 2 * n
                ):
                    check(
                        actual(n, h, x) <= {x, h, h - x, h + x, 2 * h - x}, n, h, x, "Q"
                    )
                    counts[3] += 1
            if 3 * n < 8 * x < 6 * n:
                for h in range(max(n, 3 * n - 3 * x) + 1, 3 * n - 2 * x):
                    if gcd(x, h) != 1:
                        continue
                    T = {x, 2 * x, h, h + x}
                    check(
                        actual(n, x, h, 3) <= T
                        and actual(n, h + 2 * x, x, ordinary=True) <= T,
                        "T",
                        n,
                        h,
                        x,
                    )
                    counts[4] += 1
            if 8 * x < 3 * n:
                for q in range(Hn + 2 * x + 1, 3 * n):
                    if gcd(x, q) == 1:
                        check(actual(n, q, x, ordinary=True) <= {x, 2 * x})
                a = max(3 * n - 4 * x + 1, Hn - x + 1)
                for h in range(a, 3 * n - 3 * x + 1):
                    if gcd(x, h) == 1:
                        check(actual(n, x, h, 3) <= {x, 2 * x})
        for t in range(n + 1, 2 * n):
            if t % 2:
                continue
            for h in range(1, t):
                if gcd(h, t) != 1:
                    continue
                R = actual(n, t, h)
                check(
                    R <= {t, 2 * t, h, t - h, t + h, 2 * t - h, 2 * t + h, 3 * t - h},
                    n,
                    t,
                    h,
                    "G",
                )
                if (
                    min(t + h, 2 * t - h) > Hn
                    and n < 2 * h < 2 * n
                    and n < 2 * (t - h) < 2 * n
                ):
                    check(R == {t, h, t - h}, n, t, h, "upper")
                counts[5] += 1
            for h in range(t + 1, 2 * n):
                if gcd(h, t) != 1 or 2 * h - t <= 2 * n:
                    continue
                check(actual(n, h, t) <= {t, h, h - t, h + t, 2 * h - t}, n, t, h, "R")
                counts[6] += 1
    print("finite trials P L-high L-low Q T G R", *counts)


def controls():
    check(verify_f_kill_mass() and verify_g2_barrier_exact())
    verify_239_240_exact()
    print("oracle barriers including two-sided mass checked")

    def test(tag, n, V):
        V = set(V)

        def misses(ordinary):
            count = 0
            for j in [0] if ordinary else [0, 1, 3]:
                qmax = 3 * n - 1 if ordinary else (n if j else 2 * n)
                for q in range(1, qmax + 1):
                    if ordinary and q in (n, 2 * n):
                        continue
                    for a in range(q):
                        if gcd(a, q) != 1:
                            continue
                        c, d = (a * j * n + 1, j * n * q) if j else (a, q)
                        if all(
                            n * min(c * v % d, -c * v % d) >= d + int(ordinary)
                            for v in V
                        ):
                            count += 1
            return count

        high = sum(1 for x in V if n < 2 * x <= 2 * n and x % 2)
        gaps = len({2 * i for i in range(1, n + 1)} - V)
        I, A = misses(False), misses(True)
        print(tag, n, len(V), max(V) <= 9 * n // 4, high, gaps, I, A)
        return I, A

    print("control n size fits upper-odds doubled-gaps indexed-misses ordinary-misses")
    for tag, (V, n) in CANONICAL_SETS.items():
        I, A = test(tag, n, V)
        if tag in ("EX_CONSEC_12", "EX_DOUBLES_12"):
            check(I == A == 0)
    test("1347", 5, [1, 3, 4, 7])
    check(test("n22", 22, [1, 4, 5, 6, 7, 16, 25, 29, *range(34, 48)])[0] == 0)
    for m in range(1, 5):
        test("3m", 3 * m, [*range(1, m), *range(4 * m + 1, 6 * m + 1)])
    tight = sorted((set(range(1, 74)) - {70, 72}) | {140, 144})
    check(test("sprint4", 74, tight)[1] == 0 and exact_p_N(tight, 74) == 0)
    I, A = test("doubled-minus-last", 22, range(2, 44, 2))
    check(I > 0 and A == 0)


if __name__ == "__main__":
    controls()
    families()
    replay()
