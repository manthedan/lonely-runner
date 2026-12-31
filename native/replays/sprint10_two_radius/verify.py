"""Exact finite checks for sprint10_two_radius: the sprint review script (round4/recover/verify.py),
followed by the endpoint sweeps of closed_sets.py. No limiting inference."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import exact_p_N, exact_L, exact_k_eff, euler_phi as phi

def check(ok, *data):
    if not ok:
        raise ValueError(data)

def controls():
    for n, vs, target in [(5, (1,3,4,7), F(1,5))] + [
        (n, list(range(1, size+1)), F(1,size+1))
        for n in (5,8,13) for size in (n-1,n)]:
        check(exact_p_N(vs,n)==0 and exact_L(vs)[0]==target,n,vs)
        # Union equals the mean of the merged count iff the double length is zero.
        check(1-exact_p_N(vs,4*n)==F(exact_k_eff(vs),2*n),n,vs)
        print("zero strict length and quarter doubles", n, tuple(vs), "clearance", target)
    for n in (20,40,60):
        vs=list(range(1,n//2+1))+list(range(n+1,3*n//2))
        check(len(vs)==n-1 and 1-exact_p_N(vs,4*n)==F(exact_k_eff(vs),2*n))
        # q in (4N/5,9N/10), all z in (1/64,1/32) miss.
        miss=sum(F(phi(q),64*n*q) for q in range(1,n) if 4*n<5*q and 10*q<9*n)
        check(exact_p_N(vs,n)>=miss>0)
        holes=[q for q in range(1,n) if n<10*q<9*n and abs(10*q-5*n)>n]
        short=[j for j in range(1,n) if j not in holes]
        bound=sum(F(phi(q),20*n*q) for q in holes)
        check(exact_p_N(short,n)>=bound>0)
        print("D alone insufficient and hole test",n,"miss lower bounds",miss,bound)

def scaled_grids():
    # Integrate a periodic union on the slow arcs, then subtract coincident centers.
    for n in (6,8,12):
        m=n//2
        for scale in (n*lcm(*range(1,m+1)), n**4):
            slow=list(range(1,m+1))
            fast=list(range(1,m))
            arcs=[]
            for j in fast:
                for a in range(j+1):
                    if gcd(a,j)==1:
                        arcs.append((max(0,F(4*n*a-1,4*n*j)),min(1,F(4*n*a+1,4*n*j))))
            mean=sum(b-a for a,b in arcs)
            def area(x):
                t=x//1
                return t*mean+sum(max(0,min(b,x-t)-a) for a,b in arcs)
            joint=common=F(0)
            for i in slow:
                for a in range(i):
                    if gcd(i,a)!=1:
                        continue
                    center=F(scale*a,i)
                    width=F(scale,4*n*i)
                    joint+=F(area(center+width)-area(center-width),scale)
                    j=center.denominator
                    if j<m:
                        common+=F(1,2*n*scale*j)
            check(joint>common>0)
            if n<=8 or scale<1000:
                union=1-exact_p_N(slow+[j*scale for j in fast],4*n)
                check(joint==1-exact_p_N(slow,4*n)+mean-union,n,scale)
            print("scaled grids",n,scale,"quarter D",joint-common)

def pair_check():
    count=0
    for n in (5,8,13,29):
        for i in (1,2,n-1,n,n+1):
            for j in (4*n-i-1,4*n-i,4*n-i+1,4*n-i+2,8*n+1):
                for g in (1,3):
                    a,b=i//gcd(i,j),j//gcd(i,j)
                    common=F(1,2*n*max(a,b))
                    direct=F(1,n)-1+exact_p_N([g*i,g*j],4*n)-common
                    mesh=2*sum(min(common,F(a+b-4*n*h,4*n*a*b)) for h in range(1,(a+b-1)//(4*n)+1))
                    check(direct==mesh and 0<=mesh<=F(1,4*n*n),n,i,j,g)
                    if (i,j)==(1,4*n):
                        check(n*n*direct==F(1,8))
                    count+=1
    print("pair integrals",count,"N^2 times D on (1,4N)", F(1,8))

def lifts():
    # eta=1/64, delta=1/5, C=3, P=5. Integrate all z via an integer
    # antiderivative on a circle of period 64*N*b*q. The window spans u ticks.
    counts=Counter()
    for q,n in ((7,8),(11,13),(13,15),(17,20),(19,22),(77,91),(121,143)):
        check(4*n<5*q and 10*q<9*n and 4*phi(q)>3*q and gcd(q,30)==1)
        for b in (1,2,3,5,6,7,10,11,14,17,30,35,49,77,121,210):
            if q>=77 and b>35:
                continue
            G=b*6
            A=[a for a in range(G*q) if gcd(a,q*gcd(G,30))==1]
            M=gcd(30,b)
            beta=F(phi(M),M)
            divisors=prod(2 for p in (2,3,5) if M%p==0)
            period=64*n*b*q
            half=64*b*q
            def primitive(x):
                j,t=divmod(x+half,period)
                return 2*half*j+min(t,2*half)
            for u in sorted({1,q,2*q,3*n,2*n+1,40*q,64*q,201*n+1,
                             131*q,997*q+1,q*(2**509+1),10**220+3}):
                if gcd(u,b)>1:
                    continue
                e=gcd(u,q)
                kernel=Counter((-u*a)%(b*q) for a in A)
                check(all(r%e==0 and gcd(r,M)==1 for r in kernel))
                check(max(kernel.values())*b*phi(q)*beta<=e*len(A))
                total=central=0
                for a in A:
                    start=64*n*u*a
                    total+=primitive(start+2*u)-primitive(start+u)
                    if start%period==0:
                        central+=max(0,min(half,2*u)-u)
                expected=F(max(0,min(half,2*u)-u),b*u) if u%q==0 and gcd(b,30*q)==1 else 0
                check(F(central,u*len(A))==expected)
                non=F(total-central,u*len(A))
                check(0<=non<=1 and total<=u*len(A))
                if b==1 and u<=3*n:
                    check(non==0)
                if e==1:
                    check(non<=F(2,phi(q))<=F(4,n))
                # Layer-cake upper bound for the optional simplification.
                bound=F(2*q,n*phi(q))+F(e*divisors,b*phi(q)*beta)*min(1,F(128*b*q,u))
                check(non<=bound,n,q,b,u,non,bound)
                counts["rows"]+=1
                counts["lifts"]+=len(A)
                counts["shared-prime rows"]+=int(gcd(q,b)>1)
                counts["central b>1"]+=int(central>0 and b>1)
                if non>0:
                    k="e=1" if e==1 else ("small e>1" if n*e*e<=max(2*n,b*n,u) else "large e")
                    counts[k]+=1
    check(all(counts[k]>0 for k in ("shared-prime rows","central b>1","small e>1","large e","e=1")))
    print("integrated lift controls",sorted(counts.items()))

def grid_forcing():
    good=half_tail=0
    # c=1/m, alpha=1/16, delta=1/5 and no cap imposed on G.
    for q,n in ((11,13),(17,20),(19,22)):
        for m in (2,4,5,7):
            L=lcm(*range(1,2*m+1))
            G=q*10**60+1
            for k in range(1,65):
                d=G*k//gcd(G*k,L)
                for i in range(1,12*n+1):
                    if gcd(i,q)>1 or 16*(k*q+i)>17*m*n*gcd(i,k*q):
                        continue
                    good+=1
                    check(G*i%d==0 and G*i<=2*m*L*n*d)
                    if m==2:
                        if i%k==0:
                            check(40*i<=53*k*n)
                        else:
                            half_tail+=1
                            check(k==2*gcd(i,k) and 80*i<=21*k*n)
    check(half_tail>0)
    print("denominator clearing",good,"half-branch exceptions",half_tail)
    n=3300
    orders=[q for q in range(6931,7260) if phi(q)==q-1]
    check(lcm(*range(1,9))*8==6720 and len(orders)>2)
    count=0
    for q,r in combinations(orders,2):
        for a in (1,2,3,5,17,60,600,3000):
            for b in (1,2,3,5,17,60,600,3000):
                check(max(a*q,b*r)<=6720*n and gcd(a*q,b*r)==gcd(a,b))
                check(8*(a*q+b*r)>33*n*gcd(a,b))
                count+=1
    print("upper orders",len(orders),"violations with alpha=1/32",count)

controls()
scaled_grids()
pair_check()
lifts()
grid_forcing()

import closed_sets
closed_sets.main()

print('Established: on the listed finite cases, the ladder and overfull controls (zero strict length, zero quarter doubles),')
print('the pair overlap bound 1/(4N^2) with N^2 D=1/8 on (1,4N), the residue-count bound (7) and its window cases over all lifts,')
print('the denominator clearing with cap 6720 and its half-radius branch, the forced violations above 2N, and the exact closed')
print('safe sets of matched lists (reduced a/N only when every hole shares a factor with N).')
print('Not established: any limit, the order-sampling tail estimates, the imported repo theorems, or the near-dilates input.')
