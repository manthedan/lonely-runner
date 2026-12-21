"""Wave 34B. Run from scratch with python3 -OB verify.py."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod
from collections import Counter
from base_native.oracle import verify_lp_dual_exact

def check(b, info):
    if not b:
        raise ValueError(info)

def barrier():
    triples=[(a,b,(a+b)%6) for a,b in product(range(6),repeat=2) if gcd(a,b,6)==1]
    for cap in [F(9,4),F(17,8),F(2001,1000)]:
        q=F(9,5)
        h=F(1,5)+(cap-2)/2
        check(q+h>2 and q+h<cap and 2*q-h>cap and 2*q>cap and 0<h<q/2,'sharp frame')
        for n in (3,4):
            for k in range(1,n+1):
                for t in (F(0),F(1,4),F(1,3)-F(1,10000)):
                    s=k*(1-t)+(n-k)*t
                    check(s+1-t>=2 and 3*(1-t)>2,'both branches')
    # Quarter mesh on each mod-6 cell in (0,1) and (1,2), units of 1/4.
    def ok(x,y,z):
        s=x+y+z
        m=max(x,y,z)
        return s+m>=8 and (3*m>8 or 5*s>=32)
    found=[]
    for A in product(range(5),repeat=6):
        if any(A[i]+A[2*i%6]<4 for i in range(6)):
            continue
        lo=[0]*6
        for i in range(6):
            lo[2*i%6]=max(lo[2*i%6],4-A[i])
        for a,b,c in triples:
            while lo[c]<=4 and not ok(A[a],A[b],lo[c]):
                lo[c]+=1
        if sum(lo)+sum(A)>24:
            continue
        for B in product(*(range(i,5) for i in lo)):
            if sum(A)+sum(B)<=24 and all(ok(A[a],B[b],B[c]) for a,b,c in triples):
                found.append((A,B))
    check(set(found)=={((4,0)*3,)*2,((3,1)*3,)*2,((4,)*6,(0,)*6),((3,)*6,(1,)*6)},'mesh')
    forms=[(1,0),(0,1),(1,-1),(1,1)]
    check(sorted(abs(a*d-b*c) for (a,b),(c,d) in combinations(forms,2))==[1]*5+[2],'det')
    print('coarse branches',len(found),'nongrid parity survivor mass',2*(F(3,4)+F(1,4))/2)

def price():
    p=(5,7,11,13,17,19,23)
    cells=[]
    for bits in product((0,1),repeat=len(p)):
        cells.append((prod(F(1 if i else q-1,q) for i,q in zip(bits,p)),
                      prod(1-F(1,q) for i,q in zip(bits,p) if i)))
    cuts=[1,8,355,1428,2247,2344,2500]
    for a,b in zip(cuts,cuts[1:]):
        check(sum(w*min(1,21*(F(5400+b,10000)/r)**90) for w,r in cells)<F(a,10000),'tail')
    # Above five use THM_FOUR_RAYS Steps 2-10. Count all first-digit heavy sets at five.
    pts=[(x,y,(x+y)%5) for x,y in product(range(5),repeat=2) if x+y]
    masks=[s for s in range(32) if s.bit_count()<=3]
    tested=0
    for h in product(masks,repeat=3):
        B=sum(s.bit_count() for s in h)
        if not 1<=B<=7:
            continue
        N=[p for p in pts if not any(s>>x&1 for s,x in zip(h,p))]
        freq=[v for col in zip(*N) for v in Counter(col).values()]
        check(any(16*len(N)-10*sum(max(v-d,0) for v in freq)>=d*(77-10*B)
                  for d in range(1,6)),('five',h))
        tested+=1
    T=F(1539,1000)
    H=F(9999,10000)
    check(5*T+7*(1-H)<F(77,10) and 4*H>5*F(3,4),'rounding')
    for p in (2,3):
        pts=[(x,y,(x+y)%p) for x,y in product(range(p),repeat=2)]
        for h in product(range(2**p-1),repeat=3):
            k=sum(s.bit_count() for s in h)
            N=[q for q in pts if not any(s>>x&1 for s,x in zip(h,q))]
            if p==3 and k==2 and max(map(int.bit_count,h))==1:
                check(len(N)==4 and all(max(Counter(c).values())<=2 for c in zip(*N)),'corners')
            if p==3 and k==3:
                check(len(N)>=2,'two points')
            if p==3 and k==4:
                check(N,'four')
            if p==2 and k==3 and not N:
                check(any(all(s>>x&1 for s,x in zip(h,q)) for q in pts),'concurrence')
    check(min(2*H+2*T,3*H+2*T-1,4*H+T,5*H)>3*T,'three')
    d=T-F(3,2)
    m=F(3,4)+2*d
    check(min(2*H+F(3,2),2*H+3-2*m,3*H+F(3,2))>3+8*d,'siblings')
    check(2*d/F(7,10)<F(1,5) and (1+2*d/F(7,10))/2<F(3,4),'good')
    lifts=0
    for b in product(range(2),repeat=6):
        v=[i%2+2*z for i,z in enumerate(b)]
        if all((v[x]+v[2+y]-v[4+(x+y)%2])%4==0 for x,y in product(range(2),repeat=2)):
            lifts+=1
    check(lifts==0,'binary carry')
    law=[q for q in [(i,j,(i+j)%3) for i,j in product(range(3),repeat=2) if i+j] if 0 in q]
    check(len(law)==6 and all(Counter(c)=={0:2,1:2,2:2} for c in zip(*law)), 'ternary Haar')
    check(2*H-1==F(4999,5000) and F(3,2)+3*F(13,1000)==T, 'unary prices')
    check((1-H)/(1-F(999,1000))==F(1,10), 'conditional Markov')
    print('five masks',tested,'compatible lifts',lifts)

ROWS="""
P 0 181319580
P 3 542878200
P 4 542878200
P 5 352330560
P 12 541897020
P 13 444900960
P 14 444900960
P 15 423315000
M 0 1 18 19 0 1 22885285
M 0 1 18 19 1 0 106445727
M 0 2 20 21 1 0 19720284
M 0 1 22 20 1 1 51408636
M 0 1 24 22 0 1 67234235
M 0 1 24 22 1 0 13064805
M 1 2 18 19 1 1 63376704
M 1 2 20 18 0 1 180779310
M 3 1 18 19 1 0 28260094
M 1 2 19 20 1 1 86261989
M 1 2 20 22 1 0 97810218
M 2 3 20 18 1 0 70838398
M 2 3 21 18 0 1 90365850
M 2 3 22 19 1 0 125851197
M 2 3 22 20 1 0 60619458
M 2 3 23 21 0 1 181073250
M 5 6 20 18 1 0 88991370
M 7 5 19 20 1 0 12564900
O 5 6 27 25 0 1 95273820
M 6 7 20 18 1 0 113636790
O 6 7 24 22 1 0 83939535
O 8 6 23 24 1 0 125932590
O 6 7 26 23 1 1 4123440
O 6 7 24 25 1 0 490590
O 7 8 22 20 1 0 14464125
O 7 8 22 24 1 0 194008680
O 8 9 22 19 1 0 145506510
O 8 9 22 23 1 0 125932590
O 9 10 18 16 1 0 199920600
O 9 10 18 16 1 1 48988620
O 11 9 17 18 1 0 45059760
O 10 11 16 14 1 0 96226020
O 10 11 16 14 1 1 490590
O 10 11 16 17 0 1 32205060
O 10 11 18 16 1 0 152192610
O 14 10 16 17 0 1 1962360
O 12 10 17 18 0 1 125156340
O 11 12 15 17 1 0 23337180
O 11 12 16 17 0 1 32205060
O 11 12 16 18 1 0 100645470
O 11 12 16 18 1 1 146965860
O 13 11 16 17 1 0 981180
O 13 14 16 18 0 1 47622420
O 13 14 18 16 1 1 48988620
O 15 13 16 17 0 1 1751220
O 14 15 17 15 1 1 5362680
O 16 14 16 17 1 0 32409990
O 16 14 16 17 1 1 54351300
O 15 16 15 16 1 1 6737160
"""
def pack():
    A=[];B=[];Y=[]
    R=[F(0)]*64
    for line in ROWS.strip().splitlines():
        key,*args=line.split()
        *v,w=map(int,args)
        y=F(w,542878200)
        z=[F(0)]*64
        if key=='P':
            i,=v
            check(0<=i<6 or 12<=i<16,'pure')
            for t in (i,32+i,32+2*i,33+2*i):
                z[t]+=F(1,2)
            B.append(1)
        else:
            l,u,v,w,a,b=v
            check((a,b) in [(0,1),(1,0),(1,1)],'parity')
            for x,h in [(l,v),(u,w)]:
                check(x>=0 and h>=0 and x+h<=32,'range')
                if key=='M':
                    check(h>=18 and x+2*h<=48 and x+h>=16,'mixed')
                else:
                    check(key=='O' and 2*x+h>=36 and x+2*h>=36,'ordinary')
            for i,j,c in [(l,u,a),(v,w,b),(l+v,u+w,(a+b)%2)]:
                check(i!=j,'flat')
                for t in range(min(i,j),max(i,j)):
                    z[32*(1-c)+t]+=F(1,abs(j-i))
            R=[r+y*t for r,t in zip(R,z)]
            B.append(F(3,2))
        A.append(z);Y.append(y)
    c=[F(1,2)]*64
    check(verify_lp_dual_exact(A,B,c,Y)==16,'mass')
    check(all(sum(y*z[i] for y,z in zip(Y,A))==c[i] for i in range(64)),'tight')
    check(sum(y for y,b in zip(Y,B) if b!=1)==F(32,5),'triple')
    I=[3,4,5,*range(20,24),*range(48,64)]
    check(not set(I).intersection({2*i+j for i in I for j in range(2)}),'disjoint')
    L=sum(min(R[i//4],R[32+i//4],2*R[32+i//2]) for i in I)/64
    check(F(13,1000)*L/F(539,1000)>F(1,1000),'six')
    check(F(39,1000)*F(2,5)/F(539,1000)>F(1,35),'twelve')
    print('exact packing',len(A),'rows, L =',L,'mod6 >=',13*L/539,'mod12 >=',F(78,2695))

if __name__=='__main__':
    barrier()
    price()
    pack()
