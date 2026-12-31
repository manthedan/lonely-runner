from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from oracle import dist_to_int

def check(q,*info):
    if not q:raise ArithmeticError(info)

def choose(m,k,ban,star=1):
    if m<5:
        if not ban:return {2:[star],3:[1],4:[0,3]}[m]
        if m==2:return []
        return ([2], [3] if m==4 else [], [0], [1])[k]
    check(m>=8)
    N=(m-1-k)//4+1
    l=m-1-k-4*(N-1)
    f=(min(ban)-k)//4 if ban else N
    g=(m-1-max(ban)-l)//4 if ban else N
    need=N-1+int(k>=2 or k==1 and f>0)+int(l>=2 or l==1 and g>0)
    first=(k==1 and (not ban or f==1)) or (k==2 and f==0)
    last=(l==1 and (not ban or g==1)) or (l==2 and g==0)
    out=[]
    for j in range(int(not first),m-int(not last)):
        if (not out or j-out[-1]>=3) and not ban.intersection({j-1,j,j+1}):
            out.append(j)
    check(len(out)>=need,m,k,ban,need,out)
    return out[:need]

def test_paths():
    tests=0
    for m in list(range(2,5))+list(range(8,49)):
        total=0
        for k in range(4):
            K=list(range(k,m,4))
            scores=[]
            for mask in range(1<<len(K)):
                a={j for i,j in enumerate(K) if mask>>i&1}
                W=[choose(m,k,U) for U in (a,set(K)-a)]
                for U,w in zip((a,set(K)-a),W):
                    check(all(0<=j<m and not U.intersection({j-1,j,j+1}) for j in w))
                    check(all(j+3<=l for j,l in zip(w,w[1:])))
                if m>=8:
                    check(sum(0 in w for w in W)<=int(k in (1,2)))
                    check(sum(m-1 in w for w in W)<=int((m-1-k)%4 in (1,2)))
                scores.append(sum(map(len,W)))
                tests+=1
            check(min(scores)==max(scores))
            total+=scores[0]
        check(total==({2:6,3:7,4:12}.get(m,2*m+2)))
    print('Masks with complementary phase',tests)
    for d in range(1,1000):
        check((4*d-1)//3>=d)
    for f in range(100):
        for k in range(4):
            m=4*f+k
            start=(k==1 and f==1) or (k==2 and not f)
            check((m-2+int(start)+2)//3>=f+int(k>=2 or k==1 and f>0))
    print('Run inequalities passed')

def short(m,a,bits):
    out=[]
    for z in range(8):
        k=(a-z)%4
        banned={k} if k<m and (z+k)%8==a+4*((bits>>k)&1) else set()
        out.append(choose(m,k,banned))
    return out

def joins():
    cases=0
    for a in (0,2):
        check(sum((a-2*k-1)%4 in (1,2) for k in (1,2))==1)
        for m in (3,4):
            for t in (3,4):
                top=0
                for B in range(1<<m):
                    X=short(m,a,B)
                    for C in range(1<<t):
                        Y=short(t,a,C)
                        r=sum(0 in X[z] and t-1 in Y[(2*z-t)%8] for z in range(8))
                        cases+=1
                        top=max(top,r)
                check(top<=(0 if t==3 else 1 if m==3 else 3),m,t,a,top)
    print('Short joins checked',cases)

def oracle():
    total=checked=0
    for n in range(3,87):
        H=9*n//4
        for x in range(1,n//2+1,2):
            if n<8*x<2*n:continue
            for a in (0,2):
                for d in (1,3,9):
                    def blocked(v):
                        return v%8==a+4*((v//(4*d)+v%d)%2)
                    ends=set()
                    orders=[]
                    for u in range(n+1,n+x+1):
                        if gcd(u,x)>1:continue
                        m=(2*n-u)//x+1
                        k=(a-u)*pow(x,-1,4)%4
                        ban={j for j in range(m) if blocked(u+j*x)}
                        J=choose(m,k,ban,int(not(2*u>H and 2*u+x<=3*n)))
                        if m-1 in J:ends.add(u+m*x)
                        for j in J:orders.append((u,j))
                    seen=set()
                    for u,j in orders:
                        if not j and 2*u<=H and 2*u in ends:continue
                        h=u+j*x
                        if j:
                            q=h
                            t=F(pow(x,-1,q),q)
                            labs=[h,h-x,h+x,2*h,2*h-x,2*h+x]
                        else:
                            q=h-x
                            check(2*h+x<=3*n and h+x<2*n)
                            t=F(pow(-x,-1,q)*n+1,n*q)
                            labs=[h,h+x,2*h,2*h+x]
                        R={v for v in labs if v<=H}
                        check(R and not R&seen and all(v>n and (v>2*n or not blocked(v)) for v in R))
                        seen.update(R)
                        total+=1
                        if n<=20:
                            O={v for v in range(1,H+1) if dist_to_int(v*t)<F(1,n)}
                            check(O==R|{x},n,x,h,R,O)
                            checked+=1
    print('Changing residues, rows and direct checks',total,checked)

test_paths()
joins()
oracle()

def predictions():
    cases=0
    for mask in range(1<<10):
        Y=[2*i for i in range(10) if mask>>i&1]
        for m in (1,3,5):
            for j in (1,3):
                h=2*m*j
                pairs=[y for y in Y if y+h in Y]
                for cut in (1,5,8,11,13,16,19):
                    kept=[y for y in pairs if (y<cut)==(y+h<cut)]
                    check(len(kept)>=len(pairs)-h)
                    best=sum(min(sum(1 for y in Y if (y<cut)==b and y%m==r and y%4==c)
                                 for c in (0,2)) for b in (0,1) for r in range(m))
                    check(2*best>=len(kept))
                    cases+=1
    print('Best residue and interval rules',cases)
predictions()

def substitutes():
    count=safe=first=second=0
    large=exc=0
    first_exc=None
    for n in range(3,65):
        H=9*n//4
        hist={}
        for x in range(1,n//2+1,2):
            for h in range(n+1,2*n+1):
                if gcd(x,h)!=1:continue
                if h>n+x:
                    q=h
                    a=pow(x,-1,h)
                    num,den=a,q
                    hi=[h-x,h,h+x,2*h-x,2*h,2*h+x]
                else:
                    if 2*h+x>3*n or h+x>=2*n:continue
                    q=h-x
                    a=pow(-x,-1,q)
                    num,den=n*a+1,n*q
                    hi=[h,h+x,2*h,2*h+x]
                row={x}|{w for w in hi if w<=H}
                got=set()
                good=True
                for w in range(1,H+1):
                    move=n*(num*w%den)
                    if min(move,n*den-move)<den:got.add(w)
                    if 97*den<=100*move<100*den or 100*den<=100*(n*den-move)<=103*den:good=False
                check(row==got,n,x,h)
                count+=1
                if n<=16:
                    check(row=={w for w in range(1,H+1) if dist_to_int(F(w*num,den))<F(1,n)})
                if not good:continue
                safe+=1
                for w in range(1,H+1):
                    move=n*(num*w%den)
                    check((w in row)==(min(move,n*den-move)<den))
                    if w in row:
                        check(100*move+w*den//n<100*den or n*den-move<den)
                    else:
                        check(move>=den and 100*n*(n*den-move-den)>=w*den)
                for v in row:
                    if v%2 or not n<v<=2*n:continue
                    check(abs(h-v) in (x,0))
                    for w in row-{v}:
                        hist.setdefault((v,w),set()).add(x)
        for (v,w),xs in hist.items():
            if w==2*v:
                exc=max(exc,len(xs))
                if len(xs)>1 and first_exc is None:first_exc=(n,v,w,sorted(xs))
            else:
                large=max(large,len(xs))
                check(len(xs)<=2)
                if w<=n:first+=1
                else:second+=1
    check(first_exc is not None and large==2)
    for j in range(4,11):
        n=2**j-1
        h=n+1
        check(2*h<=9*n//4)
        for x in range(1,n//2+1,2):
            q=h-x
            check(gcd(q,x)==1 and q<=n and 2*h+x<=3*n and h+x<2*n)
            num=pow(-x,-1,q)*n+1
            for w in (x,h,2*h):
                check(min(w*num%(n*q),-w*num%(n*q))<q)
    print('Replacement trials, safe, low and high counts, largest ordinary multiplicity',count,safe,first,second,large)
    print('Fourth multiple exceptional multiplicity and first example',exc,first_exc)
substitutes()
