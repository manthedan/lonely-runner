"""Exact Wave 74C marked windows and two terminal neighbors."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement


def check(ok, label):
    if not ok:
        raise AssertionError(label)


C = (1, 2, 3, 6)
W = (2, 2, 1, 1)


def cls(i):
    return (i % 2 == 0) + 2*(i % 3 == 0)


G = F(6079,10000)


REF2 = (
    "000000000000004030202000101010101000000080706050403020201010101010100000"
    "00807060504030202010101010101000a090807060504030202010101010101000000000"
    "000000000000000000000000000020200000101010101010100000000000000000000000"
    "000000403030202020101010101010101010000000000000000000000000000040003020"
    "202000101010101010101000000000000000a09080706050404030302020201010101010"
    "10101010a0a0908070605040302020101010101010000000000000000000000061514141"
    "3131002020001010101010101010000000000000aeae9e81716151414130302020201010"
    "101010101010100000000000000000000000000000410031002020001010101010101010"
    "000000000000a2a29282716150404030302020201010101010101010100000000000bfa3"
    "a39382716151414131312020201010101010101010100000000000000000000000000000"
    "002000000000101010101010101000000000000000000000003000202020001010101010"
    "101010101010000000000000000000000000002020200000001010101010101010100000"
    "000000000000004030302020202010101010101010101010101000000000000000000040"
    "303020202020101010101010101010101010"
)
MOVES2 = [(213, 0, 0), (146, 1, 0), (17, 295, 0), (161, 1023, 0), (280, 0, 0), (86, 0, 0), (11, 1, 0), (420, 1, 0), (51, 1023, 0)]


REF3 = (
    "000000807060504030202010101010101000a090807060504030202010101010101000a0"
    "90807060504030202010101010101000a090807060504030202010101010101000000000"
    "000000000000000000000031000020200000001010101010101010100000000000000000"
    "000000000041003000202020101010101010101010101010000000000000000000000000"
    "004100312020202000101010101010101010101000000000000000918171615040403030"
    "2020202010101010101010101010101000a0908070605040302020101010101010000000"
    "0000000000830062514141313121212120000010101010101010101010000000000000a3"
    "938371615141413131212020201010101010101010101010100000000000000000000062"
    "520041313121212020000010101010101010101010000000000000a29282726252414131"
    "3020202020101010101010101010101010aa0000a7a5a5a5938373625241413131212121"
    "211010101010101010101010100000000000000000000000000000000000000000002000"
    "000000000000101010101010101010101000000000000000000000000000000000000000"
    "202020000000001010101010101010101010101010000000000000000000000000000000"
    "000000002020200000000000101010101010101010101010100000000000000000000000"
    "000000003000202020202000101010101010101010101010101010101000000000000000"
    "000000000000000030000020202020000010101010101010101010101010101010"
)
MOVES3 = [(293, 0, 0), (341, 0, 0), (148, 0, 0), (174, 63, 0), (438, 1, 0), (221, 0, 0), (556, 1, 0), (147, 7, 0), (343, 1023, 127)]


# Wave 73C Steps 18-20. Reconstruct both certified all-threshold tables.
def witness(R):
    eps = F(3,100) if R==2 else F(3,400)
    REFERENCE,MOVES = (REF2,MOVES2) if R==2 else (REF3,MOVES3)
    mass = {1: F(13*9, 160), 2: F(13*11, 160)} if R==2 else {1:F(18,25),3:F(22,25)}
    check(sum(mass.values()) == (F(13,8) if R==2 else F(8,5)), "majorant cost")
    types = list(product(mass, C))
    cells = []
    for (a,i),(b,j) in combinations_with_replacement(types, 2):
        if cls(i) & cls(j):
            continue
        B, A = F(a+b, 2), F(b-a, 2)
        cuts = sorted({F(k, 12) for k in range(6*(a+b)+1)} |
                      {F(s, d) for d in range(1, 11) for s in (A, B)})
        for x, y in zip(cuts, cuts[1:]):
            cells.append((a,i,b,j,x,y))
    check(len(REFERENCE) == 2*len(cells) == (972 if R==2 else 1146), "contact cells")

    def column(k, f, g):
        a,i,b,j,x,y = cells[k]
        check(g & f == g and 2*y*f.bit_length() <= a+b and 2*y*g.bit_length() <= b-a, "orders and matching")
        q = F(6079, 10000)*mass[a]*mass[b]*W[cls(i)]*W[cls(j)]*(y-x)
        q *= F(1 if (a,i)==(b,j) else 2, 24*a*b)
        v = [F(0)]*9
        for d in range(1, f.bit_length()+1):
            if not (f >> (d-1)) & 1:
                continue
            w = (g >> (d-1)) & 1
            v[(a//2)*4+cls(d*i)] += F(q*(1+w), 2*d)
            v[(b//2)*4+cls(d*j)] += F(q*(1-w), 2*d)
            v[8] += F(q*(1-w)*(x+y), 2)
        return v


    ideals = [s for s in range(1024) if all(not (s >> (d-1)) & 1 or (s >> (e-1)) & 1
              for d in range(1,11) for e in range(1,d) if d % e == 0)]
    def mask(s):
        return {"b":959, "e":5, "f":31}.get(s,(1 << int(s,16))-1)
    refs = [(k,mask(REFERENCE[2*k]),mask(REFERENCE[2*k+1])) for k in range(len(cells))]
    cols = {k:column(*k) for k in refs+MOVES}
    target = [F(mass[a]*W[cls(i)], 6*a) for a,i in types]+[F(1)]


    original = target[:]
    extras = [(k,1,0) for k,(a,i,b,j,x,y) in enumerate(cells) if not x and (a==2 or R==3)]
    for k in extras:
        cols[k] = column(*k)
    target = [t-eps*sum(cols[k][z]-cols[refs[k[0]]][z] for k in extras)
              for z,t in enumerate(target)]
    rhs = [t-sum(v) for t,v in zip(target,zip(*(cols[k] for k in refs)))]
    mat = [[x-y for x,y in zip(cols[k],cols[refs[k[0]]])] for k in MOVES]
    system = [list(v)+[b] for v,b in zip(zip(*mat), rhs)]
    for i in range(9):
        j = next(j for j in range(i,9) if system[j][i])
        system[i], system[j] = system[j], system[i]
        system[i] = [F(x, system[i][i]) for x in system[i]]
        for h in range(9):
            if h != i:
                system[h] = [x-system[h][i]*y for x,y in zip(system[h],system[i])]
    sol = [r[9] for r in system]
    weights = {k:F(1) for k in refs}
    for k,x in zip(MOVES,sol):
        weights[k] = x
        weights[refs[k[0]]] -= x
    for k in extras:
        weights[k]=weights.get(k,F(0))+eps
        weights[refs[k[0]]]-=eps
    check(min(weights.values())>=0,"weights")
    for k,f,g in weights:
        check(f in ideals and g in ideals, "ideal")
    for k in range(len(cells)):
        check(sum(w for (l,f,g),w in weights.items() if l==k)==1, "mixture")
    check(all(sum(cols[k][z]*w for k,w in weights.items())==t for z,t in enumerate(original)),
          "balances and volume")

    # Net mixed and direct long measures in the separation variable.
    for (k,f,g),r in weights.items():
        a,i,b,j,x,y = cells[k]
        if b!=R or not r:
            continue
        mult = 1 if (a,i)==(b,j) else 2
        for d in range(1,11):
            if (f^g)>>(d-1)&1:
                density=G*mass[a]*mass[b]*W[cls(i)]*W[cls(j)]*mult*r*F(1,24*a*b*d*d)
                yield a,cls(d*j),x*d,y*d,density


def mark_weights(alpha,beta):
    return [alpha*beta,beta,alpha,F(1)]


def mean(w):
    return F(sum(v*n for v,n in zip(w,W)),6)


def gain(x,y,u,v,k,N):
    total=F(0)
    for d in range(1,N+1):
        A=F(d*(x+y),2)
        for i,j in product(C,repeat=2):
            if cls(i)&cls(j):
                continue
            w=u[cls(d*i)]*v[cls(d*j)]
            B=F(2*d*x*y*w,k)
            check(A==B==0 or 0<=B<A,"central cap")
            J=1 if A>=1 else 1-F((1-A)**2,1-B)
            total+=F(G*W[cls(i)]*W[cls(j)]*w*J,24*d*d)
    return total


def harmonic(N):
    return sum(F(1,d) for d in range(1,N+1))


def long_test(R):
    if R==2:
        L,P,x,N=F(5,12),F(143*5,320*12),F(1,100),300
        upper,lower=F(123,10**6),F(147,10**6)
    else:
        L,P,x,N=F(9,10),F(22*3,25*10),F(1,50),120
        upper,lower=F(344,10**6),F(652,10**6)
    cut=[F(1,2),F(1,4),F(1,3),F(1,10)]
    def triangle(t,a,b):
        return F(max(0,t-a)**2-max(0,t-b)**2,2)
    bound=F(0)
    for a,j,s,t,density in witness(R):
        if a==R:
            bound+=density*triangle(L,s,t)
            if R==2:
                check(t<=F(1,12) or s>=L,"direct support")
                bound+=density*triangle(F(L,6),s,t)
        elif R==2:
            check(s>=cut[j],"terminal threshold")
        else:
            bound+=density*triangle(F(L,2),s,t)
    if R==2:
        for i,j in combinations_with_replacement(range(4),2):
            if cut[i]+cut[j]<L:
                check((i,j) in ((1,3),(3,3)),"short gap types")
        check(F(1,12)<F(cut[1]+cut[3],2) and F(L,2)<cut[1]+min(cut),"halved gap")
        check(F(L,6)<2*min(cut),"sixth gap")
    u=mark_weights(F(3,5),F(7,10))
    k=2*P*mean(u)
    required=F(P**2*gain(x,x,u,u,k,N)-P*x*mean([z*z for z in u]),k*harmonic(N))
    check(bound<upper<lower<required,"incompatible gap energy")
    print("R",R,"overlap below",upper,"and above",lower)


def old_ceiling():
    h,l,k=F(154,1000),F(358,1000),F(69,100)
    x=[0,h,F(h,l),1]
    w=[1,1,l,l]
    p=[F(z,1000) for z in (-257,149,124,444)]
    q=[F(z,1000) for z in (-270,58,528,407)]
    bounds=[]
    for i,j in combinations_with_replacement(range(4),2):
        a,b=w[i],w[j]
        v=gain(x[i],x[j],[a]*4,[b]*4,k,13)-x[i]*a*a-x[j]*b*b
        v+=F(p[i]*q[j]+p[j]*q[i],2)
        bounds.append((F(v,4*harmonic(13)*max(k,F(a+b,2))),i,j))
    check(min(bounds)==(F(3036743716878778139,569898651722400000000),3,3),"fixed old ceiling")


def uniform():
    h,l,k=F(2007,10000),F(3739,10000),F(6968,10000)
    eta=F(61,10000)
    N=13
    def row(*z):
        return [F(v,10000) for v in z]
    a=row(10000,8232,7930,8977)
    b=row(10000,8822,9169,8853)
    p=row(-2546,378,354,2594,2294,1583,2077,3505)
    q=row(-2130,996,511,1385,2495,5122,3972,5050)
    r=row(-3057,-777,-284,839,1157,4373,4311,3978)
    check(p[0]<0<p[-1] and 0<h<l<1 and 2*max(h,l*l)<k,"knots and cap")
    check(all(0<z<=1 for z in a+b),"mark weights")
    t=F(h,l)
    nodes=[0,F(h,2),F(h,2),h,h,t,t,1]
    u=[[z*(1 if i<5 else l) for z in mark_weights(a[i//2],b[i//2])] for i in range(8)]
    D=[x*mean([z*z for z in w]) for x,w in zip(nodes,u)]
    margins=[]
    for i,j in combinations_with_replacement(range(8),2):
        value=gain(nodes[i],nodes[j],u[i],u[j],k,N)-D[i]-D[j]
        for v,cost in ((q,k),(r,F(mean(u[i])+mean(u[j]),2))):
            margins.append(value+F(p[i]*v[j]+p[j]*v[i],2)-4*eta*harmonic(N)*cost)
    check(len(margins)==72 and min(margins)>F(1,20000),"two ledgers")
    print("Uniform budget",F(3,4)+F(eta,2),"72 margins above 1/20000")


if __name__=="__main__":
    zeta=sum(F(1,d*d) for d in range(1,201))
    check(G*(zeta+F(1,200))<1,"primitive density")
    old_ceiling()
    long_test(2)
    long_test(3)
    uniform()
