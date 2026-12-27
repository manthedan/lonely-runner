"""Small endpoint and frame controls, exact bounding constants and sharp examples."""
import sys
from pathlib import Path
from math import gcd
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import oracle

def need(b,*v):
    if not b:raise ValueError(v)

def constants(A,D,M):
    R=4*(A+1)
    r=F(1,32*R**3)
    B=8192*A*D*M*r.denominator
    N=B*(1+(B-1).bit_length())
    L=N*r//(D*M)
    need(2*A*N<=B**3 and L>=1024*(2*A*N).bit_length())
    need(F(1,6*R*R)-2*R*r>=r)
    need(2*L*(1+L.bit_length())+L+L*(2*A*N).bit_length()<=L*L//8)
for A in (1,2,3,10,100):
    for D in (1,2,32,101,10**6):
        for M in (1,6,30,197,2**20):
            constants(A,D,M)
print('125 sample size and square bounds')

def possible(T,q,h,A):
    x,y=F(h,T),F(q,T)
    # An interior perturbation at the original point goes into each preceding bin.
    e=F(1,10**7)
    xp,yp=x*(1-e)+e*e,y*(1-e)
    if 2*h==q:xp=x*(1-e)-e*e
    need(0<2*xp<yp and F(1,2)<yp<2*A)
    l=0 if q==1 else pow(h,-1,q)
    H=int(A*T)
    truths={v for v in range(1,H+1) if min(v*l%q,-v*l%q)*T<q}
    seen=set()
    for i in range(-2*A,2*A+1):
        if abs(i)>=yp:continue
        for j in range(-3*A,3*A+1):
            w=i*xp+j*yp
            if w<=0 or w>A:continue
            v=i*h+j*q
            need(v in truths,T,h,q,v)
            for D in (1,3,4,7):
                need(-(-w*D//1)==-(-v*D//T) and w*D%1!=0,T,h,q,i,j,w)
            seen.add(v)
    need(seen==truths,T,h,q,seen,truths)

cases=0
for T in [F(5,4),F(3,2),F(2),F(9,4),F(4),F(15,2),F(10),F(83,8)]:
    for A in (1,2,3):
        for q in range(1,2*int(T*A)+1):
            if 2*q<=T:continue
            for h in range(q//2+1):
                if gcd(h,q)!=1:continue
                possible(T,q,h,A)
                cases+=1
print('ordinary inward lists',cases)
frames=0
for b in (F(-5,3),F(2,5)):
    for h in range(-8,9):
        for q in range(2,10):
            if gcd(h,q)>1:continue
            n=7
            l=-pow(h,-1,q)
            t=F(l,q)+b*F(1,n*q)
            for v in range(1,3*n+1):
                i=-l*v+q*round(v*t)
                j=(v-i*h)//q
                need(i*h+j*q==v and (b*F(v,n)-i)*n/q==n*(v*t-round(v*t)))
                frames+=1
print('frame identities',frames)
for n in range(3,17):
    need(oracle.exact_p_N(list(range(1,n)),n)==0 and min(min(v,n-v) for v in range(1,n))==1)
for n,D,M in [(80,40,2),(96,48,3),(114,56,2),(99,44,1)]:
    holes={v for v in range(1,9*n//4+1) if any(i*n<D*v<=j*n and (v-a)%M==0 for i,j,a in [(D-5,D-4,0),(D-2,D-1,1),(2*D-7,2*D-5,1)])}
    V=sorted(set(range(1,9*n//4+1))-holes)
    p=oracle.exact_p_N(V,n)
    need(0<p and p*D**3*M**2<1000)
    print('sharp',n,D,M,p,'scaled',p*D**3*M**2)
print('MESH CONTROLS PASSED')
