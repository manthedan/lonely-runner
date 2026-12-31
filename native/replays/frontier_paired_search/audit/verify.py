"""Independent exact tests of E1-13 and W1-7, using the pinned export."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from math import gcd, lcm, prod, comb
from pathlib import Path
from json import loads
from sys import path

here = Path(__file__).resolve().parent
target = here.parent
base = next(p for h in here.parents for p in (h/'native',h/'base'/'native')
            if (p/'oracle.py').is_file())
path[:0] = [str(base), str(target)]
from oracle import exact_p_N, exact_L, CANONICAL_SETS
import search


def check(test, *msg):
    if not test:
        raise ArithmeticError(msg)


def context():
    for name,expected in {'search.py': '4c555cdb912445111bb5bc52964263ae31bfe19b48ca4776e8905b1577e33da0', 'paired_flow.py': 'fddf8ec5bbcc775c9ab86a23a4c622b05d25e83550d3618f4eaeb3dba9a01c0f', 'digit_io.py': 'cc7b5c339cbeee8c460af96ed27626906af64a7f3f79a921df4d6fb7f6191e3a'}.items():
        check(sha256(target.joinpath(name).read_bytes()).hexdigest()==expected, name)
    card=loads(target.joinpath('inputs.jsonl').read_text())
    delta=loads(target.joinpath('delta_claims.jsonl').read_text())
    check(card['id']=='THM_REPLICATION_CELLS' and delta['depends_on']==[card['id']])
    check(exact_L([1,2,3])==(F(1,4),F(1,4)))
    for v,n in CANONICAL_SETS.values():
        check(exact_p_N(v,n)==exact_p_N([3*w for w in v],n))
    print('Inputs, program and helper hashes, canonical dilations',len(CANONICAL_SETS))


def actual(n,Q,H,W):
    initial={i*Q for i in range(1,n)}
    check(4*len(H)<n and len(H)==len(set(H))==len(W)==len(set(W)))
    check(set(W).isdisjoint(initial) and min(W)>0)
    V=(initial-{Q*q for q in H})|set(W)
    check(len(V)==n-1)
    return n*n*exact_p_N(V,n)


def all_choices(n,m):
    for D in combinations(range(1,(n-1)//4+1),m):
        for T in product(*(range(2,1+(n-1)//(2*d)) for d in D)):
            yield tuple(zip(D,T))


def paired():
    total=wins=0
    for n in [5,9,13,14,17,18,23,25]:
        for m in range(1,min((n-1)//4,3)+1):
            vals={}
            for C in all_choices(n,m):
                Q=3 if n<15 else 1
                H=[n-d for d,t in C]
                W=[Q*t*(n-d) for d,t in C]
                p=actual(n,Q,H,W)
                check(p==search.paired_price(n,C),n,C,p)
                vals[C]=p
                total+=1
            b,c=search.best_paired(n,m)
            check(b==min(vals.values())==vals[c],n,m,b,c)
            if (n,m)==(13,2):
                check([k for k,v in vals.items() if v==b]==[((1,3),(3,2))])
            wins+=1
    check(actual(13,1,[4,6],[17,19])==F(13,68)<search.best_paired(13,2)[0]==F(13,9))
    check(actual(6,1,[4],[12])==search.best_paired(6,1)[0]==F(6,5))
    print('All paired races at selected sizes and budgets, minima',total,wins)
    print('N=13 m=2 unpaired 13/68 < paired 13/9, N=6 m=1 unpaired ties B at 6/5')


def sum_screen():
    # Both sites survive separately, but their combined raw cost fails the test on line 220.
    n=78
    test=((5,7),(7,5))
    start=search.paired_price(n,((1,2),(2,2)))
    raw=[search.paired_price(n,(r,)) for r in test]
    check(max(raw)<=start+12 and sum(raw)>start+24)
    test_value=actual(n,1,[73,71],[511,355])
    check(test_value==search.paired_price(n,test) and test_value>=sum(raw)-24>start)
    win,plan=search.best_paired(n,2)
    checked=0
    for C in all_choices(n,2):
        check(search.paired_price(n,C)>=win,n,C)
        checked+=1
    check(win==actual(n,1,[n-d for d,t in plan],[t*(n-d) for d,t in plan]))
    print('N=78 sum rejection, full unscreened evaluations and B',checked,win)


def hits(n,Q,q,h,j,w):
    # Solve for the physical speed w on each actual positive lift. No modular inverse of a row.
    r=q*Q
    period=n*r
    start=n*w*(h+q*j)
    for k in range(start//period,(start+w+r)//period+1):
        shift=k*period-start
        a,b=max(F(0),F(shift-r,w)),min(F(1),F(shift+r,w))
        if a<b:
            yield a,b,shift==0


def left(lo,hi,intervals):
    endpoints=sorted({lo,hi}|{x for a,b,_ in intervals for x in (a,b) if lo<x<hi})
    return sum((v-u for u,v in zip(endpoints,endpoints[1:])
                if all(a>=v or b<=u for a,b,_ in intervals)),F(0))


def charges(n,Q,H,W):
    # Compare E4 *before* the 48mu relaxation, with the actual assigned successes.
    P=actual(n,Q,H,W)
    m=len(H)
    R={w:(w//gcd(w,Q),Q//gcd(w,Q)) for w in W}
    T={}
    for q in H:
        ok=[a//q for a,b in R.values() if b==1 and a%q==0 and 2*(a//q)*(n-q)<n]
        if ok:
            T[q]=min(ok)
    kept={Q*t*q for q,t in T.items()}
    more=set(W)-kept
    U=set(H)-set(T)
    u=len(U)
    check(len(more)==u)
    sums={q:F(0) for q in H}
    for w in more:
        a,b=R[w]
        s=z=F(0)
        for q in H:
            if a%q:
                continue
            if q in T and a//q<b*T[q]:
                check(b>1)
                s+=F(1,b)
                sums[q]+=F(1,b)
            if q in U and b>1 and a//q*(n-q)<2*b*n:
                z+=F(1,b)
                sums[q]+=F(1,b)
        check(s<=1 and z<=2,w,s,z)
    Y={q:F(0) for q in T}
    C=F(0)
    paid=F(0)
    pair_loss=F(0)
    for q in H:
        d=n-q
        weight=F(2*n,Q*q)
        R0=next((F(1,k) for k in range(2,1+(n-1)//q) if k*q not in H),F(0))
        loss=free=central=F(0)
        for f in range(d,n):
            if gcd(f,q)>1:
                continue
            h=(-pow(f,-1,q))%q if q>1 else 0
            for j in range(Q):
                A=[v for w in W for v in hits(n,Q,q,h,j,w)]
                if q in U:
                    # Single strips only. Check the valuation model by independently averaging Z.
                    lo,hi=R0,F(d,f)
                    if lo<hi:
                        central+=weight*left(lo,hi,[v for v in A if v[2]])
                        free+=weight*left(lo,hi,A)
                        cost=max([lo]+[F(b*q,a) for a,b in R.values() if a%q==0 and j%b==0])
                        loss+=weight*max(0,hi-cost)
                else:
                    K=[v for w in kept for v in hits(n,Q,q,h,j,w)]
                    E=[v for w in more for v in hits(n,Q,q,h,j,w) if v[2]]
                    for lo,hi in [(F(0),F(d,f))]+([(F(d,f),F(1))] if f in T and q<f else []):
                        y=weight*left(lo,hi,K)
                        c=weight*left(lo,hi,K+E)
                        Y[q]+=y
                        central+=c
                        free+=weight*left(lo,hi,A)
                        if lo:
                            pair_loss+=y-c
        if q in T:
            check(central>=(1-sums[q])*Y[q] and free>=central-12*u,n,q)
        else:
            check(central==loss and free>=central-12*m,n,q)
            C+=central
        paid+=free
    check(P>=paid and sum(Y.values())==search.paired_price(n,tuple((n-q,t) for q,t in T.items())),n,P,paid)
    cap=sum(min(y,18*m) for y in Y.values())
    # B is at most any legal refill. Test the actual E4 restoration and refill.
    rest=[(n-q,T[q]) for q,y in Y.items() if y<=18*m]
    for d in range(1,m+1):
        if len(rest)<m and all(e!=d for e,t in rest):
            rest.append((d,2))
    bound=search.paired_price(n,rest)
    check(bound<=cap+6*m*u and paid>=C+cap-42*m*u and P>=bound+C-48*m*u)
    return sums,pair_loss,sum(y>18*m for y in Y.values())


def hostile():
    # 80/3 hits two paired anchors (including a double). Another double is
    # charged noncentrally when its other anchor was chosen.
    S,B,_=charges(21,3,[1,16,19,20],[80,96,114,120])
    check(S[16]==S[20]==F(1,3) and B==F(7,80),S,B)
    print('N=21 Q=3 shared 80/3, assigned double loss',B)
    S,_,_=charges(21,3,[20,10,5,4],[20,63,66,69])
    check(sum(S.values())==F(4,3),S)
    print('One 20/3 row, four unpaired charges, total',sum(S.values()))
    for q in (21,23):
        S,_,_=charges(25,12,[1,2,3,21,22,23],[12*23//b for b in [2,3,4,6]]+[24*22,24*q])
        check(S[23]==F(5,4))
    # A second eligible integral row can be dropped even on a double.
    charges(17,1,[1,15,16],[32,48,30])
    _,_,a=charges(401,2,[1,307],[1228,307])
    check(a==1)
    print('Dependent lift weight 5/4 on either side, redundant integral partner, N=401 clipped anchors',a)


def huge_row():
    # Periodic primitive integrates nonzero hits with no loop over insertion height.
    count=0
    for n,Q in ((13,6),(19,10)):
        for w in ((1<<4096)+17, Q*((1<<1024)+3), (1<<511)*15):
            for q in range(1,n):
                r=q*Q
                def length(x):
                    quotient,rem=divmod(x+r,n*r)
                    return 2*r*quotient+min(2*r,rem)
                v=0
                for i in range(r):
                    if gcd(i,q)==1:
                        start=w*n*i
                        v+=length(start+w)-length(start)
                        if start%(n*r)==0:
                            v-=min(r,w)
                check(0<=F(2*n*v,r*w)<=12,n,q)
                count+=1
    print('Integrated noncentral bounds up to 4097-bit physical speeds',count)


def passes(L,m):
    l=L.bit_length()
    return L>=64 and L>=512*l*l and L>131072*m*l


def size_and_menus():
    first=22*131072+1
    check(all((1<<l)-1<=131072*l for l in range(1,22)))
    check(not passes(first-1,1) and passes(first,1))
    check(passes((1<<25)-1,10) and not passes(1<<25,10))
    for l in range(22,90):
        for L in ((1<<(l-1)),(1<<l)-1):
            if not passes(L,1):
                continue
            m=(L-1)//(131072*l)
            check(passes(L,m) and not passes(L,m+1))
            check(F(L-3,64*l)-1-2*l>=F(L,128*l))
            check(F(L*L,1024*(2+2*l))>=F(L,128*l))
            check(F(L,2048*l)>48*m)
    check(453**2>25*8192 and 24*(453*13+70)<35*4096)
    for d in (4096,4097,4127,8191,8192):
        k=d//32
        check(65*k>=2*d and comb(2*d,k)**4<=1<<d)
    # Saturate q with small factors but place the actual N exactly at the first passing L.
    factors=lcm(*range(1,301))
    q=factors<<(first-factors.bit_length())
    n=q+2
    check(n.bit_length()==first)
    ts=list(search.raw_menu(n,2,F(0)))
    check(ts==[(j,F(0)) for j in range(2,154)])
    for t in (2,153,154):
        check((search.paired_price(n,((2,t),))==0)==(t<154))
    print('First passing L for m=1, tied zero multipliers at d=2',first,len(ts))
    print('m=10 test falls from pass to fail at L=2^25')
    e=1<<22
    n=(1<<e)+1
    L=n.bit_length()
    check(passes(L,1) and (16*L-1)//(2*e)==8)
    check(all(n%(1+2*e*i) for i in range(1,9)))
    check(16*L>30*1024*(32*L).bit_length())
    check(search.paired_price(n,((1,2),))==F(n,n-1))
    check(search.paired_price(6*(1<<e)+2,((2,2),))==0)
    print('E13 direct remainders and two giant paired prices OK')
    checked=0
    for n in (9,12,13,14,24,29):
        for d in range(1,(n-1)//4+1):
            prices={t:actual(n,1,[n-d],[t*(n-d)]) for t in range(2,n) if 2*t*d<n}
            for cap in set(prices.values())|{F(0)}:
                expected={t:x for t,x in prices.items() if x<=cap}
                check(dict(search.raw_menu(n,d,cap))==expected,n,d,cap)
                checked+=1
    print('Oracle menu tests including exact cost ties',checked)


def graph(n,mod):
    # Full graph on integer capacities, sink 0. Generate even arcs by target, not F.
    D=(n-1)//4
    scale=lcm(*range(n-D,n))*lcm(*range(1,2*D))
    G=[{} for _ in range(D+1)]
    for d in range(1,D+1):
        q=n-d
        for target in range(1,d//2+1):
            f=2*(d-target)
            if gcd(q,f)==1:
                G[d][target]=2*target*n*(scale//(q*f))
        G[d][0]=sum(n*(2*d-f)*(scale//(q*f)) for f in range(d,2*d)
                    if f%2 and gcd(q,f)==1)
    if mod:
        I={d for d,row in enumerate(G) if sum(row.values())**2<d*scale**2}
        for d,row in enumerate(G):
            for e in list(row):
                if e and (d in I or e in I):
                    row[0]+=row.pop(e)
    return G,scale


def brute(G,scale):
    D=len(G)-1
    allcuts=[]
    for bits in range(1<<D):
        S=frozenset(d for d in range(1,D+1) if bits & (1<<(d-1)))
        val=sum(cap for d in S for e,cap in G[d].items() if e not in S)
        allcuts.append((val,S))
    for j in range(2*D+1):
        price=j*scale
        best=min(x-price*len(S) for x,S in allcuts)
        winners=[S for x,S in allcuts if x-price*len(S)==best]
        lo=frozenset.intersection(*winners)
        hi=frozenset.union(*winners)
        check(lo in winners and hi in winners)
        yield j,lo,hi
        if len(lo)==D:
            return


def extremes(G,scale,j):
    # Independent integer flow. Pre-send direct paths, then use a depth-first path.
    source=len(G)
    R=[{} for _ in range(source+1)]
    price=j*scale
    sent=0
    for d in range(1,source):
        x=min(price,G[d][0])
        sent+=x
        R[source][d],R[d][source]=price-x,x
        R[d][0],R[0][d]=G[d][0]-x,x
        for e,c in G[d].items():
            if e:
                R[d][e],R[e][d]=c,0
    for step in range(10000):
        parent={source:source}
        stack=[source]
        while stack and 0 not in parent:
            v=stack.pop()
            for u,weight in R[v].items():
                if weight and u not in parent:
                    stack.append(u)
                    parent[u]=v
        if 0 not in parent:
            break
        v=0
        back=[]
        while v!=source:
            back.append((parent[v],v))
            v=parent[v]
        x=min(R[u][v] for u,v in back)
        for u,v in back:
            R[u][v]-=x
            R[v][u]+=x
        sent+=x
    else:
        raise ArithmeticError('flow test cap')
    rev={0}
    stack=[0]
    while stack:
        v=stack.pop()
        for u in R[v]:
            if u not in rev and R[u][v]:
                rev.add(u)
                stack.append(u)
    lo=set(parent)-{source}
    hi=set(range(1,source))-rev
    check(lo<=hi)
    for S in (lo,hi):
        val=sum(x for d in S for e,x in G[d].items() if e not in S)
        check(val+(source-1-len(S))*price==sent)
    return lo,hi


def prefix():
    count=ties=batches=shortened=0
    for n in list(range(5,54))+[103,421,713,1027]:
        D=(n-1)//4
        for mod in (False,True):
            G,scale=graph(n,mod)
            seq=[]
            if n<=53:
                cuts=brute(G,scale)
            else:
                cuts=((j,*extremes(G,scale,j)) for j in range(7))
            for j,lo,hi in cuts:
                if n<=53:
                    check((lo,hi)==extremes(G,scale,j))
                check(set(seq)<=lo and (j or not lo))
                ties+=lo!=hi
                batches+=len(lo)-len(seq)>1
                seq.extend(sorted(lo-set(seq)))
            for m in range(1,1+(D if n<=53 else 3)):
                check(len(seq)>=m and search.orders(n,m,mod)==seq[:m],n,mod,m,seq)
                count+=1
                shortened+=search.depth_limit(n,2*m)<D
    check(ties and batches and shortened)
    print('Independent order prefixes, ambiguous cuts, multi-entry batches, shorter windows',count,ties,batches,shortened)
    G,scale=graph(59,False)
    L,H=extremes(G,scale,2)
    check(7 in L and 14 in L and F(G[7][0],scale)==F(10679,5148)>2)
    check(F(G[14][7],scale)==F(59,45))
    check(search.orders(59,9,False)==[1,2,4,3,5,6,7,8,14])
    print('N=59 sink at 7 exceeds 2 but 14 -> 7 keeps 7 in the price-2 minimum')
    T=1<<16
    n=T+30*30030
    D=(n-1)//4
    limit=search.depth_limit(n,2)
    check(limit<T<D)
    for d in (T-1,T,T+1,2*T-1,2*T,D):
        lower=sum(2*d-f for f in range(d|1,2*d,2) if gcd(n-d,f)==1)
        check(lower>4*d)
    print('Prime screen across dyadic boundaries: N, D, price-2 limit',n,D,limit)
    G,scale=graph(14,True)
    check(extremes(G,scale,0)==(set(),{2}))
    check(search.orders(18,3,False)==[1,2,3] and search.orders(18,3,True)==[2,3,4])
    for m,expect,val in [(2,(2,4),F(321,280)),(3,(1,2,3),F(273,136))]:
        prices={D:actual(18,1,[18-d for d in D],[2*(18-d) for d in D])
                for D in combinations(range(1,5),m)}
        check(min(prices.values())==val and [D for D,x in prices.items() if x==val]==[expect])
    print('N=14 ambiguous zero cut, N=18 incompatible optimal double sets confirmed')


if __name__=='__main__':
    context()
    size_and_menus()
    huge_row()
    hostile()
    paired()
    sum_screen()
    prefix()
    print('PASS. Finite controls including true races, no proof by enumeration.')
