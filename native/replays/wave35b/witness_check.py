from fractions import Fraction as F
from math import gcd
from functools import cache
def check(c):
    if not c:raise ValueError('witness')
@cache
def paths(k):
    if k==0:return ((),)
    return tuple(w+(bit,) for w in paths(k-1) for bit in (0,1) if bit or not w or w[-1])
# brute force a certificate for each distinct pattern of high indicators
@cache
def minima(k,tags,a):
    # k is index of the first even slot above b, length includes v0
    costs=[]
    for bits in paths(len(tags)+1):
        left=a*bits[0]+sum(u*c for u,c in zip(bits[1:],tags))
        right=sum(bits[1:k])
        if k<=len(tags):right+=bits[k]*tags[k-1]
        if k+1<=len(tags):
            check(k+1==len(tags))
            right+=tags[k]*(bits[k+1] if bits[k] else tags[k-1])
        costs.append((right,left))
    return min(costs)
def run(M,phi,want):
    # m>b can have one even slot, v1>2b uncharged by R
    a,b,L=F(1,3),F(1,4),F(7,12)
    right=-b*(1-F(phi,M))/2
    left=-a/2
    for j in range(15):
        cuts=[b/2**j,L/2**(j+1),2*b/2**j]
        if j==0:cuts.insert(2,a)
        for low,high in zip(cuts,cuts[1:]):
            K=j+int(high<=L/2**(j+1))
            for m in range(M):
                tags=tuple(int(gcd(1+(m<<i),M)==1) for i in range(1,K+1))
                if j==0:r,l=0,min(int(high<=a),sum(tags))
                else:r,l=minima(j,tags,int(high<=a))
                right+=r*(high-low)/(2*M)
                left+=l*(high-low)/(2*M)
    tail=F(9,65536)
    check((right+tail,left+tail)==want)
    print(M,'brute simultaneous upper bounds',right+tail,left+tail)
run(165,80,(F(-3731,21626880),F(-1067243,14417920)))
run(105,48,(F(-1997,393216),F(-2109193,27525120)))
