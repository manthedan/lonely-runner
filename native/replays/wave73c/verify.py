"""Exact Wave 73C certificates for overlap, contact budgets and window feasibility."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement


def check(ok, label):
    if not ok:
        raise AssertionError(label)


C = (1, 2, 3, 6)
W = (2, 2, 1, 1)


def cls(i):
    return (i % 2 == 0) + 2*(i % 3 == 0)


G = F(6079,10000)


def core_test():
    eta, cap = F(53,10000), F(69,100)
    h, l = F(154,1000), F(358,1000)
    knots = [F(0),h,F(h,l),F(1)]
    weights = [F(1),F(1),l,l]
    p = [F(x,1000) for x in (-257,149,124,444)]
    q = [F(x,1000) for x in (-270,58,528,407)]
    check(0 < h < l < 1 and p[0] < 0 < p[-1], "scale")
    check(2*max(h,l*l)<cap, "cap above central value")
    H = sum(F(1,d) for d in range(1,14))
    margins = []
    for i,j in combinations_with_replacement(range(4),2):
        x,y = knots[i],knots[j]
        a,b = weights[i],weights[j]
        W = a*b
        gain = F(0)
        for d in range(1,14):
            s = F(d*(x+y),2)
            v = F(2*d*x*y*W,cap)
            check(v<=s and (s==0 or v<s), "perspective")
            integral = 1 if s>=1 else 1-F((1-s)**2,1-v)
            gain += F(G*W*integral,d*d)
        err = 4*eta*H*max(cap,F(a+b,2))
        margins.append(gain-x*a*a-y*b*b-err+F(p[i]*q[j]+p[j]*q[i],2))
    check(min(margins)>F(2,10000), "core inequality")
    print("Uniform budget",F(3,4)+F(eta,2),"margin in millionths",int(10**6*min(margins)))


def shell_bound():
    check(F(2,5)**3>=F(1,16), "chord at half")
    zeta = sum(F(1,d*d) for d in range(1,201))
    check(zeta+F(1,200)<F(1645,1000) and F(2*1645,5000)**3<2, "small z")
    H,tail = F(0),F(1645,1000)
    for k in range(1,81):
        H += F(1,k)
        tail -= F(1,k*k)
        for i in range(16):
            left = k+F(i,16)
            right = left+F(1,16)
            upper = H-F(3*k,5*right)+F(2*right*tail,5)
            check(upper**3 < F(206*left,100), "continuous windows")
    check(sum(F(1,d) for d in range(1,65))+7*F(7,10)<10, "8192 harmonic sum")
    check(H>4 and 3*(1+F(1,320))**2<4 and (H+F(81,200))**3<160, "tail induction")


def quadrature(J, res):
    base = res
    for j in range(1, J+1):
        base *= j
    rows = []
    for j in range(1, J):
        n = res
        while n > 1 and n*j*j >= 2*res:
            n //= 2
        check(base % (n*j*(j+1)) == 0, "quadrature grid")
        step = base//(n*j*(j+1))
        for h in range(n+1):
            rows.append((j, base//(j+1)+h*step, step*(1 if h in (0, n) else 2)))
    return base, rows


J = 120
BASE, ROWS = quadrature(J,256)


def support(z, cap):
    scale = BASE
    for q in z+cap:
        scale *= q.denominator
    cost = [int(v*scale) for v in z]
    low = [0]+[-int(cap[d]*scale)//d for d in range(1,4)]
    p = [0]+[cost[d%6]//d for d in range(1,J)]
    check(all(p[d]*d == cost[d%6] for d in range(1,J)), "shell grid")
    total = 0
    for j, x, w in ROWS:
        t = x*(scale//BASE)
        one = max(t-p[1],low[1])
        two = max(t-p[2],low[2]) if j>=2 else 0
        three = max(t-p[3],low[3]) if j>=3 else 0
        both = 0
        for d in range(4,j+1):
            if t<=p[d]:
                continue
            if d%6==0:
                both += t-p[d]
            elif d%3==0:
                three += t-p[d]
            elif d%2==0:
                two += t-p[d]
            else:
                one += t-p[d]
        total += w*max(0,one+max(0,two,three,two+three+both))
    free = [F((1-x)**2,6*(1+x))+F(1,J) for x in z]
    a,b,c = [max(F(1,J)-F(z[d],d),-F(cap[d],d)) for d in range(1,4)]
    a += free[1]+free[5]
    b += free[2]+free[4]
    c += free[3]
    return F(total,2*scale*BASE)+F(max(0,a+max(0,b,c,b+c+free[0])),J)


def pos(x, y):
    if x == y:
        return max(0, x)
    return F(max(0, y)**2-max(0, x)**2, 2*(y-x))


def certify(R, m, X, Y, c, n=60):
    R, c = F(R), F(c, 1000)
    X, Y = [[F(v, 1000) for v in row] for row in (X, Y)]
    slopes = [F(R*y-x, R-1) for x, y in zip(X, Y)]
    def Z(a):
        return [x+(a-1)*v for x, v in zip(X, slopes)]
    def mean(T):
        return F(sum(w*x for w, x in zip(W,T)), 6)
    def test(a, b):
        A, B = Z(a), Z(b)
        fac = F(1, a+b)
        g = mean([pos(c-y, c-y+b-1) for y in B])
        L = a*b-F(m*(b*mean(A)+a*mean(B)), 2)
        S = F(0)
        for i, j in product(C, repeat=2):
            if cls(i) & cls(j):
                continue
            z = [(A[cls(i*d)]+B[cls(j*d)])*fac for d in range(6)]
            cap = [(c+B[cls(j*d)])*fac for d in range(6)]
            S += W[cls(i)]*W[cls(j)]*support(z, cap)
        return fac*(L-F(m*m*(a-b)*g, 4)) - m*m*F(608, 1000)*(a+b)*S/96
    check(0 < c <= 1, "interpolation price")
    check(all(0 <= v <= 1 for v in slopes) and all(0 < v < 1 for v in X+Y), "prices")
    margin = F(1)
    for k in range(n+1):
        x = 1+F(k, n)*(R-1)
        for a,b in [(x,F(1)),(R,x)]:
            margin = min(margin, test(a, b))
    check(margin > F(2, 10000), "mesh margin")
    check(margin > F((R-1)**2, 2*n*n), "length interpolation")
    print("R", R, "excluded", m, "mesh margin above", int(margin*10**6), "millionths")


REF2 = (
    "000000000000004030202000101010101000000080706050403020201010101010100000"
    "00807060504030202010101010101000a090807060504030202010101010101000000000"
    "000000000000000000000000000020200000101010101010100000000000000000000000"
    "000000403030202020101010101010101010000000000000000000000000000040003020"
    "202000101010101010101000000000000000a09080706050404030302020201010101010"
    "10101010a0a0908070605040302020101010101010000000000000000000000061514141"
    "3131002020001010101010101010000000000000aeae9e81716151414130302020201010"
    "101010101010100000000000000000000000000000410031002020001010101010101010"
    "000000000000a2a29282716150404030302020201010101010101010100000000000bfa3"
    "a39382716151414131312020201010101010101010100000000000000000000000000000"
    "002000000000101010101010101000000000000000000000003000202020001010101010"
    "101010101010000000000000000000000000002020200000001010101010101010100000"
    "000000000000004030302020202010101010101010101010101000000000000000000040"
    "303020202020101010101010101010101010"
)
MOVES2 = [(213, 0, 0), (146, 1, 0), (17, 295, 0), (161, 1023, 0), (280, 0, 0), (86, 0, 0), (11, 1, 0), (420, 1, 0), (51, 1023, 0)]


REF3 = (
    "000000807060504030202010101010101000a090807060504030202010101010101000a0"
    "90807060504030202010101010101000a090807060504030202010101010101000000000"
    "000000000000000000000031000020200000001010101010101010100000000000000000"
    "000000000041003000202020101010101010101010101010000000000000000000000000"
    "004100312020202000101010101010101010101000000000000000918171615040403030"
    "2020202010101010101010101010101000a0908070605040302020101010101010000000"
    "0000000000830062514141313121212120000010101010101010101010000000000000a3"
    "938371615141413131212020201010101010101010101010100000000000000000000062"
    "520041313121212020000010101010101010101010000000000000a29282726252414131"
    "3020202020101010101010101010101010aa0000a7a5a5a5938373625241413131212121"
    "211010101010101010101010100000000000000000000000000000000000000000002000"
    "000000000000101010101010101010101000000000000000000000000000000000000000"
    "202020000000001010101010101010101010101010000000000000000000000000000000"
    "000000002020200000000000101010101010101010101010100000000000000000000000"
    "000000003000202020202000101010101010101010101010101010101000000000000000"
    "000000000000000030000020202020000010101010101010101010101010101010"
)
MOVES3 = [(293, 0, 0), (341, 0, 0), (148, 0, 0), (174, 63, 0), (438, 1, 0), (221, 0, 0), (556, 1, 0), (147, 7, 0), (343, 1023, 127)]


def witness(R, eps):
    REFERENCE,MOVES = (REF2,MOVES2) if R==2 else (REF3,MOVES3)
    mass = {1: F(13*9, 160), 2: F(13*11, 160)} if R==2 else {1:F(18,25),3:F(22,25)}
    check(sum(mass.values()) == (F(13,8) if R==2 else F(8,5)), "majorant cost")
    types = list(product(mass, C))
    cells = []
    for (a,i),(b,j) in combinations_with_replacement(types, 2):
        if cls(i) & cls(j):
            continue
        B, A = F(a+b, 2), F(b-a, 2)
        cuts = sorted({F(k, 12) for k in range(6*(a+b)+1)} |
                      {F(s, d) for d in range(1, 11) for s in (A, B)})
        for x, y in zip(cuts, cuts[1:]):
            cells.append((a,i,b,j,x,y))
    check(len(REFERENCE) == 2*len(cells) == (972 if R==2 else 1146), "contact cells")

    def column(k, f, g):
        a,i,b,j,x,y = cells[k]
        check(g & f == g and 2*y*f.bit_length() <= a+b and 2*y*g.bit_length() <= b-a, "orders and matching")
        q = F(6079, 10000)*mass[a]*mass[b]*W[cls(i)]*W[cls(j)]*(y-x)
        q *= F(1 if (a,i)==(b,j) else 2, 24*a*b)
        v = [F(0)]*10
        for d in range(1, f.bit_length()+1):
            if not (f >> (d-1)) & 1:
                continue
            w = (g >> (d-1)) & 1
            cut = max(0, min(y, F(a+b, 24*d))-x)
            hits = (a == 1 and d*i % 6 != 0)+(b == 1 and d*j % 6 != 0)
            v[9] += F(q*cut*hits, d*(y-x))
            v[(a//2)*4+cls(d*i)] += F(q*(1+w), 2*d)
            v[(b//2)*4+cls(d*j)] += F(q*(1-w), 2*d)
            v[8] += F(q*(1-w)*(x+y), 2)
        return v


    ideals = [s for s in range(1024) if all(not (s >> (d-1)) & 1 or (s >> (e-1)) & 1
              for d in range(1,11) for e in range(1,d) if d % e == 0)]
    def mask(s):
        return {"b":959, "e":5, "f":31}.get(s,(1 << int(s,16))-1)
    refs = [(k,mask(REFERENCE[2*k]),mask(REFERENCE[2*k+1])) for k in range(len(cells))]
    cols = {k:column(*k) for k in refs+MOVES}
    target = [F(mass[a]*W[cls(i)], 6*a) for a,i in types]+[F(1)]


    original = target[:]
    extras = [(k,1,0) for k,(a,i,b,j,x,y) in enumerate(cells) if not x and (a==2 or R==3)]
    for k in extras:
        cols[k] = column(*k)
    target = [t-eps*sum(cols[k][z]-cols[refs[k[0]]][z] for k in extras)
              for z,t in enumerate(target)]
    rhs = [t-sum(v) for t,v in zip(target,zip(*(cols[k] for k in refs)))]
    mat = [[x-y for x,y in zip(cols[k],cols[refs[k[0]]])] for k in MOVES]
    system = [list(v)+[b]+[int(i==j) for j in range(9)] for i,(v,b) in enumerate(zip(zip(*mat), rhs))]
    for i in range(9):
        j = next(j for j in range(i,9) if system[j][i])
        system[i], system[j] = system[j], system[i]
        system[i] = [F(x, system[i][i]) for x in system[i]]
        for h in range(9):
            if h != i:
                system[h] = [x-system[h][i]*y for x,y in zip(system[h],system[i])]
    sol = [r[9] for r in system]
    weights = {k:F(1) for k in refs}
    for k,x in zip(MOVES,sol):
        weights[k] = x
        weights[refs[k[0]]] -= x
    for k in extras:
        weights[k]=weights.get(k,F(0))+eps
        weights[refs[k[0]]]-=eps
    check(min(weights.values())>=0,"weights")
    price = [-sum(v[9]*r[j+10] for v,r in zip(mat,system)) for j in range(9)]+[F(1)]
    score = sum(cols[k][9]*w for k,w in weights.items())

    for k,f,g in weights:
        check(f in ideals and g in ideals, "divisor order")
    for k in range(len(cells)):
        check(sum(w for (l,f,g),w in weights.items() if l==k)==1, "cell sum")
    check(all(sum(cols[k][z]*w for k,w in weights.items())==t for z,t in enumerate(original)),
          "all balances and unit volume")
    print("R",R,"cells",len(cells),"transfer",eps,"early short incidence",score)
    if not eps:
        check(R==2 and score==F(5675289424388182171300201,341356198725668044800000000),
              "optimal value")
        def value(k,f,g):
            return sum(x*y for x,y in zip(price,column(k,f,g)))
        count = 0
        for k,(a,i,b,j,x,y) in enumerate(cells):
            # Switch increments are independent of the enclosing face ideal.
            face = {f:value(k,f,0) for f in ideals if 2*y*f.bit_length()<=a+b}
            switch = {g:value(k,g,g)-face[g] for g in face if 2*y*g.bit_length()<=b-a}
            best = value(*refs[k])
            for f,u in face.items():
                for g,v in switch.items():
                    if g & f == g:
                        count += 1
                        check(u+v<=best, "dual upper bound")
        check(count==99056 and all(value(*k)==value(*refs[k[0]]) for k in MOVES),
              "all columns and dual ties")
    rates = [487,460,234,224,333,306,159,148] if R==2 else [467,239,159,208,257,217,116,54]
    cutoff = F(0) if eps else F(7,100)
    jumps = [{} for _ in types]
    for (k,f,g),r in weights.items():
        a,i,b,j,x,y = cells[k]
        mult = 1 if (a,i)==(b,j) else 2
        for d in range(1,11):
            if f>>(d-1)&1:
                u=F(6079,10000)*mass[a]*mass[b]*W[cls(i)]*W[cls(j)]*mult*r*F(a+b,48*a*b*d*d)
                for z in (4*(a//2)+cls(d*i),4*(b//2)+cls(d*j)):
                    for h,v in ((x,u),(y,-u)):
                        t=F(2*d*h,a+b)
                        jumps[z][t]=jumps[z].get(t,F(0))+v

    for (a,i),row,rate in zip(types,jumps,rates):
        area = slope = last = F(0)

        row[cutoff]=row.get(cutoff,0)
        row[F(1)]=row.get(F(1),0)
        for t in sorted(row):
            area+=slope*(t-last)
            if a==1 and t<=cutoff:
                check(area>=2*t**3,"short types below cutoff")
            if t>=cutoff:
                check(area>=F(rate*t**3,1000),"cubic lower bound")
            slope+=row[t]
            last=t
        check(last==1 and slope==0, "time range")

    for mask in range(1,256):
        rate=F(sum(v for i,v in enumerate(rates) if mask>>i&1),1000)
        L=U=0
        for i,(a,r) in enumerate(types):
            for j,(b,s) in enumerate(types):
                if cls(r)&cls(s) or not ((mask>>i|mask>>j)&1):
                    continue
                c=F(608,1000)*mass[a]*mass[b]*W[cls(r)]*W[cls(s)]*F(1,24*a*b)
                L+=c*(a+b)
                U+=2*c
        L=F(L,sum(F(mass[a],a) for a in mass))
        U=F(U,sum(F(mass[a],a) for a in mass))
        bound = F(27*L**3*U*206,51200)
        check(rate>bound and bound<2, str(mask))
        if not eps and mask%16==0:
            check(10*cutoff*L<1,"pure long types below cutoff")


if __name__=="__main__":
    zeta = sum(F(1,d*d) for d in range(1,201))
    check(G*(zeta+F(1,200))<1<F(608,1000)*(zeta+F(1,201)), "primitive density")
    core_test()
    shell_bound()
    witness(2,F(0))
    witness(2,F(3,100))
    witness(3,F(3,400))
    certify(2,F(1616,1000),[542,272,272,272],[659,420,509,260],272,56)
    certify(3,F(397,250),[396,275,275,275],[658,469,546,333],275,72)
