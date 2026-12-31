"""Exact controls for packing. Run from project root under python3 -OB."""
from fractions import Fraction as F
from math import gcd, isqrt, prod
from pathlib import Path
import sys
import json
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import dist_to_int
import query_graph


def check(ok,*why):
    if not ok:
        raise ValueError(why)


def primes(bound):
    return [p for p in range(2,bound+1) if all(p%i for i in range(2,isqrt(p)+1))]


def direct(n,a,q,shift=False):
    c,d=(n*a+1,n*q) if shift else (a,q)
    vset=range(1,9*n//4+1)
    hits={v for v in vset if n*min(v*c%d,-v*c%d)<d}
    if n<=20:
        check(hits=={v for v in vset if n*dist_to_int(F(v*c,d))<1},'oracle',n,a,q,shift)
    return hits


def prices():
    cnt=[0,0,0]
    for n in range(3,101):
        M=(n+2)//4
        for x in range(1,n//2+1):
            used=set()
            if x%2:
                dd=sum(gcd(y,x)==1 for y in range(1,2*M,2))
                centers=[v for v in range(4*(n//4+1),2*n+1,4) if gcd(v,x)==1]
                check(len(centers)==dd,'degree',n,x)
                for v in centers:
                    shift=v<=n+x
                    q=v-x if shift else v
                    a=pow(-x if shift else x,-1,q)
                    row=direct(n,a,q,shift)
                    expected={x,v,v+x,2*v,2*v+x}
                    if shift:
                        if 2*v+x>3*n:
                            expected.add(v+2*x)
                    else:
                        expected.update((v-x,2*v-x))
                    check(row=={s for s in expected if s<=9*n//4},'switch formula',n,x,v,row)
                    check({s for s in row if s<=n or (s%2==0 and s<=2*n)}=={x,v},'center',n,x,v)
                    check(used.isdisjoint(row-{x}),'switch collision',n,x,v)
                    used.update(row-{x})
                    cnt[int(shift)]+=1
            else:
                for v in range(2*n-x+1,2*n+1):
                    if gcd(x,v)!=1:
                        continue
                    row=direct(n,pow(x,-1,v),v)
                    check(row=={s for s in (x,v-x,v,v+x) if s<=9*n//4},'terminal',n,x,v)
                    check(all(s>n and s%2 for s in row-{x}),'odd',n,x,v)
                    check(used.isdisjoint(row-{x}),'terminal collision',n,x,v)
                    used.update(row-{x})
                    cnt[2]+=1
    print('Rows n=3..100, oracle through 20. Odd x ordinary/shift, even x ordinary',cnt)


def degree():
    d=[]
    for m in range(1,4096):
        x=2*m-1
        c=int(x==1)
        for j in range(m-1):
            if gcd(2*j+1,x)==1:
                d[j]+=1
                c+=1
        d.append(c)
        check(all(g>j for j,g in enumerate(sorted(d))),'degree',m)
    print('Odd coprime degree order, every M=1..4095 OK')


def degree_bounds():
    C=prod(1+F(1,p*(p-1)) for p in primes(401) if p>2)*F(401,400)
    check(C<F(13,10),'mean')
    check(F(13,10)*(1+F(1+14,2*4096))<F(131,100),'small correction')
    check(F(31,100)*F(8,7)<1-F(3,5)-F(1,64),'low rank')
    check(8*15<=2*64,'minimum phi')
    check(1+F(7,10)+F(7**2,200)+F(7**3,6000)>2,'log 2')
    # M>=2^12. Monotone majorants after normalizing by M.
    check(F(15,4096)+F(3*14,128)+F(14,4*12)<F(2,3),'large primes')
    check(F(15,4096)+F(8*12*14,4096)+F(4*14,3*12)<2,'prime count')
    for K in range(12,24):
        Lmax=2*((3*K+7)//8)-1
        h=2**(len(primes(Lmax))-2)
        err=(h+F(3*K,4)*((h+F(1,2))*F(7*(K+2),20)+F(h,2)))*F(1,2**K)
        check(err**2*25*K<1,'rounding',K,err)
    check(25*24*26**4<2**32,'rounding at 24')
    check(F(25,24)**5<2,'rounding ratio')
    for L in (3,5,7):
        P=prod(1-F(1,p) for p in primes(L) if p>2)
        for b in (F(1,L+1),min(F(2,5),F(1,L-1))):
            check(P*(1-F(1,2*(L+1))/b)-b>=F(7,120),'small cutoff',L,b)
    check(12*25*F(7,120)**2>1 and F(1,3)>(F(3,8)+F(1,5))**2,'large cutoff')
    print('Odd degree moment, binomial and cutoff bounds OK')


def inverse_phi():
    primes10=primes(10000)
    b=prod(1+F(1,p*(p-1)) for p in (3,5,7))
    check(b==F(301,240),'small mean')
    g=prod(1+F(1,p*(p-1)) for p in primes10 if p>7)
    g2=prod(1+F(2*p-1,p*(p-1)**2) for p in primes10 if p>7)
    u=F(1,10000)
    check(F(g2)/(1-2*u-u*u)-2*g*(1+u)+1<F(3165,10**6),'Euler')
    c=F(0)
    s=F(0)
    for d in range(2,10001):
        if gcd(d,210)>1:
            continue
        ps=[p for p in primes10 if d%p==0]
        if prod(ps)!=d:
            continue
        w=prod(F(2*p-1,(p-1)**2) for p in ps)-2*prod(F(1,p-1) for p in ps)
        check(w>=0,'negative',d)
        c+=w
        s+=w*F(1,d)
    check(c<F(89,100) and s>F(3122,10**6),'cutoff')
    total=b*F(1,2)*(F(11,10)+10*F(3165,10**6))+F(35,16)*120*F(43,10**6)+F(27*179,2*100000)
    check(total<F(3,4),'envelope')
    # If phi(y)<100000 and y odd then y<100000^2, at most nine odd primes in y.
    check(prod(primes10[1:11])>100000**2 and prod(1-F(1,p) for p in primes10[1:10])>F(1,4),'finite cap')
    N=100000
    f=list(range(4*N))
    for p in range(2,len(f)):
        if f[p]==p:
            for j in range(p,len(f),p):
                f[j]-=f[j]//p
    births=[0]*(N+1)
    for j in range(1,len(f),2):
        if f[j]<N:
            births[f[j]+1]+=1
    t=0
    for a in range(1,N+1):
        t+=births[a]
        check(4*t<=3*a,'odd totient',a,t)
    print('Odd inverse totient count through 100000, tail coefficient',total,'< 3/4 OK')


def stability():
    U=[(F(1),F(3,8)),(F(5,4),F(1,4)),(F(17,12),F(1,12)),(F(3,2),F(1,4)),(F(31,20),F(3,10))]
    D=[(F(7,4),F(1,4)),(F(2),F(1,2))]
    for table in (U,D):
        for t,u in table:
            if t<=F(3,2):
                L=max(2,3*t-F(9,4))-max(t+F(1,2),F(9,8)+F(1,2)*t)
            elif t<=F(31,20):
                L=t-F(5,4)
            else:
                L=t-F(3,2)
            check(L==u,'knot',t,u)
            area=F(0)
            for (x,a),(y,b) in zip(table,table[1:]):
                area+=(y-x)*max(F(0),min(F(1),(u-min(a,b))*F(1)/(max(a,b)-min(a,b))))
            check(15*area<=22*u,'sublevel',t,u,area)
    check(F(143,300)<F(49,100) and F(100000,100*12)>12 and F(100000,80)>2,'margin')
    tested=[0]*5
    for n in range(3,101):
        for v in range(2*(n//2+1),2*n+1,2):
            for z in range(1,12*n//5+1,2):
                if gcd(v,z)!=1:
                    continue
                if 2*v<=3*n:
                    if not (2*z>2*v+n and 8*z>9*n+4*v and 4*z<max(8*n,12*v-9*n)):
                        continue
                    case=int(z>2*n)
                elif 20*v<=31*n:
                    if not (z>2*v-n and 4*z<12*v-9*n):
                        continue
                    case=2
                elif 4*v<=7*n:
                    if not (4*z>3*n and 40*z<31*n):
                        continue
                    case=3
                else:
                    if not (n<z and 2*z<2*v-n):
                        continue
                    case=4
                q=z if case==0 else v
                x=z if case==3 else abs(z-v)
                holes={x,v-x} if case in (1,2,3) else {x}
                extras={v} if case==3 or 4*z>9*n else {v,z}
                check(all(n<2*y<=2*n and y%2 for y in holes),'partners holes',n,v,z)
                check(n<q<=2*n and direct(n,pow(x,-1,q),q)==holes|extras,'partner row',n,v,z)
                tested[case]+=1
    print('Partner intervals and greedy slack OK. Ordinary rows n=3..100',tested)


def mixed():
    def f(z):
        if z<F(1,12):
            return F(0)
        if z<F(1,8):
            return 2*z*F(1,3)
        if z<F(3,16):
            return F(1,12)+(8*z-1)*F(1,6)
        return F(1,6)
    knots=(F(0),F(1,12),F(1,8),F(3,16))
    for z in set(knots)|{c*F(2,3) for c in knots}:
        check(3*(2*f(z)+f(3*z*F(1,2)))<=8*z,'pattern',z)
    check(F(8,9)*F(13,10)*F(6,7)==F(104,105),'moment factor')
    def h(t,tail):
        l=1+t if t<=F(5,8) else (F(9,4)-t if t<=F(3,4) else F(9,8)+t*F(1,2))
        return (2-l)*F(1,4)+min(t-F(1,2),(1-t)*F(1,2))*F(1,2)+F(tail,24)
    pieces=[]
    endpoints=(F(1,2),F(5,8),F(2,3),F(3,4),F(5,6),F(1))
    for a,b in zip(endpoints,endpoints[1:]):
        tail=int(a>=F(5,6))
        pieces.append((b-a,h(a,tail),h(b,tail)))
    for u in {v for _,a,b in pieces for v in (a,b)}|{F(1,8),F(3,16)}:
        area=F(0)
        for width,lo,hi in pieces:
            if lo==hi:
                area+=width*int(u>=lo)
            else:
                area+=width*max(F(0),min(F(1),F(u-min(lo,hi))/(max(lo,hi)-min(lo,hi))))
        check(F(1,8)<=u and area<=min(F(1,2),8*u-1),'upper sublevel',u,area)
    count=[0]*6
    for n in range(3,101):
        def base_zone(u,tail):
            if u%2==0:
                return u%8==0 and u>2*n
            return (tail and u>2*n) or (u%4==1 and 3*n<2*u<=4*n and (not tail or 6*u<=11*n))
        for x in range(n//2+1,n+1):
            if x%4!=1:
                continue
            used=set()
            for v in range((n//4+1)*4,2*n+1,4):
                if v+x>=2*n or gcd(v,x)!=1:
                    continue
                q=v-x
                r=direct(n,pow(-x,-1,q),q,True)
                check(r=={u for u in (x,v,v+x,2*v) if 4*u<=9*n},'base',n,x,v)
                check(all(base_zone(u,False) for u in r-{x,v}) and used.isdisjoint(r-{x}),'base zone',n,x,v)
                used.update(r-{x})
                count[0]+=1
        used=set()
        for v in range(4*(n//4+1),2*n+1,4):
            if 4*n<3*v<=6*n and v//2+1<=n and v//2-1>n//2 and 3*v//2-1>2*n:
                x=v//2-1
                r=direct(n,pow(x,-1,v),v)
                check(r=={u for u in (v,x,v-x,v+x,2*v-x) if 4*u<=9*n},'tail',n,v)
                if 2*v>3*n+4:
                    check(r=={v,x,v-x},'base I top',n,v)
                check(used.isdisjoint(r-{x,v-x}),'tail overlap',n,v)
                used.update(r-{x,v-x})
                count[1]+=1
        for x in range(2,n+1,2):
            used=[set() for j in range(4)]
            if 2*x<=n:
                for v in range(n+1,2*n+1):
                    if gcd(x,v)!=1 or (x%4==0 and v%4!=3) or (x%4==2 and not (v%4==1 and 11*n<8*v<=12*n)):
                        continue
                    q=v if v>n+x else v-x
                    r=direct(n,pow(x if q==v else -x,-1,q),q,q!=v)-{x}
                    colors=[(2*v//x)%3]
                    if v>2*n-x:
                        colors.append(3)
                    for j in colors:
                        check(used[j].isdisjoint(r),'low overlap',n,x,j,v)
                        used[j].update(r)
                    check(all(u>n and (u%2 or u>2*n) and not base_zone(u,False) for u in r),'low zone',n,x,v)
                    count[2+x%4//2]+=1
            else:
                start=8*(n+x) if 8*x<=5*n else (18*n-8*x if 4*x<=3*n else 9*n+4*x)
                tail=x%4==0 and 6*x>5*n
                for q in range(n+1,2*n+1):
                    if gcd(q,x)!=1:
                        continue
                    high=8*q>start and (q%4==3 or (tail and 6*q>11*n))
                    low=x%4==0 and max(4*n-2*x,2*n+x)<2*q<=3*n
                    if not (low or high):
                        continue
                    r=direct(n,pow(x,-1,q),q)
                    check(r=={u for u in (x,q,q-x,q+x,2*q-x) if 4*u<=9*n},'high formula',n,x,q,r)
                    check(all(u==x or (2*u>n and (u%2 or u>2*n) and not base_zone(u,tail)) for u in r),'high zone',n,x,q,r)
                    residual={u for u in r if u>n}
                    check(used[0].isdisjoint(residual),'high overlap',n,x,q)
                    used[0].update(residual)
                    count[4+int(low)]+=1
    print('Mixed regime. Chain envelope, base/tail/low0/low2/upper/supplement rows',count,'OK')


def low_failure():
    trials=selected=common=0
    for k in range(1,6):
        n=16*k
        holes=set(range(1,n+1,2))|set(range(n//2+4,n+1,4))
        A={x for x in holes if 2*x<=n}
        F0=(set(range(1,n+1))-holes)|{2*x for x in holes-A}
        free={v for v in range(n+1,2*n+1) if v%2==0 and v not in F0}
        check(len(A)==4*k and free==set(range(n+4,2*n,8)),'free',k)
        check(not any(2*x in holes for x in holes),'double-free',k)
        used=set()
        for q in sorted(free):
            r=direct(n,1,q)
            check(r.isdisjoint(F0) and r&A=={1} and (r-holes).isdisjoint(used),'low packing',k,q)
            used.update(r-holes)
            selected+=1
        top=set()
        for y in range(3*n//4,n+1,4):
            for s in (-1,1):
                q=2*y+s
                if 3*n<2*q<4*n:
                    r=direct(n,pow(y,-1,q),q)
                    check(r-holes=={q} and q not in used and r.isdisjoint(F0),'singleton',n,q)
                    top.add(q)
                    used.add(q)
                    selected+=1
        check(len(top)==2*k,'top',k)
        for shift in (False,True):
            for q in (range(1,n+1) if shift else range(n+1,2*n+1)):
                for a in range(q):
                    if gcd(a,q)!=1:
                        continue
                    r=direct(n,a,q,shift)
                    trials+=1
                    if not r.isdisjoint(F0) or not r&A:
                        continue
                    check(bool(free&r) and not r&(holes-A-set(range(1,n+1,2))),'price upper',n,a,q,shift)
                    common+=1
    print('Low-hole constraint n=16,32,48,64,80: tested, residual touching low, packed unrestricted',trials,common,selected)


def uniform_failure():
    counts=0
    for m in range(2,17):
        n=4*m
        A=set(range(1,n//2+1,2))
        B=set(range(n//2+1,n+1,2))
        F_empty=(set(range(1,n))-A)|{2*n}
        F_full=(F_empty-B)|{2*x for x in B}
        shared=set(range(n+4,2*n,4))
        common=set()
        own=set()
        for v in range(n+2,2*n,2):
            row=direct(n,1,v)
            seen=common if v%4==0 else own
            check(not row&F_empty and not seen&(row-A),'low',m,v)
            if v%4==0:
                check(not row&F_full,'common',m,v)
            seen.update(row-A)
        check(len(shared)==m-1 and not common&{2*n-1},'count',m)
        q=2*n-1
        check(direct(n,pow(n,-1,q),q)=={n-1,n,q},'top',m)
        for shift in (False,True):
            for q in (range(1,n+1) if shift else range(n+1,2*n+1)):
                for a in range(q):
                    if gcd(a,q)==1:
                        r=direct(n,a,q,shift)
                        if not r&(F_full|F_empty):
                            check(n not in r and r&shared,'common upper',n,q,a,shift)
                            counts+=1
    print('Uniform packing obstruction n=4m, m=2..16, common residual rows',counts,'OK')


def reserve_and_budget():
    totals=[0,0,0,0]
    for n in range(3,61):
        H=9*n//4
        for x in range(2,n+1,2):
            seen=[set() for _ in range(3)]
            if 10*x<=9*n:
                for q in range(39*n//20+1,2*n+1):
                    if gcd(x,q)!=1:
                        continue
                    r=direct(n,pow(x,-1,q),q)-{x}
                    c=(q//x)%3
                    check(r=={v for v in (q-x,q,q+x) if v<=H} and all(v%2 and v>n for v in r),'reserve',n,x,q)
                    check(seen[c].isdisjoint(r),'color',n,x,q)
                    seen[c].update(r)
                    totals[0]+=1
            else:
                for y in range(4*n//5+1,n+1):
                    if gcd(x,y)==1:
                        q=x+y
                        check(direct(n,pow(x,-1,q),q)=={x,y,q},'upper reserve',n,x,q)
                        totals[1]+=1
        for q in range(n+1,2*n+1):
            for a in range(q):
                if gcd(a,q)==1:
                    check(any(v%2==0 and v<=2*n for v in direct(n,a,q)),'grid upper',n,q,a)
                    totals[2]+=1
        M=(n+2)//4
        for root in range(1,n+1,2):
            chain=[]
            v=root
            while v<=n:
                chain.append(v)
                v*=2
            for mask in range(1<<len(chain)):
                if mask&(mask<<1):
                    continue
                chosen=[y for i,y in enumerate(chain) if mask>>i&1]
                low=sum(2*y<=n for y in chosen)
                high_e=sum(2*y>n and y%2==0 for y in chosen)
                count0=sum(y%4==0 for y in chosen)
                check(low+high_e<=(2*root<=n)+count0,'chain budget',n,root,mask)
                totals[3]+=1
        check(M==len(range(1,n//2+1,2)),'roots',n)
    # For every dyadic chain, all lower prefixes and the optional upper endpoint.
    for length in range(1,14):
        for prefix in range(length):
            for top in (0,1):
                if top and prefix!=length-1:
                    continue
                eligible=(1<<prefix)-1 | (top<<(length-1))
                dp=prev=0
                for j in range(length):
                    dp,prev=max(dp,prev+((eligible>>j)&1)),dp
                check(dp==sum((eligible>>j)&1 for j in range(0,length,2)),'chain capacity',length,prefix,top)
    print('Reserve colors / upper singletons / grid hits / dyadic budgets',totals,'and exact chain capacity OK')


def sparse_upper():
    count=0
    for n in range(3,81):
        for x in range(1,n//2+1,2):
            used=[set() for _ in range(4)]
            for q in range(n+x+1,2*n+1):
                if gcd(q,x)!=1:
                    continue
                r=direct(n,pow(x,-1,q),q)-{x}
                check(r=={i*q+j*x for i in (1,2) for j in (-1,0,1) if i*q+j*x<=9*n//4},'sparse formula',n,x,q)
                colors=[(q//x)%3]
                if q>2*n-x:
                    colors.append(3)
                for j in colors:
                    check(used[j].isdisjoint(r),'sparse color',n,x,q,j)
                    used[j].update(r)
                count+=1
    for a in (F(1,4),F(7,24),F(23,72),F(1,2)):
        mu=F(1,6)+(a-F(1,4)+min(F(1,12),max(0,3*a-F(7,8))))*F(1,2)
        check(46*mu<=35*a,'sparse envelope',a,mu)
    check(F(2,3)<F(35,46) and F(35,46)*F(13,10)==F(91,92),'sparse product')
    print('Sparse upper holes: odd-hole ordinary rows and chain envelope',count,'OK')


def check_cards():
    root=Path(__file__).resolve().parent
    claims=query_graph.load_claims()
    ids=query_graph.load_object_ids()
    groups=query_graph.parse_objects((root/'delta_objects.yaml').read_text())
    check(set(groups)=={'objects','counterexamples'},'object groups')
    for card in groups['objects']:
        query_graph.check_fields(card,{'id','kind','symbol','definition','status','source'},{'invariants'})
        check(card['status'] in query_graph.OBJECT_STATUSES[card['kind']],'proposed object')
    for card in groups['counterexamples']:
        query_graph.check_fields(card,{'id','kind','definition'},{'properties'})
        check(card['kind'] in query_graph.EXAMPLE_KINDS,'proposed counterexample')
    installed=query_graph.parse_objects((query_graph.DIR/'objects.yaml').read_text())
    seen=set()
    for section, cards in groups.items():
        for card in cards:
            check(card in installed[section], 'object mismatch', card['id'])
            check(card['id'] not in seen,'duplicate object')
            seen.add(card['id'])
    for line in (root/'delta_claims.jsonl').read_text().splitlines():
        card=json.loads(line,object_pairs_hook=query_graph.unique_mapping)
        check(card['id'] not in seen,'duplicate claim')
        seen.add(card['id'])
        live=claims.get(card['id'],{})
        for field in ('kind','hypotheses','conclusion'):
            check(live.get(field) == card[field],'claim mismatch',card['id'],field)
        for path in card['evidence_paths']:
            check(root.parents[2].joinpath(path).is_file(),'file',path)
    errors=query_graph.validate(claims,ids)
    check(not errors,'graph',errors)
    print('Packing cards match the installed graph and pass schema and DAG checks.')


if __name__=='__main__':
    prices()
    degree()
    degree_bounds()
    inverse_phi()
    stability()
    mixed()
    low_failure()
    uniform_failure()
    reserve_and_budget()
    sparse_upper()
    check_cards()
