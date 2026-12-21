from verify import check, F, gcd, Counter, make_cost, w28b_rows, build_cert_row
import certs_w30b, certs_w30b_p2
from itertools import product
from pathlib import Path
from functools import lru_cache
cases={
'CERT_B47_35':(5,47,54,F(4039657567,4032000000)),
'CERT_A13_35':(5,46,54,F(1017866959,1008000000)),
'CERT_J_35':(5,42,54,F(1291116389,1260000000)),
'CERT_J_37':(7,42,54,F(1308091307,1260000000)),
'CERT_LEFT35_B0':(5,40,48,F(61164653939,60480000000)),
'CERT_LEFT37_B0':(7,40,48,F(294487663,288000000)),
'CERT_L35_P1':(5,40,49,F(37533781961,36960000000))}
def original(name):
    return getattr(certs_w30b if hasattr(certs_w30b,name) else certs_w30b_p2,name).strip().splitlines()
@lru_cache(None)
def geometry(geo):
    key,*args=geo.split()
    i,*args=map(int,args)
    pairs=w28b_rows(key,i,args)
    if key=='L':
        h,s=args
        check(0<=h<=i and 0<=h+s<=i+1 and s not in (0,1),'h strictly between 0 and q')
        # All possible labels in the strict cell, modulo sign
        for j in range(3):
            for k in range(-6,7):
                if j==0 and k<=0 or j*24>=i+1:continue
                x,y=j*h+k*i,j*(h+s)+k*(i+1)
                if min(x,y)<54 and max(x,y)>-54:check((j,k,x,y) in pairs,'L list')
    if key=='D':
        u,v=args
        for j in range(1,54//i+1):
            for n in range(-1,j+2):
                if j*i<54 and 24*abs(j*u-n*v)<(i+1)*v:
                    check((j,-n,j*i,j*(i+1)) in pairs,'D list')
    dirs=[];out=[]
    for j,k,x,y in pairs:
        l,h=sorted((x,y))
        if l>=54 or h<=-54:continue
        g=gcd(j,k);d=(j//g,k//g)
        if d not in dirs:dirs.append(d)
        check(h>l and g in (1,2,3,4,6,12),'slope/multiplier')
        out.append((j,k,g,dirs.index(d),l,h))
    check(1<=len(dirs)<=4 and all(1<=abs(x*w-y*z)<=4 for i,(x,y) in enumerate(dirs) for z,w in dirs[:i]),'directions')
    return dirs,out
def line(q):
    return [(1,t) for t in range(q)]+[(t,1) for t in range(0,q,2 if q==4 else q)]
def row(geo,a,b,r,s,piv):
    dirs,seg=geometry(geo)
    check((a,b) in line(4) and (r,s) in line(3)+[(0,0)] and -1<=piv<len(dirs),'params')
    acc=Counter()
    for j,k,g,t,l,h in seg:
        step=4*(g&-g)
        if (r,s)==(0,0):
            check(len(dirs)==1,'Haar at 3 on a single ray')
            prob=[(1,F(1))] if g%3==0 else [(0,F(2,3)),(1,F(1,3))]
        else:
            check(g%3!=0,'no tripling of a constrained input')
            prob=[(int((j*r+k*s)%3==0),F(1))]
        for u in range((j*a+k*b)%step,16,step):
            e=(u&-u).bit_length()-1 if u else 4
            for z,w in prob:
                c=(4*e+2*z+int(t==piv))*54
                val=w*F(step,16*(h-l))
                for v in range(max(-54,l),min(54,h)):
                    acc[c+(v if v>=0 else -1-v)]+=val
    return acc
def rows():
    for geo in sorted({l.rsplit(' ',7)[0] for name in cases for l in original(name)}):
        dirs,seg=geometry(geo)
        triples=any(g%3==0 for j,k,g,t,l,h in seg)
        seen=set()
        for (a,b),(r,s),piv in product(line(4),[(0,0)] if triples else line(3),range(-1,len(dirs))):
            v=row(geo,a,b,r,s,piv)
            h=frozenset(v.items())
            if h in seen:continue
            seen.add(h)
            yield (geo,a,b,r,s,piv),v
scale=10**8
