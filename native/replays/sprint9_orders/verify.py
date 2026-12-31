"""Finite controls only. Run from the pinned export with python3 -OB /path/to/verify.py."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import factorial, gcd, lcm, prod, isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import (CANONICAL_SETS, euler_phi, exact_p_N, exact_L, verify_239_240_exact,
                    verify_f_kill_mass, verify_g2_barrier_exact)


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def norm(x):
    t = x % 1
    return min(t, 1-t)


def primes(n):
    return [j for j in range(2, n+1) if all(j % p for p in range(2, isqrt(j)+1))]


def controls():
    check(verify_239_240_exact() and verify_f_kill_mass() and verify_g2_barrier_exact(), "barriers")
    rows = list(CANONICAL_SETS.values()) + [([1, 3, 4, 7], 5)]
    zero = sum(exact_p_N(v, n) == 0 for v, n in rows)
    ladder = [6*j for j in range(1, 12)]
    best, t = exact_L(ladder)
    check(best == F(1, 12) and exact_p_N(ladder, 12) == 0 and
          min(norm(w*t) for w in ladder) == best, "ties matter")
    print("oracle sets", len(rows), "zero strict length", zero, "dilated ladder", best, "at", t)


def projected_units():
    total = shared = collapsed = 0
    for G in (1, 4, 6, 12, 18, 30):
        for r in range(2, 20):
            m = r*G
            units = [k for k in range(m) if gcd(k, m) == 1]
            for v in sorted(set(range(1, 28)) | {m, m//2, 2*m, 3*m+1}):
                a, q = v//gcd(v, G), G//gcd(v, G)
                d = gcd(a, r)
                b = r*q//d
                check(b == m//gcd(v, m), "reduction")
                check((b == 1) == (q == 1 and a % r == 0), "central order")
                counts = Counter((v*k % m)//(m//b) for k in units)
                check(len(counts) == euler_phi(b) and len(set(counts.values())) == 1
                      and all(gcd(j, b) == 1 for j in counts), "noncoprime projection")
                total += 1
                shared += gcd(r, G) > 1 and gcd(r, q) > 1 and b > 1
                collapsed += b == 1
    print("unit projections", total, "shared primes in r,G,q", shared, "central", collapsed)


def antiderivative(t, rho):
    j = (t+rho)//1
    return 2*rho*j + min(2*rho, t+rho-j)


def displaced_hit(u, x, rho):
    if not x:
        return F(int(norm(u) <= rho))
    return (antiderivative(u+x, rho)-antiderivative(u-x, rho))*F(1, 2*x)


def grid():
    cases = ties = sharp = 0
    rho = F(1, 12)
    for b in range(2, 40):
        for e in range(1, b+1):
            if b % e:
                continue
            for shift in (F(0), rho, F(1, 2), F(1, b)-rho):
                centers = [F(j, b)+shift for j in range(0, b, e)]
                for x in (F(0), F(1, 24), F(1, 3), F(5, 4)):
                    mass = sum(displaced_hit(u, x, rho) for u in centers)*F(1, b)
                    error = abs(mass - 2*rho*F(1, e))
                    bound = F(1, b) if not x else min(F(1, b), rho*F(1, b*x))
                    check(error <= bound, "endpoint or period bound")
                    cases += 1
                    sharp += error == bound
                    if not x:
                        ties += sum(norm(u) == rho for u in centers)
    check(sharp and ties, "must exercise endpoints")
    print("weighted grid checks", cases, "closed endpoint incidences", ties, "sharp bounds", sharp)


def normalize():
    G0 = 32*81*5*7
    X = [G0*i for i in range(1, 19)]
    M = max(X)
    V = X + [G0//q for q in (2, 3, 4, 9, 8, 27, 16, 81, 32, 5, 7)] + [2*M]
    G = G0
    history = [G]
    while True:
        qlist = [G//gcd(G, v) for v in V if v <= 2*M and 1 < G//gcd(G, v) <= 3]
        if len(qlist) <= 1:
            break
        G //= lcm(*qlist)
        history.append(G)
    labels = [v for v in V if v <= 2*M and not v % G]
    U = labels + [G0//5]
    check(gcd(*labels) == G and G == 70 and gcd(*U) == 14 and 2*M in labels, "primitive union")
    Y = {v//G for v in labels}
    A = {v//gcd(*U) for v in U}
    demanded = {r for r in range(1, 31) if any(y % r == 0 for y in Y)}
    preserved = {r for r in range(1, 31) if any(y % r == 0 for y in A)}
    check(demanded < preserved, "direction after enlargement")
    print("gcd history", history, "larger gcd-normalized list", gcd(*U), "orders", len(demanded), "to", len(preserved))


def nested():
    n, G, r = 30, 6, 24
    X = [G*j for j in range(1, 21)]
    M = max(X)
    rho, h = F(1, 29), F(1, 86400)
    check(n*M*h < F(1, 20) and F(1, r)-M*h > rho, "seed slack")
    middle = [G*r*j for j in (*range(80, 87), 299)]
    check(min(middle) > 8*M and max(middle)*h < F(1, 2), "outside cutoff")
    small = [displaced_hit(F(0), v*h, rho) for v in middle]
    check(all(z == rho*F(1, h*v) for z, v in zip(small, middle)), "central probability")
    for v in middle:
        for sign in (-1, 1):
            y = sign*rho*F(1, v)
            check([u for u in middle if norm(u*y) <= rho] == [u for u in middle if u <= v],
                  "nested closed boundaries")
    check(sum(small) > 1 and max(small) < F(1, 3), "sum loses union")
    for j in (300, 600):
        check(displaced_hit(F(0), G*r*j*h, rho) == 2*rho, "complete periods")
    print("central rows", len(middle), "union", max(small), "sum > 1", sum(small) > 1,
          "at half-width 1/2", 2*rho)


def margin():
    n, k, p, g, v, J = 100, 13, 3, 12, 24, 1
    eta, delta = F(1, 16), F(1, 1024)
    guard = (1+eta*F(1, 8))*F(1, n)
    target = (1+delta)*F(1, n)
    s = (1 + p*(guard + delta*F(1, 2*n)))*F(1, k*v)
    center = (k*s+F(J, g))*F(1, p)
    old = norm(v*center-eta*F(1, 8*n))
    new = norm(v*center-eta*F(1, 16*n))
    check(norm(v*center) > guard and F(1, n) < old < target < new, "moving cutoff")
    print("moving grid n*distance old,target,new", n*old, n*target, n*new)


def band_split():
    # n=2^12, alpha=1/12, n^(1-2 alpha)=1024, n^(3 alpha)=8.
    n = 4096
    big = [p for p in primes(n) if p > 8]
    regular = {r for p in big for r in range(p, n+1, p)}
    base = factorial(8)**4
    for a in (base, base*11*13*19*29):
        band = {r for r in range(1, n+1) if gcd(a, r) >= 1024}
        factors = [p for p in big if a % p == 0]
        paid = {r for p in factors for r in range(p, n+1, p)}
        check(band & regular <= paid, "large factor forced")
        check(all(a % p == 0 for r in band & regular for p in big if r % p == 0),
              "all large primes divide a")
        check(len(paid) <= sum(n//p for p in factors), "union count")
        if not factors:
            check(band and not band & regular, "discard is real")
        else:
            check(band & regular, "nontrivial retained case")
        print("large primes of a", factors, "band", len(band), "regular band", len(band & regular),
              "charged union", len(paid))
    # Products of k large factors with a short cofactor are uniquely readable.
    k, B = 3, 256
    N = B**k
    ps = [p for p in primes(B) if p**(4*k) >= B**(4*k-1)]
    a = factorial(B)**(k+1)
    seen = set()
    for factors in combinations(ps, k):
        t = prod(factors)
        for u in range(N//t//2+1, N//t+1):
            r = t*u
            check(2*r > N and r <= N and a % r == 0 and u < min(ps) and r not in seen,
                  "smooth product witness")
            seen.add(r)
    check(len(seen) > 0, "nonempty witness")
    print("distinct smooth witnesses", len(seen), "at N", N, "primes in slice", len(ps))


def weighted_least():
    masks = cases = strict = 0
    for V, n in list(CANONICAL_SETS.values()) + [([1, 3, 4, 7], 5)]:
        for v in V:
            den = {v//gcd(u, v) for u in V if u < v and v//gcd(u, v) <= 5}
            D = lcm(*den)
            check(v % D == 0, "least-hit frequency")
            allowed = {j for j in range(D) if all(j % d for d in den)}
            masks += 1
            for j in range(v):
                for sign in (-1, 0, 1):
                    t = F(n*j+sign, n*v)
                    if j % D not in allowed:
                        check(any(norm(u*t) < F(1, n) for u in V if u < v), "slower strict hit")
                        strict += 1
                    else:
                        check(norm((v//D)*t-F(j % D, D)) <= F(1, D*n), "translated arc")
            for r, p in ((14, 7), (21, 7), (22, 11)):
                for G in (1, 7, 12, 77):
                    a = v//gcd(v, G)
                    q = G//gcd(v, G)
                    if a % p == 0:
                        continue
                    A = v//gcd(v, r*G)
                    b = r*G//gcd(v, r*G)
                    bp = r*G//gcd(v//D, r*G)
                    check(bp == b*D//gcd(A, D) and bp % p == 0 and bp//p >= q,
                          "prime in lifted grid")
                    check(euler_phi(bp) >= (p-1)*euler_phi(bp//p), "prime denominator")
                    cases += 1
    print("least-hit masks", masks, "strict slower contacts", strict, "lifted prime tests", cases)


def top_edge():
    checks = 0
    for n in (12, 23, 30, 44, 61, 97):
        rho = F(1, n)
        for b in range(2, n):
            for x in (rho, rho*F(2, 3), rho*F(1, 100)):
                observed = sum(displaced_hit(F(j, b), x, rho)
                               for j in range(b) if gcd(j, b) == 1)*F(1, euler_phi(b))
                expected = max(0, 1 - (F(1, b) - rho)*F(1, x))*F(1, euler_phi(b))
                check(observed == expected and observed <= F(b, n*euler_phi(b)), "top edge")
                checks += 1
    m, p = 6, 101
    r = m*p
    n = r+1
    mass = sum(displaced_hit(F(j, r), F(1, n), F(1, n)) for j in range(r)
               if gcd(j, r) == 1)*F(1, euler_phi(r))
    check(n*mass > 2, "no universal small-width baseline for m=6")
    print("upper edge checks", checks, "m=6 p=101 n*cost", n*mass)


def partial_sieve():
    total = newzero = shared = 0
    for G in (12, 35, 77, 105):
        for r in range(2, 15):
            for Z in (2, 5):
                gs = prod(p for p in primes(Z) if G % p == 0)
                m = r*G
                admitted = [u for u in range(m) if gcd(u, r*gs) == 1]
                candidates = {G, 2*G, r*G, r, 2*r, 3*r, 5*r, 7*r, r+1, 2*r+1}
                for v in sorted(candidates):
                    a, q = v//gcd(v, G), G//gcd(v, G)
                    b = r*q//gcd(a, r)
                    if b == 1:
                        continue
                    hist = Counter((v*k % m)//(m//b) for k in admitted)
                    check(set(hist) == {j for j in range(b) if gcd(j, gcd(b, r*gs)) == 1}
                          and len(set(hist.values())) == 1, "partial sieve projection")
                    possible = a % r == 0 and gcd(q, gs) == 1
                    check(F(hist[0], len(admitted)) == (F(1, q) if possible else 0),
                          "central mass after partial sieve")
                    total += 1
                    newzero += possible
                    shared += gcd(q, r) > 1
    check(newzero > 0, "exercise added zeros")
    print("partial sieve projections", total, "nonunit central cases", newzero, "shared", shared)


def divisor_records():
    for a in (101*420, 211*720, 65536*3, 11*13*17*19):
        s, n = 1000, 5000
        U = a//s
        small = [p for p in primes(U) if a % p == 0]
        records = set()
        for r in range(s, n+1):
            if a % r:
                continue
            u = a//r
            record = []
            recovered = a
            for p in small:
                t, w = u, 0
                while t % p == 0:
                    t //= p
                    w += 1
                if r % p == 0:
                    record.append((p, w))
                    recovered //= p**w
                else:
                    while recovered % p == 0:
                        recovered //= p
            check(recovered == r and tuple(record) not in records, "unique fan record")
            records.add(tuple(record))
        check(len(records) > 1, "exercise divisors")
        print("fan numerator", a, "cofactor bound", U, "distinct records", len(records))


if __name__ == "__main__":
    controls()
    projected_units()
    grid()
    normalize()
    nested()
    margin()
    band_split()
    weighted_least()
    top_edge()
    partial_sieve()
    divisor_records()
print("This run replays the order reviewer's finite checks: unit projections, closed grid endpoint counts, the gcd history")
print("of the normalization in blueprint Step 2, nested central hits and band splits. Some lines test the reviewer's supplementary notes.")
print('It does not check any asymptotic step of the order theorem.')
