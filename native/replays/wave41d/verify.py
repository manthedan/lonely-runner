from fractions import Fraction as F

def check(ok):
    if not ok:
        raise ValueError("certificate failed")

a, h = F(41,100), F(92,1000)
def w(t):
    return t-a+(9*max(F(0),2*h-t)-8*max(F(0),h-t)-max(F(0),h-abs(t-3*h)))/5

def parent(d):
    for p in (2,3,5):
        if d%p == 0:
            return d//p
    return 1

def tree(s,n):
    v = [0]+[w(d*s)/d for d in range(1,n+1)]
    for d in range(n,1,-1):
        v[parent(d)] += max(F(0),v[d])
    return max(F(0),v[1])

def main():
    knots = [0,h,2*h,3*h,4*h,a,F(1)]
    check(all(w(t)<=0 for t in knots[:-1]))
    check(4*h<a)
    upper = sum(max(F(0),1-a*10000/i) for i in range(1,10001))
    check(w(F(1,50))+upper/10000+F(1,50)<F(1,10))
    check(w(F(1,50))+(upper/10000+F(1,50))/2<0)
    check(w(F(1,50))+(upper/10000+F(1,50))/2+F(1,20)<0)
    grid = {F(i,2000) for i in range(20,2001)}
    grid.update(t/d for d in range(1,101) for t in knots[1:] if t/d>=F(1,100))
    xs = sorted(grid)
    total = F(0)
    for l,r in zip(xs,xs[1:]):
        n = int(2/(l+r))
        check(n*r<=1 and (n+1)*l>=1)
        total += (r-l)*(tree(l,n)+tree(r,n))/2
    gamma = F(607928,1000000)
    check(gamma*(sum(F(1,i*i) for i in range(1,2001))+F(1,2001))>1)
    K = gamma*total
    print("K upper (millionths)", -(-K*10**6//1))
    m = F(16049,10000)
    check(K<F(132761,1000000))
    check(a*m+F(132761,1000000)*m*m<1)
    print("PASS m > 16049/10000")
if __name__ == "__main__":
    main()
