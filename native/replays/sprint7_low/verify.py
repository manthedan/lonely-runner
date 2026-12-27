"""Exact exhaustive 60-period calculation and arithmetic controls."""
from fractions import Fraction as F
from math import gcd

def need(ok,*vals):
    if not ok:raise ArithmeticError(vals)
expected={'1':None,'110301':(0,1,3,5),'1103010301':(5,4,2,1),'1030':(0,1,2,1),
          '301110':(2,1,2,1),'3010':(2,1,2,1),'3003010300':(5,1,2,1),'300':None}

def explore():
    L=60
    units=[x for x in range(1,L) if gcd(x,L)==1]
    sizes=[0,0,0]
    def visit(w):
        if len(w)<31:
            yield from visit(w+[0])
            if not any(w[-2:]):yield from visit(w+[1])
            return
        sizes[0]+=1
        z=w+w[-2:0:-1]
        need(len(z)==60)
        if any(sum(z[i:i+3])>1 for i in (29,)) or z[-1]+z[0]+z[1]>1:return
        sizes[1]+=1
        base=[z[i-1]+z[(i+1)%L] for i in range(L)]
        for u in units:
            if not z[u] and any(z[i-u]+z[(i+u)%L]!=base[i] for i in range(L)):return
        need(all(sum((z+z)[i:i+3])<=1 for i in range(L)))
        sizes[2]+=1
        r=''.join(str(1-base[i]+2*z[i])for i in range(L))
        yield next(r[:d]for d in range(1,L+1) if r[:d]*(L//d)==r)
    found=list(visit([]))
    need(sorted(found)==sorted(expected),found)
    print('linear, cyclic, surviving counts',*sizes)
    return found

def frames(word):
    args=expected[word]
    if args is None:
        print(word,'grid',len(word))
        return
    b,c,Y,X=args
    d=len(word)
    need(gcd(b,c,d)==1 and 0<X<2*Y)
    checks=0
    for k in range(Y):
        for j in range(-3,4):
            if k==0 and j<=0:continue
            i=(k*c+j*b)%d
            v=F(k*X,4)+j*Y
            R=int(word[i])
            need(not R or abs(v)>R,word,k,j,v)
            checks+=1
    need(4*Y-(Y-1)*F(X,4)>3)
    print(word,b,c,Y,F(X,4),'excluded forms',checks)

def controls():
    total=0
    for p in range(7,120):
        if any(p%i==0 for i in range(2,p)):continue
        n=(p+1)//2
        v=set(range(1,p,2))
        need(len(v)==n-1 and not any(x%p==0 for x in v))
        for q in range(n+1,2*n):
            for h in range(1,q):
                if gcd(h,q)!=1:continue
                need(q in v or h in v or q-h in v)
                total+=1
    print('upper odd block minus final prime, inverse trials',total)
    ps=[p for p in range(2,500)if all(p%k for k in range(2,p))]
    for p in ps:
        m=p
        while 60%m==0:m*=p
        u=3 if p==2 else 2
        for x in (u,u+2):
            need(gcd(x,p)==1 and x%m not in (1,m-1))
    print('incompatible pairs of long centers, prime-power templates',len(ps))
if __name__=='__main__':
    for w in explore():frames(w)
    controls()
