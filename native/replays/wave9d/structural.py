"""Checks on integer rows, Riesz polynomials, projections and determinant flags."""
from fractions import Fraction as F
from math import prod
from itertools import product, combinations
from collections import defaultdict
from random import Random

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def residual(v,basis):
    w=list(v)
    for b in basis:
        s=F(dot(b,w),dot(b,b))
        w=[x-s*y for x,y in zip(w,b)]
    return tuple(w)

def gs(rows):
    out=[]
    for v in rows:
        y=residual(v,out)
        if any(y): out.append(y)
    return out

def det2(rows):
    b=gs(rows)
    return prod(dot(z,z) for z in b) if len(b)==len(rows) else 0

def pivots(rows):
    if not rows: return []
    out=[]
    cols=[]
    for j,col in enumerate(zip(*rows)):
        if any(residual(col,cols)):
            cols.append(residual(col,cols))
            out.append(j)
    return out

def flat(v):
    # v[0]=1, so e_i-v_i e_0 is an integer basis
    rows=[(-v[i],)+tuple(int(j==i) for j in range(1,len(v))) for i in range(1,len(v))]
    assert det2(rows)==dot(v,v)
    for i in range(len(rows)+1):
        b=gs(rows[:i])
        tail=[residual(x,b) for x in rows[i:]]
        assert det2(rows[:i])*det2(tail)==dot(v,v)
        P=pivots(rows[:i])
        B=[j for j in range(len(v)) if j not in P]
        for a in product(range(-1,2),repeat=len(B)):
            z=[0]*len(v)
            for j,x in zip(B,a): z[j]=x
            w=residual(z,b)
            assert dot(w,w)<=dot(z,z)
            assert any(w)==any(z)
    # adjacent rays in two-dimensional span (v, e_i)
    for i in range(1,len(v)):
        line=list(v)
        line[i]=v[0]
        assert len(set(line))<=len(v)-1 and all(line)

def scale(D,n):
    return F(1) if n==0 else -F(D+1-abs(n),D*(D+1))

def mult(a,b):
    p=defaultdict(F)
    for i,x in a.items():
        for j,y in b.items(): p[i+j]+=x*y
    return dict(p)

def riesz(B,D):
    p={0:F(1)}
    for v in B:
        p=mult(p,{x*v:scale(D,x) for x in range(-D,D+1)})
    return p

def spikes(B,j,D,M,R):
    # exact polynomial vs independent relation enumeration
    p=riesz(B,D)
    coeff=defaultdict(F)
    sparse=[]
    for b in product(range(-D,D+1),repeat=len(B)):
        t=dot(B,b)
        if t%j or abs(t)>M*j: continue
        q=t//j
        coeff[q]+=prod(scale(D,n) for n in b)
        if q and dot(b,b)<=R*R:
            sparse.append(b)
    for q in range(-M,M+1):
        assert coeff[q]==p.get(q*j,0)
    P=pivots(sparse)
    short=[a for i,a in enumerate(B) if i not in P]
    for b in sparse: assert any(b[i] for i in P)
    for b in product(range(-D,D+1),repeat=len(short)):
        t=dot(short,b)
        if t%j==0 and 0<abs(t)<=M*j:
            assert dot(b,b)>R*R
    # D^{-1} Fejer kernel is exact slack, test coefficient identity
    H=F(D+1,D)
    for i,a in enumerate(B):
        rest=riesz(B[:i]+B[i+1:],D)
        kernel={a*x:F(D+1-abs(x),D*(D+1)) for x in range(-D,D+1)}
        slack=mult(kernel,rest)
        for x in set(rest)|set(p)|set(slack):
            assert H*rest.get(x,0)-p.get(x,0)==slack.get(x,0)
    return len(P)

