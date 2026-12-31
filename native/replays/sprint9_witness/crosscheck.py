"""Independent small audit from direct numerators. No inverse-row code or dual bound."""
from itertools import combinations
from math import gcd

def check(ok, *context):
    if not ok:
        raise ArithmeticError(context)

def prove(n,d,bound,block):
    # Can any admissible list attain <= bound? Start with all fractions,
    # construct masks directly, and use only forced-cost and cardinality pruning.
    N=3*n
    half=n//2
    allowed=half-d
    masks=[sum(1<<(j*g-1) for j in range(1,1+min(half,N//g))) for g in range(1,N+1)]
    masks=[a for a in masks if a.bit_count()>allowed]
    by_speed=[[] for i in range(N)]
    for a in masks:
        for j in range(N):
            if (a>>j)&1:
                by_speed[j].append(a)
    cost={}
    for q in range(1,6*n+1):
        for a in range(q):
            if gcd(a,q)!=1:
                continue
            b=sum(1<<(i-1) for i in range(1,N+1) if min(a*i%q,-a*i%q)*n<=q)
            cost[b]=cost.get(b,0)+(bound+1 if block and q<=3*n else 1)
    rows=sorted(cost,key=lambda b:(cost[b]<=bound,b.bit_count(),-cost[b],b))
    visits=0
    def rec(selected,pool,k,active,remaining):
        nonlocal visits
        visits+=1
        if pool.bit_count()<k:
            return
        if k==0:
            if sum(cost[i] for i in active)<=remaining:
                check(gcd(*(j+1 for j in range(N) if selected>>j&1))>1,n,selected)
            return
        if not active:
            for more in combinations((j for j in range(N) if pool>>j&1),k):
                s=selected+sum(1<<j for j in more)
                if all((s&a).bit_count()<=allowed for a in masks):
                    check(gcd(*(j+1 for j in range(N) if s>>j&1))>1,n,s)
            return
        # Branch on a fraction rather than on a row of unknown optimal weight.
        # Distinguish including the first compatible label from avoiding them all.
        covered=0
        packed=0
        r=active[0]
        width=N+1
        keep=[]
        for m in active:
            opt=m&pool
            if not opt:
                remaining-=cost[m]
                if remaining<0:
                    return
                continue
            keep.append(m)
            if cost[m]>remaining and not (covered&opt):
                packed+=1
                covered|=opt
                if packed>k:
                    return
            if opt.bit_count()<width:
                r=m
                width=opt.bit_count()
        if not keep:
            rec(selected,pool,k,[],remaining)
            return
        # Largest speed first, unlike the C++ search.
        choices=r&pool
        while choices:
            j=choices.bit_length()-1
            bit=1<<j
            choices-=bit
            pool-=bit
            s=selected|bit
            avail=pool
            for pref in by_speed[j]:
                if (s&pref).bit_count()==allowed:
                    avail&=~pref
            rec(s,avail,k-1,[i for i in keep if not i&bit],remaining)
        if cost[r]<=remaining:
            rec(selected,pool,k,[i for i in keep if i!=r],remaining-cost[r])
    rec(0,(1<<N)-1,n-1,rows,bound)
    print('excluded',n,d,bound,'blocked through',3*n if block else 0,'nodes',visits,flush=True)

if __name__=='__main__':
    for n,d,total,high in [(9,2,4,28),(10,2,10,50),(11,2,6,70),(12,2,8,20),(13,2,2,88)]:
        prove(n,d,total-1,False)
        prove(n,d,high-1,True)
