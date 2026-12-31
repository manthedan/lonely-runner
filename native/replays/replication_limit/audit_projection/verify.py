"""Exact controls for the phase 6 projection audit. No random trials."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod, floor, ceil
from pathlib import Path
from typing import NamedTuple
from collections import defaultdict
import sys

for parent in Path(__file__).resolve().parents:
    for root in (parent, parent / "base"):
        if (root / "native" / "oracle.py").is_file():
            sys.path.insert(0, str(root / "native"))
            break
    else:
        continue
    break
from oracle import exact_p_N, dist_to_int


def check(condition, context):
    if not condition:
        raise ValueError(context)


class Chart(NamedTuple):
    q: int
    h: int
    pair: bool
    left: F
    right: F
    cost: F


def charts(n, holes, chosen):
    """Positive q charts surviving integral partners. Count both signs at q.
    Check the actual failing frame speeds on the surviving pieces.
    Each pair occurs at two q, so use half weight only for the union price.
    """
    speeds = [t*q for q, t in chosen.items()]
    for q in sorted(holes):
        d = n-q
        check(2*q > n, ("cell range", q))
        for f in range(d, n):
            if gcd(f, q) != 1:
                continue
            h = (-pow(f, -1, q)) % q
            start = F(h, q)
            switch = start + F(d, f*n*q)
            end = start + F(1, n*q) if f in holes else switch
            cuts = {start, switch, end}
            for w in speeds:
                for k in range(ceil(w*start-F(1, n)), floor(w*end+F(1, n))+1):
                    for side in (-1, 1):
                        x = F(n*k+side, n*w)
                        if start < x < end:
                            cuts.add(x)
            cuts = sorted(cuts)
            for left, right in zip(cuts, cuts[1:]):
                x = (left+right)*F(1, 2)
                if any(n*dist_to_int(w*x) <= 1 for w in speeds):
                    continue
                pair = x > switch
                hits = {w for w in range(1, n)
                        if n*min(w*x.numerator % x.denominator,
                                 (-w*x.numerator) % x.denominator) <= x.denominator}
                check(hits == ({q, f} if pair else {q}), ("frame", n, q, f, x))
                if q in chosen:
                    check(n*(q*left-h)*chosen[q] >= 1, ("own", n, q))
                    check(pair or f < chosen[q]*d, ("single cutoff", n, q, f))
                yield Chart(q, h, pair, left, right, 2*n*n*(right-left))


def floor_integral(x):
    j = floor(x)
    return j*x-F(j*(j+1), 2)


def charge(n, c, row, explicit_Q):
    """Return (zero, nonzero) in price units, averaging all lifts.
    The periodic primitive also handles arbitrarily large a and b.
    """
    a, b = row.numerator, row.denominator
    radius = F(b, n)

    def primitive(x):
        return floor_integral(a*x+radius)-floor_integral(a*x-radius)

    total = F(2*n*n, a*b)*(primitive(c.right)-primitive(c.left))
    zero = F(0)
    if a % c.q == 0:
        stop = F(c.h, c.q)+F(b, a*n)
        zero = F(2*n*n, b)*max(0, min(stop, c.right)-c.left)
    check(0 <= zero <= total <= c.cost, ("charge", n, c, row))
    if explicit_Q:
        # Enumerate the physical lifts, including repetitions if b<Q.
        direct = [F(0), F(0)]
        for j in range(explicit_Q):
            first = ceil(F(a*(j+c.left)-radius, b))
            last = floor(F(a*(j+c.right)+radius, b))
            for k in range(first, last+1):
                r = b*k-a*j
                l = max(c.left, F(r-radius, a))
                u = min(c.right, F(r+radius, a))
                check(l <= u, ("lift interval", n, c, row))
                direct[int(a*c.h != c.q*r)] += F(2*n*n, explicit_Q)*(u-l)
        check(direct == [zero, total-zero], ("lift charge", n, c, row, direct))
    return zero, total-zero


def price(parts):
    return sum((F(c.cost, 2 if c.pair else 1) for c in parts), F(0))


def frame(n, Q, holes):
    return {Q*q for q in range(1, n) if q not in holes}


def one_row_price(n, holes, chosen, row):
    # Specialized check with only one discarded row on a terminal frame.
    pieces = list(charts(n, holes, chosen))
    return price(pieces)-sum(F(sum(charge(n, c, row, 0)), 2 if c.pair else 1)
                             for c in pieces)


def audit(label, n, Q, holes, inserts, C, T, *, giant=False):
    m = len(holes)
    check(4*m < n and m == len(inserts) and len(set(inserts)) == m, label)
    check(holes <= set(range(1, n)) and min(inserts) > 0, label)
    check(not set(inserts) & frame(n, Q, set()), label)
    rows = {F(v, Q) for v in inserts}
    paired = {}
    for q in holes:
        ts = [r.numerator//q for r in rows if r.denominator == 1
              and r.numerator % q == 0 and 2*(r.numerator//q)*(n-q) < n]
        if ts:
            paired[q] = min(ts)
    check(len({t*q for q, t in paired.items()}) == len(paired), ("partners", label))
    D = {q: t for q, t in paired.items() if t <= T and n-q <= C*m}
    u = m-len(paired)
    s = m-len(D)
    dropped = sorted(rows - {t*q for q, t in D.items()})
    k = sum(r.denominator > 1 for r in dropped)
    check(k <= u <= s == len(dropped), ("counts", label))
    fill = [n-d for d in range(1, m+1) if n-d not in D][:s]
    B = dict(D)
    B.update({q: 2 for q in fill})
    partners = {q*t for q, t in B.items()}
    check(len(B) == len(partners) == m and min(partners) >= n, ("fill", label))
    check(len(holes-set(B)) <= s and len(rows-partners) <= s, ("edits", label))
    V = frame(n, Q, holes) | set(inserts)
    check(len(V) == n-1, label)
    # V_D and V_B are Q times their versions in unit scale.
    D_unit = frame(n, 1, D) | {q*t for q, t in D.items()}
    B_unit = frame(n, 1, B) | partners
    P_D = n*n*exact_p_N(D_unit, n)
    P_B = n*n*exact_p_N(B_unit, n)
    directed_B = P_B - n*n*exact_p_N(B_unit | D_unit, n)
    if giant:
        check(s == 1 and min(holes)*2 > n, ("giant", label))
        P = one_row_price(n, holes, D, dropped[0])
        directed_D = P_D - one_row_price(n, D, D, dropped[0])
    else:
        P = n*n*exact_p_N(V, n)
        directed_D = P_D - n*n*exact_p_N(V | {v*Q for v in D_unit}, n)
        if s == 1 and min(holes)*2 > n:
            check(P == one_row_price(n, holes, D, dropped[0]), ("one row", label))
    check(0 <= P <= n*n, label)
    parts = list(charts(n, D, D))
    full = list(charts(n, B, B))
    check(price(parts) == P_D and price(full) == P_B, ("oracle", label))
    bound = 3*(T*C+1)*m
    for q in D:
        check(sum(c.cost for c in parts if c.q == q) <= bound, ("site", label, q))
    loss = F(0)
    zero_sites = set()
    maximum = F(0)
    for row in dropped:
        a, b = row.numerator, row.denominator
        z0, nz = defaultdict(F), defaultdict(F)
        for c in parts:
            z, y = charge(n, c, row, 0 if giant else Q)
            if z:
                q, t = c.q, D[c.q]
                ell = a//q
                check(b > 1 and a == q*ell and ell < b*t, ("central", label))
                check(0 < 2*(ell*n-a) < b*n, ("sharing", label))
                z0[q] += z
                zero_sites.add(q)
            nz[c.q] += y
        check(len(z0) <= b and all(b*v <= bound for v in z0.values()), ("lifts", label))
        check(sum(z0.values()) <= bound, ("sum central", label))
        maximum = max(maximum, max(nz.values(), default=F(0)))
        check(maximum <= 12, ("sum nonzero", label))
        loss += sum(z0.values())+sum(nz.values())
    check(max(P_D-P, 0) <= directed_D <= loss <= 12*m*s+bound*k, ("P6", label))
    if label == "discard half":
        check(directed_D > 0, ("deleted partners do attack", label))
    if label == "large central":
        check(directed_D > 12 and maximum == 0, ("zero price", label))
        print("single zero contact, P(V_D clear but V blocked)", directed_D, "> 12")
    gain = F(0)
    for q in fill:
        for paired_chart in (False, True):
            subtotal = sum(c.cost for c in full if c.q == q and c.pair == paired_chart)
            check(subtotal <= 3*m, ("fill charge", label, q))
            gain += subtotal
    check(max(P_B-P_D, 0) <= directed_B <= gain <= 6*m*s, ("P7", label))
    check(P_B-P <= 18*m*s+bound*u, ("combined", label))
    print(label, "N,m,s,u,k", (n, m, s, u, k), "zero sites", sorted(zero_sites),
          "max nonzero x1000 floor", (1000*maximum)//1,
          "P6,P7 increase", (P_D > P, P_B > P_D))
    return zero_sites, P_D-P, P_B-P_D, (s, u), parts


def physical():
    # A closed equality time alone does not contribute to strict length.
    equal = {2*i for i in range(1, 7)}
    check(min(dist_to_int(F(v, 14)) for v in equal) == F(1, 7)
          and exact_p_N(equal, 7) == 0, "scaled equality")
    n = 13
    doubles = [exact_p_N(frame(n, 1, H) | {2*q for q in H}, n)
               for H in combinations(range(7, 13), 2)]
    V = frame(13, 1, {10, 12}) | {20, 36}
    check(exact_p_N(V, n) == F(1, 117) < min(doubles) == F(3, 286), "finite price")
    # Check the endpoints and exclude intrusions on the two open segments.
    left, right = F(1, 13), F(19, 234)
    for x, y in ((left, right), (1-right, 1-left)):
        for v in V:
            check(floor(v*x) == floor(v*y)
                  and min(dist_to_int(v*x), dist_to_int(v*y)) >= F(1, n),
                  ("finite segment", v, x, y))
        for z in (x, y):
            check(min(dist_to_int(v*z) for v in V) == F(1, n), ("endpoint", z))
    check(2*(right-left) == F(1, 117), "two segments")
    print("closed-only N=7; N=13 mixed 1/117 < all 15 pure doubles, minimum 3/286")
    audit("mixed", 13, 1, {10, 12}, [20, 36], 2, 2)
    audit("large central", 151, 2, {127, 150}, [762, 127], 12, 3)
    qset = {28, 30, 35, 36}
    z, _, _, _, _ = audit("four sites", 37, 23, qset | {33},
                          [46*q for q in qset]+[1260], 2, 2)
    check(z == qset, ("four positive central contacts", z))
    shared = [138, 414, 184, 345]  # q=23 times Q*(1/2,3/2,2/3,5/4)
    z, _, _, _, parts = audit("shared lifts", 25, 12, {1, 2, 3, 4, 22, 23},
                              [528, 552]+shared, 1, 2)
    check(z == {23}, "shared q")
    h = 11
    x = F(h+F(3, 125), 23)
    check(any(c.q == 23 and c.left < x < c.right for c in parts), "lift sample")
    hits = [{j for j in range(12) if 25*dist_to_int(F(v*(j+x), 12)) <= 1}
            for v in shared]
    check(hits == [{j for j in range(12) if (23*j+h) % b == 0}
                   for b in (2, 2, 3, 4)], ("joint congruences", hits))
    check(len(set.union(*hits)) == 8 and sum(map(len, hits)) == 19, "shared marginal")
    print("q=23 positive chart h=11 z=3/5: union 8/12 vs summed marginals 19/12")
    _, _, _, counts, _ = audit("boundary", 32, 1, {31, 30, 29, 28, 26, 24},
                               [62, 60, 90, 145, 112, 48], 1, 2)
    check(counts == (4, 3), "strict threshold and least partner")
    _, loss, gain, counts, _ = audit("both increases", 83, 1, {82, 76, 68, 64},
                                     [246, 152, 136, 128], 5, 2)
    check(counts == (1, 0) and loss == F(49433389, 160187328)
          and gain == F(83, 82), "monotonicity trap")
    print("N=83 exact P_D-P", loss, "P_B-P_D", gain)
    for m in (4, 8, 12):
        n = 8*m+1
        H = set(range(n-m, n))
        rows = [(3 if 2*(n-q) <= m else 2)*q for q in H]
        _, _, _, counts, _ = audit("discard half", n, 1, H, rows, 1, 2)
        check(counts == (m//2, 0), "linear paired discards")
    # Calibrate the one-extra-row integral at oracle scale, then use very
    # large physical numerators and conductors on the same nontrivial frame.
    H = {30, 29, 27, 25}
    for a, b in ((43, 7), (211, 1), (270, 7)):
        audit("primitive control", 31, b, H, [60*b, 87*b, 54*b, a], 2, 3)
    a = lcm(*H)*40**2*10**80
    for b in (1, 7, a//40+1, a*10**50+1):
        check(gcd(a, b) == 1, "reduced giant")
        z, _, _, _, _ = audit("giant digits a,b "+str((len(str(a)), len(str(b)))),
                              31, b, H, [60*b, 87*b, 54*b, a], 2, 3, giant=True)
        check(z == (set() if b <= 7 else H-{25}), ("giant contacts", z))
    print("giants use periodic lift integral, no full-height oracle sweep")


def rank_check():
    # For R=5, V is in [1,15/8], so the height iteration from 1
    # reaches rho=V immediately and stays there. Test every shift and tie.
    def v(q):
        return (F(3, 2) if q % 3 == 0 else F(1))*(F(5, 4) if q % 5 == 0 else F(1))
    M = F(49, 40)
    M2 = F(sum(v(q)**2 for q in range(30)), 30)
    check(sum(v(q) for q in range(30)) == 30*M, "mean height")
    worst = F(0)
    deviations = set()
    ties = 0
    for m in (98, 113):
        for shift in range(30):
            n = 10**90+shift
            ranks = sorted((F(d*M, m*v(n-d)), v(n-d)) for d in range(1, 2*m+1))
            ref = [w for a, w in ranks if a < 1]
            deviations.add(len(ref)-m)
            ties += sum(a == 1 for a, w in ranks)
            check(abs(sum(ref)-F(m*M2, M)) <= 30*F(15, 8), "weighted rank")
            for i, (a, w) in enumerate(ranks):
                if a <= 1:
                    worst = max(worst, abs(i-m*a), abs(i+1-m*a))
            worst = max(worst, abs(len(ref)-m))
    check(worst <= 30 and ties > 0 and len(deviations) > 1, "strict rank band")
    print("R=5, 60 shifted rank counts, template minus m", sorted(deviations),
          "ties at 1", ties, "max jump discrepancy bound", worst)


def auxiliary():
    # Independent exact checks of the three A1 moments needed for the height cap.
    primes = [p for p in range(3, 3001) if all(p % j for j in range(2, isqrt(p)+1))]
    small = primes[:4]
    D = {1: F(1297, 1000), 2: F(1775, 1000), 20: F(264000)}
    tail = {}
    for j, upper in D.items():
        factors = [1+F(F(p, p-1)**j-1, p) for p in primes]
        check(prod(factors)*(1+F(j, 3000-2*j)) < upper, ("moment", j))
        tail[j] = F(upper, prod(factors[:4]))
    conditional = F(0)
    for mask in product((0, 1), repeat=4):
        w = prod(F(p, p-1)**r for p, r in zip(small, mask))
        prob = prod(F(1 if r else p-1, p) for p, r in zip(small, mask))
        conditional += prob*min(max(0, w-2)+w*(tail[1]-1),
                                F(19**19, 20**20*2**19)*w**20*tail[20])
    A = F(51, 50)
    low_b = sum(F(2, j*3**j) for j in (1, 3, 5))-F(1, 2)
    check(conditional < F(1, 200) and A*F(1, 400) < low_b*(A-1), "root cap")
    check(A*D[1] < F(1324, 1000), "mean")
    check(F(6, 7)+F(1, 3)*F(3, 7) == 1 and F(9, 14) < F(6, 7), "trial profile")
    check(F(8, 98)*(36+F(45, 4)) == F(27, 7) < 4, "trial value")
    print("A1 moments 1,2,20 through 3000 + tails, 16 masks, excess bound x10^6 floor",
          (conditional*10**6)//1, "cap and price OK")


if __name__ == "__main__":
    physical()
    rank_check()
    auxiliary()
