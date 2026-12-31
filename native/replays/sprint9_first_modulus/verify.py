"""Round 11 independent replication. Run from the pinned base, no arguments."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import dist_to_int, euler_phi


def check(test, context):
    if not test:
        raise ValueError(context)


LIMIT = 12765
DIV = [[] for _ in range(LIMIT+1)]
for v in range(1, LIMIT+1):
    for multiple in range(v, LIMIT+1, v):
        DIV[multiple].append(v)
PHI = [0] + [euler_phi(j) for j in range(1, LIMIT+1)]


def survivors(D, H):
    """Partition the integers u mod D by g = gcd(u,D)."""
    return sum(PHI[D//g] for g in DIV[D] if all(g % h for h in H))


def stable(D):
    """Q lists prime factors forbidden in every row. Remove one-use orders."""
    Q = 1
    primes = [p for p in DIV[D] if len(DIV[p]) == 2]
    while True:
        # There is a second admissible multiplier iff some prime < h is admissible.
        # For h|D and Q|D the least admissible prime is at most 13.
        H = [h for h in DIV[D] if any(p < h and h*Q % p
                                      for p in (2, 3, 5, 7, 11, 13))]
        if 2*survivors(D, H) >= D:
            return [], Q
        forced = prod(p for p in primes
                      if 2*survivors(D, [h for h in H if h % p]) >= D)
        if Q == forced:
            return H, Q
        check(forced % Q == 0 and D % forced == 0, (D, Q, forced))
        Q = forced


def cheapest_clearance(D, paid, free):
    """Min survivors among sets costing <1. paid = [(h, reciprocal price)].
    Allow every free order. Index by omitted paid orders, use subset sums.
    """
    b = len(paid)
    bins = [0] * (1 << b)
    for g in DIV[D]:
        if all(g % h for h in free):
            key = sum(1 << i for i, (h, _) in enumerate(paid) if g % h == 0)
            bins[key] += PHI[D//g]
    scale = lcm(*(c for _, c in paid))
    saved = [0]
    for i, (_, c) in enumerate(paid):
        saved += [z + scale//c for z in saved]
        bit = 1 << i
        for start in range(0, len(bins), 2*bit):
            for j in range(start, start+bit):
                bins[j+bit] += bins[j]
    check(bins[-1] == survivors(D, free), (D, paid, free))
    return min(r for r, z in zip(bins, saved) if saved[-1]-z < scale)


def price(h, d):
    """Reciprocal of the positive charge. Zero means free."""
    if h in (3, 4, 6):
        return 2
    if h == 8:
        return 4
    if h == 5:
        if d % 3:
            return 3
        if d % 2:
            return 2
    if h in (7, 10, 14) and d % 3:
        return 4
    if h in (11, 13, 20, 22, 28) and gcd(d, 15) == 1:
        return 6
    return 0


def column_audit(h):
    """Maximize the exact sum over m|p, m<h by saturating primes outside 30."""
    mult = [m for m in range(1, h) if gcd(m, h) == 1]
    big = lcm(*mult)
    powers = []
    for q in (2, 3, 5):
        values = [1]
        while big % q == 0:
            big //= q
            values.append(values[-1]*q)
        if h % q:
            values.append(values[-1]*q)
        powers.append(values)
    best = 0
    for factors in product(*powers):
        p = big*prod(factors)
        check(gcd(p, h) == 1, (p, h))
        costs = (price(h, p//m) for m in mult if p % m == 0)
        best = max(best, sum(Fraction(1, c) for c in costs if c))
    check(best <= 1, (h, best))
    return best


def lower():
    # Independent checks against literal divisibility counts on the early gaps.
    for D in [*range(1, 21), 105]:
        H = DIV[D][1:]
        counts = {}
        for k in range(len(H)+1):
            for sub in combinations(H, k):
                r = sum(all(u % h for h in sub) for u in range(D))
                check(r == survivors(D, sub), (D, sub))
                counts[sub] = r
        relaxed = cheapest_clearance(D, [(h, PHI[h]) for h in H], [])
        direct = min(r for sub, r in counts.items()
                     if sum(Fraction(1, PHI[h]) for h in sub) < 1)
        check(relaxed == direct, D)
        if D in (20, 105):
            print("relaxed optimum", D, direct)
            check(direct == {20: 12, 105: 48}[D], D)
        else:
            cases = [(), *((h,) for h in H if h > 2)]
            if D == 15:
                cases.append((3, 5))
            check(min(counts[sub] for sub in cases) == direct, D)
    histogram = Counter()
    special = []
    states = 0
    for D in range(1, 10005):
        H, Q = stable(D)
        if not H:
            histogram[0] += 1
            continue
        paid = []
        for b, h in enumerate(H[:11], 1):
            cap = sum(gcd(m, h*Q) == 1 for m in range(1, h))
            check(cap >= 2, (D, h, Q))
            paid.append((h, cap))
            states += 1 << b
            if 2*cheapest_clearance(D, paid, H[b:]) >= D:
                histogram[b] += 1
                break
        else:
            # Verify a genuine obstruction to the uniform final charge.
            check(Q == 1 and all(h in H for h in (3, 5, 7))
                  and 2*survivors(D, (3, 5, 7)) < D
                  and sum(Fraction(1, PHI[h]) for h in (3, 5, 7)) < 1, D)
            special.append(D)
    print("paid prefix sizes and orders certified", sorted(histogram.items()))
    print("subset sums inspected", states, "unresolved", special)
    check(histogram[0] == 9778 and sum(histogram.values()) == 9998, histogram)
    check(special == [4620, 5460, 7140, 7980, 9240, 9660], special)
    charged = sorted({h for D in special for h in DIV[D]
                      if any(price(h, d) for d in DIV[30])})
    print("max charge per pair", " ".join(f"{h}={column_audit(h)}" for h in charged))
    print("gcd classes", DIV[30])
    for D in special:
        by_type = []
        for d in DIV[30]:
            allowed = [h for h in DIV[D] if h > 2 and gcd(h, d) == 1]
            paid = [(h, price(h, d)) for h in allowed if price(h, d)]
            free = [h for h in allowed if not price(h, d)]
            by_type.append(cheapest_clearance(D, paid, free))
        print("minimum survivors at cost <1", D, by_type)
        check(2*min(by_type) >= D, D)


def vector(m, primes):
    indices = []
    for q in primes:
        k = 0
        while m % q == 0:
            k += 1
            m //= q
        indices.append(k)
    return indices if m == 1 else []


def box(D, primes, maps, L, target):
    check(prod(maps) == D and all(euler_phi(p) == p-1 for p in (*maps, *primes))
          and gcd(prod(primes)*L, D) == 1 and L > max(maps), D)
    T = 10000
    Amax = prod(primes)**(T-1)
    n = L*Amax
    total = 0
    upper = 0
    for h, (b, coeff) in maps.items():
        check(len(coeff) == len(primes) and coeff[0] == 1, h)
        cover = {}
        for m in range(1, h):
            v = vector(m, primes)
            if v and max(v) <= 4:
                cover.setdefault(sum(a*t for a, t in zip(coeff, v)) % b, m)
        check(len(cover) == b, (h, cover))
        m = cover[-(T-1)*sum(coeff) % b]
        check(gcd(Amax*m, h) == 1, (h, m))
        # Count all image-zero vectors by exact cyclic convolution.
        counts = [1] + [0]*(b-1)
        for a in coeff:
            freq = Counter(a*t % b for t in range(T+4))
            counts = [sum(c*counts[(r-s) % b] for s, c in freq.items())
                      for r in range(b)]
        check(sum(counts) == (T+4)**len(primes), h)
        bound = (T+4)**(len(primes)-1)*((T+3+b)//b)
        check(counts[0] <= bound, h)
        total += counts[0]
        upper += bound
        print("order", h, "images 0..b-1 from", [cover[i] for i in range(b)],
              "pairs", counts[0])
    size = T**len(primes)
    check(total <= upper < size and gcd(D, *(D*L//h for h in maps)) == 1, D)
    if D == 10005:
        check(upper == 996089791196351254979584, D)
    mod = n % D
    good = sum(all((1+mod*j) % h for h in maps) for j in range(D))
    check(good == euler_phi(D) == target and 2*good < D, D)
    print("D", D, "rows", size, "pairs", total, "bound", upper,
          "L", L, "n mod D", mod, "anchor survivors", good)


def boxes():
    primes = (2, 7, 11, 13, 17, 19)
    box(10005, primes, {
        3: (2, (1, 0, 0, 0, 0, 0)), 5: (3, (1, 0, 0, 0, 0, 0)),
        23: (12, (1, 5, 7, 9, 10, 11)), 29: (13, (1, 5, 8, 10, 11, 12))
    }, 31, 4928)
    box(12765, primes+(29,), {
        3: (2, (1, 0, 0, 0, 0, 0, 0)), 5: (3, (1, 0, 0, 0, 0, 0, 0)),
        23: (12, (1, 5, 7, 9, 10, 11, 12)), 37: (13, (1, 5, 7, 9, 10, 11, 12))
    }, 41, 6336)


def intersect(intervals, v, j, D, n):
    """Clip x against (i+1/n) <= v(x+j)/D <= (i+1-1/n) for any i."""
    result = []
    for lo, hi in intervals:
        start = (lo+j)*v // D
        stop = (hi+j)*v // D
        for i in range(start, stop+1):
            a = max(lo, Fraction((n*i+1)*D, n*v)-j)
            b = min(hi, Fraction((n*(i+1)-1)*D, n*v)-j)
            if a <= b:
                result.append((a, b))
    return result


def stationary(W, n):
    """Complement of the union of open intervals. Use a common integer scale."""
    if not W:
        return [(Fraction(0), Fraction(1))]
    scale = lcm(*W)
    bad = []
    for w in W:
        q = scale//w
        bad.extend((k-q, k+q) for k in range(0, n*scale+1, n*q))
    out = []
    right = 0
    for lo, hi in sorted(bad):
        if lo >= right:
            out.append((Fraction(right, n*scale), Fraction(lo, n*scale)))
        right = max(right, hi)
    check(right > n*scale, (W, n))
    return out


def actual(V, D, n):
    """Exact maximum on the whole circle, maximum on open cells, anchor count."""
    check(len(set(V)) == len(V) == n-1 and min(V) > 0, (n, D))
    base = stationary([v//D for v in V if v % D == 0], n)
    events = defaultdict(lambda: [0, 0])
    anchor = 0
    for j in range(D):
        cells = base
        for v in V:
            if v % D:
                cells = intersect(cells, v, j, D, n)
        counted = any(lo <= Fraction(1, n) <= hi for lo, hi in cells)
        direct = all(dist_to_int(Fraction(v*(1+n*j), n*D)) >= Fraction(1, n) for v in V)
        check(counted == direct, (D, n, j))
        anchor += counted
        for a, b in cells:
            events[a][0] += 1
            events[b][1] += 1
    best = inside = active = 0
    for x in sorted(events):
        add, remove = events[x]
        active += add
        best = max(best, active)
        active -= remove
        inside = max(inside, active)
    check(active == 0 and best <= D, (D, n, active, best))
    return best, inside, anchor


def realize(D, A, pairs, L):
    n = L*max(A)
    check(len(pairs) < len(A) and len(set(A)) == len(A), (A, pairs))
    V = [D*i for i in range(1, n+1) if i not in {L*d for d in A}]
    for p, h in pairs:
        check(h > 1 and D % h == 0 and gcd(p, h) == 1, (p, h))
        V.append(D*L*p//h)
    V.extend(D*(1+s*n) for s in range(1, n-len(V)))
    bound = max(survivors(D, {h for p, h in pairs if p % d == 0 and p < d*h})
                for d in A)
    data = actual(V, D, n)
    if gcd(L, D) == 1:
        check(data[0] <= bound, (D, A, pairs, L, bound, data))
    return bound, data


def races():
    print("whole races: D n model-upper (max, max-on-open-cells, at-1/n)")
    p2 = [1, 2, 4, 8, 16, 32]
    two = [(2, 3), (8, 3), (32, 3), (4, 5), (32, 5)]
    for D, A, pairs, L in [
        (1, [1], [], 7),
        (4, [1, 3], [(3, 4)], 5),
        (12, [1, 2, 4, 8], [(2, 3), (8, 3)], 5),
        (15, p2, two, 1), (15, p2, two, 7),
        (20, [1, 4], [(4, 5)], 3),
        (20, [1, 3, 9, 27, 81, 243],
         [(3, 4), (27, 4), (243, 4), (9, 10), (243, 10)], 1),
        (20, [7, 9, 21, 27, 63, 189],
         [(21, 4), (27, 4), (189, 4), (63, 10), (189, 10)], 1),
        (105, p2, two, 11)
    ]:
        bound, data = realize(D, A, pairs, L)
        print(D, L*max(A), bound, data)
        if L > 1 or max(A) == 189:
            check(data[0] == bound, (D, A, data))
    bad = realize(4, [1, 3], [(3, 4)], 2)
    check(bad[0] == 3 and bad[1][2] == 4, bad)
    print("without coprime L: D=4 n=6", bad)
    n, d = 36, 30
    U = {i for i in range(1, d) if gcd(i, d) == 1}
    U.update(i for i in range(1, n//2+1) if gcd(i, n) == 1)
    W = set(range(1, n)) - U - {d}
    edge = actual(sorted({2*i for i in W} | U | {3}), 2, n)
    check(edge == (1, 1, 1), edge)
    print("larger edit regime: D=2 n=36 k", len(U)+1, edge)
    cases = strict = 0
    for D in range(2, 13):
        for A in combinations(range(1, 6), 2):
            for h in DIV[D][1:]:
                numerators = {d*m for d in A if gcd(d, h) == 1
                              for m in range(1, h) if gcd(m, h) == 1}
                for p in sorted(numerators):
                    bound, data = realize(D, A, [(p, h)], 1)
                    cases += 1
                    strict += data[0] < bound
    print("small whole-race tests", cases, "strictly below model upper", strict)


if __name__ == "__main__":
    lower()
    boxes()
    races()
    print("Establishes: the finite model has 2*B_D >= D for every D <= 10004 (forcing, relaxed")
    print("pricing and the six special orders); the 10005 and 12765 patterns have fewer pairs than")
    print("rows and leave only the units; small whole races respect the model upper bound.")
    print("Does not establish: the asymptotic reduction of races to the finite model (blueprint")
    print("Steps 2-6), and nothing about ordinary safety of any race.")
