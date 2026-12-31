"""Independent finite controls for the marked and adjacent-count arguments."""
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import exact_p_N, exact_K_at_M, exact_k_eff, euler_phi


def check(value, *details):
    if not value:
        raise ArithmeticError(details)


def ceilquot(a, b):
    return -((-a) // b)


def local_phase():
    # Shifted sieve. A primitive degree-two rational phase constant on
    # every permitted residue at m=24, exactly cancelling after doubling.
    cases = 0
    for shift in (-23, 0, 5, 8101):
        for k in range(8):
            m = 24 * (2**k)
            u = [x for x in range(m) if gcd(x-shift, 6) == 1]
            R = [(x-shift)**2 % m for x in range(m)]
            if not k:
                check(set(R[x] for x in u) == {1})
            else:
                step = m//4
                check(all((R[(x+step)%m] - R[x]) % m == m//2 for x in u))
                check({(x+step)%m for x in u} == set(u))
            cases += 1
    print('Sieved square residues at 24 and 24*2^k, translated classes', cases)


def center_law(n, M, D, beta: F, lo=F(-1), hi=F(1)):
    """Sum disjoint deleted lengths over reduced grid centers, lifting j."""
    check(2*max(M) <= n and -1 <= lo < hi <= 1)
    widest = {}
    for q in sorted(M):
        for d in range(1, q+1):
            if q % d == 0:
                widest.setdefault(d, q)
    removed = F(0)
    for d,q in widest.items():
        for a in range(d):
            if gcd(a,d) != 1:
                continue
            # j + beta*u/n is within D/(nq) of Da/d, j runs on R.
            mid = F(D*a,d)
            radius = F(D,n*q)
            start = (mid-radius-beta*hi/n)//1
            stop = (mid+radius-beta*lo/n)//1
            for j in range(start,stop+1):
                if gcd(j,D) != 1:
                    continue
                left = n*(mid-radius-j)/beta
                right = n*(mid+radius-j)/beta
                removed += max(F(0), min(hi,right)-max(lo,left))
    return ((hi-lo)*euler_phi(D)-removed)*F(1,2*euler_phi(D))


def boundary():
    for k in (3,5,9,13):
        n = 24*k
        a,b = n//6,n//3
        def mark(q):
            return (F(q*q,8) + F((q-a)*(b-q),n**10)) % 1
        M = [q for q in range(1,n//2+1) if mark(q) <= F(1,n**8)]
        check(M == list(range(a,b+1,4)))
        check([q for q in M if mark(q)==0] == [a,b])
        base = exact_p_N(M,n)
        check(base < exact_p_N(M[1:-1],n))
        # c tending to 1. Margin 1/n in residues beats all offsets.
        D = n*k+1
        p = center_law(n,M,D,F(1,n**3))
        check(p == F(exact_K_at_M(M,n,D),euler_phi(D)))
        # c tending to 0. Clip a non-full u interval at D=1.
        u = center_law(n,M,1,F(k),F(-1,5),F(1,3))
        check(0 <= u <= F(4,15))
        # High H, one full period per numerator on just [0,1].
        check(2*center_law(n,M,15,F(15*n),F(0),F(1)) == base)
        # Bounded H control. Unit residues at +/-1 admit a one-sided hit.
        grid = list(range(1,n//2+1))
        check(center_law(n,grid,n,F(1,4)) == F(1,2))
        check(exact_p_N(grid,n) < F(1,2))
        print('Boundary N, selected, uniform, tiny offset, D=1 clipped', n,len(M),base,p,u)


def direct_hit(n, M, r, g, j, window):
    """Exact survival on one original numerator, restricted in z."""
    lo,hi = window
    pieces = []
    for q in M:
        v = g*q
        for a in range(ceilquot(n*j*v-v-r,n*r), (n*j*v+v+r)//(n*r)+1):
            y = n*(a*r-j*v)
            x1,x2 = max(lo,F(y-r,v)), min(hi,F(y+r,v))
            if x1 < x2:
                pieces.append((x1,x2))
    last = lo
    length = F(0)
    for x1,x2 in sorted(pieces):
        length += max(F(0),x1-last)
        last = max(last,x2)
    return (length + hi - last)*F(1,2)


def mixed_classes():
    windows = {1:(F(1,3),F(3,4)),2:(F(-1),F(-2,3)),4:(F(-1,2),F(1,2))}
    cases = nonunits = 0
    for B,A in [(3,11),(3,11*13),(5,29),(7,53)]:
        n = 8*ceilquot(A,B)
        M = list(range(n//4,n//2+1))
        r,g = 4*A,4*B
        base = exact_p_N(M,n)
        total = clipped = F(0)
        grouped = {}
        for j in range(r):
            e = gcd(j,r)
            d = gcd(e,A)
            h = e//d
            check(h == gcd(j,4))
            window = windows[h]
            val = direct_hit(n,M,r,g,j,window)
            grouped[e] = grouped.get(e,F(0)) + val
            both = direct_hit(n,M,r,g,j,(F(-1),F(1)))
            total += both
            if d != 1:
                check(d>B*B)
                k = ceilquot(n*d,4*A)
                check(k*(A//d) in M)
                tau = F(d,B*k)
                check(0 <= F(1,2)-tau <= F(B,2*A)+F(B,4*d))
                lo,hi = window
                blocked = max(F(0), min(tau,hi) - max(-tau,lo))
                check(2*val == hi-lo-blocked and both == 1-tau)
                nonunits += 1
                clipped += val
            cases += 1
        for e,num in grouped.items():
            d = gcd(e,A)
            block = center_law(n,M,A//d,F(B,d),*windows[e//d])
            check(num == euler_phi(r//e)*block, e,num,block)
        oracle = F(n,2)*(base - exact_p_N([B*q for q in M]+[A], n))
        check(total == r*oracle)
        print('Band B,A,N, nonunit restricted mass over all j',B,A,n,clipped*F(1,r))
    print('Original numerators, nonunit corrections',cases,nonunits)


def noncentral():
    # Exact trapezoidal sum for arbitrary relative scales.
    cases = 0
    for n in (5,11,14,23):
        for A in range(1,32):
            for q in range(1,2*n+1,3):
                for B in (1,2,n-1,3*n+1):
                    if gcd(A,B)>1:
                        continue
                    h = gcd(q,A)
                    x,y = A,q*B
                    # z*y uniform [-y,y], differences n*h*k, k nonzero.
                    twice = 2*sum(max(0,min(y,n*h*k+x)-max(-y,n*h*k-x))
                                  for k in range(1,(x+y)//(n*h)+1))
                    check(F(h*twice,2*y*A) <= F(2,n),n,A,B,q)
                    cases += 1
    print('Noncentral exposure bound over varying scales',cases)


def ladder_and_grids():
    for n in (6,8,10,12):
        m = n//2
        core = list(range(1,m+1))
        other = list(range(1,m))
        p = exact_p_N(core,n)
        p1 = exact_p_N(other,n)
        check(p1 == 1-F(2,n)*exact_k_eff(other))
        L = n*lcm(*core)
        joint = exact_p_N(core+[L*q for q in other],n)
        check(joint == p*p1)
        reverse = exact_p_N([L*q for q in core]+other,n)
        check(reverse == p*p1)
        if n<=8:
            poly = exact_p_N(core+[n**4*q for q in other],n)
            check(abs(poly - joint) <= F(m*(m+1),n**4))
        remainder = list(range(m+1,n))
        mu = F(2,n)*exact_k_eff(remainder)
        check(mu<1 and p>0 and exact_p_N(core+remainder,n)==0)
        doubles = sum(F(2*(q+v-n),n*q*v) for q in remainder for v in remainder
                      if q<v and gcd(q,v)==1)
        check(0<doubles<p)
        check(sum(p-exact_p_N(core+[v],n) for v in remainder) == p+doubles)
        print('Ladder N, mean on circle, mean on F, scaled grid joint',n,mu,1+doubles/F(p),joint)


def arbitrary_subsets():
    # A false extension of adjacent counts from gcd classes to individual
    # numerators. The marked survivor occupies whole open 1/G cells.
    for n in (6,8,10):
        m = n//2
        G = n*n*lcm(*range(1,m+1))
        core = list(range(1,m+1))
        p = exact_p_N(core,n)
        def good_cell(j):
            a = 2*j+1
            return all(n*min((a*q)%(2*G),(-a*q)%(2*G)) > 2*G for q in core)
        clear = [good_cell(j) for j in range(G)]
        check(sum(clear)==G*p and not clear[0] and clear[G//n])
        check(gcd(1+2*(G//n),2*G)==1)
        active = hits = 0
        for q in range(2,m+1):
            kept = used = 0
            for a in range(G*q):
                if gcd(a,q)!=1:
                    continue
                kept += 1
                j = a//q
                if clear[j]:
                    continue
                used += 1
                check(n*j*q < n*a-1 < n*a+1 < n*(j+1)*q)
                # Some core hit contains BOTH ends of the selected interval.
                v = G*q
                covered = any(abs(n*((a*b+v//2)//v*v-a*b))+b <= v for b in core)
                hits += int(not covered)
            check(kept==G*euler_phi(q) and used==kept*(1-p))
            active += used
        check(active > 0 and hits == 0)
        print('Arbitrary numerator control N, selected centers, lacking a covering core hit',n,active,hits)


if True:
    local_phase()
    boundary()
    mixed_classes()
    noncentral()
    ladder_and_grids()
    arbitrary_subsets()
