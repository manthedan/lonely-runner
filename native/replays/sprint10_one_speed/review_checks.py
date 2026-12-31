"""Independent exact checks for the one-grid calculation. Run from the project root."""
from collections import Counter
from fractions import Fraction as F
from math import ceil, floor, gcd, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import euler_phi, exact_p_N


def need(test, *data):
    if not test:
        raise ArithmeticError(data)


def divisors(a):
    return [d for d in range(1, a + 1) if a % d == 0]


def units(a):
    return [j for j in range(a) if gcd(j, a) == 1]


def gaps(n, m):
    # Reduced fractions sorted on [0,1], including both ends.
    ends = sorted([F(a, q) for q in range(1, m + 1) for a in units(q)] + [F(1)])
    for lo, hi in zip(ends, ends[1:]):
        a, q, b, v = lo.numerator, lo.denominator, hi.numerator, hi.denominator
        need(b*q-a*v == 1 and q+v > m)
        if q+v < n:
            yield lo+F(1, n*q), hi-F(1, n*v), a, q, b, v


def marked_gaps(n, m, A, B, counts):
    # Whole lifted intervals, then signed line coordinates. Account for repeated wraps.
    by_j = [F(0)]*A
    for lo, hi, a, q, b, v in gaps(n, m):
        for j in range(floor(A*lo-F(B, n))+1, ceil(A*hi+F(B, n))):
            x, y = A*b-j*v, q*j-A*a
            need((x*q+y*v, x*a+y*b, gcd(x, y)) == (A, j, gcd(A, j)))
            length = min(B, n*(A*hi-j)) - max(-B, n*(A*lo-j))
            need(length == min(B, F(n*x-A, v)) - max(-B, F(A-n*y, q)) > 0)
            by_j[j % A] += F(length, 2*B)
            counts['lines'] += 1
            counts['axis'] += int(x*y == 0)
            counts['negative'] += int(min(x, y) < 0)
            counts['outside'] += int(j < 0 or j >= A)
            counts['cutoff'] += int(n*gcd(A, j) == A+n*B)
    return by_j


def union_length(intervals):
    end = total = F(0)
    for left, right in sorted(intervals):
        if right > max(left, end):
            total += right-max(left, end)
            end = right
    return total


def primitive(n, m, D, beta):
    # Positive x suffices after averaging over inversion and both signs of j.
    E = floor(F(D+m*beta, n))
    loss = F(0)
    for y in units(D):
        intervals = []
        for e in range(-E, E+1):
            for i in range(1+(-e*y-1) % D, m+1, D):
                intervals.append((max(0, F(n*e-D, i)), min(beta, F(n*e+D, i))))
        loss += union_length(intervals)
    return 1 - F(loss, beta*euler_phi(D))


