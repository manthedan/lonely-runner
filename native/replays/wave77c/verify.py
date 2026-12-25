"""Wave 77C. Exact finite screen and regression checks for the analytic proof."""
from fractions import Fraction as F
from functools import reduce
from pathlib import Path
import sys

try:
    import oracle
except ModuleNotFoundError as error:
    if error.name != "oracle":
        raise
    sys.path.insert(0, str(Path(__file__).parents[2]))
    import oracle


def check(value, *context):
    if not value:
        raise ArithmeticError(context)


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def ceildiv(a, b):
    return (a + b - 1) // b


def hit(a, Q, N):
    return N * (a % Q) < Q or N * (Q - a % Q) <= Q


def controls():
    check(oracle.verify_239_240_exact(), "239/240")
    check(oracle.verify_g2_barrier_exact(), "G2")
    check(oracle.verify_f_kill_mass(), "F")
    check(oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5), "coprime")
    for name, (V, _) in oracle.CANONICAL_SETS.items():
        best, t = oracle.exact_L(V)
        check(best == min(oracle.dist_to_int(t*v) for v in V), name)
        if reduce(gcd, V) == 1 and any(
                2*sum(v % q == 0 for v in V) > len(V) for q in range(2, 11)):
            check(best > F(1, len(V)+1), name)
    V = [1, 2, 3, 4, 6, 9]
    A = [0, 1, 1, 1, 1, 0]
    shifted = max(min(oracle.dist_to_int(F(v*a, 2*d)+F(e, 2)) for v, e in zip(V, A))
                  for d in {u+v for u in V for v in V} for a in range(2*d))
    check(shifted == F(3, 22) < F(1, 7) < oracle.exact_L(V)[0] == F(1, 5), V)
    return len(oracle.CANONICAL_SETS)


