"""Independent rational certificates for the Wave 41A replacement steps."""
from fractions import Fraction as F


def check(condition, label):
    if not condition:
        raise ValueError(label)


for d, h in ((10000, 7), (100000, 8)):
    J = 10**d
    l = 10**h * J
    check(10**(10**(h-2)//3) > 400*J**2*l, "height endpoint")
    check(l > 100*J and l > 10000, "derivatives")
    check(3*(100*d+100+10*(d+h)) < l//1000, "uniform envelope")
    r = (1+2*J*(J-1))*l
    check(r+3 <= 2*J**2*l and 100*(r+3) < 400*J**2*l, "pivot gap")
    check(100*r*(r+1)+2*r*r < 500*J**4*l*l, "lattice")
    check(1+(J*l+2)//3+(J+4)//5+1 <= J*l, "two phase rounds")
    check(6*J <= J**2 and 8-2 == 6 and 8-3 == 5, "core")
    check(5*((J+4)//5+1)>J, "fresh X")
    check(20*l < 4*J*l*l and 2*J*l*l < 4*J*l*l, "flat cap")
    # Normalize by B. Envelope gives log(1000nr)+12Jl^2 < B/2.
    check(12*J*l*l+10*l < l**10, "small log terms")
    check(2+F(1,2)-10 <= -7 and 1-40 < -8, "boundary and tail")
    check(50-10 == 40 and F(1,2)-7 < -6, "T cancels and L fits")
    check(24 < 1000 and 8*4 < 1000 and 4*10 < 1000, "prefactors")
    # Worst endpoint n=10 for decreasing normalized Fejer errors.
    check(F(1,2)+F(2,100) < 1 and F(2,10**11)<F(1,2), "minorant")
    check(F(1,2)+F(2,100)*(F(2,10)+F(1,10**9)) < 1, "majorant")
    check(48+F(1,2)+1+F(1,2)<51 and 51*F(401,100)<205, "edges")
    check(12*10**300*J**2*l < l**10, "presentation")
    check(F(211,204)>1, "line cap")
    g = F(1,J)
    p = F(1,10**1000)
    check(F(1,10**600)-g >= p and 3*g**2 < g, "anchor")
    check(48+F(96,10)+F(64,100) <= 64, "large height")
    check(8**3*3*(1+6*16)+64 < 200000, "packing")
    check(102*5*2+1010 < 10000 and 7*200000+10000 < 2000000, "moments")
    K = 10**(d//3)
    e = F(1000,K)
    check(K**3*10 == J and 8+2000000*g < 20, "third")
    check(3*F(9,10)*F(8,10)>1 and 20>=3*6, "truncation")
    loss = 205*g*(K*K+20)+F(60,K)
    check(loss+2000000*g < e and 208*g+F(40,K**3)<e, "errors")
    check(1-2*e/p >= F(99,100) and 16+3*e<17, "Cauchy")
    check((F(99,100)**2-e/p)**2 > 17*(F(1,100)+3*e/p**2), "gap")
    check(32+10+1<100 and 5*e+12*g<=9*e, "cubic errors")
    check(100*(116+9)==12500 and 1250000*e/p**3 < F(1,10**323), "square")
    z = F(1,10**161)
    check(z+3*g<2*z and 8*z+60*e<F(1,10**160), "last cubic")
    raw = 10*z+61*e+loss+2*g
    check(raw<F(1,10**159) and raw+4*g<F(1,10**12), "displacement")

# Interpolation through seven points proves identities of degree at most six.
for u in range(7):
    a = u-1
    c = [-u**4,u**4,2*a*a-2*a*u*u,a*a]
    check(sum(v*u**i for i,v in enumerate(c)) == -a*(2-u)*u*u, "expectation")
    check(u*u-(u**3-2*u*u+2*u)==u*a*(2-u), "complement")
    check(u**3-6*u*u+16*u-16==(u-2)*(u*u-4*u+8), "last expectation")
    for x in range(4):
        b = [1,x,x*(x-1),x*(x-1)*(x-2)]
        check(sum(i*j for i,j in zip(c,b))==(x-1)*(a*x-u*u)**2, "conditional")
        check(2*x-2*b[2]+b[3]==x*(x-2)*(x-3), "outside")
        check(-16+16*x-6*b[2]+b[3]==(x-1)*(x-4)**2, "last")
        check(max(x-1,0)*x*x==b[3]+2*b[2], "Cauchy identity")

# Character orthogonality via exact geometric-sum cancellation modulo X^q-1.
for q in range(2,32):
    for shift in range(q):
        powers = [(shift*i)%q for i in range(q)]
        check(sorted(powers)==sorted((k+shift)%q for k in powers), "telescoping")
        check((len(set(powers))==1)==(shift==0), "constant character")
eps = F(1,(2*10**6)**10)
check(eps < F(1,10**63) and 10**72/eps**18 > 10**1206, "restricted barrier")
print("Wave 41A exact certificates passed")
