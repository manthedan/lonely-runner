"""Upper even stress test. Uses only this review's chain.py and rows.py."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from math import ceil,gcd
from chain import mesh,counts,need,LEVEL
from rows import trial

def extra_rows():
    count = Counter()
    for n in [*range(3,85),90,96,101,112,120,135,168]:
        used_s = set()
        used_o = set()
        for x in range(2,n,2):
            if 2*x<=n:
                continue
            # Check the unshifted at x on all numerators and remove high 4Z.
            for b in range(x):
                if gcd(x,b)!=1:
                    continue
                a=trial(n,b,x,0,2*n,True)
                need(a==trial(n,b,x,0,2*n),n,b,x,"boundary")
                after={v for v in a if v!=x and (v<=n or v%4)}
                need(after==({3*x} if x%4 and 3*x<=2*n else set()),n,b,x,a)
                count["order x"]+=1
            if not (3*x<2*n and x%4):
                continue
            r=x//2
            need(r%2 and 4*r>n and 3*r<n,n,r)
            for b in range(r):
                if gcd(r,b)==1:
                    need(trial(n,b,r,3,2*n)=={r,x},n,b,r)
                    count["S3 pair"]+=1
            for q in range(2*n+x+1,3*n):
                if gcd(q,r)==1:
                    b=pow(r,-1,q)
                    need(trial(n,b,q,0,2*n,True)=={r,x},n,b,q,r)
                    count["ordinary pair"]+=1
            used=set()
            for h in range(3*n-3*x+1,3*n-2*x):
                if gcd(x,h)!=1:
                    continue
                q=h+2*x
                b=pow(x,-1,q)
                s=pow(-h,-1,x)
                need(2*n<q<3*n and (b,q) not in used_o and (s,x) not in used_s,n,x,h)
                used_o.add((b,q))
                used_s.add((s,x))
                a=trial(n,b,q,0,2*n,True)
                z=trial(n,s,x,3,2*n)
                expected={x,2*x,h}
                if h+x<=2*n:
                    expected.add(h+x)
                need(a==z==expected,n,x,h,b,q,s,a,z)
                others=a-{x,2*x}
                need(used.isdisjoint(others) and all(n<v and v%2 for v in others),n,x,h,others)
                used.update(others)
                if h>2*n-x:
                    need(others=={h},n,x,h,others)
                    count["both singleton"]+=1
                else:
                    count["both pair"]+=1
    print("extra trials n=3..84,90,96,101,112,120,135,168",sorted(count.items()))


def area(intervals,start,end):
    cuts=sorted({start,end}|{x for piece in intervals for x in piece if start<x<end})
    return sum(b-a for a,b in zip(cuts,cuts[1:]) if any(l<=a<b<=r for l,r in intervals))


def lengths():
    # Every moving endpoint is affine. Check all crossings of those endpoints.
    h=F(1,2)
    pieces=[(0,0),(0,1),(0,h),(1,0),(2,0),(-1,1),(-2,1),(-4,2)]
    cuts={F(1,4),F(1,3),h}
    for a,b in pieces:
        for c,d in pieces:
            if a!=c:
                z=F(d-b,a-c)
                if F(1,4)<z<h:
                    cuts.add(z)
    for t in sorted(cuts):
        a=[(t,2*t),(1-t,1)]
        b=[(0,t),(1-2*t,1-t)]
        left=area(a,0,h)+area(b,h,1)
        right=area(a,h,1)+area(b,0,h)
        need(left==1-2*t and right==min(6*t-1,1) and right>=left,t)
        if t<=F(1,3):
            I=[(1-2*t,2-4*t)]
            need(area(I,0,h)+area(I,h,1)==1-2*t,t)
    print("layout breakpoints",*[str(t) for t in sorted(cuts)])


def extension():
    c=mesh()
    points,tail=counts()
    # Remove the draft's depth-one contribution, including both mod 4 classes.
    for j in range(64,128):
        a,b=F(j,256),F(j+1,256)
        for rate in (F(2,min(2*a,1-b)),F(2)):
            points[rate]-=F(1,1024)
    need(min(points.values())>=0 and sum(points.values())+tail==F(2737,8192)-F(1,8),"remove depth 1")
    gaps=[]
    cases=0
    for i in range(17,513):
        # Units of 1/8192. w lies in ((i-1)/1024, i/1024] and m in [l,l+64]/8192.
        w=8*i
        deep=tail+sum(mass*F(c[min(LEVEL,ceil(weight*w))],LEVEL) for weight,mass in points.items())
        best=(-1,-1)
        for l in range(0,min(LEVEL,4*w)+1,64):
            cases+=1
            rem=4*w-l
            total=0
            for k in range(48,64):
                # k/192 < t < (k+1)/192. Both classes include potential unpaired doubles.
                u=min(LEVEL,(192*w+k-1)//k)
                den=192-2*(k+1)
                u=min(u,(192*rem+den-1)//den)
                total+=2*c[u]
            for k in range(64,96):
                den=192-(k+1)
                cap=min(LEVEL,l+64,(384*w+den-1)//den)
                d=192-2*(k+1)
                first=min(cap,(192*rem+d-1)//d) if d else cap
                second=min(cap,rem)
                total+=c[first]+c[second]
            best=max(best,(total,l))
        upper=deep+F(best[0],4*192*LEVEL)
        gaps.append((upper-F(i-1,1024),i,best[1],upper))
    print("cell count",cases,"envelope checksum",sha256(str(gaps).encode()).hexdigest())
    print("largest four (gap, w right endpoint, m left endpoint, envelope)")
    for gap,i,l,upper in sorted(gaps,reverse=True)[:4]:
        print(gap,F(i,1024),F(l,LEVEL),upper)
    need(len(gaps)==496 and max(gaps)[0]<0,max(gaps))


if __name__=="__main__":
    extra_rows()
    lengths()
    extension()
    print("Establishes: the row lists of blueprint Steps 3-4 for the listed n, the length identities of Step 5")
    print("and a negative gap in all 49,584 cells of Step 6 for 1/64 < w <= 1/2.")
    print("Does not establish: the weak-limit, support and mark-law arguments, the case w <= 1/64,")
    print("or the four-window theorem THM_S5_FUSION_BANDS that the proof starts from.")
