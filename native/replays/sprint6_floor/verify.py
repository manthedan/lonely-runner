"""Finite controls for the transfer of the unit-mean argument to two sparse test families."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import oracle

def need(ok,*detail):
    if not ok:
        raise ValueError(detail)

def tests():
    for fun,expected in [
        (oracle.unit_mean_prices,((546092,486292),527240)),
        (oracle.unit_mean_slots,(76,20,63,927,5392,237)),
        (oracle.unit_charges,(97,25,7376,83)),
        (oracle.unit_geometry,(2680,2493,5173,258,2461))]:
        result=fun()
        need(result==expected,fun.__name__,result)
        print(fun.__name__,result)
    m=F(5,12)
    ratio=(48*(m/F(546,1000))**40+(m/F(486,1000))**40/2)*180/m
    need(ratio<1)
    print('Upper comparison in millionths at 23/8',int(ratio*10**6)+1)

def actual():
    ordin=shift=rel=0
    for C in [F(9,4),F(7,3),F(12,5),F(5,2),F(23,8),F(291,100)]:
        for n in [22,36,51,72,91,120]:
            H=int(C*n)
            for h in range(1,n):
                if 3*h>=(3-C)*n:
                    continue
                for a in range(h):
                    if gcd(a,h)!=1:
                        continue
                    den=3*n*h
                    num=3*n*a+1
                    hit=[v for v in range(1,H+1) if n*min(num*v%den,(-num*v)%den)<den]
                    need(hit==[h,2*h],C,n,h,a,hit)
                    shift+=1
                for q in range(H+2*h+1,3*n):
                    if gcd(q,h)!=1:
                        continue
                    a=pow(h,-1,q)
                    got=[v for v in range(1,H+1) if n*min(a*v%q,(-a*v)%q)<=q]
                    need(got==[h,2*h],n,h,q,got)
                    ordin+=1
            for q in range(n+1,2*n,1):
                if q%2==0 or 3*(2*n-q)>=(3-C)*n:
                    continue
                for h in range(1,2*n-q):
                    if gcd(q,h)>1:
                        continue
                    for y,v in [(q,h),(q,2*h),(q+h,h),(q-h,h)]:
                        a=pow(v,-1,y)
                        got=[u for u in range(1,H+1) if n*min(a*u%y,(-a*u)%y)<=y]
                        exp=[u for u in sorted({v,y-v,y,y+v}) if u<=H]
                        need(got==exp,C,n,q,h,y,v,got,exp)
                        rel+=1
                    if h%2:
                        x=(q-h)//2
                        need(3*x>H and 3*(x+h)>H and x+h<n and q+x>H)
    print('Pure ordinary',ordin,'pure third shift',shift,'signed slots',rel)
tests()
actual()
print('PASS finite unit means')
