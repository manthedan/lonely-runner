"""Exact finite controls of the new signed rows. Uses smaller charts than the proof."""
from pathlib import Path
import sys

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents
                            if (p / "native" / "oracle.py").is_file())))
from fractions import Fraction as F
from math import gcd
from native.oracle import exact_p_N

def check(ok,*context):
    if not ok:
        raise ArithmeticError(context)

def sweep():
    total=miss=rescued=0
    for B in (100,300,1000,3000,9000):
        for b in range(B,B+B//10):
            for d in sorted({1,(b-1)//99}):
                n=b+d
                a={-pow(f,-1,b)%b for f in range(d,n//14+1) if gcd(f,b)==1}
                full={-pow(f,-1,b)%b for f in range(d,9*n//20+1) if gcd(f,b)==1}
                full|={(-u)%b for u in full}
                old=sum((u+2)%b in a for u in a)
                improved=sum((u+2)%b in full for u in full)
                total+=1
                miss+=int(old==0)
                rescued+=int(old==0 and improved>0)
                check(improved,b,d)
                if (b,d) in ((9156,92),(9288,93)):
                    print('target -2, b d, narrow ordered pairs, signed ordered pairs',b,d,old,improved)
    print('target -2, all tests, absent on narrow strip, rescued by wider signed test',total,miss,rescued)
    check((total,miss,rescued)==(2670,110,110))

def pairset(A,B,M):
    bit=sum(1<<b for b in B)
    out=0
    mask=(1<<M)-1
    for a in A:
        out|=((bit<<a)&mask)|(bit>>(M-a))
    return out

def neg(A,M):
    return {(-i)%M for i in A}

def findpair(A,B,s,M):
    for a in sorted(A):
        b=(s-a)%M
        if b in B:
            return a,b
    raise ArithmeticError(('missing specified pair',s,M))

def four(A,s,M,last):
    B=A if last==1 else neg(A,M)
    C=pairset(A,A,M)
    D=pairset(A,B,M)
    for i in range(M):
        if (C>>i)&1 and (D>>((s-i)%M))&1:
            a,b=findpair(A,A,i,M)
            c,d=findpair(A,B,s-i,M)
            return a,b,c,last*d%M
    raise ArithmeticError(('missing four',s,M,last))

def three(A,s,M):
    C=pairset(A,A,M)
    for i in sorted(A):
        if (C>>((s-i)%M))&1:
            j,k=findpair(A,A,s-i,M)
            return i,j,k
    raise ArithmeticError(('missing triple',s,M))

def clear(n,w,t):
    a=w*t.numerator%t.denominator
    return n*min(a,t.denominator-a)>=t.denominator

def strip(n,w,l,r):
    j=(w*l)//1
    return w*l-j>=F(1,n) and j+1-w*r>=F(1,n)

def primitive(n,t):
    a=t//1
    r=t-a
    return F(2*a,n)+min(r,F(1,n))+max(F(0),r-F(n-1,n))

def allowed(n,E,l,r):
    if l==r:
        return all(clear(n,w,l) for w in E)
    # At most 1/8 loss. Enough for all the difference overlaps in (1).
    loss=F(0)
    for w in E:
        if not strip(n,w,l,r):
            loss+=F(primitive(n,w*r)-primitive(n,w*l),w)
            if 8*loss>r-l:
                return False
    return True

def tm(n,M,a,z):
    return (a+F(z,n))/M

def tested(n,g,m,cap,I,E):
    # Validate the strip criterion on the entire retained grid algebraically.
    M=g*m
    d=n-m
    A=set()
    L,R=I
    if m<n:
        check(0<L<=R<1 and cap*R<=d and (2*m>n-1 or L>=F(1,2)),n,m,cap,I)
        fs=range(d,cap+1)
    else:
        check(m==n and L==R==0,n,m,I)
        fs=range(1,m)
    for f in fs:
        if gcd(f,m)>1:
            continue
        a=-pow(f,-1,m)%m
        check((a*f+1)%m==0 and (m==n or f+m>=n))
        for U in range(a,M,m):
            if gcd(U,M)>1:
                continue
            l,r=tm(n,M,U,L),tm(n,M,U,R)
            if allowed(n,E,l,r):
                A.add(U)
    check(A,n,g,m,'empty chart')
    size=pairset(A,neg(A,M),M).bit_count()
    check(4*size>3*(M//gcd(2,M)),n,g,m,'difference subgroup',size)
    return A,size

def row(n,g,W,terms):
    # term = sign, m, U, x. Direct checks on all speeds, including the extras.
    total=F(0)
    drift=F(0)
    check(2<=len(terms)<=6)
    for sign,m,U,x in terms:
        t=tm(n,g*m,U,x)
        check(0<t<1 and all(clear(n,w,t) for w in W),n,g,m,U,x)
        total+=sign*t
        drift+=sign*F(x,n*g*m)
    check(total.denominator==1,n,g,total)
    print('signed row',[(s,m,u,str(x)) for s,m,u,x in terms], 'integer',total,'offset',drift)
    return drift

def data(n,g,holes,E,v):
    V={g*i for i in range(1,n) if i not in holes}|set(E)
    check(len(V)==n-1 and v in V,n,g,holes,E,v)
    W=V-{v}
    check(all(w%g!=0 or w>=g*n for w in E) and len(holes)==len(E))
    print('race n g deletion largest bit length',n,g,v,max(V).bit_length())
    if n*g<=350 and max(W)<10000:
        check(exact_p_N(W,n)>0,'oracle on deleted list',n,g,v)
    return W

def choose(n,g,m,us,z,step,E):
    for i in range(65):
        y=z+step*i
        if all(clear(n,w,tm(n,g*m,u,h*y)) for u,h in us for w in E):
            return y
    raise ArithmeticError(('offset',n,g,m,us,z))

def tune(n,g,m,us,ys,E,I):
    for i in range(101):
        e=F(i,2000)
        new=[ys[0]-e,ys[1]-e,ys[2]+2*e]+ys[3:]
        if all(I[0]<=y<=I[1] and all(clear(n,w,tm(n,g*m,u,y)) for w in E) for u,y in zip(us,new)):
            return new
    raise ArithmeticError(('tune',n,g,m,ys))

def interior(n,g,q,b,E):
    holes={q}|set(range(n-len(E)+1,n))
    W=data(n,g,holes,E,g*b)
    check(g*q not in W and g*b not in W)
    low=(F(1,2),F(47,50) if n==30 else F(7,8) if n in (60,997) else F(89,100))
    high=(F(3,250),F(1,50))
    check(90*n<=100*b<=96*n and gcd(q,b)==1)
    A,nd=tested(n,g,q,min(n-1,int(F(n-q,1)/F(low[1]))),low,E)
    B,nh=tested(n,g,b,n-1,high,E)
    S=-2*pow(b,-1,q)
    H=(-2-b*S)//q
    check(S*b+H*q==-2 and S%2==H%2==0)
    h1,h2=findpair(B,neg(B,g*b),H,g*b)
    off=choose(n,g,b,[(h1,1),((-h2)%(g*b),1)],F(3,250),F(1,8000),E)
    check(high[0]<=off<=high[1])
    highterms=[(1,b,h1,off),(-1,b,(-h2)%(g*b),off)]
    for s in (1,-1):
        U=four(A,S,g*q,s)
        z=F(2*n,b)
        ys=[F(z,4)]*4 if s==1 else [F(z+F(501,1000),3)]*3+[F(501,1000)]
        check(all(low[0]<y<low[1] for y in ys))
        ys=tune(n,g,q,U,ys,E,low)
        terms=[(sgn,q,u,y) for sgn,u,y in zip([1,1,1,s],U,ys)]+highterms
        check(row(n,g,W,terms)==F(2,g*q*b))
    print('4 vs 2, n g q b, low/high indices and differences',n,g,q,b,len(A),nd,len(B),nh)

def terminal(n,g,b,E):
    holes=({b} if b<n else set())
    for i in range(n-1,1,-1):
        if len(holes)==len(E): break
        holes.add(i)
    check(len(holes)==len(E) and b*100>99*n)
    W=data(n,g,holes,E,g)
    check(g not in W and g*b not in W and all(2*(n-b)*(w//(g*b))>=n for w in E if w%(g*b)==0))
    low=(F(1,2),F(47,50))
    A,nd=tested(n,g,1,n-1,low,E)
    U=min(A)
    M=g*b
    d=n-b
    z=F(21*d,10*n)
    if d==0:
        B,nh=tested(n,g,b,n,(0,0),E)
    else:
        B,nh=tested(n,g,b,9*n//20,(F(41*d,20*n),F(43*d,20*n)),E)
        # Only one extended index is needed. Check grid clearance and the inserted loss budget.
        a=next(a for a in sorted(B) if allowed(n,E,tm(n,M,a,F(41*d,20*n)),tm(n,M,a,F(7*d,n))) and all(strip(n,w,tm(n,M,a,F(41*d,20*n)),tm(n,M,a,F(7*d,n))) for w in W-set(E)))
        triple=three(B,a,M)
        z=choose(n,g,b,[(u,1) for u in triple]+[(a,3)],F(206*d,100*n),F(d,800*n),E)
        check(41*d<=20*n*z<=43*d and 3*z*n<=7*d)
        check(row(n,g,W,[(1,b,j,z) for j in triple]+[(-1,b,a,3*z)])==0)
    C=B|neg(B,M)
    k3=0
    for s in (3,2):
        H=-2-s*b*U
        if M%2==0 and H%2:
            cent=three(B,H,M)
        else:
            cent=findpair(C,C,H,M)
        if s==3: k3=len(cent)
        z=choose(n,g,b,[(u if u in B else (-u)%M,1) for u in cent],F(206*d,100*n),F(d,800*n),E)
        check(41*d<=20*n*z<=43*d)
        highterms=[(1,b,j,z) if j in B else (-1,b,(-j)%M,z) for j in cent]
        x=sum((t[0]*z for t in highterms),F(0))
        target=F(2*n,b)-F(x,b)
        ys=[F(target,3)]*3 if s==3 else [F(target+F(13,20),3)]*3+[F(13,20)]
        check(all(low[0]<y<low[1] for y in ys))
        ys=tune(n,g,1,[U]*len(ys),ys,E,low)
        terms=[(sign,1,U,y) for sign,y in zip([1,1,1,-1],ys)]+highterms
        check(row(n,g,W,terms)==F(2,M))
    print('3 vs 2, n g b, high indices and differences, first high count',n,g,b,len(B),nh,k3)

def cases():
    for t in ((30,1,2,27,[30,870]),(60,1,2,57,[60,3540]),(60,2,8,57,[127]),(101,1,3,95,[101]),(257,6,11,241,[3,2,97]),(97,30,12,91,[1,15,10,6]),(1009,2,340,947,[1,3,7]),(997,1,412,941,[997])):
        interior(*t)
    for t in ((60,1,60,[]),(103,2,103,[1]),(241,6,241,[1,2]),(300,30,300,[1,2,3]),(1000,2,999,[2000,999000,2**2048+501]),(1001,6,1000,[6006,1]),(9248,2,9156,[18496,2*51*9156]),(9381,2,9288,[18762,2*51*9288])):
        terminal(*t)

if __name__=="__main__":
    cases()
    sweep()