def compare(n, m, A, B, s, counts):
    need(gcd(A, B) == 1)
    raw = marked_gaps(n, m, A, B, counts)
    grid = [B*i for i in range(1, m+1)]
    p = exact_p_N(grid, n)
    measured = F(n, 2)*(p-exact_p_N(grid+[A], n))
    need(F(sum(raw), A) == measured, n, m, A, B)
    g, r = s*B, s*A
    if s > 1:
        scaled = [g*i for i in range(1, m+1)]
        need(F(n, 2)*(exact_p_N(scaled, n)-exact_p_N(scaled+[r], n)) == measured)
    # Elect only against these smaller speeds, including divisors of the common scale.
    rivals = sorted({z for z in (1, r//2, r//3, r//5, r-2, g) if 0 < z < r})
    winning = [all((j*v) % r for v in rivals) for j in range(r)]
    direct = sum(raw[B*j % A] for j in range(r) if winning[j])
    via_d = F(0)
    for d in divisors(A):
        D = A//d
        target = primitive(n, m, D, F(B, d))
        js = [j for j in range(A) if gcd(j, A) == d]
        need(len(js) == euler_phi(D))
        need(sum(raw[j] for j in js) == target*len(js), n, m, A, B, d)
        multiplicity = Counter(B*j % A for j in range(r) if gcd(j, A) == d and winning[j])
        need(len({multiplicity[j] for j in js}) == 1)
        via_d += target*sum(multiplicity.values())
        if D <= m and d >= B:
            need(target == 0)
        counts['blocks'] += 1
        counts['fractional elections'] += int(0 < sum(multiplicity.values()) < s*len(js))
    need(via_d == direct)
    counts['cases'] += 1
    return measured


def arithmetic_inputs():
    total = 0
    for q in range(1, 81):
        us = units(q)
        inv = {u: pow(u, -1, q) for u in us}
        signatures = Counter(((a+b) % q, (inv[a]+inv[b]) % q) for a in us for b in us)
        energy = sum(freq*freq for freq in signatures.values())
        # Count c satisfying st(2c+s+t)=0, dropping the four unit requirements.
        relaxed = 0
        for s in range(q):
            for t in range(q):
                g = gcd(2*s*t, q)
                if (s*t*(s+t)) % g == 0:
                    relaxed += g
                need(g <= 2*gcd(s, q)*gcd(t, q))
        need(energy <= relaxed <= 2*(q*len(divisors(q)))**2)
        for h in range(q):
            need(len({(h*inv[z]) % q for z in us})*gcd(h, q) >= len(us))
        total += energy
    print('Orbit and additive/inverse energy q=1..80, total quadruples', total)
    num = 0
    for D in range(1, 32):
        for j in units(D):
            h = F(pow(j, -1, D), D)
            for n in (5, 12, 37):
                lam = F(D, n)
                for x in (F(1, 19), F(7, 3), F(15)):
                    u = h+F(1, lam*x)
                    a = F(11, 12)*x
                    for e, k in ((-3, 1), (0, 1), (2, -1), (1, 0)):
                        i = D*(k-e*h)
                        ell = F(i*j+e, D)
                        need(i.denominator == ell.denominator == 1)
                        X, Z = F(e, x)+lam*(k-e*u), x*(k-e*u)
                        need((X, Z) == (F(i, n), n*(F(i*(j+F(x, n)), D)-ell)))
                        X0, Z0 = F(e, a)+lam*(k-e*u), a*(k-e*u)
                        need((X, Z) == (F(a, x)*X0+lam*(F(1, a)-F(1, x))*Z0, F(x, a)*Z0))
                        num += 1
    print('Inverse shear, signed vectors and frozen-scale matrices', num)


def frozen_widths():
    # Near zero the upper right entry can stay macroscopic for width eps^2 beta^2/H.
    cases = 0
    rejected = 0
    for lam in (F(1, 2**120), F(1, 7), F(3), F(100), F(2**120)):
        for beta in (F(1, 2**80), F(1, 5), F(1), F(2**80)):
            H = lam+beta
            for eps in (F(1, 2), F(1, 16), F(1, 2**24)):
                a = eps*beta
                old = a+F(eps**2*beta**2, H)
                rejected += int(lam*abs(F(1, a)-F(1, old)) > eps)
                w = F(eps**3*beta**2, H)
                steps = ceil(F((1-eps)*beta, w))
                width = F((1-eps)*beta, steps)
                for b in (a, beta-width):
                    for sign in (-1, 1):
                        y, x = sign*b, sign*(b+width)
                        need(abs(F(y, x)-1) <= eps and abs(F(x, y)-1) <= eps)
                        need(lam*abs(F(1, x)-F(1, y)) <= eps)
                        length = abs(F(1, lam*x)-F(1, lam*y))
                        need(length >= F(width, lam*beta**2) >= F(eps**3, 2*lam*H))
                        cases += 1
    need(rejected > 0)
    print('Frozen intervals', cases, 'negative controls rejecting larger width', rejected)


def cutoffs():
    Q, R = F(1, 4), F(2, 5)
    def W(c, z):
        w = F(c-z*Q, R)
        left, right = F(c-w, Q), F(z-c, R)
        need(right-left == F(c*(1-Q-R), Q*R))
        return F(max(0, min(1-c, right)-max(c-1, left)), 2*(1-c))
    for k in (6, 12, 60, 256):
        t = F(1, 2**k)
        for z in (R, F(R, 2), -F(R, 2)):
            need(W(t, z) == F(t*(1-Q-R), 2*(1-t)*Q*R))
        need(W(t, -R) == W(t, 2*R) == W(1-t, F(1, 2)) == 0)
        need(W(1-t, 1) == W(1-t, 2) == 1)
    print('Small-c and large-c paths including exceptional equalities passed through 2^-256')
    for A in (5, 8, 15, 19, 30):
        n = 2*A
        vals = [F(n, 2)*(exact_p_N(range(1, m+1), n)-exact_p_N(list(range(1, m+1))+[A], n))
                for m in (A-1, A)]
        need(vals == [F(euler_phi(A), A), 0])
    need(primitive(8, 3, 4, F(1, 2)) == 1 and primitive(8, 4, 4, F(1, 2)) == 0)
    print('Exact d=S=2 at N=A=8, B=1, conditional overlaps m=3,4 are 1 and 0')
    # B=2, A=1 gives a bounded D tending to zero in N-units.
    for n in (16, 64, 512, 4096):
        need(primitive(n, n//2, 1, F(2)) == F(1, 2)-F(1, n))


def envelope():
    # Every prime-power question at d<=M must be decidable modulo J.
    checks = 0
    for M in (2, 3, 5, 9, 16):
        J = lcm(*range(1, M+1))**2
        primes = [p for p in range(2, M+1) if euler_phi(p) == p-1]
        for A in range(1, 513):
            a = A % J
            tail = F(euler_phi(A), A)
            for p in primes:
                if A % p == 0:
                    tail *= F(p, p-1)
            for d in range(1, M+1):
                need((A % d == 0) == (a % d == 0))
                if a % d:
                    continue
                coef = F(1, d)
                for p in primes:
                    need(J % (p*d) == 0)
                    if (a//d) % p == 0:
                        coef *= F(p-1, p)
                need(coef*tail == F(euler_phi(A//d), A))
                checks += 1
    print('Compact residue factorization checks', checks)
    for p in (5, 11, 37, 101, 521, 1009):
        A = 2*p
        vals = []
        for n in (A, A-2):
            m = n//2
            cond = {d: primitive(n, m, A//d, F(1, d)) for d in divisors(A)}
            need(cond[2] == int(n < A))
            total = sum(F(euler_phi(A//d), A)*value for d, value in cond.items())
            vals.append(total)
        loss = sum(min(1, F(2, i)) for i in range(1, p, 2))
        need(vals[0] == F(p-1, 4*p) and vals[1] == F(3*(p-1), 4*p)-F(loss, 2*p))
        if p in (11, 101, 1009):
            print('A=2p, p', p, 'floor(1000 P) at N=A and N=A-2', *[floor(1000*v) for v in vals])


def obstructions():
    for A in (521, 1001, 1147):
        n, m = A-1, (A-1)//2
        need(not any(m < d <= n for d in divisors(A)))
        score = F(euler_phi(A)-sum(1+F(1, i) for i in range(1, m+1) if gcd(i, A) == 1), A)
        value = sum(F(euler_phi(A//d), A)*primitive(n, m, A//d, F(1, d)) for d in divisors(A))
        p = 1-sum(F(2*euler_phi(q), n*q) for q in range(1, m+1))
        need(score == value and (score > p) == (A != 1001))
        print('No divisor in (m,N], A', A, 'N', n, 'floor(1000 P)', floor(1000*score),
              'floor(1000 p)', floor(1000*p))
    A = 17*19*23
    n = A//2
    m = n//2
    need(all(A//d <= m for d in divisors(A) if d > 1))
    need(sum(euler_phi(A//d) for d in divisors(A) if d*n <= A+n) == euler_phi(A))
    print('Nonunits blocked at A', A, 'N', n, 'weight surviving gcd cutoff', F(euler_phi(A), A))


def race_checks():
    for n in (6, 8, 10, 12, 16, 20, 24, 32):
        m, b = n//2, n//2-1
        first = [(lo, hi) for lo, hi, *_ in gaps(n, m)]
        second = [(lo, hi) for lo, hi, *_ in gaps(n, b)]
        p = exact_p_N(range(1, m+1), n)
        q = exact_p_N(range(1, b+1), n)
        need(sum(hi-lo for lo, hi in first) == p and sum(hi-lo for lo, hi in second) == q)
        def antiderivative(x):
            y = x-floor(x)
            return floor(x)*q+sum(max(0, min(y, hi)-lo) for lo, hi in second)
        for L in (n*lcm(*range(1, m+1)), n**4):
            joint = F(sum(antiderivative(L*hi)-antiderivative(L*lo) for lo, hi in first), L)
            need(joint > 0)
            if L == n**4:
                need(abs(joint-p*q) <= F(len(first), L))
            else:
                need(joint == p*q)
        need(exact_p_N(range(1, n), n) == 0)
        need(all(min(i, n-i) >= 1 for i in range(1, n)))
        hit = sum(F(euler_phi(r), r)*primitive(n, m, r, F(1)) for r in range(m+1, n))
        mean = F(2*hit, n*p)
        need(mean >= 1)
        if n in (6, 12, 24, 32):
            print('N', n, 'ladder floor(1000 E[X|U])', floor(1000*mean),
                  'lcm-grid floor(1000 E[X|U])', floor(1000*(1-q)))
    print('Ladder, lcm and polynomial scales checked at 8 even N')


def main():
    counts = Counter()
    for n in (5, 7, 8, 10, 13, 16):
        for m in sorted({1, n//3, n//2, 3*n//4, n-2, n-1}):
            for A, B in [(1, 1), (1, 2*n+1), (2, 3), (3, 2), (4, 1), (8, 1), (11, 4),
                         (12, 5), (15, 2), (24, 7), (30, 11), (n*n, 1), (n*n+1, n)]:
                compare(n, m, A, B, 1, counts)
    for A, B, s in ((4, 3, 6), (8, 1, 10), (9, 2, 3), (15, 2, 6), (1, 7, 4), (30, 1, 6)):
        for m in (1, 4, 7):
            compare(10, m, A, B, s, counts)
    need(all(counts[key] for key in ('negative', 'axis', 'outside', 'cutoff', 'fractional elections')))
    print('Oracle, signed Farey and inverse-coordinate checks', dict(sorted(counts.items())))
    arithmetic_inputs()
    frozen_widths()
    cutoffs()
    envelope()
    obstructions()
    race_checks()


if True:
    main()
