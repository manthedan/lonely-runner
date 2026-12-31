"""Supplement to Sprint 5 reflection. Integer upper iteration with odd failures."""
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
        W,Z=5*scale//12+1,scale//3+1
        for count in range(1,81):
            W,Z=step(j,W,Z)
            if 100*(W-j*10000)<=9*scale and 16*Z<=scale:
                break
        print(j,count,W,Z,W-j*10000)
        need(100*(W-j*10000)<=9*scale and 16*Z<=scale,j)
        finals.append(count)
    print('iterations',sum(finals),'maximum',max(finals))
    need(F(43,90)+F(1,6)<F(2,3))
    need(F(405,5329)<F(1,12))
    need(F(1,12)+F(16,15)*F(1,4)<1)


def check_rows():
    seen=0
    for n in range(4,125):
        H=9*n//4
        for x in range(3*n//8+1,(n+1)//2):
            if x%2==0:continue
            for h in range(2*n+1,3*n-2*x):
                if gcd(x,h)!=1:continue
                q=h+2*x
                for a,d,strict in ((pow(x,-1,q),q,False),(3*n*pow(-h,-1,x)+1,3*n*x,True)):
                    hit={v for v in range(1,H+1) if n*min(a*v%d,-a*v%d)<d+int(not strict)}
                    need(hit=={x,2*x,h},n,x,h,hit)
                seen+=1
    print('odd pairs forced on both families',seen)
    for p in (3,5,7,11,13,17,19):
        z=F(1,p)
        law=(1-2*z,z,z,0)
        ind=((1-z)**2,z*(1-z),z*(1-z),z*z)
        need(law[1]+law[3]==law[2]+law[3]==z)
        need(sum(F(a*a,b) for a,b in zip(law,ind))==1+F(1,(p-1)**2))


if __name__=='__main__':
    check_rows()
    iterate()
