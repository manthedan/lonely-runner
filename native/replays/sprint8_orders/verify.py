"""Check residue classification and all possible first misses of dense examples."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle

def need(test,*data):
    if not test:
        raise ValueError(data)

def residues(d):
    L=d-1 if d%2==0 else d-2
    A=lambda s:(L*s+d)%(2*d)-d
    p=pow(L,-1,2*d)
    need(0<p<2*d and p!=d)
    need(sorted(abs((i*p+d)%(2*d)-d) for i in range(1,d))==list(range(1,d)))
    need(2*L>d and (d%2==0 or A(2)==-4))
    counts=[0]*4
    for m in range(3,2*d):
        J=(m-1)//2
        for r in range(1,(m//2)+1):
            g=gcd(m,r)
            if g>=3:
                need(m//g<=J)
                counts[0]+=1
            elif g==2:
                need(1-m//2>=-J and m//2<=2*J+1)
                need(d%2==0 or abs(A(2))*((d-1)//2)>d)
                counts[1]+=1
            elif m%2 or d%m!=m//2:
                j=(d*pow(r,-1,m))%m
                need(min(j,m-j)<=J)
                counts[2]+=1
            else:
                b=d//m
                need(b>=1 and 2*b*m>d and b*m<d)
                need(abs(A(1-d))<=d-m)
                need(A(1-d+2*b*m)-A(1-d) not in (2*b*m,-2*b*m))
                counts[3]+=1
    return counts

def example(n,d,C,e,B):
    H=int(n*C)
    L=d-1 if d%2==0 else d-2
    W=[F(s,d)*(C-e)+((L*s+d)%(2*d)-d)*e**2 for s in range(1,d)]
    holes={i for w in W for i in range(int((w-e**3)*n),int((w+e**3)*n)+1)
           if abs(F(i,n)-w)<e**3}
    need(holes and min(holes)>1 and max(holes)<H)
    def hit(q,h):
        for i in range(-((q-1)//n),1+(q-1)//n):
            v=(i*h-1)%q+1
            while v<=H:
                if v not in holes:
                    return True
                v+=q
        return False
    # q<=H present gives a multiple. Otherwise h itself works if q>n and h is present.
    tested=0
    for q in sorted(holes)+list(range(H+1,2*H+1)):
        if q<=n:
            need(hit(q,0))
            continue
        for h in sorted(holes):
            if 2*h>q:break
            if gcd(q,h)!=1:continue
            tested+=1
            if hit(q,h):continue
            need(q>B*n,n,q,h,B)
            a=pow(h,-1,q)
            margin=min(min(a*v%q,(-a*v)%q) for v in range(1,H+1) if v not in holes)
            need(margin*n>q)
            print('d n H holes candidates first strict miss q h numerator min residue',d,n,H,len(holes),tested,q,h,a,margin)
            return
    raise ValueError('no miss')

if __name__=='__main__':
    for V,N in oracle.CANONICAL_SETS.values():
        p=oracle.exact_p_N(V,N)
        s=F(oracle.exact_K(V,N,2*max(V)),max(V)**2)
        need(s*s<=24*p and p*p<=16*s)
    sums=[0]*4
    for d in range(4,161):
        sums=[a+b for a,b in zip(sums,residues(d))]
    print('residue cases d=4..160',sums)
    example(20000,5,F(9,4),F(1,20),F(43,10))
