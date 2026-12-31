"""Construct both comparisons on actual speed lists and independently optimize the finite price."""
from fractions import Fraction as F
from itertools import combinations,product
from math import prod,gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'beyond'))
from cells import check,with_oracle,trial

def primes(q,Q):
    return [p for p in range(2,Q+1) if Q%p==0 and q%p and all(p%j for j in range(2,p))]

def cost(N,q,lo):
    return F(2,N*q)*sum(max(0,F(N-q,f)-lo) for f in range(N-q,N) if gcd(f,q)==1)

def dp(N,H,Q,k):
    states={(0,0):(F(0),())}
    for q in H:
        old=dict(states)
        w=cost(N,q,F(0))
        items=[(w,())]
        for p in primes(q,Q)[:k]:
            w*=F(p-1,p)
            items.append((w,items[-1][1]+(p,)))
        for (i,j),(x,desc) in old.items():
            if i==k:continue
            for a,(y,ps) in enumerate(items[:k-j+1]):
                key=(i+1,j+a)
                val=x+y,desc+((q,ps),)
                if key not in states or val<states[key]:states[key]=val
    return min(v for (i,j),v in states.items() if i==k)

def brute(N,H,Q,k):
    values={q:[cost(N,q,F(0))*prod((F(p-1,p) for p in primes(q,Q)[:j]),start=F(1)) for j in range(k+1)] for q in H}
    return min(sum((values[q][j] for q,j in zip(S,js)),start=F(0))
               for S in combinations(H,k) for js in product(range(k+1),repeat=k) if sum(js)<=k)

def assign(N,H,v,Q):
    a=v//gcd(v,Q)
    options=[q for q in H if a%q==0]
    if v%Q==0:
        pref=[q for q in options if 2*(a//q)*(N-q)<N]
        check(len(pref)<=1)
        if pref:return pref[0]
    return min(options,default=0)

def reps(N,H,I,skip):
    return {min(v for v in I if assign(N,H,v,1)==q) for q in H
            if q not in skip and any(assign(N,H,v,1)==q for v in I)}

def upward(N,H,Q,k,I,desc):
    S={q for q,_ in desc}
    keep=reps(N,H,I,S)
    keep.update(sorted(set(I)-keep)[:len(H)-k-len(keep)])
    extra=[Q*q//p for q,ps in desc for p in ps]
    j=0
    while len(extra)<k:
        j+=1
        if j%Q and j not in extra:extra.append(j)
    return sorted([Q*v for v in keep]+extra)

def downward(N,H,Q,k,J):
    I=[v//Q for v in J if v%Q==0]
    S=set(sorted(set(H)-{assign(N,H,v,1) for v in I})[:k])
    check(len(S)==k)
    D={assign(N,H,v,Q) for v in J if v%Q}-{0}-S
    P=S|D
    keep={2*q for q in P}|reps(N,H,I,P)
    check(len(keep)<=len(H))
    keep.update(sorted(set(I)-keep)[:len(H)-len(keep)])
    check(len(keep)==len(H) and len(set(I)-keep)<=k)
    return sorted(keep)

def price(N,H,Q,rows,oracle=False):
    fn=with_oracle if oracle else trial
    s,p,_=fn(N,Q,H,rows)
    return s+p

def comparison():
    n=oracle=pos=neg=total=0
    for N,H in [(10,[9,8]),(14,[13,12,11]),(17,[16,15,13]),(23,[22,21,20,18]),(29,[27,25,23,22])]:
        m=len(H)
        L=N-min(H)
        check(4*L<N)
        for Q in (2,3,4,6,10,15):
            for k in range(1,m+1):
                M,desc=dp(N,H,Q,k)
                check(M==brute(N,H,Q,k))
                exact=(N<18 and Q<=4)
                for I in [[2*q for q in H],[N+i for i in range(m)],[2*max(H),3*max(H)]+[N+j for j in range(m-2)]]:
                    J=upward(N,H,Q,k,I,desc)
                    a=price(N,H,1,I,exact)
                    b=price(N,H,Q,J,exact)
                    diff=b-a-M
                    total+=1
                    pos+=int(diff>0)
                    neg+=int(diff<0)
                    check(diff<=F(31*k*L,N*N),N,H,Q,k,diff)
                    mixed=[[Q*v for v in I[k:]]+[1+Q*j for j in range(k)],J]
                    # Shared numerator, potentially a divisor of two sites.
                    if Q==2 and k>=1 and N==14:
                        mixed.append([Q*v for v in I[k:]]+[11*13]+[1+Q*j for j in range(k-1)])
                    for lst in mixed:
                        raised=downward(N,H,Q,k,lst)
                        x=price(N,H,1,raised,exact)
                        y=price(N,H,Q,lst,exact)
                        check(x<=y-M+F(100*k*L,N*N),N,H,Q,k)
                        n+=1
                        oracle+=2*int(exact)
                    oracle+=2*int(exact)
    check(pos and neg)
    print('Directed comparisons, lower',n,'upper',total,'nonzero signs',pos,neg,'whole-list oracle calls',oracle)

def finite_sharp():
    # Construct arbitrary cardinalities with machine-checkable strict comparisons.
    for m in (1,3,8,17):
        L=5004*m
        N=8*L+2
        H=[]
        for d in range(5000*m,L+1,2):
            q=N-d
            e=sum(gcd(f,q)==1 for f in range(d,(6*d+4)//5))
            if e*25>=d:H.append(q)
        check(len(H)>=m)
        H=H[:m]
        for q in H:
            check(q%2==0 and not primes(q,2))
            d=N-q
            e=sum(gcd(f,q)==1 for f in range(d,(6*d+4)//5))
            check(e>36*m and F(2*e,3*N*q)>F(L,50*N*N))
        print('Finite S1 uniform k, N, m, sum of saved multiples checked',N,m,m*(m+1)//2)

def boundary():
    for N,H,Q in ((14,[12,10],3),(15,[14,13,11],2),(17,[15,14,12,11],3),(20,[19,18,15],5)):
        M,desc=dp(N,H,Q,1)
        I=[2*q for q in H]
        J=upward(N,H,Q,1,I,desc)
        diff=price(N,H,Q,J,True)-price(N,H,1,I,True)-M
        check(diff)
        print('Actual list change minus finite price',N,Q,diff)

if __name__=='__main__':
    comparison()
    finite_sharp()
    boundary()
