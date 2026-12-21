#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
export PYTHONDONTWRITEBYTECODE=1
work=$(mktemp -d "$PWD/.replay.XXXXXXXX")
trap 'rm -rf -- "$work"' EXIT
for name in oracle.py query_graph.py claims.jsonl objects.yaml; do
  if [[ -f $name ]]; then
    cp "$name" "$work/$name"
  else
    curl -fsSL "https://raw.githubusercontent.com/manthedan/lonely-runner/24246bd/native/$name" -o "$work/$name"
  fi
done
(
cd "$work"
sha256sum -c <<'DIGESTS'
f52dad6e04f2e36097b5f286e543d77fada400f87996b5a7b14690863a288411  oracle.py
b5a69ec48f83376f5d728e4839771509b31db0a29d68448ee3126da62dd88c69  query_graph.py
620ccc4fcbb7c479f799980dc438ad23a8bc1ca947d494fa38186ea7528b3efd  objects.yaml
5390bd07fcf77df075f4643b881e9721271a9c4c290b8f426c2af7b4a987df6e  claims.jsonl
DIGESTS
python3 query_graph.py --validate
python3 -O -u - <<'PY'
from fractions import Fraction as F
from math import gcd
from oracle import run_all_checks, exact_L, dist_to_int

def check(ok, *data):
    if not ok:
        raise ValueError(data)

check(run_all_checks(verbose=False), 'oracle')
check(exact_L([1,5,10,11])[0] == F(1,3), 'reduced denominator')
check(exact_L([1,2])[0] == F(1,3), 'sharpness')
print('Oracle checks passed (EX_239_240 mass only).')
# Verify the square bound and both rounding choices for small circular palettes.
for p in range(2,101):
    for q in range(p//4+1,p//2+1):
        sums = range(2*q,2*p-2*q+1)
        check(len({z%p for z in sums})==len(sums), p,q)
        for z in range(2*q,2*(p-q)+1):
            check(q<=z//2<=(z+1)//2<=p-q,p,q,z)
check((6-2)%4==0, 'four-color square')

def residues(p, s):
    return tuple(i for i in range(1,p//2+1) if s & (1<<(i-1)))

def coloring(p, s):
    # Exact backtracking with propagation of singleton domains.
    ds = residues(p,s)
    adj = [tuple({(x+e*d)%p for d in ds for e in (1,-1)}) for x in range(p)]
    def extend(dom):
        if 0 in dom:
            return None
        i = next((x for x in range(p) if dom[x] in (3,5,6)), None)
        if i is None:
            if 7 not in dom:
                return tuple(c.bit_length()-1 for c in dom)
            i = dom.index(7)
        for bit in (1,2,4):
            if not dom[i]&bit:
                continue
            new = dom.copy()
            new[i] = bit
            stack = [i]
            while stack:
                u = stack.pop()
                for v in adj[u]:
                    if new[v]&new[u]:
                        new[v] ^= new[u]
                        if new[v] in (1,2,4):
                            stack.append(v)
            f = extend(new)
            if f is not None:
                return f
        return None
    return extend([7]*p)

totals = [0,0,0]
for p in range(2,36):
    n = p//2
    good = bytearray(1<<n)
    good[0] = 1
    for a in range(1,n+1):
        mask = sum(1<<(r-1) for r in range(1,n+1) if 3*min(a*r%p,-a*r%p)>=p)
        s = mask
        while s:
            good[s] = 1
            s = (s-1)&mask
    totals[0] += len(good)-1
    totals[1] += sum(good)-1
    for s in range(1,1<<n):
        if good[s] or any(not good[s^(1<<i)] for i in range(n) if s>>i&1):
            continue
        totals[2] += 1
        f = coloring(p,s)
        check(f is None, 'counterexample', p,residues(p,s),f)
print('Nonempty symmetric sets, passing multiplier, minimal failures excluded:', totals)
check(totals == [524250,11039,1773], totals)

def compatible(f):
    p = len(f)
    return tuple(r for r in range(1,p) if all(f[i] != f[(i+r)%p] for i in range(p)))

def words(p):
    # Up to color permutations, prune prefixes that have killed every distance.
    def rec(f, possible):
        if len(f)==p:
            yield f
            return
        i = len(f)
        for c in range(min(3,max(f)+2)):
            rem = possible
            for j,x in enumerate(f):
                if c==x:
                    rem &= ~(1<<(min(i-j,p-i+j)-1))
            if rem:
                yield from rec(f+(c,),rem)
    yield from rec((0,), (1<<(p//2))-1)

# Deterministic integer-only sampling with a forced compatible distance d.
state = 12001
def pick(n):
    global state
    state = (1664525*state + 1013904223) % (1<<32)
    return (state*n)>>32

def cycle_sample(p,d):
    f = [-1]*p
    for i in range(gcd(p,d)):
        f[i] = pick(3)
        x = (i+d)%p
        while x != i:
            allowed = [c for c in range(3) if c!=f[x-d] and ((x+d)%p!=i or c!=f[i])]
            f[x] = allowed[pick(len(allowed))]
            x = (x+d)%p
    return tuple(f)

def normalize(f):
    names = {}
    return tuple(names.setdefault(c,len(names)) for c in f)

def inspect(f,R):
    p = len(f)
    g = gcd(p,*R)
    h = p//g
    sums = [sum((f[(x+r)%p]-f[x])%3 for x in range(0,p,g)) for r in R]
    check(all(h<=b<=2*h and b%3==0 for b in sums),f,R,sums)
    # Integrate the averaged edge increments on the component containing 0.
    phi = {0:0}
    stack = [0]
    while stack:
        x = stack.pop()
        for r,b in zip(R,sums):
            y,z = (x+r)%p, (phi[x]+b//3)%h
            if y not in phi:
                phi[y] = z
                stack.append(y)
            check(phi[y]==z, f,R,x,r)
    check(len(phi)==h and 0<phi[g]<h, f,R,phi)
    a = phi[g]
    check(all(3*((a*r)%p)==g*b for r,b in zip(R,sums)), f,R,a)
    return g

counts = [0]*6
for p in range(2,36):
    buckets = {normalize(tuple(3*((a*x+b)%p)//p for x in range(p)))
               for a in range(1,p) for b in range(p)}
    cases = {}
    if p<=14:
        for f in words(p):
            R = compatible(f)
            check(R,f)
            inspect(f,R)
            counts[0] += 1
            cases.setdefault(R,f)
    for j in range(100):
        f = cycle_sample(p,1+pick(p//2))
        R = compatible(f)
        check(R,f)
        g = inspect(f,R)
        counts[1] += 1
        counts[2] += normalize(f) not in buckets
        counts[3] += g>1
        cases.setdefault(R,f)
    # Structured words from the exact solver for two multiplier choices.
    for a in range(1,1+min(2,p//2)):
        s = sum(1<<(r-1) for r in range(1,p//2+1) if 3*min(a*r%p,-a*r%p)>=p)
        if s:
            f = coloring(p,s)
            check(f is not None,p,s)
            R = compatible(f)
            check(set(residues(p,s))<=set(R),p,s,f)
            inspect(f,R)
            cases.setdefault(R,f)
    for R,f in cases.items():
        B = F(max(min(min(a*r%p,-a*r%p) for r in R) for a in range(1,p)),p)
        check(B>=F(1,3),f,R,B)
        half = tuple(r for r in R if 2*r<=p)
        check(exact_L(half)[0]>=B,p,R,half)
        for m in (1,3):
            V = [r+j*p for j in range(m) for r in R]
            L,t = exact_L(V)
            check(L==B and (p*t).denominator==1 and min(dist_to_int(t*v) for v in V)==L,
                  p,R,m,L,t,B)
        counts[4] += 1
        counts[5] += B==F(1,3)
    if p in (14,25,35):
        print('Through P',p, 'exhaustive words, sampled, irregular, disconnected, oracle sets, tight:',counts)
check(counts==[82400,3400,2968,1098,462,40], counts)
check(compatible((0,1,0,1,2))==(1,4), 'P=5')
check(exact_L([1,4])[0]==F(2,5) and exact_L([1])[0]==F(1,2), 'half residues')
check(min(dist_to_int(v*F(5,12)) for v in (1,4))==F(1,3), 'off-grid feasible')
PY
)
(
cd "$work"
python3 -O - <<'PY'
from pathlib import Path
from query_graph import CardLoader
import yaml

blueprint = Path('../blueprint.md').read_text().splitlines()
if not 1 <= len(blueprint) <= 150:
    raise ValueError('blueprint length')
p = Path('objects.yaml')
base = yaml.load(p.read_text(),Loader=CardLoader)
delta = yaml.load(Path('../delta_objects.yaml').read_text(),Loader=CardLoader)
if set(base)!=set(delta):
    raise ValueError('delta object sections')
for section in base:
    base[section].extend(delta[section])
p.write_text(yaml.safe_dump(base,sort_keys=False,allow_unicode=True))
with open('claims.jsonl','a') as out:
    out.write('\n'+Path('../delta_claims.jsonl').read_text())
PY
python3 query_graph.py --validate --deps THM_CHI3_IMPLIES_ONE_THIRD
)
