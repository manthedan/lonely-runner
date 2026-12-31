"""Ternary exchange supplement to Sprint 5 reflection."""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod, lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))


def need(ok,*args):
    if not ok:
        raise ValueError(args)


def patterns():
    P=(3,5,7,11,13,17,19)
    vals=[]
    for flags in product((False,True),repeat=len(P)):
        r=prod(F(p,p-1) for p,f in zip(P,flags) if f)
        w=prod(F(1 if f else p-1,p) for p,f in zip(P,flags))
        vals.append((r,w))
    k=F(162,125)/sum(w*r for r,w in vals)
    need(k==F(21218402304,20990850545))
    return vals,k


def iterate():
    vals,k=patterns()
    A=lcm(*(r.denominator for r,w in vals))
    B=lcm(*(w.denominator for r,w in vals))
    pats=[(int(r*A),int(w*B)) for r,w in vals]
    scale=1024*10000
    base=scale*A*24
    b=k.denominator
    tau=k.numerator-b
    D=base*b
    den=12*D*B
    need(den%2048==0)
    def upper(n):
        return -((-n*scale)//den)
    def step(j,W,Z):
        bot=j*10000
        top=bot+10000
        n0=max(0,W-bot)
        fw=gw=fz=gz=0
        for c,mass in pats:
            v=n0*c*24
            y=6*v*tau
            H=max(0,6*v-2*base)
            Hp=base//8+min(5*base//24,max(0,2*v-2*base//3))+min(2*base//3,max(0,4*v-4*base//3))
            h=min(D,H*b+y)
            hp=min(D,Hp*b+y)
            for wcount in (True,False):
                u=(Z+top if wcount else Z)*c*24
                L=min(D,4*u*k.numerator)
                x=y+12*u*tau
                U=H+max(0,12*u-3*base)
                Up=U+min(base//8,max(0,9*base//8-4*u))
                f=L+min(D,U*b+x)
                g=L+min(D,Up*b+x)
                if wcount:
                    fw+=mass*(h+2*f)
                    gw+=mass*(hp+2*g)
                else:
                    fz+=mass*(2*h+f)
                    gz+=mass*(2*hp+g)
        return upper(min(gw,fw+(j+1)*(den//1024))),upper(min(gz,fz+(j+1)*(den//2048)))
    print('j, rounds, W, Z, W minus lower endpoint. Scale',scale)
    finals=[]
    for j in range(64):
        W,Z=scale//3+1+(j+1)*10000,scale//3+1+(-(-scale//108))
        for count in range(1,81):
            W,Z=step(j,W,Z)
            W+=-(-scale//216)
            Z+=-(-scale//108)
            if 100*(W-j*10000)<=11*scale and 25*Z<=2*scale:
                break
        print(j,count,W,Z,W-j*10000)
        need(100*(W-j*10000)<=11*scale and 25*Z<=2*scale,j)
        finals.append(count)
    print('iterations',sum(finals),'maximum',max(finals))
    def price(c,mass,bound):
        return mass*F(1,5)*bound*c*c/F(1-c*bound)**2
    h=price(3,F(1,4),F(11,100))
    z=F(13,30)+price(4,F(1,8),F(2,25))+F(1,6)
    w=F(13,15)+price(F(16,3),F(1,4),F(2,25))
    need(h<F(1,8) and z<F(3,4) and w<F(5,4))
    need(F(1,8)+F(5,4)*F(1,2)<1)
    print('terminal coefficients',h,z,w)


def exchange():
    for d in range(2,15):
        root=1+max(0,(d-1)//2)
        # Source first two positions missing, no further adjacent omissions.
        words=[a for a in range(1<<d) if a&3==3 and (a&(a>>1))==1]
        excess=max(a.bit_count() for a in words)-root
        need(excess==int(d%2==0),d,excess)
        if d%2==0:
            dst=d-1
            eligible=1+max(0,(dst-1)//2)
            mx=max(a.bit_count() for a in range(1<<dst) if not (a&1 or a&(a>>1)))
            need(eligible-mx==1)
    for x in (F(1,2),F(2,3)):
        need(F(2,3)*3*x*F(1,4)<=1-x)
        need(F(2,3)*3*x*F(1,4)<=F(1,3))
    need(F(1,6)*F(1,3)*F(1,12)==F(1,216))
    need(F(1,6)*F(1,3)*F(1,6)==F(1,108))
    print('chain exchange d=2..14, mark and density endpoints passed')


if __name__=='__main__':
    exchange()
    iterate()
