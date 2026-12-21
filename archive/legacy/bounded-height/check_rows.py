"""Independent finite checks of the geometric arithmetic in the weighted proof."""
from fractions import Fraction as R
from math import gcd
from collections import Counter
import sys

def valuation(i):
    return (i & -i).bit_length()-1

def blockers(n,q,h,s):
    # s = numerator / denominator, and p h = 1 mod q
    num, den = s.numerator, s.denominator
    assert 0 <= num < den
    cap = 7*n//3
    assert q > 2*n and q*60 <= 141*n
    result = set()
    for j in range(-5, 3):
        lo = j*h % q or q
        for v in range(lo, cap+1, q):
            if abs(j*n*den+num*v) <= q*den:
                result.add(v)
    return result

def test(limit):
    total = Counter()
    for n in range(8,limit+1):
        cap=7*n//3
        for q in range(2*n+1,141*n//60+1):
            if gcd(q,6)>1:
                continue
            d=q-2*n
            units={h for h in range(1,q//2+1) if gcd(h,q)==1}
            assert {min(2*h,q-2*h) for h in units} == units
            low={u for u in units if 0<u<d and u%2==0}
            paired={u for u in low if valuation(u)%2==0}
            halves={u//2 for u in paired}
            assert not (halves & paired)
            assert low - paired - halves == {u for u in low if 2*u>=d and valuation(u)%2}
            seen=set()
            for h in units:
                if h==n or h<=d:continue
                row={h,q-h}
                if h<n:
                    if n-d<h and 9*h<7*n:row.add(3*h)
                    if 2*(q-h)<=cap:row.add(2*(q-h))
                    f=min(2*h,q-2*h)
                    assert d<f<=q//2
                    assert not (d<f<2*d and f%2==0)
                    i=28*h//q
                    if (28*h)%q:
                        j=28*f//q
                        assert j//2==(i if i<7 else 13-i)
                else:
                    row.add(q-2*h)
                    row.add(2*h if h%3 else 2*(q-h))
                    if 3*d<=n:assert 28*h//q>=12
                if 3*d<=n:
                    assert not seen & row
                    seen.update(row)
                    assert not any(v>2*n and gcd(v,6)==1 for v in row)
                    assert all(gcd(v,q)==1 for v in row)
                if n-d==h or 9*h==7*n or 3*(q+h)==7*n:
                    continue
                if 3*(q+h)<7*n:
                    s=(R(q-n,q+h)+R(1,2))/2
                    B=blockers(n,q,h,s)
                    assert B <= row|{q,q-2*h}
                    total['short']+=1
                else:
                    B=blockers(n,q,h,R(0))
                    possible=B-row-{q}
                    if h<n:assert possible <= {2*h,q-2*h}
                    else:assert possible <= {2*h,2*(q-h)} and len(possible)<=1
                    total['ordinary']+=1
                    for v in possible:
                        orient=h if v==2*h else -h
                        assert v>d and (v%2 or v>2*d)
                        new=blockers(n,q,orient,R(d,v))
                        assert new <= B|row
                        total['single']+=1
            total['denominators']+=1
    return total

if __name__=='__main__':
    assert __debug__
    print(test(int(sys.argv[1]) if len(sys.argv)>1 else 120))
