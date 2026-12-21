from fractions import Fraction as F
from math import gcd, lcm
from itertools import combinations

def clearance(v):
    # Maxima of a lower envelope of tents have opposite active slopes
    # (including the two sides of a single tent).
    ans = F(0)
    for d in {a+b for a in v for b in v}:
        for k in range(1,d//2+1):
            best=d
            for a in v:
                z=a*k%d
                best=min(best,z,d-z)
                if best*ans.denominator<=d*ans.numerator:
                    break
            else:
                ans=F(best,d)
    return ans

def tri(t,h):
    a=abs(t)
    return F(0) if a>=h else (1-a/h)**2/2

def halfprob(h,d):
    # P(||X-1/2||<d) for X triangular with support [-h,h].
    return 2*sum((tri(F(i)+F(1,2)-d,h)-tri(F(i)+F(1,2)+d,h)
                  for i in range(int(h)+1)), F(0))

def tests():
    for k in range(3,40):
        for i in range(1,110):
            h=F(i,12)
            p=halfprob(h,F(1,k))
            assert 0<=p<=F(2,k)
            if h<=F(1,2)-F(1,k): assert p==0
    print("triangular periodization checks passed")
    for n in range(2,8):
        K=n+1
        bound=lcm(*range(1,K//2+1))
        for d in range(2,K+1):
            if d%2==0 or any(d%p==0 for p in range(2,K//2+1)):
                bound=lcm(bound,d)
        smallest=None
        count=0
        for v in combinations(range(1,19),n):
            if any(gcd(a,b)!=1 for a,b in combinations(v,2)):continue
            score=clearance(v)
            count+=1
            if all(any(a%d==0 for a in v) for d in range(2,K+1)):
                assert any(a%bound==0 for a in v)
            assert score>=F(1,K)
            smallest=min(smallest or (score,v),(score,v))
        assert smallest[0] == [F(1,3),F(1,4),F(1,5),F(2,11),F(1,6),F(1,6)][n-2]
        print("n",n,"tested",count,"[1,18] minimum",str(smallest[0]),smallest[1])
    for k in range(2,81):
        D=lcm(*range(1,k+1))
        assert D<=2**(4*k)
        H=4*k*D
        assert (8*k*H)*(8*k)<2**(16*k)
        assert (1-F(1,4*k))**(4*k)<F(1,2)
    # Check the rotation-net grid count for small rational phases.
    for k in (5,6,7,8):
        D=lcm(*range(1,k+1))
        H=4*k*D
        for b in range(1,65):
            for a in range(1,b+1):
                if gcd(a,b)!=1 or k*min(a*D%b,-a*D%b)<b:continue
                assert b>k and b<=H
                # b terms give the complete b-grid. Count full blocks only.
                assert (H//b)*(2*b//k)*4*k>=H
        W=lcm(*range(1,41),D)
        v=[W*D]+[1+j*W for j in range(41)]
        assert all(gcd(a,b)==1 for a,b in combinations(v,2))
    # Use one common denominator for both coordinates so the strict and
    # non-strict grid tests, as well as the Dirichlet error, are integral.
    k=8
    D=lcm(*range(1,k+1))
    H=4*k*D
    Q=8*k*H
    for a in (1,151,179,427,655,1191,5732,37913,Q//7+9,Q//3+311):
        if k*min(a*D%Q,-a*D%Q)<Q:continue
        q=next(q for q in range(1,H+1) if H*min(a*q%Q,-a*q%Q)<=Q)
        assert q>k
        for u in (0,H,7*H,31*H,51*H):
            hits=sum(k*min((u+j*a)%Q,(-u-j*a)%Q)<=2*Q for j in range(H))
            assert hits*4*k>=H
    print("rotation-net and lift checks passed")

if __name__=="__main__": tests()
