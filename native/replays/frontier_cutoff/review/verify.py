"""Exact finite falsification for the midpoint test, its selection rule and the block example."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
for par in (HERE, *HERE.parents):
    for sub in ("native", "base/native"):
        path = par.joinpath(sub)
        if (path / "oracle.py").is_file():
            sys.path.insert(0, str(path))
            break
    else:
        continue
    break
from oracle import CANONICAL_SETS, exact_p_N, exact_k_eff, exact_L, euler_phi


def check(truth, why):
    if not truth:
        raise ValueError(why)


def degree(V):
    pairs = Counter(x+y for x in V for y in V)
    return {v:sum(pairs[v+x] for x in V) for v in V}


def energy(V):
    return sum(n*n for n in Counter(x+y for x in V for y in V).values())


def parameters(W, n):
    W = sorted(W)
    check(n < 2*len(W) <= 2*n, "size")
    goal = F(2*len(W)-n, 5)
    j = len(W)
    while True:
        x = F(goal-(len(W)-j), sum(W[:j]))
        if W[j-1]*x <= 1:
            break
        j -= 1
    marks = {v:max(0, 1-x*v) for v in W}
    check(x > 0 and sum(min(x*v, 1) for v in W) == goal, "shortening")
    r = F(2*sum(marks.values()), n)
    check(r == 1 + F(3*(2*len(W)-n), 5*n), "raw target")
    return x, marks, r


def owners(V):
    at = {}
    for v in sorted(V):
        for j in range(v):
            c = F(j, v)
            winner = at.setdefault(c, v)
            check((winner == v) == all(j % (v//gcd(v,w)) for w in V if w < v), "mask")
    counts = Counter(at.values())
    check(sum(F(k,v) for v,k in counts.items()) == exact_k_eff(V), "effective count")
    return at


def fall3(i):
    return i*(i-1)*(i-2)


def sweep(V, W, n, reference=False):
    """All changes integrated on one integer mesh, explicitly expanding lifts before clipping."""
    x, marks, r = parameters(W,n)
    own = owners(V)
    sub = owners(W)
    q = n*lcm(*V)*x.denominator
    d = int(F(q,n)*x)
    check(d*n == x*q, "midpoint")
    event = defaultdict(Counter)
    event[0].clear()
    event[q].clear()

    def arc(c,v,key,weight=1,shift=0):
        a,b = c*q+shift, F(q,n*v)*weight
        check(a == int(a) and b == int(b), "mesh")
        for lift in (-q,0,q):
            lo = max(0,int(a-b)+lift)
            hi = min(q,int(a+b)+lift)
            if lo < hi:
                event[lo][key] += 1
                event[hi][key] -= 1

    for c,v in own.items():
        arc(c,v,"D")
        arc(c,v,"start",shift=d)
        arc(c,v,"end",shift=-d)
        if v in marks:
            arc(c,v,"Z",marks[v])
            # Independently intersect the two endpoint intervals on the same real line.
            a = int(c*q)
            b = q//(n*v)
            for lift in (-q,0,q):
                lo = max(0, a+lift+d-b, a+lift-d-b)
                hi = min(q, a+lift+d+b, a+lift-d+b)
                if lo < hi:
                    event[lo]["both"] += 1
                    event[hi]["both"] -= 1
    for v in set(V)-set(W):
        for j in range(v):
            arc(F(j,v),v,"comp",shift=d)
    for c,v in sub.items():
        arc(c,v,"Dsub")
        arc(c,v,"fresh",marks[v])
    state = Counter()
    hist = Counter()
    prev = 0
    for t in sorted(event):
        if t > prev:
            D,base,S,Z,Y = [state[k] for k in ("D","start","Dsub","Z","fresh")]
            check(Z == state["both"] and 0 <= Z <= Y <= S <= D and Z <= base, "domination")
            hist[D,base,S,Z,Y,state['end'],state['comp']] += F(t-prev,q)
        state.update(event[t])
        prev = t
    check(sum(hist.values()) == 1 and not any(state.values()), "endpoints")
    if reference:
        check(sum(w for (D,b,S,Z,Y,e,g),w in hist.items() if D == 0) == exact_p_N(V,n), "V miss")
        check(sum(w for (D,b,S,Z,Y,e,g),w in hist.items() if S == 0) == exact_p_N(W,n), "W miss")
    mean = sum(Z*w for (D,b,S,Z,Y,e,g),w in hist.items())
    check(mean == sum(F(2,n*v)*marks[v] for v in own.values() if v in marks) <= r, "mean")
    scores = {}
    for K in range(3, n+1):
        B,C,T,A = [sum(fall3(row[i])*w for row,w in hist.items() if row[j] <= K)
                   for i,j in ((3,0),(3,2),(4,2),(3,1))]
        check(B <= C <= T, "cutoff vs re-election")
        if V == W:
            check(B == T, "whole")
        if K == 3:
            check(T <= r*r, "cutoff 3")
        joint = sum(fall3(Z)*w for (D,b,S,Z,Y,e,g),w in hist.items() if max(D,b,e)<=K and g==0)
        check(0 <= joint <= B, "extra cuts")
        scores[K] = (B,C,T,A,joint)
    return marks, r, scores


def runner_tests():
    strict = {}
    tested = 0
    for name,(a,n) in CANONICAL_SETS.items():
        V = tuple(sorted(a))
        n = max(n,5)
        if len(V)*2 <= n:
            n = len(V)+1
        deg = degree(V)
        check(sum(deg.values()) == energy(V), name)
        order = sorted(V, key=lambda v:(deg[v],v))
        marks,r,scores = sweep(V,V,n,True)
        for m in sorted({n//2+1,len(V)-1}):
            if m*2 <= n or m > len(V):
                continue
            W = tuple(sorted(order[:m]))
            sm,s,su = sweep(V,W,n,True)
            tested += 1
            check(energy(W) <= sum(deg[v] for v in W), "local certificate")
            # Common midpoint measurements. The whole-list cutoff never depends on W.
            l1 = sum(abs(marks[v]-sm.get(v,0)) for v in V)
            a = len(V)-m
            check(l1 <= 2*a, "mark stability")
            for K,(B,C,T,A,joint) in su.items():
                check(abs(B-scores[K][0]) <= F(12*K*K*a,n), "B stability")
                for key,crit in [("full",B<C), ("owner",C<T), ("time",A!=B),("joint",0<joint<B)]:
                    if K>=4 and crit and B>0 and key not in strict:
                        strict[key] = name,n,m,K,B,C,T,A,joint
    check(len(strict)==4, "missing strict example")
    print("Canonical lists",len(CANONICAL_SETS),"sublist controls",tested)
    print("Examples use the lowest additive degrees, smaller speeds first on ties.")
    print("name N m K, original B, W cutoff only, W cutoff + re-election, start cutoff, joint")
    for key in sorted(strict):
        print(key,*strict[key])
    print("Genuine strict equality controls")
    for V,n in [((1,2,3,4),5),((1,2,3,4,5,7,12),8),((1,3,4,7),5)]:
        check(exact_p_N(V,n)==0 and exact_L(V)[0]==F(1,n), "equality")
        b,r,s = sweep(V,V,n,True)
        print(V,n,exact_p_N(V,n),"r",r,"B_n",s[n][0])
    V = (1,2,3,4,5,6,7,560*8**80)
    x,marks,r = parameters(V,8)
    check(x==F(3,140) and marks[V[-1]] == 0 and 2*x*V[-1] == 8*3*8**80, "different lifts")
    check(sum(V[:-1]) < V[-1], "positive winning share")
    print("Unbounded family 1..7 plus 560*8^80, x",x,"positive two-end hits for the last speed, zero same-lift hits")


def small_exhaustion():
    records=0
    for V in combinations(range(1,10),6):
        d = degree(V)
        for W in combinations(V,4):
            R = set(V)-set(W)
            # Fourfold Holder with one restricted coordinate.
            check(sum(d[v] for v in W)**4 <= energy(W)*energy(V)**3, "sparse contamination")
            for v in V:
                L = sum(v+x==y+z for x in W for y in V for z in V)
                check(L**4 <= len(V)**2*energy(W)*energy(V), "uniform deletion")
            check(sum(d[v] for v in R) >= energy(R), "degree lower bound")
            records+=1
    print("Mixed equal-sum bounds",records,"splits")


def arithmetic():
    for j in range(81):
        X = fall3(j)-7*j*(j-1)+20*j-20
        check(X==(j-1)*(j-4)*(j-5) and X>=(-20 if not j else 0), "integer minorant")
        check(j*j*max(0,j-1)==fall3(j)+2*j*(j-1), "weighted Cauchy")
    for i in range(1,1001):
        z = F(i,1000)
        r = 1+F(3,5)*z
        if z >= F(2,5):
            check(F(40,7)*z-F(8,5)*z*z-r**3 >= F(16,875), "large z")
        if z <= F(2,5):
            A = r-1+F(2,25)*z
            L = z*(F(r**4,A)-2*r*r)-r**3
            c=F(r*r,A)
            check(c >= 4*r and c <= F(4,z), "dual coefficient")
            check(L == z*((2*c-2)*r*r-c*c*A)-r**3, "dual minorant")
            for v in (0,1,2,3,4,5,10,10000):
                check(fall3(v) >= (2*c-2)*v*(v-1)-c*c*max(0,v-1), "dual polynomial")
            check(4*A < r and L == r*r*(F(8,17)-F(71,85)*z+F(9,17)*z*z) >= F(58,425), "small z")
    words=0
    for n in range(1,10):
        for bits in product(range(2),repeat=n):
            starts = [t for t,e in enumerate(bits) if not e]
            if not starts:
                continue
            words+=1
            total=F()
            def loss(i):
                return min(F(i,12), F(1,8))+min(F(i,40),F(1,4))
            for i in range(1,9):
                lags=[next(k for k in range(n) if not bits[(t+i+k)%n]) for t in starts]
                check(sum(lags)<=i*sum(bits), "stationary lag")
                d=loss(i)-loss(i-1)
                total+=F(d,n)*sum(loss(i+k) for k in lags)
            check(total <= F(loss(8)**2+sum((loss(i)-loss(i-1))**2 for i in range(1,9)),2), "charging")
    print("Polynomial controls",1000,"periodic words",words)


def block_counts(t, u, radius, short):
    """Conditional mass of each (full,short) count in a single translated block."""
    e = defaultdict(Counter)
    e[F(0)].clear()
    e[F(1)].clear()
    for j in range(1,u+1):
        for k,w in enumerate((radius,short)):
            for a in (-1,0,1):
                c = (-j*t)%1 + a
                l,r = max(0,c-w), min(1,c+w)
                if r > l:
                    e[l][k] += 1
                    e[r][k] -= 1
    law=Counter()
    last=F()
    state=Counter()
    for a in sorted(e):
        if last < a:
            law[state[0], state[1]] += a-last
        state.update(e[a])
        last=a
    check(sum(law.values())==1 and all(0<=z<=d<=u for d,z in law), "block slice")
    return law


def affine_model(n,h):
    """Exact integration. Conditional factorial mass of h independent identical slices.
    Counts probabilities vary affinely on each cell in t. Integrate degree <= h exactly.
    """
    u=n//h
    m=h*u
    w=F(2,n) * (1-F(2*m-n,5*m))
    radius=F(1,n)
    short=w*F(1,2)
    ends=(radius,-radius,short,-short)
    edges={F(0),F(1)}
    for a,b in product(ends,repeat=2):
        for k in range(1,u):
            for l in range(k):
                edges.add(F((a-b)%1+l,k))
    edges=sorted(edges)
    check(h<=5, "quadrature range")
    # Use the Lagrange formula in all degrees for independence from a table.
    nodes=[F(2*i+1,2*h+2) for i in range(h+1)]
    weights=[]
    for x in nodes:
        poly=[F(1)]
        for y in nodes:
            if x==y:
                continue
            poly=[F(a-y*b,x-y) for a,b in zip([0]+poly,poly+[0])]
        weights.append(sum(F(c,k+1) for k,c in enumerate(poly)))
    for j in range(h+1):
        check(sum(v*x**j for v,x in zip(weights,nodes))==F(1,j+1), "quadrature moments")
    byD=Counter()
    miss=F()
    for L,R in zip(edges,edges[1:]):
        for node,weight in zip(nodes,weights):
            law=block_counts(L+(R-L)*node,u,radius,short)
            old={(0,0):F(1)}
            for _ in range(h):
                new=Counter()
                for (i,j),a in old.items():
                    for (k,l),b in law.items():
                        new[i+k,j+l]+=a*b
                old=new
            mass=weight*(R-L)
            miss += mass*old.get((0,0),0)
            for (d,z),p in old.items():
                byD[d]+=mass*p*fall3(z)
    return w,miss,byD


def main_block_checks():
    for h,u,n in [(3,4,12),(3,6,20),(4,5,20),(5,4,21)]:
        w,miss,D = affine_model(n,h)
        r=h*u*w
        check((1-F(2*u,n))**h <= miss <= (1-F(2*u,n))**h + F(2*h*u*u,n*n), "miss sandwich")
        # Order and placements for three different blocks or exactly two blocks.
        three=h*(h-1)*(h-2)*(u*w)**3
        two=3*h*(h-1)*u*(u-1)*w*w*u*w
        one=Counter()
        for ell in range(2,u):
            for q in range(1,(u-1)//ell+1):
                one[ell,q] = 6*h*w*w*(ell-1)*(u-ell*q)*F(euler_phi(q),ell*q)
        check(sum(D.values())==three+two+sum(one.values()), "one-block cone")
        for k in range(4,n+1):
            T=sum(p for d,p in D.items() if d<=k)
            lower = three-F(40,k)+(1-F(4,k))*sum(p for (l,q),p in one.items() if k*q>4*u)
            upper = three+two+sum(p for (l,q),p in one.items() if l<k)
            check(lower<=T<=upper, "full truncation bounds")
        print("Exact affine model, h u N",h,u,n,"miss",miss,"uncut",sum(D.values()),"K=4",D[3]+D[4],"r^3",r**3)
    for h,n in [(3,19),(7,64),(8,201),(9,511)]:
        Q=n**12
        u=n//h
        V=tuple(Q**(h+1)+Q**j+i for j in range(1,h+1) for i in range(1,u+1))
        x,marks,r=parameters(V,n)
        check(sum(V)*x==F(2*len(V)-n,5), "no saturation")
        check(max(abs(b-F(n*r,2*len(V))) for b in marks.values()) <= F(2,Q), "nearly equal")
        deg=degree(V)
        check(sum(deg.values())==(2*h*h-h)*(2*u**3+u)//3 and max(deg.values())<=2*h*u*u, "block degree")
        g=gcd(*V)
        check(g==1 and max(V)<2*min(V) and max(V)>n**(12*h), "height")
        # A single exact cleared time per full list. No large arc sweeps.
        check(all(min(v,2*max(V)-v)*n > 2*max(V) for v in V), "strict clearance at 1/(2 max V)")
        print("Actual block list N h u",n,h,u,"height bits",max(V).bit_length(),"E/N^3",F(sum(deg.values()),n**3))
    for u in range(4,150):
        for l in range(2,u):
            scaled = F(2*(l-1),u*u*l)*sum(F(euler_phi(q),q)*(u-l*q) for q in range(1,(u-1)//l+1))
            check(0<=scaled<=F(1,l),"triangular majorant")
    print("Totient sums u=4..149, 3<=h<=5 exact integration, 4 high integer controls")


def splitting_tests():
    n=17
    V=tuple(range(1,n))
    G=tuple(range(1,6))
    W=tuple(range(6,n))
    check(exact_p_N(V,n)==0 and exact_p_N(G,n)>0, "non-sparse exclusion")
    check(all(s[0]==0 for s in sweep(V,W,n,True)[2].values()), "no triple on a ladder")
    g=owners(G)
    full=owners(V)
    check(all(full[c]==g[c] for c in g), "prefix election")
    G2=tuple(range(6,n))
    own=owners(G2)
    diff=exact_k_eff(G2)-sum(F(1,v) for v in full.values() if v in G2)
    check(diff>0 and diff==sum(F(1,v) for c,v in own.items() if full[c]!=v), "suppression charge")
    for rad in [F(1),F(1,3),F(1,29)]:
        lost=sum(F(2*rad,n*v) for c,v in own.items() if full[c]!=v)
        check(lost == F(2*rad*diff,n), "small radius")
    print("Ladder n=17 nonsparse W, triple zero, p(G)",exact_p_N(G,n),"suppression in reverse direction",diff)
    # Illustrative thresholds only. No universal numerical parameter is claimed.
    h=103
    for V,n in [(tuple(range(1,h)),h),
                (tuple(range(1,22))+tuple(5**(j+3) for j in range(h-21)),h),
                (tuple(3**j for j in range(h)),h)]:
        d=degree(V)
        levels=[F(1,2**j) for j in range(1,11)]
        sets=[{v for v in V if d[v]>=t*n*n} for t in levels]
        i=next(j for j in range(len(sets)-1) if 8*len(sets[j+1]-sets[j])<=n)
        W=set(V)-sets[i]
        check(energy(W) <= levels[i]*n**3,"prefix degree")
        R=sorted(V,key=lambda v:(-d[v],v))[n//2:]
        print("Illustrative degree cut",len(V),n,levels[i],len(sets[i]),"E(R)/n^3",F(energy(R),n**3))


def real_mesh(V,G,n,J):
    W=tuple(sorted(set(V)-set(G)))
    x,marks,r=parameters(W,n)
    den=n*x.denominator*J*lcm(*V)
    step=int(F(2*den*x,n*J))
    check(step*n*J==2*den*x,"exact displacement")
    check(len(G)==1 and step*G[0]*n < den, "single-bit sampling")
    horizon=J+2+(2*den)//(step*n*G[0])
    check(horizon*step < 2*den,"lift range")
    centers=[(int(c*den)+w*den,den//(n*v),v in W)
             for c,v in owners(V).items() for w in (-1,0,1,2,3,4)]
    # Use raw G centers, as elected G need not recover raw G alone.
    raw=[(den*j//v,den//(n*v)) for v in G for j in range(v)]
    edges={0,den}
    for i in range(horizon+1):
        for c,b,w in centers:
            edges.update(((c-b-i*step)%den,(c+b-i*step)%den))
        for c,b in raw:
            edges.update(((c-b-i*step)%den,(c+b-i*step)%den))
    edges=sorted(edges)
    pr=bad=delay=pair=first=0
    for a,b in zip(edges,edges[1:]):
        t2=a+b
        def gb(i):
            return any((t2+2*i*step-2*c+2*r)%(2*den)<4*r for c,r in raw)
        if gb(0):
            continue
        pr+=b-a
        def hits(i):
            return {c for c,r,w in centers if w and abs(t2+2*i*step-2*c)<2*r}
        start=hits(0)
        check(start,"initial miss not covered")
        first+=len(start)*(b-a)
        pair+=len(start)*(len(start)-1)*(b-a)
        if start & hits(J):
            continue
        bad+=b-a
        i=next(j for j in range(1,J+1) if not start & hits(j))
        l=next((j for j in range(i,horizon+1) if not gb(j)),None)
        check(l is not None,'return beyond computed horizon')
        check(hits(l)-start and start & hits(i-1),"coverage at return")
        if l>i:
            delay+=b-a
    return F(pr,den),F(bad,den),F(delay,den),F(pair,pr)-F(first,pr)**2


def mesh_cases():
    for V,n in [((1,3,4,7),5),((1,2,3,4,5,7,12),8),(tuple(range(1,10)),10)]:
        rows = [real_mesh(V,(g,),n,3) for g in V]
        check(all(a[0]==1-F(2,n) and a[1]>0 and a[3]<0 for a in rows), "conditional control")
        check(rows[-1][2]>0,"delayed return")
        print("Real mesh",n,"G singletons",len(rows),"last label F, F&Z=0, delayed, pair defect",*rows[-1])


def high_certificate():
    # This one integer family is handled by proved inequalities, without enumerating its arcs.
    h,u,K=201,8192,8192
    n=h*u
    Q=n**12
    w=F(8,5*n)
    den=lcm(*range(1,u+1))
    phi=[0]+[euler_phi(i) for i in range(1,u)]
    inner=sum((den//(l*q))*(l-1)*(u-l*q)*phi[q]
              for l in range(2,u) for q in range(4*u//K+1,(u-1)//l+1))
    # l*q<=u, so den//(l*q) is exact in every summand.
    same=6*h*w*w*F(inner,den)
    three=h*(h-1)*(h-2)*(u*w)**3
    score=three-F(100,K)+(1-F(5,K))*same-F(20*n**5,Q)
    miss=(1-F(2,h))**h-F(20*n**2,Q)
    check(score-F(8,5)**3>F(1,25) and miss>F(1,8) and F(2,h)<F(1,100),"certificate")
    print("I_K finite lower bound, h u N K",h,u,n,K,"excess >1/25, miss >1/8, max degree <1/100")



def range_controls():
    # Preserve the full election and complement, while replacing W by an upper prefix U.
    cases=0
    diffs=0
    for name,(a,n) in CANONICAL_SETS.items():
        V=tuple(sorted(a))
        n=max(5,n)
        own=owners(V)
        # Smallest case has no room for a nonempty complement with two majorities.
        G=(V[len(V)//3],) if len(V)-2>n//2 else ()
        W=tuple(v for v in V if v not in G)
        first=owners(W)
        for size in sorted({len(W)-1,n//2+1}):
            if size<=n//2 or size>=len(W):
                continue
            U=W[:size]
            cases+=1
            delta=F(len(W)-len(U),n)
            sub=owners(U)
            check(all(first[c]==v for c,v in sub.items()),"prefix fractions")
            x,m,r=parameters(W,n)
            y,b,s=parameters(U,n)
            check(0<=exact_p_N(U,n)-exact_p_N(W,n)<=2*delta, "miss transfer")
            check(0<=F(2,n)*(exact_k_eff(W)-exact_k_eff(U))<=2*delta,"mass transfer")
            check(sum(abs(m[v]-b.get(v,0)) for v in W)<=2*n*delta, "absolute mark transfer")
            check(abs(r**3-s**3)<=10*delta, "cubic center")
            # Both start counts on one circle. Three whole-list cuts use U's displacement.
            edges=defaultdict(Counter)
            edges[0].clear()
            edges[1].clear()
            def gate(c,v,tag,shift=0,weight=1):
                l=(c-shift-F(1,n*v))%1
                rr=l+F(2*weight,n*v)
                for off in (0,-1):
                    left,right=max(0,l+off),min(1,rr+off)
                    if left<right:
                        edges[left][tag]+=1
                        edges[right][tag]-=1
            for c,v in own.items():
                for i in range(3):
                    gate(c,v,i,F(i*y,n))
                if v in m:
                    gate(c,v,"w",weight=m[v])
                if v in b:
                    gate(c,v,"u",weight=b[v])
            for c,v in first.items():
                gate(c,v,"wi",weight=m[v])
                if v in b:
                    gate(c,v,"ui",weight=b[v])
            for v in G:
                for j in range(v):
                    gate(F(j,v),v,"g")
            val=Counter()
            prev=0
            loss=Counter()
            for t in sorted(edges):
                if t>prev:
                    weight=t-prev
                    check(0<=val["w"]<=val["wi"] and 0<=val["u"]<=val["ui"],"internal increase")
                    check(val["w"]<=val[0] and val["u"]<=min(val[i] for i in range(3)), "actual cuts")
                    loss["void"]+=weight*((val["wi"]==0)!=(val["ui"]==0))
                    for idx,j in (("w","u"),("wi","ui")):
                        loss[idx]+=weight*abs(val[idx]-val[j])
                    if not val["g"]:
                        for k in (4,6,n):
                            if max(val[i] for i in range(3))<=k:
                                loss[k]+=weight*abs(fall3(val["w"])-fall3(val["u"]))
                val.update(edges[t])
                prev=t
            check(not any(val.values()),"cross cuts")
            check(max(loss[j] for j in ("w","wi","void"))<=4*delta,"mean and void transfer")
            check(all(loss[k]<=12*k*k*delta for k in (4,6,n)),"frozen shift cubic")
            diffs+=int(loss[4]>0)
    check(diffs>0,"trivial clipping transfers")
    for a in range(101):
        p=F(a,100)
        for i in range(101):
            s=F(i,100)
            aa=p*(1-s)
            mu=1+F(aa,2)
            check(mu+s>=1+F(p,2), "one scale implies whole-prefix mass")
            check(F(4*mu-mu**2,6)>=F(1,2), "two-moment miss test")
    print("Frozen shifts on actual prefixes",cases,"strict differences at 4",diffs,"mass checks",101**2)


if __name__=="__main__":
    runner_tests()
    splitting_tests()
    small_exhaustion()
    arithmetic()
    mesh_cases()
    range_controls()
    main_block_checks()
    high_certificate()
