"""Proof controls for the endpoint at height three."""
from fractions import Fraction as F
from math import gcd
def check(ok,*detail):
    if not ok:raise ArithmeticError(detail)

def primes():
    count=orders=trials=holes=both=0
    for p in range(11,300):
        if any(p%k==0 for k in range(2,p)):continue
        n=(p+1)//2
        d=n//2
        v={p-h if h<=d else p+h for h in range(1,n)}
        check(max(v)==3*n-2 and len(v)==n-1 and gcd(*v)==1)
        check({a*x%p for x in v for a in (-1,1)}==set(range(1,p)))
        check(p not in v)
        for m in (2,3):
            for q in range((2*m-1)*n//2+1,m*n):
                orders+=1
                if q!=p and q!=3*n-1:check(q in v,q)
                if q==3*n-1:continue
                if n<48 or q==p:
                    for a in range(q):
                        if gcd(a,q)!=1:continue
                        check(any(min(a*x%q,-a*x%q)*n<q for x in v),p,q,a)
                        trials+=1
        for eps in (F(1,5),F(1,8),F(1,10)):
            for q in range(2*n+1,3*n):
                if not 2+F(3,4)*eps<F(q,n)<2+eps:continue
                for h in range(1,n):
                    if not F(1,8)*eps<F(h,n)<F(1,4)*eps or gcd(h,q)!=1:continue
                    a=pow(h,-1,q)
                    check(min(min(a*x%q,-a*x%q)for x in v)>=3)
                    holes+=1
        for g in (1,2,3):
            check(len(v-set(range(g,g*n+1,g)))>=F(n-1,2)-2)
        count+=1
        both|=1<<(n%2)
    check(both==3 and holes>10)
    print('prime endpoints, band orders, direct strict trials, upper-band holes',count,orders,trials,holes)

def isolated():
    count=0
    for n in (50,71,99,127):
        for C in (F(2),F(9,4),F(5,2),F(11,4),F(23,8)):
            top=int(n*C)
            for q in range(max(2*n,top)+1,3*n):
                for h in range(1,(q-top-1)//2+1):
                    if gcd(h,q)!=1:continue
                    a=pow(h,-1,q)
                    check([v for v in range(1,top+1)if n*min(a*v%q,-a*v%q)<=q]==[h,2*h])
                    count+=1
    print('isolated small inverse lists',count)
    for i in range(128):
        x=F(2*i+1,128)
        check(sum(F(3,2)<abs(x+2*j)<2 or F(5,2)<abs(x+2*j)<3 for j in range(-3,4))==1)
    print('endpoint signed tiling, tested interior points',128)
if __name__=='__main__':
    primes()
    isolated()
