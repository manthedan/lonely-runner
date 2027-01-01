"""Signed relations on complete strips checked directly against integer speeds."""
from pathlib import Path
import sys

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents
                            if (p / "native" / "oracle.py").is_file())))
from fractions import Fraction as Q
from math import gcd
from native.oracle import exact_p_N

def need(ok,*ctx):
    if not ok:
        raise ArithmeticError(ctx)

def centers(n,g,W,m,l,h):
    """All unit centers where every point of the closed strip clears."""
    M=g*m
    P=n*M*l.denominator*h.denominator
    base=P//M
    shift=l.numerator*h.denominator
    width=h.numerator*l.denominator-shift
    need(0<=l<=h<1 and P%n==0)
    ans=[]
    for a in range(M):
        if gcd(a,M)!=1:
            continue
        t=base*a+shift
        for w in W:
            r=w*t%P
            if min(r,P-r-w*width)<P//n:
                break
        else:
            ans.append(a)
    return ans

def covered(A,M):
    neg=sum(1<<(-a%M) for a in A)
    all_bits=(1<<M)-1
    out=0
    for a in A:
        out|=((neg<<a)&all_bits)|(neg>>(M-a))
    k=out.bit_count()
    need(k*4>3*(M//gcd(2,M)),'difference deficiency',M,len(A),k)
    return k

def select(A,M,S,signs):
    """Reconstruct signed center sums without using preselected witnesses."""
    last={a for a in A}
    need(2<=len(signs)<=4)
    if len(signs)==2:
        lead=[()]
    elif len(signs)==3:
        lead=((a,) for a in A)
    else:
        lead=((a,b) for a in A for b in A)
    seen=set()
    for pre in lead:
        s=(S-sum(e*a for e,a in zip(signs,pre)))%M
        if s in seen:
            continue
        seen.add(s)
        for a in A:
            b=(signs[-1]*(s-signs[-2]*a))%M
            if b in last:
                return pre+(a,b)
    raise ArithmeticError(('unattained',M,S,signs,len(A)))

def checkrow(n,g,W,terms,result):
    need(2<=len(terms)<=6)
    total=drift=Q(0)
    for sign,m,a,x in terms:
        t=(Q(a)+Q(x,n))*Q(1,g*m)
        need(0<t<1,'seam',t)
        need(all(n*min(w*t.numerator%t.denominator,-w*t.numerator%t.denominator)>=t.denominator for w in W),'unsafe',m,a,x)
        total+=sign*t
        drift+=sign*Q(x,n*g*m)
    need(total.denominator==1 and drift==result,total,drift,result)
    print('row',[(s,m,a,str(x)) for s,m,a,x in terms],'integer',total,'drift',drift)

def shifts(sigs,L,R,target):
    bottom=sum(L if s>0 else -R for s in sigs)
    scale=Q(target-bottom,len(sigs))
    need(0<scale<R-L,'target',sigs,L,R,target)
    return [L+scale if s>0 else R-scale for s in sigs]

def race(n,g,v,holes,extra):
    V={g*j for j in range(1,n) if j not in holes}|set(extra)
    need(len(V)==n-1 and g*v in V and v%2==1 and 2*v>n and v<n)
    W=sorted(V-{g*v})
    if n<=220 and max(W)<1000:
        need(exact_p_N(W,n)>0,'oracle',n,g,v)
    return W

def first(n,g,q,v,extra,R):
    holes={q}|set(range(n+1-len(extra),n))
    W=race(n,g,v,holes,extra)
    need(gcd(q,v)==1 and g*q not in W and 3*v!=2*n)
    L=Q(1,2)
    A=centers(n,g,W,q,L,R)
    y=Q(n-v,4*n)
    B=centers(n,g,W,v,y,2*y)
    print('low missing',n,g,q,v,'counts and differences',len(A),covered(A,g*q),len(B),covered(B,g*v))
    eq=[]
    for j in (1,2):
        sigs=([1,1,1] if 3*v<2*n else [1,1,-1]) if j==1 else [1]*4
        H=-2*j*pow(2*q,-1,v)
        S=(-j-q*H)//v
        need(v*S+q*H==-j and (S-j)%2==0 and H%2==0)
        i,k=select(B,g*v,H,[1,-1])
        a=select(A,g*q,S,sigs)
        x=shifts(sigs,L,R,Q(j*n,v))
        terms=[(s,q,u,z) for s,u,z in zip(sigs,a,x)]+[(1,v,i,y),(-1,v,k,y)]
        checkrow(n,g,W,terms,Q(j,g*q*v))
        eq.append(Q(j,sum(sigs)))
    need(eq[0]!=eq[1])

def second(n,g,v,b,extra,R):
    holes=set(range(n-len(extra),n))
    need((b==n or b in holes) and gcd(b,v)==1 and 100*b>99*n)
    W=race(n,g,v,holes,extra)
    need(all(w%(g*b) or 2*(w//(g*b))*(n-b)>=n for w in W))
    L=Q(1,2)
    A=centers(n,g,W,v,L,R)
    M=g*b
    D=Q(n-b,n)
    B=centers(n,g,W,b,Q(41,20)*D,Q(43,20)*D)
    print('unserved upper',n,g,b,v,'counts and differences',len(A),covered(A,g*v),len(B),covered(B,M))
    z=Q(21,10)*D
    if b==n:
        need(set(B)=={-u%M for u in B})
    else:
        C=centers(n,g,W,b,Q(41,20)*D,7*D)
        need(C and set(C)<=set(B))
        t=select(B,M,C[0],[1,1,1])
        checkrow(n,g,W,[(1,b,u,z) for u in t]+[(-1,b,C[0],3*z)],0)
    for sigs in ([1,1,1],[1,1,1,-1]):
        S=-2*pow(b,-1,v)+(len(sigs)%2)*v
        H=(-2-S*b)//v
        need(b*S+v*H==-2 and S%2==len(sigs)%2)
        if M%2==0 and H%2:
            need(len(sigs)==3)
            high=[(1,b,i,z) for i in select(B,M,H,[1,1,1])]
        else:
            Rset=set(B)
            C=sorted(Rset|{-u%M for u in B})
            high=[(1,b,i,z) if i in Rset else (-1,b,-i%M,z) for i in select(C,M,H,[1,1])]
        X=sum((s*x for s,_,_,x in high),Q(0))
        x=shifts(sigs,L,R,Q(2*n-v*X,b))
        a=select(A,g*v,S,sigs)
        checkrow(n,g,W,[(s,v,u,y) for s,u,y in zip(sigs,a,x)]+high,Q(2,g*v*b))

if __name__=='__main__':
    for t in [(211,1,1,121,[211]),(211,2,2,133,[422]),(211,6,3,161,[1,2,3]),(331,2,8,271,[1,2*331]),(563,1,107,457,[563]),(997,1,304,579,[997])]:
        first(*t,Q(47,50))
    for t in [(1009,1,541,1009,[]),(1009,2,563,1009,[1]),(1000,2,541,999,[2000]),(1001,1,571,1000,[1001]),(1301,2,743,1300,[2602])]:
        second(*t,Q(87,100))
