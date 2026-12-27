"""Exact linear inequalities for low omissions and a common high profile."""
from fractions import Fraction as F
from math import gcd,isqrt,lcm

N = 24
H = 9*N//4
M = 8192
MASS = 10**30
SCALE = 10**10

def check(test, *why):
    if not test:
        raise ValueError(why)

def ceildiv(a,b):
    return -((-a)//b)

def sieve():
    """CDF upper bounds at j/M and bounds for the CDF divided by its argument."""
    d=[0]*(M+1)
    d[M]=MASS
    mean=square=F(1)
    for p in range(3,4097,2):
        if any(p%q==0 for q in range(3,isqrt(p)+1,2)):
            continue
        mean*=1+F(1,p*(p-1))
        square*=1+F(2*p-1,p*(p-1)**2)
        for k in range(1,M+1):
            if not d[k]:
                continue
            s=ceildiv(d[k],p)
            d[k]-=s
            d[k*(p-1)//p]+=s
    check(sum(d)==MASS and d[0]==0)
    check(mean*F(4096,4095)<F(13,10) and square*F(4096,4093)<2)
    # Three odd-residue-product bounds and one directed finite convolution.
    for j in range(1,M+1):
        d[j]+=d[j-1]
    c=[0]
    r=[0]
    for j in range(1,M+1):
        b=min(M,j*512//511)
        cap=min(F(j,M),F(2*j*j,M*M),F(d[b],MASS)+F(3,65536))
        ratio=min(F(1),F(2*j,M),cap*F(M,max(j-1,1)) if j>1 else F(1))
        c.append(ceildiv(cap.numerator*M,cap.denominator))
        r.append(max(r[-1],ceildiv(ratio.numerator*M,ratio.denominator)))
    return c,r

def label(i,r):
    return i*4+(r%4)

def mark(i,r):
    return label(i+H,r)

A,T,O,Z = range(4*(N+H),4*(N+H)+4)

class Ledger:
    """Every column is nonnegative and has an explicit upper bound."""
    def __init__(self):
        self.rows=[]
        self.ub=[1]*(Z+1)
        for i in range(N//2,N):
            for p in (1,3):
                self.ub[label(i,p)]=self.ub[mark(i,p)]=0
        self.base()

    def var(self):
        self.ub.append(1)
        return len(self.ub)-1

    def row(self,terms,b=0):
        t={}
        for i,c in terms:
            t[i]=t.get(i,0)+c
        self.rows.append(([(i,c) for i,c in t.items() if c],b))

    def base(self):
        def sig(v,s):
            terms=[(j,1) for j in s]+[(v,-4*N)]
            self.row(terms)
            self.row([(j,-c) for j,c in terms])
        sig(A,range(2*N))
        sig(T,range(4*N,4*H))
        sig(O,range(4*N+1,4*H,2))
        sig(Z,[j for j in range(4*N,4*H) if j%4 or j>=8*N])
        self.row([(T,4*N),(A,-4*N)]+[(j,-1) for j in range(2*N+2,4*N,4)],N//2)
        for j in range(N//2,N):
            self.row([(label(j,2),3),(label(2*j,0),-3),(label(2*j+1,0),-3)],-2)
        self.row([(Z,1),(A,-1)])
        self.row([(T,12)],5)
        self.row([(A,3)],1)
        self.row([(j,15) for j in range(0,2*N,2)]+[(O,-13*4*N)])
        for i in range(N):
            s=1 if i<N//2 else -1
            for p in (0,1):
                self.row([(label(i,p),1),(label(i,p+2),1),
                          (label(2*i,2*p),s),(label(2*i+1,2*p),s)],1+s)
            for p in range(4):
                if i>=N//2 and p%2:
                    continue
                k=mark(i,p)
                self.row([(label(i,p),1),(k,-1)])
                if p%2:
                    self.row([(k,i),(T,-N)])
                    self.row([(k,16 if 3*(i+1)<=N else 15),(Z,-64)])
                    self.row([(k,5*i)],2*N)
                else:
                    c=max(i,N//4) if i<N//2 else N-i-1
                    self.row([(k,c),(O,-2*N)])
                self.lines(i,p)

    def lines(self,i,p):
        # t=i+u, h=j+s*u. The unit of length on both axes is 1/N.
        for s in (-2,2,1):
            for j in range(N,2*N+1):
                z=j+s
                if not N<=z<=2*N:
                    continue
                if j>=N+i and z>=N+i+1:
                    forms=[(1,-1),(1,0),(1,1),(2,-1),(2,0),(2,1)]
                elif j<=N+i and z<=N+i+1 and j+i<=2*N and z+i+1<=2*N:
                    forms=[(1,0),(1,1),(2,0),(2,1),(2,2)]
                    if max(2*j+i,2*z+i+1)>3*N:
                        forms.append((1,2))
                else:
                    continue
                if any(a*s+b==0 for a,b in forms):
                    continue
                den=lcm(*(abs(a*s+b) for a,b in forms))
                for r in range(4):
                    if (p|r)%2==0:
                        continue
                    terms=[(mark(i,p),den)]
                    for a,b in forms:
                        l,u=sorted((a*j+b*i,a*z+b*(i+1)))
                        check(N<=l<u)
                        terms.extend((label(w,a*r+b*p),-a*(den//(u-l))) for w in range(l,min(u,H)))
                    self.row(terms)

    def pivot(self,i):
        """Maximize one coefficient at an arbitrary nonboundary odd omission."""
        check(0<=i<N//2)
        target=self.var()
        theta=self.var()
        parts={}
        def clip(j,r,direction):
            check(N<=j<H and direction in (-1,1))
            v=label(j,r)
            key=(v,direction)
            if key not in parts:
                w=parts[key]=self.var()
                self.row([(w,1),(v,-1)])
                self.row([(w,1),(theta,-1)])
                self.row([(v,1),(theta,1),(w,-1)],1)
            return parts[key]
        for j in range(N,2*N):
            forms=[(1,0),(1,1),(2,0),(2,1)]
            if j>=N+i:
                forms.extend([(1,-1),(2,-1)])
            if j<=N+i:
                forms.append((2,2))
                if 2*(j+1)+i+1>3*N:
                    forms.append((1,2))
            for r in range(4):
                terms=[(target,1)]
                for a,b in forms:
                    l=a*j+b*i
                    u=l+a
                    c=a*r+b
                    check(l>=N)
                    terms.extend((label(w,c),-1) for w in range(l,min(u,H)))
                    if b==1:
                        if l<H:terms.append((clip(l,c,1),1))
                        if u<H:terms.append((clip(u,c,1),-1))
                    if b==-1:
                        if j>N+i and l-1<H:terms.append((clip(l-1,c,-1),-1))
                        if u-1<H:terms.append((clip(u-1,c,-1),1))
                    if b==2:
                        terms.extend((label(w,c),-1) for w in range(u,min(H,u+2)))
                self.row(terms)
        return target

    def restrict(self,i,k,cr):
        c,r=cr
        for p in (1,3):
            x,w=label(i,p),mark(i,p)
            self.row([(w,M)],k)
            self.row([(x,M)],c[k])
            self.row([(x,M),(w,-r[k])])

    def price(self,target,weights):
        y=[0]*len(self.ub)
        y[target]=SCALE
        cost=0
        last=-1
        for j,v in weights:
            check(type(j) is type(v) is int and last<j<len(self.rows) and v>0)
            last=j
            row,b=self.rows[j]
            cost+=b*v
            for i,k in row:
                y[i]-=k*v
        return cost+sum(max(0,c)*b for c,b in zip(y,self.ub))
