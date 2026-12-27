"""Solver-free verification from the base root. Adapts the finite checks of
Sprint 5 differences to both signs mod 6 and the new triple geometries.
"""
from fractions import Fraction as F
from math import gcd, prod
from pathlib import Path
import gzip
import json
import sys
from system import base,pairs,check,contradiction,cuts,split,row
D=Path(__file__).resolve().parent
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import oracle
import query_graph as graph

def card_test():
    ids=graph.load_object_ids()
    add=json.loads((D/'delta_objects.yaml').read_text())
    check(set(add)=={'objects','counterexamples'} and not add['counterexamples'])
    for obj in add['objects']:
        graph.check_fields(obj,{'id','kind','symbol','definition','status','source'},{'invariants'})
        check(obj in graph.parse_objects((graph.DIR/'objects.yaml').read_text())['objects'] and obj['status'] in graph.OBJECT_STATUSES[obj['kind']])
    claims=graph.load_claims()
    labels=[]
    for line in (D/'delta_claims.jsonl').read_text().splitlines():
        c=json.loads(line)
        check(claims[c['id']]==c and c['status']=='AUDITED' and c['evidence_paths'])
        for name in c['evidence_paths']:
            p=Path(name)
            check((p.parts[:-1]==('native','replays',D.name) or p==Path('native/blueprints', D.name+'.md')) and D.parents[2].joinpath(p).is_file(),name)
        labels.append(c['id'])
    errors=graph.validate(claims,ids)
    check(not errors,errors)
    print('in-memory graph',*labels)

