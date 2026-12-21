from fractions import Fraction as F
from itertools import combinations,product
from collections import Counter
from math import gcd, floor, ceil, prod

def intervals(L,den):
    # One increasing half-period of cells, reflected about W=0 and W=L.
    for mask in range(1<<(L//2)):
        ids=[0]+[i for i in range(1,L//2+1) if mask>>(i-1)&1]
        mid=ids[-1]*2==L
        count=len(ids)-1
        for cuts in combinations(range(den,den*L),count):
            ends=[F(a,den) for a in cuts]+[F(L)]
            I={}
            for z,i in enumerate(ids):
                u=ends[z-1] if z else -ends[0]
                v=2*L-u if mid and i==ids[-1] else ends[z]
                I[i]=(2*i-v,2*i-u)
                I[-i%L]=(u-2*i,v-2*i)
            assert sum(b-a for a,b in I.values())==2*L
            assert all(I[-i%L]==(-b,-a) for i,(a,b) in I.items())
            yield I

def has_hit(I,L,b,c,y,x,t):
    M=max(B for A,B in I.values())
    assert gcd(b,c,L)==1 and y>0
    for k in range(floor(y+abs(t)*M)+1):
        for m in range(ceil((-M-k*x)/y),floor((M-k*x)/y)+1):
            if k==m==0: continue
            r=(k*c+m*b)%L
            X=k*x+m*y
            if r in I and I[r][0]<=X<=I[r][1] and abs(k+t*X)<=y:
                return True
    return False

def audit(I,L):
    M=max(b for a,b in I.values())
    eps=F(1,100000)
    for i,(a,b) in I.items():
        d=2*i-a
        if d.denominator!=1 or d%L not in I or not (I[d%L][0]<=0<=I[d%L][1]) or (2*i<d and I[d%L][1]==0):
            w=i+F(1,8)
            assert any(not has_hit(I,L,1,0,2+eps,-d-w*eps,t*eps) for t in (0,4,-4))
            return 'cut'
    assert M.denominator==1
    M=int(M)
    E={i for i,(a,b) in I.items() if a==-M}
    for i in E:
        if (-M-i)%L not in E:
            assert not has_hit(I,L,M+i,1,M-eps,2-3*eps,0)
            return 'first'
        if (-M-2*i)%L not in E:
            d,e=(2*i+M)%L,(3*i+M)%L
            assert I[d][1]>0 and I[d][0]<=0
            if e not in E:
                alpha=F(1,3*M)
                reason='second-entry'
            else:
                u=int(min(I[d][1],I[e][1]+M))
                assert 0<u<M
                alpha=F(u,M)+F(1,2*M*M)
                assert alpha<1 and alpha*(M-1)<u
                reason='second-exit'
            assert any(not has_hit(I,L,-i,1,M+eps,2+alpha,t*eps) for t in (10,-10))
            return reason
    assert all((2*i+j*M)%L in E for i in E for j in (0,1))
    assert L%M==0 and I=={j:(-M,M) for j in range(0,L,M)}
    for i in E:
        assert has_hit(I,L,M+i,1,M-eps,2-3*eps,0)
        for t in (-10,0,10):
            assert has_hit(I,L,-i,1,M+eps,F(5,2),t*eps)
            assert has_hit(I,L,1,0,2+eps,-(2*i+M)-eps*(i+F(1,8)),t*eps)
    return 'grid'

def averaging():
    for H in range(2,51):
        primes=[p for p in range(2,H+1) if all(p%i for i in range(2,p))]
        D=100*H**3
        def exponent(a,p):
            r=0
            while a%p==0:r+=1;a//=p
            return r
        loss=sum(2*(1-prod(F(D-exponent(j,p),D) for p in primes)) for j in range(1,H+1))
        assert loss<F(1,4*H) and (1-loss)/H-loss>F(1,2*H)
        assert prod(F(D+max(exponent(j,p) for j in range(1,H+1))+1,D) for p in primes)<F(21,20)
    # Test the discrete difference law for all bounded small folded arrays.
    count=0
    for q in (3,5,7,9):
        for half in product(range(4),repeat=(q+1)//2):
            z=half+half[:0:-1]
            if sum(z)>q:continue
            neg=0
            for h in range(q):
                u=2*h%q
                R=z[u]-1+(z[u]==0)-(z[h]==0)
                if R<0:
                    assert z[h]==0 and z[u]<2
                    neg-=R
            assert sum(abs(z[2*h%q]-1+(z[2*h%q]==0)-(z[h]==0)) for h in range(q))<=2*neg
            count+=1
    print('averaging, folded arrays',count)

if __name__=='__main__':
    averaging()
    totals=Counter()
    for den,limit in [(1,10),(2,7)]:
        for L in range(1,limit+1):
            counts=Counter(audit(I,L) for I in intervals(L,den))
            assert counts['grid']==sum(L%i==0 for i in range(1,L+1))
            totals.update(counts)
    print('ordered interval checks',dict(totals))
    assert all(totals[x] for x in ('cut','first','second-entry','second-exit','grid'))
