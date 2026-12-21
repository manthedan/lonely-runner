#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
export PYTHONDONTWRITEBYTECODE=1
stage=$(mktemp -d "$PWD/.replay.XXXXXXXX")
trap 'rm -rf -- "$stage"' EXIT
rev=24246bd2590c4b4ed32adb5a4e5de32db2f939b6
for f in PROTOCOL.md objects.yaml claims.jsonl query_graph.py oracle.py; do
  if [[ -f "$f" ]]; then
    cp -- "$f" "$stage/$f"
  else
    curl -fsSL "https://raw.githubusercontent.com/manthedan/lonely-runner/$rev/native/$f" -o "$stage/$f"
  fi
done
python3 -OB - "$stage" <<'PY'
from pathlib import Path
from hashlib import sha256
import sys, subprocess
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

def check(ok, context):
    if not ok:
        raise RuntimeError(str(context))

root = Path.cwd()
stage = Path(sys.argv[1])
pins = {
    "PROTOCOL.md": "c2660eb798bf953f81685fb9437c3398aefa82cc64a4b7dd3a6bc274f86b3f24",
    "objects.yaml": "620ccc4fcbb7c479f799980dc438ad23a8bc1ca947d494fa38186ea7528b3efd",
    "claims.jsonl": "5390bd07fcf77df075f4643b881e9721271a9c4c290b8f426c2af7b4a987df6e",
    "oracle.py": "f52dad6e04f2e36097b5f286e543d77fada400f87996b5a7b14690863a288411",
    "query_graph.py": "b5a69ec48f83376f5d728e4839771509b31db0a29d68448ee3126da62dd88c69",
}
for f, digest in pins.items():
    check(sha256((stage / f).read_bytes()).hexdigest() == digest, ("pin mismatch", f))
lines = (root / "blueprint.md").read_text().splitlines()
check(0 < len(lines) <= 150, "blueprint length")
print("24246bd, blueprint lines", len(lines), flush=True)
sys.path.insert(0, str(stage))
import oracle, query_graph as graph, yaml

def validate():
    subprocess.run([sys.executable, "-OB", "query_graph.py", "--validate"], cwd=stage, check=True)

validate()
check(oracle.run_all_checks(verbose=False), "oracle")
print("Oracle passed (EX_239_240 mass only)", flush=True)
obj = stage / "objects.yaml"
base = yaml.load(obj.read_text(), Loader=graph.CardLoader)
extra = yaml.load((root / "delta_objects.yaml").read_text(), Loader=graph.CardLoader)
check(base.keys() == extra.keys(), "object groups")
for key in base:
    base[key].extend(extra[key])
obj.write_text(yaml.safe_dump(base, sort_keys=False, allow_unicode=True))
with (stage / "claims.jsonl").open("a") as out:
    out.write("\n" + (root / "delta_claims.jsonl").read_text())
validate()

def endpoints(V, right=False, ambient=None):
    # Sweep only left (or only right) endpoints. Midpoints give free bits.
    q = len(V) + 1 if ambient is None else ambient
    tset = {F(2*j+1, 2*v) for v in V for j in range(v)}
    tset.update(F(q*j+(q-1 if right else 1), q*v) for v in V for j in range(v))
    found = {}
    for t in sorted(tset):
        a, d = t.numerator, t.denominator
        m = free = 0
        for i, v in enumerate(V):
            r = a*v % d
            if q*min(r, d-r) < d:
                break
            if 2*r == d:
                free |= 1 << i
            elif 2*r > d:
                m |= 1 << i
        else:
            z = free
            while True:
                found.setdefault(m | z, t)
                if not z:
                    break
                z = (z-1) & free
    return found

def bounds(V, mask, b):
    # Endpoints of 2q*(b_i + I_i).
    q = len(V)+1
    return [(2*q*j+q, 2*q*j+2*q-2) if mask >> i & 1
            else (2*q*j+2, 2*q*j+q) for i,j in enumerate(b)]