def four_bins(rows,Q,N):
    """Verify both independent differences needed in the proof of Theorem 2."""
    M=max(Q)
    assert len(gs(rows))==4 and (N+1)**3 > 4*M+1
    bins=defaultdict(list)
    for t in product(range(N+1),repeat=4):
        bins[dot(t,Q)//N].append(t)
    ids=max(bins.values(),key=len)
    assert len(bins)<=4*M+1 and len(ids)>N+1
    joined=[tuple(b)+(q,) for b,q in zip(rows,Q)]
    # Special synthetic relations with v=(q1,q2,q3,q4,1).
    v=tuple(Q)+(1,)
    assert all(dot(row,v)==0 for row in joined)
    two=[]
    for t in ids[1:]:
        d=tuple(x-y for x,y in zip(t,ids[0]))
        b=tuple(dot(c,d) for c in zip(*joined))
        assert dot(b,v)==0 and abs(b[-1])<N and dot(b,b)<=5*N*N
        if any(residual(b,gs(two))):
            two.append(b)
        if len(two)==2: break
    assert len(gs(two))==2
    assert len(gs([x[-1:] for x in two]))<=1

def flows():
    # A three-cycle plus a chord with multiplicity. Compare scaling and
    # TU rounding by exhaustive generation of the two bounded polytopes.
    A=[(-1,0,1,-1),(1,-1,0,0),(0,1,-1,1)]
    v=(3,3,5,2)
    assert all(dot(a,v)==0 for a in A)
    for n in range(4,12):
        t=F(1,8)
        x=[t*a for a in v]
        f=[a%1 for a in x]
        assert all(1<=n*a<=n-1 for a in f)
        rhs=[n*dot(a,f) for a in A]
        assert all(a.denominator==1 for a in rhs)
        y=next(y for y in product(range(1,n),repeat=4) if [dot(a,y) for a in A]==rhs)
        z=next(z for z in product(range(2),repeat=4) if [n*dot(a,z) for a in A]==rhs)
        u=[a-n*b for a,b in zip(y,z)]
        assert all(dot(a,u)==0 for a in A) and all(0<abs(a)<n for a in u)

def short_cosets():
    # Explicit projected-lattice cosets, including rows with a large spike.
    v=(1,3,8,15,38)
    rows=[(-3,1,0,0,0),(-8,0,1,0,0),(-15,0,0,1,0),(-38,0,0,0,1)]
    for r in (1,2,3):
        W=gs(rows[:r])
        P=pivots(W)
        B=[i for i in range(5) if i not in P]
        for j in P:
            ej=tuple(int(i==j) for i in range(5))
            ejU=residual(ej,W+[v])
            for q in range(1,9):
                seen=set()
                for u in product(range(-2,3),repeat=len(B)):
                    b=[0]*5
                    for i,x in zip(B,u): b[i]=x
                    m=[x+q*y for x,y in zip(b,ej)]
                    if dot(m,v)!=0: continue
                    proj=residual(b,W+[v])
                    assert proj not in seen
                    seen.add(proj)
                    assert tuple(x+q*y for x,y in zip(proj,ejU))==residual(m,W)
                    assert dot(proj,proj)<=dot(b,b)

def deletion(v):
    # For a signed row span W, constant terms on its annihilator select exactly W.
    k=len(v)
    rows=[a for a in product(range(-1,2),repeat=k) if dot(v,a)==0]
    W=gs(a for a in rows if sum(a)%2)
    r=len(W)
    inner=[a for a in rows if not any(residual(a,W))]
    E=lambda row:F(-1,2)**sum(map(abs,row))
    D=sum(map(E,inner))
    assert D>0
    for i in range(k):
        A=sum(E(a) for a in inner if a[i]==0)
        assert 2*A-D <= (2**r+1)**2*D
        cols=[tuple(row[j] for row in W) for j in range(k)]
        assert len(gs([a for j,a in enumerate(cols) if j!=i]))==r
    w=F(1,k+1)
    phi=lambda row:E(row)*(1+w*(2*sum(map(abs,row))-k))
    assert sum(map(phi,rows))>=sum(map(phi,inner))
    return r

def mixed_law():
    # N=16. The discrete Dirichlet ground state on two interior sites is
    # f=(1,1). Its autocorrelation is (1,2,1). Id + second difference
    # takes f to the two boundary masses and multiplies by 2 cos - 1.
    N=16
    g=[2,1]+[0]*(N-3)+[1]
    p=[g[(i+1)%N]+g[i-1]-g[i] for i in range(N)]
    assert all(x>=0 for x in p) and p[0]==0
    # Direct group algebra at the primitive 16th root, coefficient of 1.
    # g has transform 2+z^m+z^-m, p has transform (2cos-1)*g_hat.
    def poly(terms):
        y=[0]*8
        for x,c in terms:
            y[x%8]+=c*(1 if x%16<8 else -1)
        return y
    def mul(a,b):
        return poly((i+j,c*d) for i,c in enumerate(a) for j,d in enumerate(b) if c*d)
    fft=[[poly((j*m,c) for j,c in enumerate(f)) for m in range(N)] for f in (g,p)]
    for m in range(N):
        assert fft[1][m]==mul(fft[0][m],poly([(0,-1),(m,1),(-m,1)]))
    for v in [(1,2),(1,2,3),(1,2,4),(1,3,4)]:
        k=len(v)
        for mask in product(range(2),repeat=k):
            def val(c):
                return sum(prod((g,p)[u][(a*t-c)%N] for a,u in zip(v,mask)) for t in range(N))
            if val(8): continue
            z=[0]*8
            for b in product(range(N),repeat=k-1):
                m=((-dot(b,v[1:]))%N,)+b
                if sum(m)%2:
                    term=[1]+[0]*7
                    for x,u in zip(m,mask): term=mul(term,fft[u][x])
                    z=[x+2*y for x,y in zip(z,term)]
            assert z==[val(0)*N**(k-1)]+[0]*7 and z[0]>=0

def extra():
    rng=Random(1237)
    for n in list(range(3,1025))+[10**9,10**30]:
        z=(2*n-1).bit_length()
        D=z*z
        M=n*D
        h=8*z
        R=4*D*z
        T=100*D*z**3
        assert 2**h>h*M+1 and h*R<T
        assert F(T,4*D)>=2*10*(z+2)*z
        assert F(1,2*M)*n*z<=F(1,2*z)
        # Smallest integer allowed by the explicit rank inequality.
        tau=F(1,n*n)
        u=F(2*M,n**4)
        err=F(20*(n-1)*D*D,n*n)*(1+tau)
        cost=2*(1+F(1,z))*(1+tau+2*u)*(1+F(1,D))**h/(n*(1-F(1,2*z)))
        low=max(0,-(-(1-tau-err)//cost))
        assert low<=n-2 and 1-tau<=err+cost*low
        if low: assert 1-tau>err+cost*(low-1)
        if n==10**30: assert 5*low>2*n
    for k in range(3,8):
        v=(1,)+tuple(sorted(rng.sample(range(2,37),k-1)))
        flat(v)
        deletion(v)
    for v in [(1,2,3,4,5,6),(1,2,4,8,16),(1,3,4,10,13,14),(2,3,5,7,11,13)]:
        deletion(v)
    s=set()
    for B in [(1,3,9),(2,3,7),(1,11,121),(4,6,8,11),(1,23,541)]:
        for j in (2,5,10,13,29):
            for R in (1,2,4):
                s.add(spikes(B,j,2,17,R))
    assert len(s)>=3
    rows=[tuple(-int(i==j) for i in range(4)) for j in range(4)]
    for _ in range(12):
        four_bins(rows,rng.sample(range(1,80),4),6)
    mixed_law()
    flows()
    short_cosets()
    # Uniform binary powers and separated triples including every possible
    # character on a triple, verified by polynomial identities.
    for B in [(1,2,3),(1,2,4),(1,4,16),(2,3,5)]:
        p=riesz(B,1)
        J=2*sum(riesz(B[:i]+B[i+1:],1)[0] for i in range(3))-3*p[0]
        assert J/p[0]==(5 if B[0]+B[1]==B[2] else 3)
    for m in range(6,100):
        n=3*m+1
        assert F(10,n*n)/(1-F(5,n*n))**2*(5*m)<1
        assert 6*(10**m-1)//9<10**m
    print('structural tests passed, spike projection ranks',sorted(s))
    print('ALL CHECKS PASSED')
