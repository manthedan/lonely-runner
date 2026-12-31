from fractions import Fraction as F
from pathlib import Path
from math import gcd
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from oracle import dist_to_int

def check(x,*args):
    if not x:
        raise ArithmeticError(args)

# (scaled inverse label, residue modulo eight) maps to (left bin, center residue)
directions={
    (1, 1): [(23, 3), (24, 2), (24, 5), (24, 6), (26, 3), (27, 3), (27, 5), (27, 6), (31, 7)],
    (2, 5): [(18, 6), (18, 7), (19, 1), (19, 7), (20, 1), (20, 6), (20, 7), (23, 7), (29, 7), (30, 7), (31, 2), (31, 6)],
    (2, 7): [(19, 2), (19, 6), (21, 3), (28, 5), (30, 2), (31, 1), (31, 3), (31, 5)],
    (8, 4): [(24, 1), (24, 3), (24, 7), (25, 1), (25, 5), (26, 1), (26, 7), (27, 1), (27, 7), (28, 1), (29, 3), (30, 1), (30, 3), (30, 5)],
}
def templates():
    for (i,p),pairs in directions.items():
        for j,r in pairs:
            yield i,p,j,r

def images(i):
    return ((1,-1),(1,0),(1,1),(2,-1),(2,0),(2,1))

def mask_check():
    slots=set()
    check(set(directions)=={(1,1),(2,5),(2,7),(8,4)})
    for i,p,j,r in templates():
        check(0<=r<8 and j>=16 and gcd(8,p,r)==1)
        check((j-i>=16 and j+1<=32))
        for a,b in images(i):
            check(4*a>abs(b))
            for ell in range(a):
                w=a*j+b*i+ell
                c=(a*r+b*p)%8
                if w>=36:continue
                check(w>=16 and (w>=32 or c!=0) and (w,c) not in slots,i,p,j,r,a,b,w,c)
                slots.add((w,c))
    E=F(1,100000)
    rate=43*(F(1,16)-8*E)*(1-E)/8
    check(len(list(templates()))==43 and rate>F(1,3)+F(1,500))
    print('Groups and slots',len(list(templates())),len(slots),'rate',rate)

def exercise(n):
    # Larger perturbations than the proof permits, with corresponding trimming.
    V=set()
    indices=set()
    checked=0
    count=0
    for i,p,j,r in templates():
        x=i*n//16+p
        for h in range(j*n//16+30,(j+1)*n//16-29):
            if h%8!=r or gcd(h,x)!=1:continue
            q=h
            a=pow(x,-1,q)
            R={s*h+b*x for s,b in images(i) if 4*(s*h+b*x)<=9*n}
            check(n+x<q<2*n and R and min(R)>n and not R&V and (q,a) not in indices,n,x,h)
            check(all(w>2*n or w%8 for w in R))
            V.update(R)
            indices.add((q,a))
            if count%7==0 and n<=2048:
                t=F(a,q)
                O={v for v in range(1,9*n//4+1) if dist_to_int(v*t)<=F(1,n)}
                check(O==R|{x},n,x,h,O,R)
                checked+=1
            count+=1
    print('Stress case, rows, labels, oracle',n,count,len(V),checked)
    check(count>0)

def saturation():
    for n in range(16,1200):
        for u in range(n//16+1,n//8+1):
            if u%2==0:continue
            check(8*u<=n and 4*u<=n//2<8*u and 16*u>n and (8*u)%4==0)
    for bits in range(16):
        if bits&(bits<<1):continue
        if (bits&7).bit_count()==2:check(bits==5)
    print('Three charged labels force both endpoints')

mask_check()
exercise(1024)
exercise(2048)
exercise(8192)
saturation()