def pairs(V, intervals):
    return [(i,j) for i,j in combinations(range(len(V)),2)
            if intervals[i][0]*V[j] > intervals[j][1]*V[i]
            or intervals[j][0]*V[i] > intervals[i][1]*V[j]]

expected = {
    "EX_CONSEC_12":12, "EX_DOUBLES_12":12, "EX_TRIPLES_PLUS1_12":36,
    "EX_TWOGRID_ZERO":8, "EX_N12_CAP":22, "EX_N32_OUTLIER":66,
    "EX_V6PP_12":24, "EX_ODDS_2N_12":4096, "EX_COPRIME_POWERS_12":44,
    "EX_SQRT_GRIDS_4x4":208, "EX_COPRIME_1347":4,
}
suite = dict(oracle.CANONICAL_SETS, EX_COPRIME_1347=([1,3,4,7],4))
check(suite.keys()==expected.keys(), "suite mismatch")
for name, (V,k) in suite.items():
    q=k+1
    seen = endpoints(V)
    check(len(V)==k and len(seen)==expected[name], (name,len(seen)))
    check(seen.keys()==endpoints(V, True).keys(), ("right endpoints",name))
    check(oracle.exact_L(V)[0] >= F(1,q), ("clearance", name))
    for m,t in seen.items():
        box=bounds(V, m, [v*t.numerator//t.denominator for v in V])
        check(not pairs(V,box), ("dual",name,m))
        check(all(lo*t.denominator<=2*q*v*t.numerator<=hi*t.denominator
                  for v,(lo,hi) in zip(V,box)), ("primal",name,m))
    print(name, str(len(seen))+"/"+str(1<<k), "=", F(len(seen),1<<k))

def finite_graph(V,m):
    # Flooring 2q*f preserves the bounds because their scaled endpoints are integers.
    # Translation pins f(0)=0. Exhaust all legal extensions on the actual 4H window.
    q=len(V)+1
    box=bounds(V,m,[0]*len(V))
    choices={v:[sum(1<<((z+d)%(2*q)) for d in range(lo,hi+1))
                for z in range(2*q)] for v,(lo,hi) in zip(V,box)}
    x=[0]
    def search(n):
        if n>4*max(V):
            return True
        a=(1<<(2*q))-1
        for v in V:
            if v<=n:
                a &= choices[v][x[n-v]]
        while a:
            bit=a&-a
            x.append(bit.bit_length()-1)
            if search(n+1):
                return True
            x.pop()
            a-=bit
        return False
    return search(1)

total=0
for k in (3,4):
    for V in combinations(range(1,7),k):
        hits=endpoints(V)
        for m in range(1<<k):
            # Reduce slope mod 1. Then 0 <= b_i < v_i.
            dual=any(not pairs(V,bounds(V,m,b)) for b in product(*(range(v) for v in V)))
            check(dual==finite_graph(V,m)==(m in hits), ("graph",V,m))
            total+=1
check(total==400,total)
print("Finite graph / pair LP / endpoint agreement:",total)

def triple_branch(k,m):
    s=[0]+[m>>i & 1 for i in range(k)]
    b=[0,0]
    for n in range(2,k+1):
        values={b[i]+b[n-i]+(s[i] if s[i]==s[n-i] else 1-s[n])
                for i in range(1,n//2+1)}
        if len(values)!=1:
            return None
        b.append(values.pop())
    return b[1:]

def shortest(V, box):
    # Max-plus DP over signed steps, independent of the gap argument.
    # Every violation has a positive simple cycle inside 0..2H-1.
    H=max(V)
    moves=[(n,w) for v,(lo,hi) in zip(V,box) for n,w in ((v,lo),(-v,-hi))]
    # Translate the cycle to its minimum vertex and start there.
    best={0:0}
    for length in range(1,2*H+1):
        nxt={}
        for x,c in best.items():
            for n,w in moves:
                y=x+n
                if 0<=y<2*H and (y not in nxt or nxt[y]<c+w):
                    nxt[y]=c+w
        if nxt.get(0,0)>0:
            return length
        best=nxt
    return None

def phi(n):
    return sum(gcd(i,n)==1 for i in range(1,n+1))

def cell_clearance(V, a, b, m):
    k=len(V)
    A,u=a.numerator,a.denominator
    B,v=b.numerator,b.denominator
    check(u*B-v*A==1 and u+v>k, ("neighbors",a,b))
    interior=(1+(B%2==0))*u+(1+(A%2==0))*v
    d=min(x for x in (2*u if A%2 else 0, 2*v if B%2 else 0, interior)
          if k<x<=2*k)
    # Independent elimination of t from a/2 <= t <= b/2 and
    # (z_i + clearance)/i <= t <= (z_i + 1 - clearance)/i.
    z=triple_branch(k,m)
    J=list(zip(V,z))
    optimum=min([i*b/2-x for i,x in J]+[x+1-i*a/2 for i,x in J]+
                [F(i*(y+1)-j*x,i+j) for i,x in J for j,y in J])
    check(optimum==F(1,d), ("cell clearance",k,a,b,m,d,optimum))
    return d

tested=0
for q in range(4,17):
    k=q-1
    V=list(range(1,q))
    hits=endpoints(V)
    check(len(hits)==(1+(q%2==0))*phi(q), ("grid count",q))
    passing=set()
    lengths={}
    for m in range(1<<k):
        tested+=1
        b=triple_branch(k,m)
        if b is None:
            check(m not in hits, ("triple rejection",q,m))
            continue
        passing.add(m)
        box=bounds(V,m,b)
        length=shortest(V,box)
        check((length is None)==(m in hits)==(not pairs(V,box)), ("cycle",q,m))
        if length is not None:
            lengths[m]=length
    # Enumerate all generic patterns by the ordered doubled-phase breakpoints.
    cuts=sorted({F(i,v) for v in V for i in range(2*v+1)})
    patterns=set()
    thresholds={}
    for a,b in zip(cuts,cuts[1:]):
        m=sum(((v*(a+b)//2)%2)<<i for i,v in enumerate(V))
        check(m in passing and m not in patterns, ("cell",q,a,b))
        patterns.add(m)
        d=cell_clearance(V,a,b,m)
        thresholds[m]=d
        check((d==q)==(m in hits), ("cell vs grid",q,m,d))
    # Test the block filter separately, dilating by two and varying ambient q.
    for ambient in range(q,2*k+2):
        block=endpoints([2*v for v in V],ambient=ambient)
        check(set(block)=={m for m,d in thresholds.items() if d<=ambient},
              ("block filter",k,ambient))
    check(passing==patterns and len(passing)==2*sum(map(phi,V)), ("Schur count",q))
    check(min(lengths.values())==lengths[0]==q//2+2, ("first obstruction",q))
    target=q//2+2 if q%2 else q+1
    witness=0 if q%2 else sum(1<<(i-1) for i in V if i%2==0)
    check(lengths[witness]==max(lengths.values())==target, ("sharp depth",q))
    if q%2==0:
        D=q+1
        hard={sum((2*(a*v%D)>D)<<i for i,v in enumerate(V))
              for a in range(2,D-1) if gcd(a,D)==1}
        check(len(hard)==phi(D)-2 and all(lengths[m]==D for m in hard), ("even family",q))
    print("q",q,"Schur",len(passing),"feasible",len(hits),"worst shortest violation",target)
for k in range(3,101):
    V=list(range(1,k+1))
    m=sum(1<<(i-1) for i in V if k<=2*i and i<k)
    b=triple_branch(k,m)
    check(b==[0]*(k-1)+[1] and pairs(V,bounds(V,m,b))==[(k-2,k-1)], ("pair depth",k))
print("PASS:",tested,"signs on consecutive sets, pair extremizers through k=100")
PY
