"""Independent CDF and subset-count certificate. Neither imports nor reads the draft."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import accumulate, combinations
from math import ceil, prod

LEVEL = 8192
SCALE = 10**30
STOP = 4096


def need(ok, *why):
    if not ok:
        raise ValueError(why)


def odd_primes():
    survive = [True]*(STOP+1)
    ans = []
    for p in range(2,STOP+1):
        if survive[p]:
            if p>2:
                ans.append(p)
            for n in range(2*p,STOP+1,p):
                survive[n] = False
    return ans


def mesh():
    primes = odd_primes()
    # Certify both moment factors by averaging the two outcomes directly.
    moments = []
    for d,tail in [(1,1),(2,3)]:
        moment = prod((p-1+F(p,p-1)**d)*F(1,p) for p in primes)*F(STOP,STOP-tail)
        moments.append(moment)
    need(moments[0]<F(13,10) and moments[1]<2, "moments")
    # e^x <= (1-x/64)^(-64) by log(1-u)<=-u.
    need((1-F(STOP,4090*64))**64*3>1, "mgf")
    need(4**(4096//512)==65536 and STOP+1==4097 and 4097%6==5, "tail")
    print("primes",len(primes),"last",primes[-1],"moment upper bounds in millionths",
          *[ceil(m*10**6) for m in moments])
    # Exact law of rounding the product coordinate downward, no probability rounding.
    # In parallel reconstruct probability rounding with two arrays and count its error.
    den = 1
    exact = [0]*LEVEL+[1]
    rounded = [0]*LEVEL+[SCALE]
    errors = 0
    for p in primes:
        nx = [0]*(LEVEL+1)
        nr = [0]*(LEVEL+1)
        for k in range(LEVEL+1):
            dest = k - (k+p-1)//p
            need(0<=dest<=k and p*dest<=k*(p-1)<p*(dest+1),k,p)
            nx[k] += exact[k]*(p-1)
            nx[dest] += exact[k]
            moved, rem = divmod(rounded[k],p)
            if rem:
                moved += 1
                errors += 1
            nr[k] += rounded[k]-moved
            nr[dest] += moved
        den *= p
        exact = nx
        rounded = nr
        need(sum(exact)==den and sum(rounded)==SCALE and not rounded[0],p)
    cdf = list(accumulate(exact))
    dist = list(accumulate(rounded))
    # Each upward probability error contributes less than one scaled mass unit
    # to TV. An exact Markov step contracts TV. The sign is also checked below.
    for j,x in enumerate(cdf):
        delta = dist[j]*den-x*SCALE
        need(0<=delta<=errors*den,j,delta)
    print("probability rounding TV bound",errors,"units of",SCALE)
    table = []
    table_exact = []
    for k in range(LEVEL+1):
        b = min(LEVEL,k+(k//511))
        for a,mass,total in [(table,dist[b],SCALE),(table_exact,cdf[b],den)]:
            cap1 = (2*k*k+LEVEL-1)//LEVEL
            cap2 = (LEVEL*8*mass+3*total+8*total-1)//(8*total)
            a.append(min(LEVEL,cap1,cap2))
    need(table[0]==0 and table[-1]==LEVEL and table==sorted(table),"round monotonicity")
    need(table==table_exact,"exact vs directed cdf ceilings")
    print("identical 8193 CDF ceilings",sha256(str(table).encode()).hexdigest())
    return table


def lengths(t):
    # Compute window unions geometrically after splitting at their endpoints.
    a = [(t,2*t),(1-t,1)]
    b = [(0,t),(1-2*t,1-t)]
    def covered(intervals):
        cuts = sorted({c for i in intervals for c in i})
        return sum(v-u for u,v in zip(cuts,cuts[1:]) if any(l<=u<v<=r for l,r in intervals))
    need(covered(a)==covered(b)==min(2*t,1-t),t)
    need(covered(a+b)==min(1,4*t),t)
    return covered(a)


def even(t):
    both = t+max(0,min(1,4*t)-3*t)
    val = max(F(1,3),both)
    need(val==max(F(1,3),t,min(2*t,1-2*t)),t)
    return val


def price(lo,hi):
    # Test the price used in the manuscript against ALL possible break points.
    lower = max(F(1,3),lo,min(2*lo,1-2*hi))
    points = [lo,hi]+[t for t in (F(1,6),F(1,4),F(1,3)) if lo<t<hi]
    need(lower<=min(even(t) for t in points),lo,hi)
    return F(2)*F(1,lower)


def bottlenecks(weights):
    # For every cardinality r use the maximum bottleneck of an r-element
    # non-adjacent subset, computed by the gap-removing bijection.
    j = len(weights)
    ans = []
    for r in range(1,(j+1)//2+1):
        value = max(min(weights[i+b] for i,b in enumerate(sub))
                    for sub in combinations(range(j-r+1),r))
        ans.append(value)
    need(ans==sorted(ans,reverse=True),weights)
    return ans


def counts():
    points = Counter()
    tail = F(13,8192)
    mass = F(0)
    cases = 0
    # Closed endpoints have zero density. Only the two class bounds combined
    # are used at depth one, and the individual chain masses thereafter.
    for depth in range(1,12):
        cell = F(1,128*2**depth)
        for k in range(64):
            a = F(1,2**(depth+1))+cell*k
            b = a+cell
            need(a*2**(depth-1)>=F(1,4) and b*2**(depth-1)<=F(1,2),depth,k)
            mass += cell*F(depth,2)
            if depth==1:
                span = min(lengths(a),lengths(b))
                roots = [F(2)*F(1,span),F(2)]
            else:
                roots = [F(4),F(4)]
            for first in roots:
                costs=[first]+[price(a*2**i,b*2**i) for i in range(1,depth)]
                for bottleneck in bottlenecks(costs):
                    points[bottleneck] += cell*F(1,4)
                cases += 1
    need(mass+tail==F(1,2),"tail or measure")
    need(ceil(max(points))==6 and F(1,64)<F(1,36),"small w")
    ideal = sum(points.values())+tail
    need(ideal< F(1,2),ideal)
    print("classes x root bins",cases,"unique thresholds",len(points),
          "pre-packing mass",mass,"tail",tail,"post-packing cap",ideal)
    return points,tail


def certify(table,points,tail):
    values = []
    for hi in range(17,513):
        total = tail
        for ratio,area in points.items():
            k = min(LEVEL,ceil(ratio*hi*8))
            total += area*F(table[k],LEVEL)
        gap = total-F(hi-1,1024)
        need(gap<0,hi,total)
        values.append((gap,hi,total))
    print("cells checked",len(values),"all gaps SHA256",sha256(str(values).encode()).hexdigest())
    print("largest four (gap, right endpoint, envelope)")
    for gap,i,total in sorted(values,reverse=True)[:4]:
        print(gap,F(i,1024),total)
    need(max(values)==(F(-3891,1048576),256,F(257229,1048576)),"reported bound")


if __name__=="__main__":
    certify(mesh(),*counts())
