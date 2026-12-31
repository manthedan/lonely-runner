"""Independent checks. Run at fd415a45 root with python3 -OB."""
import sys
from pathlib import Path
from fractions import Fraction as F
from math import gcd, prod
from bisect import bisect_left
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle as O


def check(cond, *args):
    if not cond:
        raise ValueError(args)


def hit(n, v, a, q):
    r = a*v % q
    return n*min(r, q-r) < q


def row(n, a, q):
    limit = (q-1)//n
    return frozenset(v for v in range(1, 9*n//4+1)
                     if (a*v + limit) % q <= 2*limit)


def units(q):
    return (b for b in range(q) if gcd(b,q)==1)


def shift(n, j, b, q):
    return row(n, b*j*n+1, q*j*n)


def minimize(rows):
    # Compare each candidate only against retained subsets whose least label it has.
    result = set()
    by_least = {}
    for r in sorted(set(rows), key=len):
        check(r, 'empty row')
        if any(s <= r for x in r for s in by_least.get(x, ())):
            continue
        by_least.setdefault(min(r), []).append(r)
        result.add(r)
    return result


def controls():
    O.verify_239_240_exact()
    O.verify_g2_barrier_exact()
    O.verify_f_kill_mass()
    check(O.exact_L([1,3,4,7])[0]==F(1,5), '1347')
    for V,n in O.CANONICAL_SETS.values():
        H=max(n,max(V))
        check(bool(O.exact_K(V,n,2*H))==bool(O.exact_p_N(V,n)), 'canonical')
    print('Canonical controls',len(O.CANONICAL_SETS),'and EX_239_240, G2, F_KILL, 1347 passed')
    cases = [(22,{1,4,5,6,7,16,25,29,*range(34,48)}),
             (74,(set(range(1,74))-{70,72})|{140,144})]
    for m in (1,2,5,11,19):
        cases.append((3*m,{*range(1,m),*range(4*m+1,6*m+1)}))
    for n,V in cases:
        H=9*n//4
        p=O.exact_p_N(V,n)
        K=O.exact_K(V,n,2*H)
        misses=sum(all(not hit(n,v,b,q) for v in V)
                   for q in range(1,2*H+1) for b in units(q))
        check(bool(p)==bool(K) and misses>=K, n,'contacts')
        if n==74:
            check(misses>0 and not p, n,'tight')
        print('control n, size, strict misses, weak misses, p>0',n,len(V),misses,K,bool(p))


P = prod(k for k in range(2,2049) if O.euler_phi(k)==k-1)
density = prod(F(k-1,k) for k in range(2,2049) if P%k==0 and O.euler_phi(k)==k-1)


def wt(n,v,kind):
    # kind 0 is just the prefix, 1 is the reviewed witness, 2 adds a lower strip.
    if kind>=1 and 4*v>7*n and gcd(v,6)==1:
        return 3
    if kind==2 and 13*n<8*v<=14*n and gcd(v,P)==1:
        return 3
    if v>2*n:
        return 0
    valuation=(v & -v).bit_length()-1
    return 1 + int((3*v<=2*n and valuation%2) or (2*n<3*v<=3*n))


def costs():
    check(density<F(1,12),'rough density')
    check(F(23,27)+F(1,12)*(F(2,3)+1)==F(107,108),'cost')
    check(F(107,108)+F(1,12)*density<F(431,432),'extended cost')
    for n in (511,512,1023,1024,4095,4096,10000,20003):
        H=9*n//4
        V=range(1,H+1)
        masses=[sum(wt(n,v,k) for v in V) for k in range(3)]
        for v in V:
            loss=v-O.euler_phi(v)
            if 4*v>7*n and 3*loss<v:
                check(wt(n,v,1)==3,'saturation',n,v)
            if 8*v>13*n and 2048*loss<v:
                check(wt(n,v,2)==3,'extension',n,v)
        check(masses[0]<=masses[1]<3*n and masses[1]<=masses[2],'costs',n,masses)
        print('n, thrice costs prefix, original, extension',n,*masses)
    n,d,e=480,199,391
    z=2*d+3*e
    labels=[d,e,d+e,d+2*e]
    check(d%12==e%12==7 and gcd(d,e)==1 and 3*n<z<4*n and
          row(n,pow(d+e,-1,z),z)==set(labels),'disjunction row')
    for k in (1,2):
        check([wt(n,v,k) for v in labels]==[1,2,1,0],'activations')
    print('All-rays failure at n=480',labels,'order',z,'weights in thirds 1 2 1 0')


def check_endpoints(n):
    H=9*n//4
    odds={v for v in range(1,H+1,2) if 10*v>3*n}
    check(abs(40*len(odds)-39*n)<=40,n,'size')
    plus={}
    minus=[]
    shifts=set()
    indexed=set()
    ordinary=set()
    by_large=set()
    moving=[]
    cases=Counter()
    grids=[set(range(g,g*n+1,g)) for g in (1,2)]
    for v in range(1,H+1):
        for k in range(v):
            r=shift(n,1,k,v)
            plus[v,k]=r
            minus.append((F(n*k-1,n*v)%1,v,k))
            check(all(g & r for g in grids),'grid',n,v,k)
            prefix={x for x in r if x<=2*n}
            check(len(prefix)>=2,n,'prefix size')
            if len(prefix)==2:
                d=min(prefix)
                check(prefix=={d,2*d} and (3*d>2*n or 2*d<n),n,'pair',r)
            check(sum(wt(n,x,0) for x in r)>=3,n,v,k,'weight')
            m=gcd(k,v)
            q=v//m
            if m>=5:
                by_large.add(q)
                check({q,2*q,3*q}<=r,'triple',n,q)
            elif m==2 and q>n:
                moving.append((v,k))
            if not r & odds and any(x%2 for x in r):
                w=min(x for x in r if x%2)
                check(2*w in r,n,'odd miss',r)
    for j in range(1,5):
        for q in range(1,(H if j==1 else n)+1):
            for b in units(q):
                sr=shift(n,j,b,q)
                shifts.add(sr)
                if j in (1,3) and q<=n:
                    indexed.add(sr)
    for q in by_large:
        target={q,2*q,3*q}
        good=0
        for b in units(q):
            s=shift(n,4,b,q)
            if 16*q<=7*n or q<=6*((-pow(b,-1,q))%q)<=3*q:
                check(s==target,n,q,b,'guaranteed triple')
            good+=s==target
        check(good>0,n,q,'missing triple')
        cases['S4 good']+=good
        cases['S4 total']+=O.euler_phi(q)
    minus.sort()
    load=Counter()
    for v,k in moving:
        q,b=v//2,k//2
        left,right=F(n*k+1,n*v),F(n*b+1,n*q)
        i=bisect_left(minus,(left,))
        if i<len(minus) and minus[i][0]<=right:
            t,w,l=minus[i]
            check((w//gcd(w,l)<=n or gcd(w,l)!=2),'recurrent m2')
            target=plus[w,(-l)%w]
            check(row(n,t.numerator,t.denominator)==target,'reflection')
            cases['stop minus']+=1
        else:
            t=right
            target=plus[q,b]
            cases['stop S1']+=1
        load[t]+=1
        check(target<=plus[v,k] and 0<t-F(b,q)<F(1,n*n),'motion',n,q,b)
    # The two types together charge a given stopping time at most twice.
    check(max(load.values(),default=0)<=2,n,'movement load')
    full=minimize(plus.values())
    check(full==minimize(shifts),'shift generation',n)
    strict=set()
    short=set()
    unseen=set()
    for q in range(1,2*H+1):
        for b in units(q):
            r=row(n,b,q)
            strict.add(r)
            if q<=2*n:
                indexed.add(r)
            if q<3*n and q not in (n,2*n):
                ordinary.add(r)
            if q<2*H:
                short.add(r)
            if n==12 and q!=36:
                unseen.add(r)
    check(full==minimize(strict),n,'rational generation')
    check((full==minimize(short))==(n>=3),n,'2H-1')
    if n==12:
        target=frozenset((2,17,19))
        unseen.update(row(n,b,q) for q in range(2*H+1,5*n+1) for b in units(q))
        unseen.update(shift(n,j,b,q) for j in (1,3) for q in range(1,n+1) for b in units(q))
        check(row(n,17,36)==target and target in full and target not in unseen,'3n anomaly')
    for w in range(1,3*n//10+1,2):
        pair=frozenset((w,2*w))
        check(pair in full and pair in indexed and
              (n<12 or pair in ordinary),n,'pair',w)
    if n>=12:
        for family in (indexed,ordinary):
            # Subrows of a miss also miss, so filtering may precede minimization.
            mm=minimize(r for r in family if not r & odds)
            check(len(mm)<=n and all(r==set(range(min(r),min(r)*(len(r)+1),min(r)))
                                       for r in mm),n,'minimal family')
            cases['minimal family misses']+=len(mm)
    missed={r for r in full if not r & odds}
    check(len(missed)<=n,n,'ray bound')
    for r in missed:
        d=min(r)
        check(r==set(range(d, d*(len(r)+1),d)) and (d%2==0 or len(r)==2),n,'nonray',r)
    if n in (4,12,22,40,64,92):
        print('n, odds size, Full, missed minimal, weak misses through 2H',
              n,len(odds),len(full),len(missed),O.exact_K(odds,n,2*H))
    cases['endpoints']+=len(plus)
    cases['Full']+=len(full)
    cases['missed minimal']+=len(missed)
    return cases


def check_sharp(n):
    H=9*n//4
    m=(n-12)//20
    e=9*m+5
    d=2*e+1
    missing={e,d,d+e,d+2*e}
    V=set(range(1,H+1))-missing
    Q=2*H-1
    b=pow(d+e,-1,Q)
    misses={(a,q) for q in range(1,2*H+1) for a in units(q)
            if all(not hit(n,v,a,q) for v in V)}
    check(misses=={(b,Q),(Q-b,Q)},n,'sharp orders',misses)
    check(row(n,b,Q)==missing,n,'sharp row')
    check(all(shift(n,j,a,q)&V for j in (1,3)
              for q in range(1,n+1) for a in units(q)),n,'BOTH')
    check(O.exact_K(V,n,2*H)==2,n,'strictly clear')
    check(b==10 and O.exact_p_N(V,n)==F(2*(5*n-Q),n*H*(H-1)),'sharp measure')
    if n<=32:
        check(O.exact_L(V)[0]==F(5,Q),'oracle')
    print('sharp n, Q, one witness numerator',n,Q,b)


def inverse_row(n,h,q):
    """Full strict rational row at h^{-1}/q, including every positive lift."""
    H=9*n//4
    lim=(q-1)//n
    return frozenset(x for k in range(-lim,lim+1)
                     for x in range(1+(h*k-1)%q,H+1,q))


def interval(n,den):
    # t = 1/den; delta = 8t, u = t/10.  Scale by 40*den to avoid rounding.
    H=9*n//4
    scale=40*den
    e,d=18*den-40,36*den-40
    def near(center, radius):
        left=(center-radius)*n//scale+1
        right=((center+radius)*n-1)//scale
        return set(range(left,right+1))
    rem=set().union(*(near(c,4) for c in (e,d,d+e,d+2*e)))
    lo={v for v in rem if v<=n}
    check(n not in rem and all(2*v not in rem for v in lo),'P1/S3',n)
    # Potential S1 miss has the first two lifts y and h=y+q removed.
    s1=0
    for y in lo:
        for h in rem:
            q=h-y
            if h<=n or not 1<=q<=n or gcd(q,y)!=1:
                continue
            a=(-pow(y,-1,q))%q
            s1+=1
            check(any(1<=v<=H and v not in rem and hit(n,v,n*a+1,n*q)
                      for v in (2*y,2*y+h)), 'S1',n,y,h)
    # In (n,2n] the order, and a signed inverse, must be removed.
    p2=0
    for q in rem-lo:
        if q<=2*n:
            for h in rem:
                if h*2<q and gcd(h,q)==1:
                    check(not inverse_row(n,h,q)<=rem,'P2',n,q,h)
                    p2+=1
    # At z>2n the smaller signed inverse h hits. If 2h<=H it also hits.
    # Otherwise either z-h or z-2h lies in [1,H]. Enumerate both possibilities.
    misses={}
    for h in rem:
        if 2*h<=H:
            check(2*h not in rem,n,'double',h)
            continue
        for k in (1,2):
            for r in rem:
                z=k*h+r
                if 2*n<z<=2*H and z>2*h and gcd(h,z)==1:
                    R=inverse_row(n,h,z)
                    if R<=rem:
                        check(z*den>(9*den-16)*n//2 and 4*n<z<5*n and
                              abs(z*scale-(3*d+4*e)*n)<=12*n,n,'cutoff',z,h)
                        misses[h,z]=R
    minimal=minimize(misses.values())
    found=set()
    for E in near(e,1):
        for D in near(d,1):
            if gcd(E,D)!=1:
                continue
            s,w,z=D+E,D+2*E,3*D+4*E
            R=frozenset((E,D,s,w))
            check(misses.get((s,z))==R and R in minimal and R not in found,
                  n,'inner box',E,D)
            found.add(R)
    check(found and p2 and s1,'interval sample',n)
    print('box n, 1/t, removed, S1 candidates, P2 candidates, high misses +/- paired, minimal, inner',
          n,den,len(rem),s1,p2,len(misses),len(minimal),len(found))


def raw_examples():
    # The short odd set only controls distinct *minimal* rows.
    for n in (80,160,320,640):
        V={x for x in range(1,9*n//4+1,2) if 10*x>3*n}
        rows=set()
        for w in range(n//5+1,(n+3)//4):
            if w%2==0:
                continue
            for a in range(21*n//10+1,(11*n+4)//5):
                if a%2 or gcd(w,a)!=1:
                    continue
                q=a+2*w
                R=row(n,pow(w,-1,q),q)
                check(R=={w,2*w,a} and not R&V and R not in rows,'raw',n,w,a)
                rows.add(R)
        witnesses=set()
        for d in range(39*n//100+1,(2*n+4)//5):
            if d%2:
                continue
            for q in range(15*n//4+1,(31*n+7)//8):
                if gcd(d,q)==1:
                    b=pow(d,-1,q)
                    check(row(n,b,q)=={d,2*d,3*d} and (b,q) not in witnesses,
                          'even ray',n,d,q)
                    witnesses.add((b,q))
        shifted=ordinary=0
        for d in range(n//5+1,(n+3)//4):
            if d%2:
                continue
            for b in units(d):
                check(shift(n,3,b,d)=={d,2*d},'even indexed',n,d,b)
                shifted+=1
            for q in range(11*n//4+1,3*n):
                if gcd(d,q)==1:
                    check(inverse_row(n,d,q)=={d,2*d},'even ordinary',n,d,q)
                    ordinary+=1
        check(shifted and ordinary,'missing even pairs',n)
        print('n, raw triples, clear even triples indexed, S3 pairs, ordinary pairs',
              n,len(rows),len(witnesses),shifted,ordinary)


def main():
    controls()
    costs()
    counts=Counter()
    ns=[*range(2,53),64,72,74,92]
    for n in ns:
        counts.update(check_endpoints(n))
    print('n=2..52,64,72,74,92',sorted(counts.items()))
    for n in range(12,113,20):
        check_sharp(n)
    for n in range(50000,50004):
        interval(n,1000)
    interval(100003,2000)
    raw_examples()
    print('Independent orders checks passed')
    print('Establishes: on n=2..52,64,72,74,92 that every plus endpoint row contains a row of the shifted family T')
    print('and the minimal-row counts; the six exact cutoff examples n=12,...,112; five interval examples.')
    print('Does not establish: the statements for all n, the o(n^2) counting equivalence or the measure bounds.')


if __name__=='__main__':
    main()
