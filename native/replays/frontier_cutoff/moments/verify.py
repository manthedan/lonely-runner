"""Exact finite controls for the first midpoint card. No limiting identities assumed."""
import sys
from collections import Counter
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path

for root in Path(__file__).resolve().parents:
    paths = (root.joinpath("base", "native"), root.joinpath("native"))
    target = next((p for p in paths if p.joinpath("oracle.py").is_file()), None)
    if target:
        sys.path.insert(0, str(target))
        break
import oracle as O


def require(ok, message):
    if not ok:
        raise ValueError(message)


def raw(N, W):
    budget = F(2 * len(W) - N, 5)
    require(0 < budget < len(W), "domain")
    for j, v in enumerate(sorted(W, reverse=True)):
        x = F(budget-j, sum(w for w in W if w <= v))
        if x*v <= 1:
            require(sum(min(w*x, 1) for w in W) == budget, "raw loss")
            return x
    raise ValueError("root")


def cells(N, V, shifts):
    """Partition at all translated full-hit endpoints. Return integer grid."""
    Q = lcm(N*lcm(*V), *(s.denominator for s in shifts))
    ends = {0, Q}
    for v in V:
        for sign in (-1, 1):
            for s in shifts:
                start = sign*(Q//(N*v))-int(s*Q)
                ends.update((start+j*(Q//v)) % Q for j in range(v))
    grid = sorted(ends)
    return Q, zip(grid, grid[1:])


def hits(N, V, u, Q, x=F(0)):
    """Actual real lifts at time u/(2Q). Merge by center after applying widths."""
    a, b = x.numerator, x.denominator
    distinct = {}
    for v in V:
        n = (v*u+Q)//(2*Q)
        if b*N*abs(v*u-2*Q*n) < 2*Q*(b-a*v):
            g = gcd(v, n)
            key = (n//g, v//g)
            distinct[key] = min((v,n), distinct.get(key,(v,n)))
    return set(distinct.values())


def weights(V):
    won = {v: F(sum(all(n % (v//gcd(v, w)) for w in V if w < v)
                     for n in range(v)), v) for v in V}
    require(sum(won.values()) == O.exact_k_eff(V), "least-speed masks")
    return won


def cubic(n):
    return n*(n-1)*(n-2)


def gates(N, V, W, K=4):
    V, W = sorted(V), sorted(W)
    require(5 <= N and set(W) <= set(V) and len(V) == len(set(V)) <= N
            and len(W) == len(set(W)) and min(V) > 0, "score domain")
    G = sorted(set(V)-set(W))
    x = raw(N, W)
    Q, arcs = cells(N, V, (F(0), F(x, N), F(2*x, N)))
    m = int(2*Q*F(x, N))
    s = Counter()
    for a, b in arcs:
        u = a+b
        start = hits(N, V, u, Q)
        end = hits(N, V, u+2*m, Q)
        mid = hits(N, V, u+m, Q)
        short = hits(N, W, u+m, Q, x)
        span = {(v, n) for v, n in start & end if v in W}
        require(span == {(v,n) for v,n in hits(N, V, u+m, Q, x) if v in W},
                "same-lift identity")
        dw, d, z = len(hits(N, W, u+m, Q)), len(mid), len(span)
        require(span <= short and z <= len(short) <= dw <= d, "midpoint inclusion")
        require(V != W or (z == len(short) and d == dw), "equality")
        f = not G or not hits(N, G, u, Q)
        vals = (cubic(z)*(d <= K), cubic(len(short))*(d <= K),
                cubic(len(short))*(dw <= K), cubic(z)*(len(start) <= K),
                cubic(z)*(d <= K)*f, d, z, f, z*f, z*(z-1)*f)
        for i, val in enumerate(vals):
            s[i] += (b-a)*val
    row = tuple(F(s[i], Q) for i in range(10))
    B, alt, T, _, gated, mean, h, p, _, _ = row
    require(gated <= B <= alt <= T and mean == F(2,N)*O.exact_k_eff(V), "gate means")
    w = weights(V)
    require(h == F(2,N)*sum(w[v]*max(1-v*x,0) for v in W)
            <= 1+F(3,5)*(F(2*len(W),N)-1), "span mean")
    require(p == (O.exact_p_N(G,N) if G else 1), "G miss")
    return row


def tall(v, K=4):
    """One fast, coprime label above a fixed speed prefix. Work in midpoint time."""
    N, U = 8, list(range(12,19))
    W = [w for w in U if w != 14]+[v]
    x = raw(N, W)
    require(x == F(1,455) and v*x > 1 and gcd(v,lcm(*U)) == 1, "fast label")
    Q, arcs = cells(N, U, (F(0), -F(x,N), F(x,N)))

    def accumulated(t):
        # Fast label wins exactly n=1,...,v-1. Length in units 1/(Qv).
        y, radius = t*v, Q//N
        whole = max(0,min(v-1,(y-radius)//Q))
        extra = min(2*radius,max(0,y+radius-(whole+1)*Q)) if whole < v-1 else 0
        return 2*radius*whole+extra

    require(accumulated(Q) == 2*(Q//N)*(v-1), "nonshared fast weight")
    base = loss = 0
    for a,b in arcs:
        d = len(hits(N,U,a+b,Q))
        z = sum(w != 14 for w,n in hits(N,U,a+b,Q,x))
        if d <= K:
            base += cubic(z)*(b-a)
        if d == K:
            loss += cubic(z)*(accumulated(b)-accumulated(a))
    return F(base,Q)-F(loss,v*Q), F(base,Q)


def mesh(J):
    """Full G includes 10, prefix G only 2. Prefix 1..6 covers exactly."""
    N, U, G, W = 7, list(range(1,7)), [2,10], [1,3,4,5,6]
    require(O.exact_p_N(U,N) == 0, "prefix coverage")
    w, internal = weights(U+[10]), weights(U)
    require(all(internal[v] == w[v] for v in U), "unchanged prefix masks")
    step = F(2*raw(N,W), N*J)
    # Moving past one G-prefix interval of length 1/N suffices for return.
    H = J + 1 + step.denominator//(N*step.numerator)
    require(step < F(1,2)-F(1,N), "return cannot skip a gap")
    Q, arcs = cells(N, U+[10], tuple(i*step for i in range(H+1)))
    shift = int(2*Q*step)
    r = [F(2,N)*sum(w[v]*min(F(N*v*i,2)*step,1) for v in W) for i in range(H+1)]
    d = [r[i]-r[i-1] for i in range(1,J+1)]
    require(d == sorted(d,reverse=True) and d[-1] >= 0, "concavity")
    require(r[J] <= F(2,5)*(F(2*len(W),N)-1), "prefix cost")
    ends, starts, delay = Counter(), Counter(), Counter()
    f0 = fp = void = waiting = arrivals = 0
    bound = F(0)
    for a,b in arcs:
        u, mass = a+b,b-a
        def active(i):
            return {(v,n) for v,n in hits(N,U,u+i*shift,Q) if v in W}
        def bit(i):
            return bool(hits(N,[2],u+i*shift,Q))
        f = not hits(N,G,u,Q)
        f0 += f*mass
        first = active(0)
        gone = set()
        pre = not bit(0)
        fp += pre*mass
        local = 0
        last = 0
        for i in range(1,J+1):
            now = active(i)
            leave = first-now-gone
            gone.update(leave)
            if leave:
                last = i
            ends[i] += mass*len(leave)
            starts[i] += mass*len(now-first)
            if pre:
                n = next(j for j in range(i,H+1) if not bit(j))
                entered = active(n)-first
                require(not leave & entered, "disjoint real intervals")
                delay[i] += mass*(n-i)
                bound += mass*d[i-1]*r[n]
                local += len(leave)*len(entered)
        if pre and first == gone:
            require(last and local, "departure witness")
            waiting += mass*(bit(last) and not (active(last)-first))
            void += mass*f
        arrivals += mass*local
    require(F(f0,Q) == O.exact_p_N(G,N) < F(fp,Q) == O.exact_p_N([2],N), "two misses")
    for i in range(1,J+1):
        require(F(ends[i],Q) == d[i-1] and F(starts[i],Q) == r[i], "departures")
        require(delay[i] <= i*(Q-fp), "mean residual run")
    require(2*bound <= Q*(r[J]**2+sum(y*y for y in d)), "averaged bound")
    return tuple(F(y,Q) for y in (f0,fp,void,waiting,arrivals,bound))


def suppression():
    U, G, N = list(range(1,9)), [3,4,6,7,8], 9
    internal, full = weights(G), weights(U)
    S = F(2,N)*sum(internal[v]-full[v] for v in G)
    require(S > 0, "genuine suppression")
    for q in (2,5):
        Q, arcs = cells(q*N, U, (F(0),))
        charged = upper = 0
        for a,b in arcs:
            inside = hits(q*N,G,a+b,Q)
            original = hits(q*N,U,a+b,Q)
            missing = inside-original
            outside = {(v,n) for v,n in original if v not in G}
            require({F(n,v) for v,n in missing} <= {F(n,v) for v,n in outside},
                    "suppressed G intervals inject at the same centers")
            charged += (b-a)*len(missing)
            upper += (b-a)*len(outside)*bool(inside)
        require(F(charged,Q) == F(S,q) <= F(upper,Q), "scaled charge")
    return S


def algebra():
    def gap(z):
        return F(40,7)*z-F(8,5)*z*z-(1+F(3,5)*z)**3
    require(min(gap(F(2,5)),gap(F(1))) == F(16,875) > F(3,200), "concave endpoints")
    for z in (F(1,100000),F(1,8),F(2,5)):
        r = 1+F(3,5)*z
        c = F(25*r*r,17*z)
        require(c > 4*r and 2*c*z < 5, "minorant coefficients")
        gap2 = z*((2*c-2)*r*r-c*c*(r-1+F(2,25)*z))-r**3
        require(gap2 == r*r*(F(8,17)-F(71,85)*z+F(9,17)*z*z) >= F(58,425),
                "small z endpoint")
        for n in range(33):
            small = (2*c-2)*n*(n-1)-c*c*max(n-1,0)
            large = 7*n*(n-1)-20*n+20*int(n>0)
            require(cubic(n)-small == max(n-1,0)*(n-c)**2 and small*z <= 5*n*n,
                    "quadratic lower bound")
            require(cubic(n)-large == (n-1)*(n-4)*(n-5)+20*int(n==0) >= 0 and large <= 7*n*n,
                    "integer lower bound")
    print("minorant checks, spare margin",F(16,875)-F(3,200))


def main():
    require(O.verify_239_240_exact() and O.verify_f_kill_mass() and O.verify_g2_barrier_exact(),
            "oracle controls")
    for V,N in O.CANONICAL_SETS.values():
        if N >= 5:
            gates(N,V,V)
        else:
            require(O.exact_p_N(V,N) == 0, "N=4 control")
    special = [1,3,4,7]
    require(O.exact_p_N(special,5) == 0 and O.exact_L(special)[0] == F(1,5), "strict equality")
    gates(5,special,special)
    print("oracle controls and canonical lists",len(O.CANONICAL_SETS),
          "N=4 outside score, [1,3,4,7] equality at N=5")
    V = list(range(12,18))
    for W in (V[:-1], V[1:]):
        B,re,T,start,restricted,_,h,p,m1,m2 = gates(6,V,W)
        require(0 < restricted < B <= re < T and start != B, "distinct gates")
        require((B==re) == (W==V[:-1]), "internal mask comparison")
        require(m1 != h*p and m2 != h*h*p, "finite nonfactorization")
        print("N=6 V=12..17 W", W, "K=4 original, reelect, local, start, original and G miss",
              B,re,T,start,restricted)
    for J in (1,3,7):
        f,fp,void,wait,raw_bound,product = mesh(J)
        require(wait > 0 and product < void <= raw_bound, "finite product substitution fails")
        print("mesh",J,"G miss, prefix miss, joint void, need wait, path bound, formal product",
              f,fp,void,wait,raw_bound,product)
    print("suppression mass on G at N=9",suppression())
    V = list(range(12,19))+[1823]
    require(tall(1823)[0] == gates(8,V,[v for v in V if v!=14])[0], "fast integral check")
    v = 1820*lcm(*range(12,19))*2**2048+1
    B, base = tall(v)
    require(0 < B < base, "even saturated fast label changes the gate")
    q = (v-1)//1820
    require(1 < q+1 < v and F(v,1820)-q == F(1,1820) < F(1,8),
            "return from 1/v at displacement 1/1820 is a different winning lift")
    print("N=8 fast integral matched at 1823. Fast bits",v.bit_length(),
          "strict gate loss and different lift")
    algebra()
    print("PASS")


if __name__ == "__main__":
    main()
