"""Independent arithmetic controls for the low orders and shared owners. No solver."""
from pathlib import Path
import sys

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents
                            if (p / "native" / "oracle.py").is_file())))
from fractions import Fraction as F
from itertools import product
from math import gcd, prod

HERE = Path(__file__).resolve().parent
from native.oracle import CANONICAL_SETS, exact_K, exact_p_N, euler_phi

MENU = ((0,1), (1,1), (1,2), (1,3), (2,3), (1,4), (3,4))
ALL = MENU + ((1,5),(2,5),(3,5),(4,5))

def check(ok, *context):
    if not ok:
        raise ArithmeticError(context)

def charge(V,n,c,d,contacts=True):
    if contacts:
        return {v for v in V if n*min(c*v%d, -c*v%d)<=d}
    return {v for v in V if n*min(c*v%d, -c*v%d)<d}

def time(r,p,a,b):
    i=(-pow(p,-1,r))%r
    D=b*p+a*r
    c,rem=divmod(i*D+b,r)
    check(rem==0 and gcd(c,D)==1 and (r*c-b)==i*D and p*c-D*((i*p+1)//r)==-a,'lift',r,p,a,b)
    return c,D

def covers(n,r,p):
    A,B,X,Y,Z=p-r,p+2*r,2*p,2*p+r,2*p+2*r
    if p<2*n:
        yield from ((r,),(p,),(p+r,),(Y,),(X,Z))
        if p+r>=2*n:yield (A,)
        if 3*p+r>=4*n:yield (A,Z)
        if 3*p+2*r>=4*n:yield (X,B)
        if 2*p+r>=3*n:yield (A,B)
        if 3*p+r>=5*n:yield (X-r,B)
    else:
        j=p//n
        for i in range(1,j+1):yield (i*r,)
        for t in range(1-j,j+1):yield (p+t*r,)
        if p+r>=(j+1)*n:yield (p-j*r,)
        if 2*p+r>=(2*j+1)*n:yield (p-j*r,p+(j+1)*r)

def continuous(V,n,r,p):
    # Work directly on the physical real line. Include all bad arcs meeting the interval.
    c,d=time(r,p,1,1)
    lo=F(c,d)
    c,d=time(r,p,0,1)
    hi=F(c,d)
    arcs=[]
    for w in V:
        for j in range((w*lo).__floor__(),(w*hi).__floor__()+2):
            a,b=F(n*j-1,n*w),F(n*j+1,n*w)
            if a<=hi and b>=lo:arcs.append((a,b))
    reach=lo
    for a,b in sorted(arcs):
        if reach<a:return False
        reach=max(reach,b)
    return reach>=hi

def all_cells(limit=26):
    num=full=bad=0
    critical={t:0 for t in MENU}
    for n in range(6,limit+1):
        universe=set(range(1,3*n+1))
        for r in range(1,n//2+1):
            for p in range(n+1,6*n):
                if gcd(r,p)!=1:continue
                num+=1
                tests={s:charge(universe,n,*time(r,p,*s)) for s in MENU if s[1]*p+s[0]*r<=6*n}
                D=[set(c) for c in covers(n,r,p) if max(c)<=3*n]
                for v in D:
                    full+=1
                    check(all(v&w for w in tests.values()),'false cover',n,r,p,v)
                    if n<=18:check(continuous(v,n,r,p),'physical gap',n,r,p,v)
                singles=set.union(set(),*(y for y in D if len(y)==1))
                for drop in product(*(y for y in D if y.isdisjoint(singles))):
                    V=universe-singles-set(drop)
                    bad+=1
                    good=[s for s,w in tests.items() if V.isdisjoint(w)]
                    check(good,'no strict sample',n,r,p,drop)
                    if len(good)==1:critical[good[0]]+=1
                    if n<=13:check(not continuous(V,n,r,p),'physical cover',n,r,p,drop)
    check(min(critical.values())>0,critical)
    print('cell checks n=6..',limit,'coprime pairs',num,'small covers',full,'maximal or smaller failures',bad)
    print('individual necessity frequency',critical)

def is_top(c,d,n):
    for h in range(n//2+1,n+1):
        j=(2*h*c+d)//(2*d)
        if gcd(j,h)==1 and n*abs(c*h-j*d)<=d:return True
    return False

def menu_race():
    n=40
    V={1,2,10,12,14,18,19,21,22,26,28,36,43,45,46,48,52,60,69,71,76,77,78,80,81,82,85,86,91,93,94,95,98,101,103,106,107,115,118}
    gap=min(sum(g*x not in V for x in range(1,n//2+1)) for g in range(1,3*n+2))
    check(len(V)==n-1 and gap>0 and 1 in V,'menu budget')
    print('one menu race n=40, minimum half omissions',gap,'K',exact_K(V,n,6*n))
    pairs=((3,70),(3,59),(7,55),(4,61),(15,41),(4,55),(3,53))
    for needed,(r,p) in zip(MENU,pairs):
        hits=[s for s in ALL if s[1]*p+s[0]*r<=6*n and not charge(V,n,*time(r,p,*s))]
        c,d=time(r,p,*needed)
        check(hits==[needed] and not is_top(c,d,n),'menu mismatch',needed,r,p,hits)
        print('  required',needed,'r,p',r,p,'only strict fraction',F(c,d))

def threshold():
    n,q=40,61
    for r in (16,17,18):
        pair={q+2*r,2*q-r}
        V=set(range(1,n))-{r,18 if r!=18 else 17}|pair
        check(len(V)==39 and 1 in V and min(sum(g*x not in V for x in range(1,21)) for g in range(1,122))>=2,'threshold race')
        c,D=time(r,q,1,3)
        touched=charge(V,n,c,D)
        hit=charge(V,n,c,D,False)
        check(touched==(set() if r==16 else pair) and hit==(pair if r==18 else set()),'threshold',r,c,D,touched,hit)
        check(continuous(V,n,r,q)==(r>=17),'threshold interval',r)
        print('transition n=40 r,q',r,q,'time',F(c,D),'hits',sorted(hit),'contacts',sorted(touched-hit))

def price():
    primes=[p for p in range(2,101) if all(p%d for d in range(2,p))]
    H=prod(1+F(1,p*(p-1)) for p in primes)*F(100,99)
    check(H<F(49,25),'H',H)
    z=F(15,56)
    check(F(7,12)-F(23,75)*z==F(1,3)+F(47,75)*z==F(421,840)>F(1,2),'intersection')
    check(F(1,3)*F(4,3)*F(9,8)==F(1,2),'density')
    total=0
    for n in range(6,57):
        for t in (F(1,6),F(1,2),F(2,3),F(3,4),F(1)):
            T=t*n
            for r in range(1,T.__ceil__(),2):
                seen=set()
                for p in range(2*n-min(r,T-r).__ceil__()+1,2*n):
                    if gcd(r,p)!=1:continue
                    c=pow(r,-1,p)
                    upper={u for u in (p-r,p,p+r,2*p-r,2*p,2*p+r) if u<=3*n}
                    check(upper|{r}==charge(range(1,3*n+1),n,c,p),'price row',r,p)
                    check(seen.isdisjoint(upper) and all(2*n-T<w<2*n+T or 4*n-2*T<w<=3*n for w in upper),'price collision',r,p)
                    seen.update(upper)
                    total+=1
    print('mean reciprocal bound',H,'intersection',F(421,840),'short rows checked',total)

def band(n,a,b,odd=False):
    return {x for x in range(n*a//1000+1,(n*b+999)//1000) if not odd or x%2}

def race(n):
    V=set(range(1,n+1))-set(range(3,n//2+1,2))
    V.update(band(n,1000,1350,True)-band(n,1255,1262))
    for lo in (330,360,480):
        R=band(n,lo,lo+1,True)
        V.difference_update(2*x for x in R)
        V.update(4*x for x in R)
    for k,lo in ((3,537),(4,558),(5,534)):
        R=band(n,lo,lo+1,True)
        V.difference_update(R)
        V.update(k*x for x in R)
    for lo in (2574,2694):V.update(band(n,lo,lo+13,True))
    V.update(band(n,2514,2519))
    V.update(band(n,2954,2963))
    left=n-1-len(V)
    check(left>=0,'overfull',left)
    V.update(sorted(band(n,2805,2870))[:left])
    check(len(V)==n-1 and 1 in V and max(V)<=3*n,'padding')
    return V

def owner_check(n):
    V=race(n)
    def single(d,k):
        return V.intersection(range(d,3*n+1,d))=={k*d}
    kcounts=[0]*6
    for d in range(n//2+1,n+1):
        row=[w//d for w in range(d,3*n+1,d) if w in V]
        check(row,'unpaid top',d)
        if len(row)==1:kcounts[row[0]]+=1
    for d in range(1,n//2+1):
        check(any(i*d in V for i in range(1,4+int(3*d>=n))),'unpaid bottom',d)
    miss=min(sum(g*x not in V for x in range(1,n//2+1)) for g in range(1,8))
    check(miss*10000>=n and min(kcounts[1:])>0,'separation',miss,kcounts)
    even=0
    for d in range(2,n,2):
        if d in V:continue
        for q in range(2*((3*n+d+2)//4)+1,2*n,2):
            check(q-d in V or q+d in V,'unpaid even',n,d,q)
            even+=1
    print('family n',n,'movers',len(V),'min gaps through step 7',miss,'single counts',kcounts[1:],'even trials',even)
    P=sorted(p for p in band(n,2700,2701) if gcd(p,30)==1)
    for p in P:
        examples=[]
        for name,a in [('left',466),('right',488),('three',330),('four',480),('six',360),('twice',360),('top',910)]:
            cand=[]
            for r in sorted(band(n,a,a+1,True)):
                if gcd(r,p)!=1:continue
                if name=='left' and (p-r)%4:continue
                if name=='three' and (r%15 or (r-p)%4!=2):continue
                if name=='six' and r%3:continue
                if name=='twice' and (r-p)%3:continue
                if name=='top' and (p-2*r)%3:continue
                cand.append(r)
            if not cand:break
            examples.append((name,cand[0],len(cand)))
        if len(examples)==7:break
    check(len(examples)==7,'missing simultaneous example')
    print('one common upper label',p,'example role, index, supply',examples)
    def test(q,r,v):
        c=pow(r,-1,q)
        check(charge(V,n,c,q)=={v} and charge(V,n,c,q,False)=={v},'sole blocker',q,r,v,sorted(charge(V,n,c,q)))
    def exit_test(r,m,h,k,g):
        check(single(g*r,k) and m==k*g and all(r*i not in V for i in range(1,m)),'owner',r,m)
        i=(-pow(h,-1,r))%r
        c,D=m*n*i+1,m*n*r
        check(charge(V,n,c,D)=={m*r,p} and charge(V,n,c,D,False)=={p},'bad exit',r,m,h,p,sorted(charge(V,n,c,D)))
    for name,r,_ in examples:
        if name in ('left','right'):
            q=(p+r)//2 if name=='left' else p-2*r
            u,v=q+2*r,2*q-r
            check(single(2*r,1) and {r,q-r,q,q+r}.isdisjoint(V) and u in V and v in V,'bad edge',r,q)
            test(q,r,v)
            test(2*q+r,q,u)
            check(continuous({u,v},n,r,q),'pair gap',r,q)
            if name=='right':exit_test(r,2,p,1,2)
            print('  pair',r,q,u,v)
        if name=='three':
            check(all(v%3 and v%5 and v%4 for v in (p,p-r,p-2*r)),'second residues')
            test(p,r,p)
            exit_test(r,3,p,1,3)
        if name=='four':
            test(p+2*r,r,p)
            exit_test(r,4,p,2,2)
        if name in ('six','twice'):
            d=2*r
            q=p-d
            check(d not in V and 3*n+d<2*q<4*n and p%5 and (d%3==0 or ((q-d)%3==0 and 2*q<3*n+2*d)),'W06',d,q)
            test(q,d,p)
        if name=='top':
            h=(p-2*r)//3
            exit_test(r,1,h,1,1)
    for r in sorted(band(n,100,110,True)):
        q=19*n//10
        if gcd(r,q)==1:
            c=pow(r,-1,q)
            check(not charge(V,n,c,q),'strict omitted',r,q)
            print('  independent strict witness',F(c,q),'inverse',r)
            return
    raise ArithmeticError('missing strict control')


def open_tops(V,n):
    # Sweep physical intervals including a blocked or isolated center.
    U=0
    for d in range(n//2+1,n+1):
        for a in range(1,d):
            if gcd(d,a)!=1:continue
            L,H=F(n*a-1,n*d),F(n*a+1,n*d)
            reach=L
            arcs=[]
            for v in V:
                for j in range((v*L).__floor__(),(v*H).__floor__()+2):
                    left,right=F(n*j-1,n*v),F(n*j+1,n*v)
                    if left<=H and right>=L:arcs.append((left,right))
            for left,right in sorted(arcs):
                if left>reach:break
                reach=max(reach,right)
            U+=int(reach<H)
    return U

def top_by_classes(V,n):
    failures=set()
    for d in range(n//2+1,n+1):
        first=next((w for w in range(d,3*n+1,d) if w in V),None)
        for h in range(1,d):
            if gcd(h,d)>1:continue
            arcs=[]
            for b in (1,2,3):
                for w in range((b*h)%d or d,3*n+1,d):
                    if w in V:arcs.append((F(b*n-d,w),F(b*n+d,w)))
            check(len(arcs)<=18,'arc count',n,d)
            reach=F(d,first) if first else F(0)
            for left,right in sorted(arcs):
                if left>reach:break
                reach=max(reach,right)
            if reach<1:failures.update(((h,d),(d-h,d)))
    return len(failures)

def decomposition(V,n):
    V=set(V)
    top=0
    K=exact_K(V,n,6*n)
    check(bool(K)==bool(exact_p_N(V,n)),'Farey',n,V)
    strict=set()
    for d in range(1,6*n+1):
        for c in range(d):
            if gcd(c,d)==1 and not charge(V,n,c,d):
                strict.add((c,d))
                top+=int(is_top(c,d,n))
    check(len(strict)==K,'K mismatch',n,V)
    F0=sum(euler_phi(r) for r in range(1,n//2+1) if all(v%r for v in V))
    R=sum((pow(r,-1,p),p) in strict for p in range(4*n,6*n+1) for r in range(1,n//2+1) if gcd(r,p)==1)
    bad=0
    for r in range(1,n//2+1):
        for p in range(n+1,6*n):
            if gcd(p,r)>1:continue
            passed=any(V.issuperset(t) for t in covers(n,r,p))
            successes={time(r,p,*s) for s in MENU if time(r,p,*s) in strict}
            check(passed==bool(not successes),'menu',n,r,p)
            bad+=int(not passed)
    U=open_tops(V,n)
    check(U==top_by_classes(V,n),"residue tops",n,U,V)
    check(bad<=2*K and F0<=bad and U<=11*K and top<=145*U and U+bad<=13*K and K<=145*U+23*bad,'global',n,V)
    return K,U,bad,top,F0,R

def controls():
    examples={k:(V,n) for k,(V,n) in CANONICAL_SETS.items() if n>=6 and max(V)<=3*n}
    examples.update({'n8':([1,4,5,6,7,11,13],8),'n13':([1,2,3,5,7,8,9,10,11,12,17,19],13),
                     'only-six':([6],12),'all-high':(list(range(38,56)),19)})
    print('decomposition K, top intervals U, failed low cells E, strict top count, free, long inverse')
    for k,(V,n) in examples.items():
        print(k, decomposition(V,n))
    # The three grids should have equality but no strict time.
    for g in range(1,4):
        V={g*i for i in range(1,18)}
        check(decomposition(V,18)==(0,0,0,0,0,0),'grid',g)
        check(charge(V,18,1,18*g) and not charge(V,18,1,18*g,False),'isolated equality',g)
    print('three equality grids at n=18 passed')

if __name__=='__main__':
    controls()
    price()
    all_cells()
    menu_race()
    threshold()
    owner_check(120000)
