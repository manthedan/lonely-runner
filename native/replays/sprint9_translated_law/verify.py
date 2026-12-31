"""Run from the pinned project root with python3 -OB.  Integers and exact rationals."""
from fractions import Fraction as F
from math import gcd, prod
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import (CANONICAL_SETS, dist_to_int, euler_phi, exact_p_N, verify_f_kill_mass,
                    verify_239_240_exact, verify_g2_barrier_exact)


def require(valid, description):
    if not valid:
        raise ValueError(description)


def closed_pieces(n, speeds):
    """Complement of OPEN hits. Equal endpoints give singleton safe pieces."""
    intervals = sorted((F(n*k-1, n*v), F(n*k+1, n*v))
                       for v in speeds for k in range(v+1))
    end = F(-1)
    pieces = []
    for a, b in intervals:
        if a >= end and end >= 0:
            pieces.append((end, a))
        end = max(end, b)
    require(end > 1, "origin covered")
    return pieces


def clip(pieces, n, v):
    # Intersect with the single closed safety condition at speed v.
    result = []
    for x,y in pieces:
        for k in range((x*v)//1, (y*v)//1 + 1):
            a = max(x, F(k*n+1, n*v))
            b = min(y, F((k+1)*n-1, n*v))
            if a <= b:
                result.append((a,b))
    return result


def challenge_shell():
    # Same gaps 6 and 2, and the same empty trial shell. Does this force a cover?
    for n in (48, 468):
        q, w = n-6, n-2
        V = (set(range(1, n)) - {q, w}) | {2*q, 2*w}
        shell = [i for i in range(7, 8) if gcd(q, i) == 1]
        edge = [i for i in range(6, 13) if gcd(q, i) == 1]
        require(not shell and edge == ([11] if n == 48 else []), "different edges")
        pieces = closed_pieces(n, V)
        measure = sum(b-a for a, b in pieces)
        isolated = [a for a, b in pieces if a == b]
        units = [F(a, n) for a in range(n) if gcd(a, n) == 1]
        require(measure == exact_p_N(V, n), "oracle length")
        require(isolated == units and len(units) == euler_phi(n), "anchor singletons")
        once = clip(pieces, n, w)
        twice = clip(once, n, n)
        require(all((a, a) in once for a in units), "base test necessary")
        require([ab for ab in once if ab[0] < ab[1]] == twice, "only anchors removed")
        require(bool(twice) == bool(edge), "strict cover of closed set")
        if twice:
            y = F(25, 48)
            t = F(19, q) + F(y, n*q)
            require(any(a < t < b for a, b in twice), "explicit strict escape")
            require(min(dist_to_int(v*t) for v in V | {w, n}) > F(1,n), "escape margins")
            for j in range(210):
                lifted = F(t+j, 210)
                require(all(dist_to_int(210*v*lifted) > F(1,n) for v in V | {w,n}),
                        "dilation escape")
        else:
            require(once == [(a, a) for a in units], "zero length with anchors")
        print("n", n, "shell", shell, "edge", edge, "length", measure,
              "isolated", len(isolated), "intervals", len(pieces)-len(isolated),
              "after w", len(once), "after w,n", len(twice))


def challenge_normalization():
    for m in (2,3):
        n = 2*m**4
        holes = {n-2*a for a in range(1,m+1)}
        speeds = (set(range(2,n+1))-holes) | {2*q for q in holes}
        require(len(speeds)==n-1 and gcd(*speeds)==1, "primitive full list")
        whole = exact_p_N(speeds,n)
        outside = exact_p_N(speeds | {1},n)
        require(whole >= F(1,15*n), "large low row")
        require(outside <= F(3*m*(m+1),4*n*n), "upper mass away from one")
        require(whole > 2*outside > 0, "dominant missing singleton speed")
        print("whole-set test n", n, "total", whole, "outside", outside,
              "mass at speed one", F(whole-outside,whole))


def challenge_lifts():
    # A shared prime factor of D,q and overlapping composite orders outside q.
    q, D = 11, 3960
    orders = (4, 6, 8, 9, 10, 15, 18, 20, 24, 30, 45)
    require(all(D % h == 0 and gcd(h,q) == 1 for h in orders), "orders")
    lower = prod(F(h-1,h) for h in orders)
    fractions = set()
    for f in range(1,q):
        a = (-pow(f,-1,q)) % q
        kept = sum(all((a+q*j) % h for h in orders) for j in range(D))
        fractions.add(F(kept,D))
    require(len(fractions) == 1 and min(fractions) > lower, "lift association")
    print("all", q-1, "units at D", D, "kept", min(fractions), "product", lower)


def challenge_real():
    # Uniform integer shifts by a complete period of a rational test.
    # Check the periodized tiling bound also at common closed endpoints.
    n = 12
    cases = ties = wide = 0
    for b in range(1, 2*n+2):
        a = 2*b+1
        for j in range(2*n):
            z = F(j, 2*n)
            hits = sum(dist_to_int(F(z+a*i,b)) <= F(1,n) for i in range(b))
            arcs = sum(dist_to_int(z-F(2*i+1-b,n)) <= F(1,n) for i in range(b))
            require(hits <= arcs, "rational block bound")
            cases += 1
            ties += hits < arcs
            wide += b < n and hits == 2
    require(ties and wide, "boundary stress reached")
    print("rational blocks", cases, "tiling overcounts", ties, "double hits below n", wide)


def transfer_checks():
    require(verify_g2_barrier_exact() and verify_f_kill_mass() and verify_239_240_exact(),
            "oracle obstructions")
    cases = list(CANONICAL_SETS.values()) + [([1,3,4,7],4)]
    positive = 0
    for speeds, count in cases:
        n = count + 1
        p = exact_p_N(speeds,n)
        eps = F(1,100*n**4)
        loss_width = (n+1)*eps
        perturbed = exact_p_N(speeds, F(1, F(1,n)+loss_width))
        require(0 <= p-perturbed <= 2*len(speeds)*loss_width, "boundary loss")
        positive += perturbed > 0
    print("canonical boundary budgets",len(cases),"with positive trimmed length",positive)
    n = 12
    small = large = partial = 0
    for freq in (F(1, 12*12), F(1,24), F(1,13), F(1,12), F(3,34),
                 F(13,71), F(7,13), F(14,17), F(111,53), F(10**12+1,7)):
        for x in (F(0), F(1,3), F(1,7), F(11,12)):
            for target in (F(j,24) for j in range(24)):
                count = sum(dist_to_int(freq*(x+i)-target) <= F(1,n) for i in range(n))
                if freq <= F(1,n+1):
                    require(count <= 2 + F(2,n*freq), "slow spacing")
                    small += 1
                    continue
                err,b,a = min((abs(freq*i-j),i,j) for i in range(1,n+1)
                              for j in ((freq*i)//1,(freq*i)//1+1))
                require(a > 0 and err <= F(1,n+1), "positive approximant")
                factor = gcd(a,b)
                b,a = b//factor, a//factor
                bound = 0
                for start in range(0,n,b):
                    center = target-freq*start
                    z = a*x-b*center
                    bound += sum(dist_to_int(z-F(2*(2*i+1-b),n)) <= F(2,n)
                                 for i in range(b))
                require(count <= bound, "rounded blocks and translated arcs")
                large += 1
                partial += n % b != 0
    require(small and partial, "both regimes reached")
    print("slow frequencies", small, "rounded block tests", large, "partial", partial)


def short_scale_checks():
    # n^(1/10)=10.  Powers of two in [n^(1/4),n^(1/3)] have disjoint inverses.
    n = 10**10
    scales = (512,1024,2048)
    rows = units = 0
    hit_rows = 0
    frequencies = [1, 2, 10**7, n-2, 3*(n-4), (n-3)*(n-5), 10**42+1]
    for scale in scales:
        require(n <= scale**4 and scale**3 <= n, "scale bounds")
        for d in range(1,11):
            q = n-d
            eligible = [f for f in range(scale,2*scale) if gcd(f,q)==1]
            require(eligible and max(eligible)*F(d,2*scale) < d, "inverse interval")
            require(F(n,2*d)*F(d,3*scale)>1, "integral center exclusion")
            rows += 1
            units += len(eligible)
        for p in frequencies:
            for h in (1,7,11,10**18+1):
                if gcd(p,h) != 1:
                    continue
                exceptional = []
                for d in range(1,11):
                    q = n-d
                    J = h + F(p*d,q*scale)
                    b = q//gcd(q,p)
                    if J < 10 and b**6 < n:
                        exceptional.append(q)
                require(len(exceptional) <= 1, "two small reduced moduli")
                hit_rows += len(exceptional)
    require(hit_rows > 0,"small modulus branch reached")
    print("small-gap scales", rows, "unit inverses", units, "rare rows", hit_rows)


if __name__ == "__main__":
    transfer_checks()
    short_scale_checks()
    challenge_shell()
    challenge_lifts()
    challenge_real()
    challenge_normalization()
    print("This run replays the tower reviewer's finite checks: the trial arithmetic of blueprint Steps 3-5 on small cases and the")
    print('two doubled-hole races n=48 and n=468. The remaining lines test supplementary notes of the reviewer that no card here uses.')
    print('It does not check the counting estimate, the sieve steps or any asymptotic constant of the theorem.')
