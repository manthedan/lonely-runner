"""Wave 76B. Exact screens and certificates. Read the frozen data beside oracle."""
import sys
from pathlib import Path
try:
    import oracle
except ModuleNotFoundError:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    import oracle

import ast
import json
from fractions import Fraction as F
from itertools import product

REPLAYS = Path(oracle.__file__).parent.joinpath("replays")
C, A = F(9, 4), F(7, 4)
PRIMES = (3, 5, 7, 11, 13, 17, 19)


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def controls():
    zeros = {name for name, (v, n) in oracle.CANONICAL_SETS.items()
             if oracle.exact_p_N(v, n) == 0}
    check(zeros == {"EX_CONSEC_12", "EX_DOUBLES_12", "EX_TRIPLES_PLUS1_12",
                    "EX_TWOGRID_ZERO", "EX_N12_CAP"}, "frozen controls")
    check(oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5), "coprime")
    check(oracle.verify_239_240_exact() and oracle.verify_g2_barrier_exact()
          and oracle.verify_f_kill_mass() and oracle.verify_parity_occupancy(), "oracle")
    check(oracle.four_ray_covers() == (24370, 30000, 48, 1920, 144), "four rays")


def check_frame(x, z):
    q = z-x
    check(0 < x < q*F(1, 2) and 1 < q < 2 and 2*q-x > C and z < C, (x,z))


def geometry():
    # Affine margins at both endpoints and strictness in the interior.
    # z is the outer label, q=z-x and y=z-2x.
    for l, r, bounds in (
        (0, F(1,2), lambda x: ([A, 1+2*x, (C+3*x)*F(1,2)], [2, A+x])),
        (0, F(3,8), lambda x: ([1+2*x, (C+3*x)*F(1,2)], [A])),
        (F(3,8), F(5,8), lambda x: ([2, 1+2*x, (C+3*x)*F(1,2)], [C, A+x])),
        (F(1,2), F(3,4), lambda x: ([1, C-2*x], [A-x])),
        (F(7,8), 1, lambda x: ([1+x, C-x], [2])),
    ):
        for x in (l, r, (l+r)*F(1,2)):
            lo, hi = bounds(x)
            check(max(lo) <= min(hi) and (x in (l,r) or max(lo) < min(hi)), (x, bounds))
    for x in (F(5,8), F(3,4)):
        y = F(3,2)-x
        check(F(3,4) <= y <= F(7,8) and x+2*y >= C and 2 < y+2*x <= C, "matching")
    for z in (A, F(15,8), 2):
        x = F(1,4)+F(3,4)*(z-A)
        check(1 <= z-2*x and z-x < A and 2*z-3*x > C, "strip transport")
        check_frame(x,z)
    # At least one full or sum >= 2 implies the conditional inequality.
    for a,b,c,d in product(range(9), repeat=4):
        if max(a,b,c,d)==8 or a+b+c+d>=16:
            check((8-b)*int(a<8)<=c+d, "pivot")
    for p in PRIMES:
        for x,y in product(range(p), repeat=2):
            if x or y:
                check(sum(t%p==0 for t in (x,y,x+y,x-y))<=1, "same pair")
        check(all(k%p for k in (-2,-1,1,2)), "odd determinant")
        check(2*(p-1)+(p-1)*(p-2)==p*(p-1), "axis coupling")


