import ast, math
from fractions import Fraction as F
from itertools import product
from pathlib import Path
def check(ok,msg='failure'):
    if not ok: raise ValueError(msg)
def ast_check():
    paths=[Path('w33b_audit'),Path('w33b_audit/w31a_audit/wave31a_fable'),Path('w33b_audit/w31b_audit'),Path('w34b_replay')]
    files=[p for root in paths for p in root.glob('verify*.py')]+[Path('audit.py'),Path('joint.py'),Path('witness_check.py')]
    for p in files:
        tree=ast.parse(p.read_text())
        for n in ast.walk(tree):
            check(not isinstance(n,ast.Assert),p)
            if isinstance(n,ast.Constant): check(type(n.value).__name__ not in ("float","complex"),p)
            if isinstance(n,ast.Name):check(n.id not in ('float','complex'),p)
    print('AST',len(files),'verifiers: zero assert, float/complex literals or constructors')
def margins():
    # Worst bounds for 0<delta<=1/10, d<=51/200; s0-s in [delta/20,delta/10] in abs value.
    d,delta,C=F(51,200),F(1,10),F(9,4)
    check(3/(2+d)>F(5,4))
    check(F(1,2)/(1+delta)>F(1,10)) # 1/2 - s >= delta/(2(1+delta))
    check((1-d)/(1+delta)-F(1,5)>F(2,5))
    check(4-C/2>2+d+F(1,2))
    check(4-3*F(7,24)>C)
    check(3-(d/F(5,3)+delta/10)*C>2+d+F(1,4))
    check(F(7,24)<F(3,8) and C+2*F(7,24)<3)
    check(C*d/(1-d)<F(4,5) and 2*(2-d)>C)
    # Verify finite lift alternatives at both sides of 1/4. All units h independent of V.
    cnt=0
    for n in range(20,141):
        for D in range(1,51*n//200+1,2):
            q=2*n+D
            for h in range(1,(q+1)//2):
                if math.gcd(h,q)>1:continue
                for v in (2*h,2*h-q,2*h+q,2*h-2*q):
                    if abs(v)*4>9*n:continue
                    if abs(v)>D and not any(w*v<0 and abs(w)*4<=9*n and (e*n-q)*abs(v)<=D*abs(w) for e in (3,4,5) for w in (e*h+k*q for k in range(-4,3))):continue
                    check((v==2*h and h<=D) or (v==2*h-q and (-v<=D or n-D<=h<=3*n//4)),(n,D,h,v))
                    cnt+=1
    print('uniform margins and finite outward lift classification',cnt)
def locally():
    cnt=refined=0
    for x in product(range(2),repeat=3):
        if min(x[0]+x[1],x[1]+x[2])==0:continue
        for p in product(range(2),repeat=3):
            # independent raw z counts including optional unforced hits, not using simplified price
            vals=[]
            for more in product(range(3),repeat=3):
                z=[a+b+c for a,b,c in zip(x,p,more)]
                B=[max(0,t-1) for t in z]
                R=[B[j]-(z[j-1]==0) for j in (1,2)]
                if min(R)<0:continue
                check(1-x[0]+B[0]+sum(R)>=p[0]+p[1]*p[2],(x,p,z))
                check(sum(R)>=math.prod(p),(x,p,z))
                check(B[0]+R[0]>=p[0]*p[1],(x,p,z))
                vals.append(sum(R));refined+=1
            check(vals)
            cnt+=1
    check(cnt==40)
    print('40 cases incl.',refined,'admissible raw z refinements')
def slots():
    # exact integer intervals, test disjoint paid slots, including reflected labels
    for n in (2520,11880,83160):
        for D in {1,n//255,n//78,n//51,n//45-1,n//45,n//21-1,n//21,n//20,n//9,n//9+1,n//4}:
            L=n//3+D; Q=2*n+D
            used=set()
            def pay(u):
                check((u%2==0 and u<=2*D) or (u%4==0 and 2*D<u<=L),u)
                check(u not in used,(n,D,u))
                used.add(u)
            for m in range(1,D+1,2):
                j=1
                while (m<<j)<=D:pay(m<<j);j+=1
                v=m<<j; pay(v)
                if j%2 and 2*v<=L:pay(2*v)
                if j%2==0 and 4*v<=L:pay(2*v);pay(4*v)
            for u in range(4*D+4,L//2+1,4):
                e=(u&-u).bit_length()-1
                if e==2 or e>=4 and e%2==0 and u>8*D:pay(u);pay(2*u)
            check(used.isdisjoint(Q-u for u in used))
            check(len({Q-u for u in used})==len(used))
    print('slot partitions and reflected charges pass')
def products():
    for p in range(3,204,2):
        if any(p%k==0 for k in range(2,math.isqrt(p)+1)):continue
        for q in range(1,p):
            allowed=[{x for x in range(p) if (q-y*x)%p} for y in (1,2,4)]
            check(len(allowed[0]&allowed[1])==p-2)
            check(len(set.intersection(*allowed))==(1 if p==3 else p-3))
        if p>=7:check(p**3*(p-3)-(p-1)**4==p*p*(p-6)+4*p-1>=76)
    check(F(1,3)/F(2,3)**4==F(27,16) and F(2,5)/F(4,5)**4==F(125,128))
    check(F(3,4)*(1-F(1,16)-F(1,36)-F(1,16))==F(61,96))
    print('all residues for odd primes <= 203, exceptional factors, product constants pass')
def algebra():
    # Multiaffine equalities determined by endpoint evaluations on a box.
    for b,r,t,z in product([F(1,9),F(1,4)],*[list(map(F,(0,1)))]*3):
        L=b+F(1,3)
        u=(L/2-4*b)/8; w=(L/2-8*b)/24
        check(48*u==1-21*b and 36*(u+w)==1-27*b)
        gap=b*(1+r)/6-b*(1-r)/2
        check(6*(gap+t*(L/2-b)/3)==b*(4*r-2)+(F(1,3)-b)*t)
        check(3*(gap+t*b/3)==b*(2*r+t-1))
        check(72*(gap+t*b/3+t*(L/4-b)/6)==b*(48*r+15*t-24)+t)
        check(48*(gap+t*b/2+z*u)==z*(1-21*b)-8*b*(2-4*r-3*t))
        check(36*(gap+t*b/2+z*(u+w))==z*(1-27*b)-6*b*(2-4*r-3*t))
        six=b/6+F(1,270)+(b/6-F(1,180))*r+r/180+(F(2,45)-b/6)*t-((b-F(1,6))*(1-r)/2+F(1,36))
        check(six==r*(2*b/3-F(1,12))+t*(F(2,45)-b/6)-b/3+F(8,135))
        if b==F(1,4):check(1080*six==90*r+3*t-26)
    check(64**2+61*64==8000 and 96**2+61*96==15072)
    check(61*21**2+128*21*50-64*50**2>0)
    check(125*21==2625 and 16*128==2048)
    print('all multiaffine budget identities pass, corrected radicals 8000 and 15072')
if __name__=='__main__':
    ast_check();margins();locally();slots();products();algebra()