def screen():
    extras = {(1, 3, 4, 7), (1, 3, 4, 5, 9), (1, 2, 3, 4, 5, 7, 12),
              (1, 4, 5, 6, 7, 11, 13)}
    counts = []
    for k in range(1, 9):
        N = k + 1
        rows = sorted({sum(1 << (v-1) for v in range(1, 41)
                           if N*min(a*v % b, -a*v % b) <= b)
                       for b in range(2, 81) for a in range(1, b//2+1)},
                      key=lambda r: (bin(r).count("1"), r))
        rows = [r for i, r in enumerate(rows) if not any(c & r == c for c in rows[:i])]
        cols = [sum(1 << i for i, r in enumerate(rows) if r >> v & 1) for v in range(40)]
        leaves = []

        def visit(unhit, available, speeds):
            if not unhit:
                check(len(speeds) == k, k, speeds)
                leaves.append(tuple(sorted(speeds)))
                return
            if len(speeds) == k:
                return
            choices = available & rows[(unhit & -unhit).bit_length()-1]
            while choices:
                bit = choices & -choices
                choices ^= bit
                available ^= bit
                v = bit.bit_length()
                visit(unhit & ~cols[v-1], available, speeds + (v,))

        visit((1 << len(rows))-1, (1 << 40)-1, ())
        check(len(leaves) == len(set(leaves)), k)
        counts.append(len(leaves))
        primitive = {V for V in leaves if reduce(gcd, V) == 1}
        check(primitive == {tuple(range(1, N))} | {V for V in extras if len(V) == k}, k)
        for V in primitive:
            check(oracle.exact_L(V)[0] == F(1, N), V)
            for q in range(2, 11):
                check(2*sum(v % q == 0 for v in V) <= k, V, q)
    check(counts == [40, 20, 13, 15, 12, 6, 11, 5], counts)
    return counts


def fibers():
    # All maximal oriented intervals and all unit multipliers, with repetitions.
    # State records union of hits and gcd of speeds together with q.
    cases = 0
    for q in range(2, 11):
        divisors = [d for d in range(2, q+1) if q % d == 0]
        primes = [p for p in divisors if all(p % j for j in range(2, p))]
        for N in range(4, 2*q+3):
            c = {d: ceildiv(2*d, N) for d in divisors}
            b = {d: ceildiv(d, c[d]) for d in divisors}
            p = min(primes, key=b.get)
            tau = min(b[q], b[p]+1)
            masks = {(sum(1 << i for i in range(q) if (i*u-j) % d < c[d]), q//d)
                     for d in divisors for u in range(1, d) if gcd(u, d) == 1
                     for j in range(d)}
            states = {(0, q)}
            for m in range(1, tau+1):
                states = {(s | x, gcd(g, f)) for s, g in states for x, f in masks}
                check((((1 << q)-1, 1) in states) == (m == tau), q, N, m)
            if N >= 2*q:
                check(tau == (q if q in primes else min(primes)+1), q, N)
            # Realize the optimum at a rational base s=1/H, using a fine grid.
            d = q if tau == b[q] else p
            H = 4*N*q
            speeds = [q//d + q*((-(2*i*c[d]+c[d]-1)*(H//(2*d))) % H + i*H)
                      for i in range(b[d])]
            if d != q:
                speeds.append(1)
            check(len(set(speeds)) == tau and reduce(gcd, speeds, q) == 1, q, N)
            for j in range(q):
                check(min(oracle.dist_to_int(F(v*(1+j*H), q*H)) for v in speeds) < F(1, N),
                      q, N, j)
            cases += 1
    return cases


def windows():
    for m in range(3, 33):
        D, N = (m+2)*(m+1)**2, 2*m+2
        s = F(1, m+2)
        check(s-F(m+1, 2*D) > F(1, N), m)
        check(F(1, m)-F(1, 2*m)-F(m+1, 4*D) > F(1, N), m)
        U = []
        for i in range(m):
            e = min(range(m+2), key=lambda t: oracle.dist_to_int(F(1+m*t, m*(m+2))+F(i, m)))
            v = 1+m*(D*i+e)
            check(oracle.dist_to_int(F(v, m)*(s+i)) <= F(1, 2*m+4), m, i)
            U.append(v)
        V = U + [m*a for a in range(1, m+2)]
        check(len(set(V)) == N-1 and reduce(gcd, V) == 1, m)
        t = F(s+F(1, m*D)+1, m)
        check(min(oracle.dist_to_int(t*v) for v in V) > F(1, N), m)
    return 30


def shells():
    counts = [0, 0, 0]
    for p, limit in ((2, 7), (3, 4), (5, 3), (7, 2), (11, 2), (13, 1)):
        for s in range(1, limit+1):
            B = p**s
            for N in range(B+1, p*B+1):
                for d in range(s+3):
                    q = p**d
                    Q = p*q
                    if N == p*B:
                        probability = (F(0) if q < B else F(1, (p-1)*B) if q == B else F(2, N))
                        check(probability <= F(2, N), p, q, N)
                    else:
                        hits = Q//N - q//N
                        probability = F(2*hits, (p-1)*q)
                        if N >= (p-1)*B+2:
                            check(B*hits <= q, p, N, q)
                    if Q <= 500:
                        actual = sum(hit(j, Q, N) for j in range(1, Q) if j % p)
                        check(probability == F(actual, (p-1)*q), p, N, d)
                    counts[0] += 1
                if (p-1)*B+2 <= N < p*B:
                    U = [a for a in range(1, p*B//2+1) if a % p]
                    V = U + [B*(1+i*p*(N-1)) for i in range(N-1-len(U))]
                    check(len(U)*2 == (p-1)*B <= N-2 and len(set(V)) == N-1, p, N)
                    check(all(N*min(v % (N-1), -v % (N-1)) > N-1 for v in V), p, N)
                    # Inverse representatives run through every class up to sign.
                    check({a for v in U for a in (pow(v, -1, p*B), -pow(v, -1, p*B) % (p*B))}
                          == {j for j in range(p*B) if j % p}, p, N)
                    counts[1] += 1
            # Conditional means for a fixed oriented class, including repeated residues.
            D = p*B
            if D > 100:
                continue
            for N in {B+1, p*B-1, (p-1)*B+1}:
                for d in range(1, s+2):
                    q = p**d
                    for a in range(1, D):
                        if a % p == 0:
                            continue
                        prev = F(0)
                        for i in range(min(s, 3)):
                            l = p**i
                            Q = p*l*q
                            u = 2*p+1
                            vals = range(a, max(Q, D), D)
                            val = F(l*sum(hit(j*u, Q, N) for j in vals), len(vals))
                            z = Q//N
                            predicted = F(B, q)*sum((j-a*u) % D == 0 for j in range(-z, z+1))
                            check(val == predicted and val >= prev, p, N, d, i, a)
                            if Q == D:
                                check(prev == 0 and val in (0, l), p, N, d, i)
                            prev = val
                            counts[2] += 1
    return counts


def frac(x):
    return x - x.numerator//x.denominator


def covers():
    # Two-shell covers with repeated entries as well as examples with no entry.
    for s in range(4, 9):
        B = 2**s
        N = 4*B//3
        positions = list(range(0, B//2+1, 2)) + list(range(B//2+1, B, 2))
        units = [pow(3, -j, 4*B) for j in positions]
        for count in {0, (N-2)//2-len(units)}:
            U = units + [2+4*i*B for i in range(count)]
            g = F(N, 2)-len(U)
            alpha = F(B, N)
            z = {0: F(len(units), B), -1: F(2*count, B)}
            X = [sum(z[r]*frac(alpha*F(2**i, 2**(-r))) for r in z) for i in range(3)]
            S = z[0]
            check(S >= F(1, 8*(B//4)) and sum(z.values()) <= 10*S, B)
            for i in (0, 1):
                l = 2**i
                Q = 2*B*l
                hits = [sum(hit(a*v, Q, N) for v in U) for a in range(1, Q, 2)]
                check(min(hits) >= 1, B, count)
                surplus = F(l, 2)*(F(sum(hits), len(hits))-1)
                check(surplus == X[i]-X[i+1]-F(l, N)*g, B, i)
                check(surplus >= (F(0) if not i else F(z[-1], 2)), B, i)
                Y = sum(z[r]*int(2*frac(alpha*F(l, 2**(-r)))) for r in z)
                check(Y == 2*X[i]-X[i+1], B, i)
    return 5


def series():
    # Integer upper choice of n. Check the disk estimates and exact product identity.
    cases = 0
    for p in (2, 3, 5, 7, 13, 37):
        for u in (1, 2, 4):
            h = F(1, 8*u)
            n = 16*u*(24*p).bit_length()
            eta = F(1, 64**n)
            check((1-h/2)**n*24*p <= 1 and eta*24**(n-1) <= F(1, 64), p, u)
            check((p*(1-2*h))**2 >= p, p, u)
            weights = {-4: F(1, 5), -1: F(1, 4), 0: F(1, 2), 2: F(1, 3)}
            digits = [(i*i+1) % p - (i**3 % p) for i in range(12)]
            for i in (0, 1, n//2, n-2, n-1):
                x = 1-2*h+F(i, n-1)*h
                y = F(4*x-1, 3)
                check(abs(F(-1-3*y, 3+y)) <= 1-h/2, p, i)
                for j in (0, n//2, n-1):
                    v = F(4*(1-2*h+F(j, n-1)*h)-1, 3)
                    check(abs(F(y-v, 1-v*y)) >= F(abs(i-j), 4*(n-1)), p, i, j)
                coeff = sum(x**j*value for j, value in enumerate(digits))
                kernel = sum(x**(-r)*v for r, v in weights.items())
                product = sum(x**i*sum(v*digits[i+r] for r, v in weights.items()
                                         if 0 <= i+r < len(digits))
                              for i in range(-max(weights), len(digits)-min(weights)))
                check(kernel >= F(1, 2) and coeff*kernel == product, p, i)
                cases += 1
    return cases


if __name__ == "__main__":
    print("Canonical controls", controls())
    print("Covering leaves", screen())
    print("Primitive thresholds", fibers())
    print("Blocked centers with strict witnesses", windows())
    print("Shell rows, sharp families, conditional counts", shells())
    print("Two-shell scales", covers())
    print("Series checks", series())