def flip(j):
    return 6*(j//6)+(-j)%6

def mirror(r):
    terms,b=r
    return row(((flip(j),a) for j,a in terms),b)

def certificate():
    C=162
    B=base(8,8,14,5)
    P=pairs(8,8,14,5)
    U=base(8,8,14,1)
    Q=pairs(8,8,14,1)
    check((len(B),len(P))==(5289,94))
    check(all(0<=i<C for terms,b in B for i,a in terms))
    check({mirror(r) for r in B}==set(U))
    check({(flip(k),flip(j)) for k,j in P}==set(Q))
    print('both signs, linear rows',len(B),'nonlinear pairs',len(P))
    # A half mixture of grid profiles satisfies the linear rows, including
    # both positive gap bounds, but fails the nonlinear pairs.
    mix=[]
    for j in range(C):
        i,r=divmod(j,6)
        if i<18:
            mix.append(F(int(i<8)+int(i<16 and r%2==0),2))
        else:
            mix.append(1 if i-18<8 else F(int(r%2==0),2))
    for L,R in [(B,P),(U,Q)]:
        check(all(sum(mix[j]*a for j,a in terms)>=b for terms,b in L))
        bad=sum(16*(mix[j]+mix[k])-15*mix[j]*mix[k]<16 for j,k in R)
        check(bad>0)
        print('grid mixture linear pass, nonlinear violations',bad)
    with gzip.open(D/'tree.json.gz','rt') as f:
        T=json.load(f)
    stats=[0,0,0,0]
    used=set()
    gaps=[]
    def branch(tree,low,up,depth):
        stats[0]+=1
        stats[1]=max(stats[1],depth)
        if isinstance(tree,list):
            check(len(tree)==3)
            for child,(a,b) in zip(tree[1:],split(low,up,tree[0])):
                branch(child,a,b,depth+1)
            return
        check(type(tree) is dict and set(tree)=={'w'})
        extra=cuts(P,low,up)
        refl=cuts(Q,[low[flip(j)] for j in range(C)],[up[flip(j)] for j in range(C)])
        check(extra is not None and refl is not None)
        check({mirror(r) for r in extra}==set(refl))
        rows=B+extra
        w=tree['w']
        gap=contradiction(rows,w)
        check(gap>0,'invalid leaf',stats[0],gap)
        # Transport the integer certificate to rows generated for e=1.
        idx={r:i for i,r in enumerate(U+refl)}
        rw={}
        for i,m in w:
            j=idx[mirror(rows[i])]
            rw[j]=rw.get(j,0)+m
        check(contradiction(U+refl,sorted(rw.items()))==gap)
        gaps.append(gap)
        stats[2]+=1
        stats[3]+=len(w)
        used.update(i for i,_ in w if i<len(B))
    branch(T,[0]*C,[1]*C,0)
    check(stats==[91,12,46,4548])
    print('both signs, base rows used',len(used),'min weighted contradiction',min(gaps))
    print('per tree: nodes depth leaves positive_weights',*stats)

def moments():
    primes=[p for p in range(3,512,2) if all(p%d for d in range(2,p))]
    for r,cap in [(1,F(4,3)),(2,2)]:
        # p>511: ( (p/(p-1))^r -1 )/p <= 3/(p-1)^2
        partial=prod(1+F(F(p,p-1)**r-1,p) for p in primes)
        check(partial*F(510,507)<cap)
    for t in [F(1,5),F(2,5)]:
        check(F(2,3)*(1-F(1,8*t))>t)
    check(15*F(3,4)*2*24**2==12960<16384 and 2*24**2<16384)
    # Coupling transition matrices have diagonal excluded up to a permutation.
    for p in primes[1:10]:
        for sign in (-1,1):
            for x in range(p):
                check(sum((y+sign*x)%p!=0 for y in range(p))==p-1)
                check((p-1)>=4)
                for z in range(p):
                    check(sum(bool((y+sign*x)%p and (y+sign*z)%p) for y in range(p))==p-2+int(x==z))
    # On unsplit mod 3 the single-class condition preserves a centered vector's norm.
    for e in (1,5):
        for sign in (-1,1):
            perm=[(e-sign*d)%3 for d in range(3)]
            check(sorted(perm)==[0,1,2])
            check(sum((x-1)**2 for x in perm)==2)
            # Product filter: 2-adic and 3-adic fibers, 5 and 7.
            M=8*9*5*7
            W={a for a in range(M) if a%6==e and gcd(a,M)==1}
            check(len(W)==4*3*4*6)
            for p in range(6):
                r=(e-sign*p)%6
                for d in range(p,M,6):
                    check(sum((v+sign*d)%M in W for v in range(r,M,6))==len(W))
    print('Euler moments, endpoints, gaps, mod-3 permutation and split CRT checks passed')

def row_test():
    cnt=brute=triples=0
    seen=set()
    for n in range(4,42):
        H=9*n//4
        for q in range(n+1,3*n):
            if 2*n<=q<=H:
                continue
            for x in range(1,q):
                if gcd(x,q)!=1:
                    continue
                if q<2*n:
                    if 8*q<9*n and x>n:
                        continue
                    labels={x,q,2*q,q-x,q+x,2*q-x,2*q+x,3*q-x}
                else:
                    if 2*x>=q:
                        continue
                    labels={x,2*x,q-x,q-2*x}
                b=pow(x,-1,q)
                actual={u for u in range(1,H+1) if n*min(b*u%q,-b*u%q)<=q}
                check(actual=={u for u in labels if 1<=u<=H},n,q,x,b,actual)
                if n<=13:
                    check(actual=={u for u in range(1,H+1) if oracle.dist_to_int(F(b*u,q))<=F(1,n)})
                    brute+=1
                cnt+=1
                check((n,q,b) not in seen)
                seen.add((n,q,b))
        for d in range(1,n+1):
            for v in range(n+1,H+1):
                if gcd(d,v)!=1:
                    continue
                for h in (v-d,v+d):
                    if not (h%6 in (1,5) and n<h and 4*h<7*n):
                        continue
                    orders=[]
                    if min(v,h)*8>9*n and v+h<3*n:
                        orders.append((v+h,min(v,h)))
                    if h==v-d and 4*(v+d)>9*n and v<2*n:
                        orders.append((v,d))
                    for q,x in orders:
                        b=pow(x,-1,q)
                        actual={u for u in range(1,H+1) if n*min(b*u%q,-b*u%q)<=q}
                        check(actual=={h,v,d},n,v,h,d,actual)
                        triples+=1
    print('ordinary rows',cnt,'Fraction comparisons',brute,'cross-band triples',triples)

def rectangles():
    # Independently check affine extrema at all four corners of each rectangle.
    n=192
    H=9*n//4
    for e in (1,5):
        ct=[0,0]
        for k,j in pairs(8,8,14,e):
            i,p=divmod(k,6)
            l,r=divmod(j,6)
            check(0<=i<8<=l<18)
            corners=[(d,v) for d in (i,i+1) for v in (l,l+1)]
            good=[]
            for sign in (-1,1):
                if (r+sign*p)%6!=e:
                    continue
                X=[(d,v,v+sign*d) for d,v in corners]
                if not all(8<=h<=14 for d,v,h in X):
                    continue
                if all(min(v,h)>=9 and h+v<=24 for d,v,h in X):
                    good.append((sign,0))
                if sign<0 and all(v<=16 and v+d>=18 and v+h>=18 for d,v,h in X):
                    good.append((sign,1))
            check(good,e,k,j)
            d,v=next((d,v) for d in range(24*i+1,24*i+24) for v in range(24*l+1,24*l+24)
                     if d%6==p and v%6==r and gcd(d,v)==1)
            for sign,case in good:
                h=v+sign*d
                q,x=[(v+h,min(v,h)),(v,d)][case]
                b=pow(x,-1,q)
                check(h%6==e and n<h and 4*h<7*n)
                check({u for u in range(1,H+1) if oracle.dist_to_int(F(b*u,q))<=F(1,n)}=={d,v,h})
                ct[case]+=1
        check(min(ct)>0)
        print('class',e,'rectangle realizations at q=v+h, v',*ct)

def controls():
    check(oracle.verify_g2_barrier_exact() and oracle.verify_239_240_exact())
    check(oracle.verify_f_kill_mass())
    oracle.verify_wave10_examples()
    check(oracle.exact_L([1,3,4,7])[0]==F(1,5))
    print('G2, 239/240, F_KILL including two-sided saturation, wave10 and 1347 passed')
    print('name n size fits ordinary_misses p(V) class1_selected/available class5_selected/available')
    def show(name,V,n):
        V=set(V)
        cnt=sum(oracle.exact_K_at_M(V,n,q) for q in range(1,3*n) if q not in (n,2*n))
        pv=oracle.exact_p_N(V,n)
        W=[{h for h in range(n+1,2*n) if 4*h<7*n and h%6==r} for r in (1,5)]
        print(name,n,len(V),max(V)<=9*n//4,cnt,pv,*(str(len(V&S))+'/'+str(len(S)) for S in W))
        check(pv>0 or cnt==0)
        return cnt,pv
    for key,(V,n) in oracle.CANONICAL_SETS.items():
        show(key,V,n)
    check(show('1347',[1,3,4,7],5)==(0,0))
    check(show('truncated_odds',set(range(1,25))|set(range(25,73,2)),48)[0]>0)
    check(show('upper_half',range(49,97),48)[0]>0)
    for e in (1,5):
        mid={h for h in range(97,168) if h%6==e}
        S=set(range(1,97-len(mid)))|mid
        check(len(S)==96 and len(mid)==12 and show('only'+str(e),S,96)[0]>0)
    for g in (1,2):
        check(show('grid'+str(g),[g*i for i in range(1,41)],40)==(0,0))
    check(show('n22',[1,4,5,6,7,16,25,29,*range(34,48)],22)[0]==4)
    for m in [1,2,3,5,11]:
        show('3m',[*range(1,m),*range(4*m+1,6*m+1)],3*m)
    V=(set(range(1,74))-{70,72})|{140,144}
    check(show('sprint4_tight',V,74)==(0,0))
    check(all(74*min(v%74,-v%74)>=74 for v in V))
    # A surrogate saturating all near-unit orders in a two-sided collar of 2.
    n=80
    collar={q for q in range(1,9*n//4+1) if 8*abs(q-2*n)<n and 10*oracle.euler_phi(q)>=9*q}
    V=set(range(1,n+1-len(collar)))|collar
    check(len(V)==n and collar and min(collar)<2*n<max(collar))
    check(show('near_unit_collar',V,n)[0]>0)
    print('collar labels',*sorted(collar))

if __name__=='__main__':
    moments()
    row_test()
    rectangles()
    certificate()
    controls()
    card_test()
