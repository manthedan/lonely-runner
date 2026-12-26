"""Exact checks for the P2 packing theorem. Run via reproduce.sh from the repo root."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, prod
from pathlib import Path
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import dist_to_int
from intervals import blocks

HERE = Path(__file__).resolve().parent
P = (3, 5, 7, 11, 13)


def check(ok, *details):
    if not ok:
        raise ValueError(details)


def high(n, q, x):
    return {v for v in (q-x, q, q+x, 2*q-x, 2*q, 2*q+x) if v <= 9*n//4}


def oracle_check(n, q, x):
    t = F(pow(x, -1, q), q)
    row = {v for v in range(1, 9*n//4+1) if dist_to_int(v*t) < F(1, n)}
    check(row == {x} | high(n, q, x), n, q, x)


def direct_prices(n):
    price = [0]
    for x in range(1, n//2+1):
        lo = n+x
        if x % 4 == 0:
            lo = max(lo, (9*n//4+x)//2)
        colors = [set(), set(), set()]
        counts = [0, 0, 0]
        terminal = set()
        size = 0
        for q in range(n+x+1, 2*n+1):
            if gcd(x, q) != 1:
                continue
            if n <= 16:
                oracle_check(n, q, x)
            h = high(n, q, x)
            check(h and min(h) > n, n, q, x)
            if q > 2*n-x:
                check(h.isdisjoint(terminal), n, q, x)
                terminal.update(h)
                size += 1
            if q > lo:
                c = (q//x) % 3
                check(h.isdisjoint(colors[c]), n, q, x)
                colors[c].update(h)
                counts[c] += 1
        price.append(max(size, *counts))
    return price


def capacity(price, a):
    # On each chain, greedily take the earliest eligible available vertex.
    total = 0
    for y in range(1, len(price), 2):
        x = y
        while x < len(price):
            if price[x] < a:
                total += 1
                x *= 4
            else:
                x *= 2
    return total


def maximizers(price, a):
    options = []
    for y in range(1, len(price), 2):
        x, eligible = y, []
        while x < len(price):
            if price[x] < a:
                eligible.append(x)
            x *= 2
        for k in range(len(eligible), -1, -1):
            part = [z for z in combinations(eligible, k) if all(2*x not in z for x in z)]
            if part:
                options.append(part)
                break
    for parts in product(*options):
        A = sorted(x for z in parts for x in z)
        check(len(A) == a, price, A)
        yield A


def pack(n, A, tested):
    rows = [(high(n, q, x), q, x) for q in range(n+1, 2*n+1)
            for x in A if q > n+x and gcd(q, x) == 1]
    used = set()
    count = 0
    for h, q, x in sorted(rows, key=lambda r: (len(r[0]), min(r[0]), r[1], r[2])):
        if h.isdisjoint(used):
            if (q, x) not in tested:
                oracle_check(n, q, x)
                tested.add((q, x))
            used.update(h)
            count += 1
    check(count >= len(A), n, A, count)
    return count


def small():
    ties = []
    for n in range(3, 160):
        price = direct_prices(n)
        for a in range(1, n//2+1):
            d = capacity(price, a)
            if d >= a:
                check(d == a, n, a, d)
                tested = set()
                sizes = [pack(n, A, tested) for A in maximizers(price, a)]
                ties.append((n, a, len(sizes), min(sizes)))
    expected = [(n, 7) for n in range(24, 31)] + [(n, 25) for n in range(144, 148)]
    check([(n, a) for n, a, _, _ in ties] == expected, ties)
    check(sum(k for _, _, k, _ in ties) == 104, ties)
    print("3..159 passed. All ties (n, a, sets, minimum packing found):", ties, flush=True)


def intervals():
    for n in range(160, 195):
        price = direct_prices(n)
        for t in range(n//2+1):
            check(500*capacity(price, t+1) <= 499*t, n, t)
    print("160..194 passed by direct counts.", flush=True)
    short = list(blocks(195, 5000, 10))
    check(len(short) == 34 and short[-1][1] == 5000, short)
    print("195..5000 passed in 34 blocks. Maximum occupied score:", max(i[3] for i in short), flush=True)
    # A complete rerun is required. The text file is only a regression check.
    if sys.argv[1:] == ["--python"]:
        data = list(blocks(5001, 199999999, 5))
        out = "".join(" ".join(map(str, z)) + "\n" for z in data)
        out += "PASS 5001 199999999 %d\n" % len(data)
    else:
        check(sys.argv[1:] in ([], ["--dp"]), sys.argv)
        source = "alternate.cpp" if sys.argv[1:] else "ranges.cpp"
        with tempfile.TemporaryDirectory() as tmp:
            dest = str(Path(tmp) / "ranges")
            subprocess.run([os.environ.get("CXX", "c++"), "-std=c++17", "-O3",
                            str(HERE.joinpath(source)), "-o", dest], check=True)
            out = subprocess.check_output([dest], text=True)
    check(out == (HERE / "ranges.txt").read_text(), "range transcript mismatch")
    lines = out.splitlines()
    check(len(lines) == 60 and lines[-1] == "PASS 5001 199999999 59", lines[-1])
    L = 5001
    scores = []
    for line in lines[:-1]:
        lo, hi, cap, score, at = map(int, line.split())
        check(lo == L and hi == min(199999999, L+L//5) and score < 0, line)
        check(0 <= at <= hi//2 and 0 < cap <= hi//2, line)
        scores.append(score)
        L = hi+1
    check(L == 200000000, L)
    print("5001..199999999 passed in 59 blocks. Maximum occupied score:", max(scores), flush=True)


def envelope(s: F) -> F:
    if s <= F(1, 4):
        return 2*s/3
    if s <= F(7, 24):
        return s/2 + F(1, 24)
    if s <= F(5, 16):
        return 2*s - F(19, 48)
    if s <= F(1, 3):
        return s - F(1, 12)
    if s <= F(1, 2):
        return s/2 + F(1, 12)
    return F(1, 3)


def patterns():
    pats = []
    delta = F(0)
    for bits in product([0, 1], repeat=len(P)):
        m = prod(p for p, bit in zip(P, bits) if bit)
        Q = 2*prod(P)//m
        phi = prod(p-1 for p, bit in zip(P, bits) if not bit)
        rho = F(2*phi, m*Q)
        b = F(m, prod(p-1 for p, bit in zip(P, bits) if bit))
        pats.append((rho, b))
        # Q times the cumulative discrepancy at integers, one full period.
        count = 0
        vals = [0]
        for t in range(1, Q+1):
            count += int(gcd(t, Q) == 1)
            vals.append(Q*count-phi*t)
        check(count == phi, Q)
        delta += F(max(vals)-min(vals)+phi, Q)
    check(delta < 108 and sum(rho for rho, _ in pats) == 1, delta)
    check(max(b for _, b in pats) == F(1001, 384), pats)
    corners = (F(1, 4), F(7, 24), F(5, 16), F(1, 3), F(1, 2))
    grid = {F(c, b) for c in corners for _, b in pats}
    beta, at = max((sum(rho*envelope(b*z) for rho, b in pats) * F(1, z), z) for z in grid)
    check(beta == F(2121793, 2402400) and beta < F(884, 1000), beta, at)
    print("32 patterns. Sum of discrepancy bounds:", delta, "envelope ratio:", beta, "at", at)


def moments():
    X, D, scale = 100000, 40000, 10**18
    primes = []
    sieve = bytearray(X+1)
    for p in range(2, X+1):
        if not sieve[p]:
            if p > 13:
                primes.append(p)
            for i in range(p*p, X+1, p):
                sieve[i] = 1
    # Directed products, G_1 down, G_2 up.
    lower = upper = scale
    for p in primes:
        h = p*(p-1)
        lower = lower*(h+1)//h
        k = h*(p-1)
        upper = (upper*(k+2*p-1)+k-1)//k
    u = F(1, X)
    v = F(upper, scale)/(1-2*u-u*u) - 2*F(lower, scale)*(1+u) + 1
    check(v < F(952, 10**6), v)
    stack = [(1, 0, F(1), F(1))]
    total, mass, terms = 0, 0, 0
    while stack:
        d, idx, a, b = stack.pop()
        if d > 1:
            c = a-2*b
            check(c >= 0, d, c)
            total += (scale*c.numerator+c.denominator-1)//c.denominator
            mass += (scale*c.numerator)//(d*c.denominator)
            terms += 1
        for j in range(idx, len(primes)):
            p = primes[j]
            if d*p > D:
                break
            stack.append((d*p, j+1, a*F(2*p-1, (p-1)**2), b*F(1, p-1)))
    check(F(total, scale) < F(723, 1000) and F(mass, scale) > F(9447, 10**7), total, mass)
    print("Euler upper bound:", v, "finite terms:", terms, "ceil sum, floor mass scaled by", scale, total, mass)


def tail():
    patterns()
    moments()
    first = P + (17, 19, 23)
    N0 = 200000000
    check(prod(first)*29 > 2*N0 and prod(F(p-1, p) for p in first) > F(8, 25), first)
    tau, S = F(27, 25), F(625, 4)
    V, T, C = F(952, 10**6), F(73, 10**7), F(723, 1000)
    check(V*S < 1 and V-F(9447, 10**7) == T and S*(tau-1)**2 == 1, V, T, S)
    main = F(884, 1000)*(tau+F(V, tau-1))
    tail_d = T*F(7, 3)*F(1001, 384)*(tau*S+F(1)/(tau-1))
    rounding = F(12*108, 8000000)*(1+S*C)
    discarded = F(125, 6*4**6)
    total = main+tail_d+rounding+discarded
    check(total < F(997, 1000), total)
    check(F(25, 2*isqrt(N0)) < F(1, 1000) and F(997, 999) < F(499, 500), N0)
    print("n >= 200000000 passed. Upper bound per nz:", total, "< 997/1000")


if __name__ == "__main__":
    small()
    intervals()
    tail()
    print("All integer ranges passed.")