def transfer():
    for x in (0,F(1,4),F(1,2)):
        y=F(11,8)-x*F(1,2)
        check(C*F(1,2)<=y<=F(11,8)<=x+y<=F(13,8) and x+2*y<3, "M")
    for x in (F(1,2),F(9,16),F(5,8)):
        z=F(21,16)+F(3,2)*x
        if x<F(5,8):
            check_frame(x,z)
        check(1<=z-2*x<=F(17,16) and F(25,16)<=z-x<=F(13,8)
              and F(33,16)<=z<=C, "four transport")
    for p in PRIMES:
        for k in (3,4):
            rows=[[F(0)]*p for _ in range(k)]
            for x,z in product(range(p),repeat=2):
                if not x and not z:
                    continue
                symbols=(x,z,z-x,z-2*x)[:k]
                if p==3 and k==4:
                    w=F(int(z!=0),p*(p-1))
                elif any(a%p==0 for a in symbols):
                    w=F(1,p*(p-1))
                else:
                    w=F(p-k,p*(p+1-k)*(p-1))
                for row,a in zip(rows,symbols):
                    row[a%p]+=w
            for i,row in enumerate(rows):
                target=[F(0),F(1,2),F(1,2)] if (p,k,i)==(3,4,1) else [F(1,p)]*p
                check(row==target,(p,k,i))
    # Lift binary laws and check each unary image through five digits.
    for n in (2,4,8,16,32):
        for k in (3,4):
            counts=[[0]*n for _ in range(k)]
            for x,z in product(range(n),repeat=2):
                if (x-z)%2:
                    for row,a in zip(counts,(x,z,z-x,z-2*x)):
                        row[a%n]+=1
            for i,row in enumerate(counts):
                check(row==([0,n]*(n//2) if i==2 else [n//2]*n), "binary")
    check(F(3,2)*F(2,3)==1 and F(5,8)*3==F(15,8) and F(3,4)*3==C, "pure images")
    # (start,end,parity,load) on sixteenths. Credit odd mass once.
    loads=[(18,22,1,4),(22,26,0,2),(22,26,1,2),
           (25,26,1,4),(16,17,0,2),(16,17,1,2)]
    check(max(sum(w for a,b,r,w in loads if a<=i<b and r==e)-e
              for i in range(16,26) for e in (0,1))==5, "overlap")
    check(F(1,4)*F(1,3)*F(5,12)-F(1,2)*(F(2,3)-F(5,8))==5*F(1,360), "gap")


def cylinders():
    # At x=3/10 and z=9/5 the two partners lie strictly in the gap.
    x,z=F(3,10),F(9,5)
    check_frame(x,z)
    check(1<z-2*x<z-x<A and A<z<2 and F(1,4)<x<F(7,16), "incidence cell")
    # At each odd prime the two marks have three possible primitive
    # divisibility states. Their exact Haar weights before normalization
    # count the nonzero pairs giving each state.
    total=0
    high_missing=0
    low_missing=0
    for states in product((0,1,2),repeat=len(PRIMES)):
        n=1
        for p,state in zip(PRIMES,states):
            n*=(p-1)**(2 if state==0 else 1)
        low=1 in states
        high=all(a==2 for a in states)
        check(not (low and high), "primitive joint cover")
        total+=n
        high_missing+=n*int(high)
        low_missing+=n*int(low)
    expected=1
    for p in PRIMES:
        expected*=p*p-1
        # Removing this prime from the high omission condition creates
        # a primitive hole. The low input is divisible by p alone.
        pattern=tuple(1 if k==p else 2 for k in PRIMES)
        check(1 in pattern and all(a==2 for k,a in zip(PRIMES,pattern) if k!=p),
              "indispensable prime")
    check(total==expected and 0<high_missing<low_missing<total,"CRT count")
    # Check determinant reduction with both orientations in the low square.
    # A same-sign pair with lower abscissa >=3/4 has difference <3/2.
    check(C==3*F(3,4) and C-F(3,4)==F(3,2), "pigeonhole")
    check(all(k%p for k in (1,2) for p in PRIMES),"independent marks")


def chains():
    bands = ((F(1,4),F(7,16)),(F(7,8),F(1)))
    check(bands[0][1]*2==bands[1][0] and bands[0][0]*4==bands[1][1], "partition")
    check(sum(b-a for a,b in bands)*F(4,3)==F(5,12), "saving")
    check(F(3,16)*F(2,3)==F(1,8), "variable strip")
    for j in range(13):
        vals = [sum(bits) for bits in product((0,1),repeat=j+1)
                if all(a+b<=1 for a,b in zip(bits,bits[1:]))]
        check(max(vals)==(j+2)//2, "path")
        check((j+2)//2-(j+1)//2==int(j%2==0), "even depth")
    u = v = F(1)
    for p in PRIMES:
        u *= F(p-1,p)
        v *= F(1,p)
        mass = F(5,4)-v*F(1,8)-(1-u)*F(5,12)
        check((mass < 1)==(p>=13), "initial segments")
    check((u,v)==(F(110592,323323),F(1,4849845)), "prime measures")
    check(mass==F(12620633,12932920) and mass+u*F(1,20)==F(755401,760760)<1, "strip")
    check(F(9,8)+(u-v)*F(1,8)>1, "combined")
    check(F(1,4)>F(1,2)*F(1,8) and F(1,3)>F(1,16), "pressure")
    check(F(3,4)+(1+F(8,15))*F(1,8)==F(113,120)
          and F(113,120)+F(8,15)*F(1,20)==F(581,600)<1, "four")
    check(A-F(83,50)+F(1,100)==F(1,10) and F(83,50)<F(5,3), "collars")


def frozen(wave, keys):
    # Read only integer and string data, without running another verifier.
    tree = ast.parse(REPLAYS.joinpath("wave"+wave, "verify.py").read_text())
    def plain(n):
        if isinstance(n, ast.Tuple):
            return tuple(plain(t) for t in n.elts)
        check(isinstance(n,ast.Constant) and type(n.value) in (str,int), "literal")
        return n.value
    return {t.id:plain(n.value) for n in tree.body if isinstance(n,ast.Assign)
            for t in n.targets if isinstance(t,ast.Name) and t.id in keys}


def repairs():
    b = frozen("45c", {"OLD","NEW"})
    d = frozen("54e", {"MASK","NEW","PRIMAL"})
    t = frozen("58a", {"NEW","LINE","STEP"})
    check(b["NEW"]==d["NEW"]==t["NEW"], "common reference")
    z = [int(s) for row in zip(*b["NEW"]) for s in row]
    check(sum(z)==223, "reference")
    masks = {key:[int(s) for row in zip(*data) for s in row] for key,data in b.items()}
    masks["54E"] = [int(s) for row in zip(*d["MASK"]) for s in row]
    full = masks["54E"].copy()
    full[898]=full[900]=1
    masks["54E-full"]=full
    alt = masks["54E"].copy()
    alt[299],alt[897]=1,F(8,15)
    masks["54E-switch"]=alt
    check([F(sum(masks[k]),448) for k in ("54E","54E-full","54E-switch")]
          ==[F(223,224),1,F(3349,3360)], "switch mean")
    masks["54E-LP"]=[F(int(s),2) for s in d["PRIMAL"]]
    for key in ("LINE","STEP"):
        scale,_,primal,_=t[key]
        masks[key]=[F(int(s),scale) for s in primal.split()[:504]]
    for key,dist in (("54E-LP",F(31,112)),("LINE",F(3467,6720)),("STEP",F(34477,58464))):
        f=masks[key]
        check(sum(f)==224 and F(sum(abs(a-b) for a,b in zip(z,f)),224)==dist, key)
    rows = [(80,92),(84,93),(34,184),(37,183),(44,164),(48,156),(49,163),
            (51,150),(54,144),(56,140),(58,136),(62,130),(64,158),(70,112),
            (73,107),(80,94),(81,95)]
    matrix=[]
    for k,(i,j) in enumerate(rows):
        a = int(k>=2)
        s=2*(i+j)+1-a
        row=[0]*504
        row[2*i+a]=row[2*j+1]=1
        row[s]=row[s+2]=F(1,2)
        check(sum(w*b for w,b in zip(row,z))==0 and 2*i+j>=252 and i+j+2<=224, "O")
        matrix.append(row)
    check(oracle.verify_lp_dual_exact(matrix,[1]*17,[1]*504,[1]*17)==17, "repair")
    check(F(17+16,224)==F(33,224), "mass cap")
    repaired=z.copy()
    for row in matrix:
        repaired[row.index(1)]=1
    masks["45C-add"]=repaired
    m=json.loads(REPLAYS.joinpath("wave38d_p2","mask.json").read_text())
    means=[F(i,1000) for row in zip(*m) for i in row]
    means[451]=F(2,3)
    check(F(sum(means),224)==F(668093,672000),"38D")
    masks["38D-means"]=means
    masks["38D-bits"]=means
    def threshold(x):
        if x<1:
            return 1-threshold(2*x)
        return (112*x)%1
    # Scan open four-hit cells away from the switch and all bin boundaries.
    for key,f in masks.items():
        n=len(f)//2
        check(n in (252,504),key)
        hit=None
        for i in range(1,75):
            if hit: break
            for j in range(114,204):
                x,q=F(5*i+1,560),F(5*j+2,560)
                if not (2*x<q<2 and 2*q-x>C and q+x<C):
                    continue
                cells=[2*((w*(n*4//9))//1) for w in (x,q,q-x,q+x)]
                if any(c==896 for c in cells) or (q+x)*112%1==0:
                    continue
                for a,e in ((0,1),(1,0),(1,1)):
                    b=(a+e)%2
                    v=[f[c+k] for c,k in zip(cells,(a,e,b,b))]
                    if key=="38D-bits":
                        cuts=[threshold(w) for w in (x,q,q-x,q+x)]
                        if 450 in cells or any(c==u for c,u in zip(cuts,v)):
                            continue
                        v=[int(c<u) for c,u in zip(cuts,v)]
                    if max(v)<1 and sum(v)<2:
                        hit=(i,j,a,e)
                        break
                if hit: break
        check(hit is not None,key)
        print(key, hit)


def screens():
    check_frame(F(3,10),F(17,10))
    # x,q marks 6,1. Strip example, W60A top and W62E hole. In the
    # padded strip example z has mark 7 so misses the added unit collar.
    check(F(1,4)<F(3,10)<F(7,16) and F(17,10)<A-F(1,3200), "low hole")
    check(F(11,10)<F(7,6)-F(1,512)<F(7,6)+F(1,512)<F(7,5), "62E")
    check(F(3,10)+2*F(6,5)<3 and F(6,5)>C*F(1,2), "mixed")
    check(F(79,100)+F(81,100)==F(8,5)<F(83,50) and F(79,100)+F(8,5)>C, "O")
    # The W34B sharp midpoint at 9/4 with x,q marks 5,3.
    check_frame(F(13,40),F(17,8))
    for t in (F(1,4),F(3,10),F(1,3)):
        check(max(t,1-t)<1 and 2*t+1-t<2, "parity")
    # Naive fill on units through 53, tested on the same marks 5 and 3.
    g=F(1)
    for p in PRIMES+(23,29,31,37,41,43,47,53):
        g*=F(p-1,p)
    t=F(3,10)
    u=F(t-g,1-g)
    check(0<u<t and 2*u+1-t<2, "naive")
    # W58A: x,q marks 2,9, q-x and q+x have marks 7,11.
    check_frame(F(1,4),F(17,8))
    vals=[F(1,2)]+[F(1,4) if any(r%p==0 for p in PRIMES+(23,)) else 1 for r in (9,7)]+[0]
    check(max(vals)<1 and sum(vals)<2, "58A")


if __name__ == "__main__":
    controls()
    geometry()
    transfer()
    cylinders()
    chains()
    screens()
    repairs()
    print("Wave 76B exact checks passed")
