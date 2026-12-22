"""Wave 62E. Exact interval, covariance, midpoint and sieve certificates."""
from fractions import Fraction as F
from math import gcd


def check(ok, why):
    if not ok:
        raise ValueError(why)


def screen():
    b, e, y = F(1, 4), F(1, 512), F(7, 6)
    C = 2+b
    def f(x, t):
        if x < 1:
            return int(t % 2 or not (b < x < 2*b or F(b, 4) < x < F(b, 2)))
        return int(t % 2 and (abs(x-y) < e or abs(x-2) < b+e and x < 2+e))

    # All breakpoints and their reflected, doubled and halved preimages
    # occur on this grid. Midpoints evaluate entire open cells.
    n = 3072
    mass = cost = 0
    for i in range(C*n//1):
        x = F(2*i+1, 2*n)
        for t in range(4):
            mass += f(x,t)
            if x < 1:
                check(f(x,t)+f(2*x,2*t) >= 1, "pure")
            if x >= F(C,2):
                continue
            z = f(x,t)+f(C-x,1-t)
            u, j = (F(C-x,2),(1-t)//2) if t%2 else (F(x,2),t//2)
            B = int(z == 2)
            R = B-(1-f(u,j))*(1-f(C-u,1-j))
            if t%2:
                check(R >= (-f(x,t) if x <= b else 0), "odd sign")
            else:
                check(x <= 2*b or R >= 0, "even sign")
                if x <= 2*b:
                    cost += z if x <= b else B
            if x > 2*b:
                cost += max(0,R)
    check(F(mass,4*n)==F(249,256) and F(cost,4*n)==F(49,512)<F(b,2), "screen")
    check(y-e > F(C,2) and y+e < F(39,32), "mixed band")
    for v in (F(0), b):
        a = F(1-v,3)
        L = v+a
        check(F(L,2) < F(1-v,2) and L <= F(1,2), "doubling domain")
        check(F(L,3)-F(a,2) == F(7*v-1,18), "sharp bound")
        check(F(39,32)+L < 2-a-F(1,100) and F(39,16)+L < 3, "escape")
    check(F(7,6)+F(1,24)<F(39,32), "off band")
    check(F(1,2)*F(1,2)*F(4,3)==F(1,3), "chain sum")
    print("PASS screen: mass 249/256, exterior price 49/512")


def midpoint():
    for w,t in ((F(1),F(545,2000)), (F(1,2),F(397,2000))):
        u,v = F(3,10)-t,w*F(5,12)-t
        check(min(u,v)>0 and 4*u*v >= F(w,8)**2, "spectral tangent")
    check(F(545+2*397,6000) >= F(223,1000), "ternary mixture")
    b = F(1,4)
    check(F(3*(2+b),2)+F(b,4)<4 and 2+b+F(b,2)<3, "frame limits")
    # Coordinates are (mean at 1, positive even, odd >=3, odd deficit, refund).
    def evaluate(v, dual=False):
        def e(i):
            return F(3*v[i][0]+2*v[i][1]+v[i][2],6)
        def p(i):
            return F(3*v[i][0]+v[i][2],4)
        def z(i):
            return v[i][3]+v[i][4]
        value = sum(e(i)+v[i][4] for i in range(8))*F(1,8)
        value += F(223,2000)-sum(e(i) for i in range(4,8))*F(3,80)
        rows = []
        for i,weight in enumerate((17,20,14,14)):
            rows.append((p(i)+F(v[2*i][1]+v[2*i+1][1],2)-1,F(weight,240)))
        for i in (2,3):
            rows.append((F(p(i),2)+z(i)-F(1,2), F(1,20)))
            rows.append((F(v[2*i][0]+v[2*i+1][0],2)-v[i][3], F(7,80)))
        rows.append((e(0)+2*z(2)+2*z(3)-1,F(3,160)))
        if dual:
            return value-sum(s*w for s,w in rows)
        check(all(s>=0 and w>0 for s,w in rows), "primal feasibility")
        return value

    v = [[F(0)]*5 for _ in range(8)]
    price = F(5413,12000)
    check(evaluate(v,True)==price, "dual constant")
    for row in v:
        for k in range(5):
            row[k]=F(1)
            check(evaluate(v,True)>=price, "dual slack")
            row[k]=F(0)
    primal = ((8,8,8,5,0),(2,0,0,6,0),(10,10,10,1,0),(10,11,10,1,0),
              (0,0,0,12,0),(2,4,0,12,0),(2,4,0,12,0),(0,0,0,12,0))
    check(evaluate([[F(q,12) for q in row] for row in primal])==price, "sharp price")
    print("PASS midpoint subproblem",price)
    return price


def int_up(x):
    return -(-x//1)


# Adapted from Wave 58A contact(), with a common interior/exterior schedule.
def contact(b):
    limit = 10**6
    a = bytearray([1])*(limit+1)
    for i in range(2,1001):
        if a[i]:
            a[i*i::i] = bytes(len(range(i*i,limit+1,i)))
    primes = [p for p in range(3,limit+1) if a[p]]
    avoidance = F(1)
    for p in primes:
        if p<=2000:
            avoidance *= F(p-1,p)
    scale = 10**16
    loss = F(scale//limit+sum(-(-scale//(p*p)) for p in primes if p>2000),scale)
    check(avoidance>F(147,1000) and loss<F(1,15000), "interior CRT")
    tail = F(scale//limit+sum(-(-scale//(p*(p-1))) for p in primes if p>5000),scale)
    small = [p for p in primes if p<=5000]
    cache = {0:F(1)}
    bins = 96

    def success(t):
        # Condition on avoiding all mandatory primes. For this marginal the
        # remaining hit probabilities are at most 1/(p-1), independently.

        if t in cache:
            return cache[t]
        dp = [scale]+[0]*(bins-1)
        for p in small:
            if p*t.numerator <= t.denominator:
                continue
            w = -(-(bins*t.denominator)//(p*t.numerator))
            for j in range(bins-1,-1,-1):
                dp[j] += ((dp[j-w] if j>=w else 0)-dp[j])//(p-1)
        ans = sum(max(0,scale-int_up(F(scale*bins*tail, t*(bins-j))))*v
                  for j,v in enumerate(dp))
        cache[t] = F(ans,scale*scale)
        return cache[t]

    width = F(1-b,3)
    L = width+b
    check(F(1,4)<=width<F(1,3) and L < F(1-b,2), "shell")
    check(4-5*width > 2+b and F(3,2)*(2-width) > 2+b, "odd slots")
    check(1-width==F(2+b,3) and F(1-width,2)<F(1-b,2), "pure ranges")
    check(F(5,18)==F(2,3)*F(5,12), "unit classes")
    check(F(5,12)*F(1,180) > F(1,2)*F(5000,12*486)**40
          + 8*F(5000,12*546)**40, "unit mean")
    base = F(1-width,3)+width+F(F(1,2)-width,2)

    def level(d):
        if d <= 0:
            return F(0)
        return min(F(F(5,18)*2*d,8*(1-base+F(d,12))), F(F(5,18)*width,8*(1-base+F(1,48))))

    def prob(t,u=0):
        check(t>0, "threshold")
        if min(t,u or t)*5000 < 1:
            return F(0)
        pr = scale
        for p in small:
            if p*t.numerator>t.denominator and (not u or p*u.numerator>u.denominator):
                break
            pr = pr*(p-int(p*t.numerator<=t.denominator)-int(u and p*u.numerator<=u.denominator))//p
        return F(pr,scale)*max(0,success(t)+success(u)-1)

    def average(left,right,count,fun):
        # Zero price on the first cell. Round down the other left-end prices.

        step = F(right-left,count)
        return F(sum((fun(left+i*step)*10**6)//1 for i in range(1,count)),count*10**6)

    def pair(v):
        return prob(level(F(v,2)-b),level(v-b))

    main = F(0)
    for j in (1,2,3):
        left,right = max(2*b,F(L,4**j)),F(2*L,4**j)
        main += F(right-left,4)*average(left,right,128,pair)

    check(main == F(2154800019,2097152000000)>F(1027,10**6), "tail price")
    print("PASS tail lower bound",main)


def extended_shell(b):
    C, a = 2+b, F(1-b,3)
    check(2*a < 1-a and 3-2*a > C and F(a,2)>F(1,8), "slot separation")
    check(F(1,6)*F(1,3)*F(1,2)==F(1,36), "unused pair measure")
    for r in (1,5):
        for sign in (-1,1):
            for k in (1,2):
                check(gcd(r+sign*k*6,6)==1, "reflected unit")
    # Linear endpoint checks on each of d <= a/2 and d >= a/2.
    for sign in (-1,1):
        for d in (F(a,2), a if sign==1 else F(0)):
            ell = max(d,a-d)
            for v in (0,ell):
                check(2-a <= 2-d+sign*v <= 2, "farther endpoint")
    check(3*F(21,8)**2*F(1,10**4)<1, "heavy partner contradiction")
    forms = ((1,0),(0,1),(1,-1),(1,1))
    for i,(u,v) in enumerate(forms):
        for x,y in forms[:i]:
            check(abs(u*y-v*x) in (1,2), "unit determinant")


def interior_checks(b):
    C, a, D = 2+b, F(1-b,3), F(b,2)
    check(F(11,4)-2*a>C and F(24,23)-F(C,100)>1, "integer pure test")
    check(F(2,100)<F(1,9), "miss spacing")
    check(2+D+C<5 and C<3*(1-D), "lift range")
    check(2*(2-D)>C and 4-F(9*D,2)>C, "positive lift")
    check(3*(1-D)>C and 3*D<1, "negative lift")
    # Local signed counts allow both outward representatives q+x and q+h.
    for bits in range(64):
        x, minus, plus, h, left, right = [(bits >> j) & 1 for j in range(6)]
        z = x+minus+plus
        N, Nh = int(not z), int(not (h+left+right))
        B = max(0,z-1)
        check(B==z-1+N and N+x<=1, "odd payment")
        if x and minus and left:
            check(B-Nh>=1, "retained success")
    # Exercise the entire coprime permutation, including q+x and exact
    # cancellation through 2k. No almost-cover assumption on these masks.
    for n,k in ((2048,3),(4096,7),(8192,13)):
        q = 2*n+k
        slots = [x for x in range(1,n+k//2+1) if gcd(x,q)==1]
        for mask in (1,3,5):
            V = {v for v in range(1,C*n//1+1) if v!=q and v%7<mask}
            z = {x:sum(v in V for v in (x,q-x,q+x)) for x in slots}
            check(sum(z.values())==sum(gcd(v,q)==1 for v in V), "signed mass")
            N = {x:int(not z[x]) for x in slots}
            B = {x:max(0,z[x]-1) for x in slots}
            R = {x:B[x]-N[(q-x)//2 if x%2 else x//2] for x in slots}
            check(sum(R.values())==sum(z.values())-len(slots), "permutation")
            paid = sum(R[x] for x in slots if x<=2*k and not x%2)
            base = sum(-N[x] if x%2 else z[x]-1 for x in slots if x<=k)
            extra = sum(B[x] for x in slots if k<x<=2*k and not x%2)
            check(paid==base+extra, "even cancellation")
    check(1-F(1,6)-F(1,2)==F(1,3), "interior width coefficient")
    print("PASS extended shell and interior signed identities")


def transfer(price):
    b = F(1,256)
    c = F(85,86)
    d = F(b,2)
    W = F(1027,10**6)
    L = F(86,256)
    check(c*L==L-b and c*2*b>2*d and d<=b-F((1-c)*L,2), "scaled bands")
    measure = F(c,4)*sum(F(2*L,4**j)-max(2*b,F(L,4**j)) for j in (1,2,3))
    check(F(3,8)+3*measure<F(1,2), "collision errors")
    check(c*W>F(d,3)+F(1,30000), "positive range")
    right = F(147,1000)*d*F(c*W-F(d,6)-F(1,30000),2*c*W)
    gap = price+F(2*W+right,b)-1
    check(gap==F(10718459,16116000000)>0, "exclusion")
    print("PASS normalized excess",gap)
    return b


if __name__ == "__main__":
    screen()
    k = midpoint()
    height_increment = transfer(k)
    extended_shell(height_increment)
    interior_checks(height_increment)
    contact(height_increment)
