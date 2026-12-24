"""Exact Wave 68E replay. Only the dense finite theorem relies on enumeration."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path
import sys


def require(ok, *data):
    if not ok:
        raise ValueError(data)


def core(v):
    for p in (2, 3, 5, 7):
        while v % p == 0:
            v //= p
    return v


def signed_rows(V, q):
    z = [0] * q
    for v in V:
        z[v % q] += 1
        z[-v % q] += 1
    R = [z[2*h % q] - 1 + (z[2*h % q] == 0) - (z[h] == 0) for h in range(q)]
    require(sum(R) == 2*len(V) - q and min(R) >= -1, V, q)
    return z, R


def windows():
    # Use d=1/12 to check the local sign implication, independent of the
    # asymptotic size of d in the theorem. Test whole closed intervals.
    checked = 0
    for n in (160, 203, 255):
        for q in (2*n-1, 2*n+1):
            for V in (range(1, n, 3), range(n, 3*n, 4), range(2, 3*n, 6)):
                U = [v for v in V if v % q]
                z, R = signed_rows(U, q)
                for h, loss in enumerate(R):
                    u = 2*h % q
                    if loss >= 0 or gcd(h, q) > 1 or 6*min(u, q-u) <= n:
                        continue
                    require(z[h] == 0 and z[u] <= 1, q, h)
                    sign = -1 if any(-v % q == u for v in U) else 1
                    a = pow(h, -1, q)
                    for v in U:
                        left, right = sorted(v*(12*n*a + sign*x) for x in (1, 2))
                        period = 12*n*q
                        base = left // period * period
                        require(base + 12*q < left and right < base + period - 12*q,
                                n, q, h, v, sign)
                    checked += 1
    require(checked > 0)
    return checked


def tau(n):
    return sum(1 + (d*d != n) for d in range(1, isqrt(n)+1) if n % d == 0)


def spectrum():
    # Nonnegative coefficient envelopes with repeated reduced numerators.
    count = 0
    for g in (2, 6, 30, 210):
        for n in (11, 23, 59):
            pairs = [(v // gcd(v, g), g // gcd(v, g)) for v in range(1, n)]
            multiplicity = Counter(a for a, b in pairs)
            combined, upper = defaultdict(F), defaultdict(F)
            for a, b in pairs:
                for r in range(1, 31):
                    m = a*r
                    weight = min(F(2, n), F(1, b*r)) * min(F(1), F(n*n, m))
                    require(weight <= 2*min(F(1, n), F(1, b*r), F(n, m)))
                    combined[m] += weight
                    upper[m] += tau(a)*tau(r)*multiplicity[a]*weight*weight
            for m, z in combined.items():
                require(z*z <= upper[m], g, n, m)
                count += 1
    return count


def lift_check():
    checked = 0
    for n in (5, 9, 15):
        for q in (2*n-1, 2*n+1):
            units = [j for j in range(1, q) if gcd(j, q) == 1]
            for g in (1, 2, 6, 12):
                for v in (1, g+1, q, 3*q, g*q, n*g*q, n*g*q+1):
                    a, b = v // gcd(v, g), g // gcd(v, g)
                    Q = q // gcd(a, q)
                    D = b*Q
                    hist = Counter((a*j*Q + a*Q*ell // q) % D
                                   for ell in units for j in range(g))
                    require(len(set(hist.values())) == 1 and
                            set(hist) == {r for r in range(D) if gcd(r, Q) == 1})
                    # d=1/20. Integrate all translates including the zero term.
                    Y, B = F(a*Q, 10*n*q), F(D, n)
                    mass = F(0)
                    for m in range(-int(Y+B), int(Y+B)+1):
                        length = min(Y, m+B) - max(-Y, m-B)
                        if m:
                            mass += length * hist[-m % D]
                        elif length and hist[0]:
                            require(Q == 1 and length <= 2*B)
                    require(mass*n <= 4*Y*g*q, n, q, v, g)
                    checked += 1
    return checked


def grid_check():
    count = 0
    for n in range(8, 65):
        primes = [p for p in range(2*n+1, 3*n) if tau(p) == 2]
        for A in primes + [n*n, n*n+1, 2*n+1]:
            for D in (1, 2, 5, 12):
                if gcd(A, D) > 1:
                    continue
                paid = set()
                for m in range(1, 2*n+1):
                    a = F(A*m, D).numerator
                    require(a == A*(m // gcd(m, D)))
                    if a < n*n:
                        paid.update(p for p in primes if a % p == 0)
                require(len(paid) <= 1 and all(A % p == 0 for p in paid))
                count += 1
    return count


def capacities():
    S = [s for s in range(1, 15) if core(s) == 1]
    require(S == list(range(1, 11)) + [12, 14])
    rho = F(sum(gcd(i, 210) == 1 for i in range(210)), 210)
    H = rho * sum(F(1, s) for s in S[:11])
    z = F(4157, 55440)
    price = F(4157, 121275)
    require(H == F(7591, 11025) and 11*price == 2*H-1)
    require(F(1, 14) < z < F(1, 12) and 2*rho*z == price)
    for n in (16, 64, 128, 256, 1024, 4096, 10000, 50000):
        cap = Counter(core(i) for i in range(1, 2*n+1))
        truncated = sum(min(b, 11) for b in cap.values())
        require(truncated == sum(sum(gcd(c, 210) == 1 for c in range(1, 2*n//s+1))
                                 for s in S[:11]))
        need = n+1
        for t, c in enumerate(sorted(cap), 1):
            need -= cap[c]
            if need <= 0:
                break
        require(11*t >= truncated - (n-1) and abs(t-n*price) <= 2)
        if n >= 1024:
            require(cap[c] == 11 and 11*(t-1) < truncated-(n-1))


def impossible(clauses, speeds, budget, slots):
    """Exact hitting-set refutation with per-core upper bounds."""
    masks = defaultdict(int)
    groups = [core(v) for v in speeds]
    for i, c in enumerate(groups):
        masks[c] |= 1 << i

    def search(rows, available, left):
        if not rows:
            return True
        if not left:
            return False
        packed = used = 0
        pivot = None
        for row in rows:
            choices = row & available
            if not choices:
                return False
            if not packed & choices:
                packed |= choices
                used += 1
                if used > left:
                    return False
            if pivot is None or choices.bit_count() < pivot.bit_count():
                pivot = choices
        while pivot:
            bit = pivot & -pivot
            pivot -= bit
            available -= bit  # all subsequent siblings omit this choice
            c = groups[bit.bit_length()-1]
            budget[c] -= 1
            rest = available if budget[c] else available & ~masks[c]
            possible = search([r for r in rows if not r & bit], rest, left-1)
            budget[c] += 1
            if possible:
                return True
        return False

    ordered = sorted(clauses, key=lambda r: (r.bit_count(), r))
    return not search(ordered, (1 << len(speeds))-1, slots)


def tests(k, N, g, cores):
    n = k+1
    budget = Counter(cores[i] for i in range(1, N+1) if cores[i] > 1)
    fixed = [g*i for i in range(1, N+1) if cores[i] == 1]
    if max(fixed) > 20*k:
        return 0
    speeds = [v for v in range(1, 20*k+1) if cores[v] in budget]
    clauses = set()
    for q in [n] + [j for j in range(1, n) if cores[j] > 1]:
        b = 2*n*n*g*q
        f = (b-1) // n
        for x in ([0] if q == n else [0, n, 2*(n-q)]):
            for a in (range(1, 25) if x else [1]):
                if gcd(a, g*q) != 1:
                    continue
                r = 2*n*n*a+x
                if any((v*r+f) % b <= 2*f for v in fixed):
                    continue
                row = sum(1 << i for i, v in enumerate(speeds) if (v*r+f) % b <= 2*f)
                if not row:
                    return 1
                clauses.add(row)
    require(impossible(clauses, speeds, budget, k-len(fixed)), k, N, g)
    return 2


def dense():
    cores = [0] + [core(v) for v in range(1, 901)]
    smooth = [v for v, c in enumerate(cores) if c == 1]
    require(len(smooth) > 45)
    tally = Counter()
    for k in range(15, 46):
        for N in range(k, smooth[k]):
            for g in (2, 4, 6, 12):
                tally[tests(k, N, g, cores)] += 1
    return tuple(tally[i] for i in range(3))


def oracle_controls():
    try:
        import oracle
    except ModuleNotFoundError as error:
        if error.name != "oracle":
            raise
        native = Path(__file__).resolve().parent.parent.parent
        if not (native / "oracle.py").is_file():
            return
        sys.path.insert(0, str(native))
        import oracle

    require(oracle.verify_239_240_exact() and oracle.verify_g2_barrier_exact()
            and oracle.verify_f_kill_mass())
    for V, k in list(oracle.CANONICAL_SETS.values()) + [([1, 3, 4, 7], 4)]:
        signed_rows(V, 2*k+3)
    require(oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5))


if __name__ == "__main__":
    oracle_controls()
    capacities()
    print("PASS windows, frequencies, lift laws, grids",
          windows(), spectrum(), lift_check(), grid_check(), flush=True)
    counts = dense()
    require(counts == (160, 1, 2899), counts)
    print("PASS dense triples (height, empty clause, search)", counts)
