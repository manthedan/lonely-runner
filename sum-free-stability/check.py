"""Exact comparisons used in the two papers. Run with python3 -IB check.py."""
from fractions import Fraction as F
from math import factorial

if not __debug__:
    raise RuntimeError("Enable assertions.")


def atan_series(q, n):
    return sum(F((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(n+1))


def cos(x, n):
    return sum((-1)**i*x**(2*i)/factorial(2*i) for i in range(n+1))


def sin(x, n):
    return sum((-1)**i*x**(2*i+1)/factorial(2*i+1) for i in range(n+1))


# Alternating remainders. In the Machin identity pi = 16 atan(1/5) - 4 atan(1/239).
pl, ph = F("3.141592"), F("3.141593")
sl, sh = F("1.73205"), F("1.732051")
assert pl < 16*atan_series(5, 7)-4*atan_series(239, 8)
assert ph > 16*atan_series(5, 8)-4*atan_series(239, 7)
assert sl**2 < 3 < sh**2
eta, t, e, tau = map(F, (".0001", ".00025", ".0004", ".0000001"))
alpha = F(1, 3)-eta
assert (alpha**3-tau)/(alpha*(1-alpha)) > F(".1665")
assert F(".1665")*sl > F(".288")
assert F(1, 3)+sh/(2*pl)+ph**2/(6*13**2)-alpha+F("1.5")*t < F(".286")
for m in (7, 9):
    for shift in (0, 1):
        total = F(0)
        for i in range(m):
            u = F(2*i+shift, m)
            x = ph*min(u, 2-u)
            total += max(F(0), F(1, 2)-cos(x, 9))
        assert total/m < F(".615")
assert F(".615")-alpha+F("1.5")*t < F(".286")
assert F(2, 3)/(alpha*(1-alpha)) < F("3.1")
print("Sector bounds and four small grids verified")

# Section 5. Numbers here and in the error terms are normalized by w.
for theta, u, n in ((F(1, 3), F(".0027"), F(".00245")),
                    (F(-1, 3), F(".002"), F(".00265")),
                    (F(1), F(".0009"), F(".00065"))):
    assert 2*(t+2*n+u)+e-max(F(0), theta*u) <= F(".0155")
    assert 6*t+12*n+6*u < F(".06")
assert 2*(e+2*t+2*(e+2*t))+e+t <= F(".0155")
assert 4-F(12, 21)-6*e-12*t-12*(e+2*t) > F(10, 3)
for m in (9, 15):
    for j in range(1, (m-3)//6+1):
        M = F(6*j, m)
        if 5*M >= 4-F(12, m)-6*e-12*t-12*(e+2*t):
            assert M >= F(2, 3)

# Section 6. Use degree ten lower bounds on the cosines at the vertices.
u = F(".0027")
assert (sh/2+ph*u/6)/(pl-ph**3*u**2/6) < F(".2762")
assert sh/(2*pl) < F(".276")
vertices = [(F(".788"), F(0), ".1235"), (F(".788"), F(".212"), ".1197"),
            (F(1), F(0), ".1249"), (F(1), F(".265"), ".1218"),
            (F(2, 3), F(0), ".115")]


def lower(x):
    return cos(ph*x/6, 5)


for M, v, bound in vertices:
    assert M/3*lower(1+M)*lower(1+v)*lower(M-v) > F(bound)
assert cos(pl*F(5, 3)/6, 6)*cos(pl/6, 6) < F(".6")
assert ph*F(".265")/3 < F(".278")
assert sin(F(".278"), 4)/cos(F(".278"), 5) < F(".286")
assert cos(pl*(1+F(".788")/2)/3, 6) < F(".14")
assert cos(ph*(1+F("1.265")/2)/3, 5) > -F(".14")
assert (F("1.14")*F(".286")+1)/(sl/2) < F("1.55")
assert sin(ph/9, 4)/cos(ph/9, 5) < F(".365")
assert cos(pl*F(4, 3)/3, 6) < F(".18")
assert (F("1.18")*F(".365")+1)/(sl/2) < F("1.7")
for slope, neg, pos in (("1.55", ".85", "1.85"), ("1.7", "1", "2")):
    assert F(1, 2)-F(slope)*sh/2 > -F(neg)
    assert 1+F(slope)**2 < F(pos)**2
rhs_a = (F(".2762")+e/2+F("1.85")*F(".00295")+F(".85")*F(".00265")
         -F(".119")+F("1.2")*(e+t))
rhs_b = F(".276")+(e+t)/2+2*t+F(".0009")-F(".115")+F("1.2")*(2*e+3*t)
assert max(rhs_a, rhs_b) < F(".1665")
assert F(".099")*(F("1.4025")-1-F(1, 3)) > F(".001")
assert e+t+2*tau/(F(".099")*F(".01")) < F(".001")
print("Five harmonic vertices and the endpoint comparison verified")

# Companion estimate, Sections 5 through 7.
assert 3/F(".9")*30*(1+(F(100, 3)+F(3, 2))/40)**2 < 352
assert F("2.3") < 7*F(".3297")
assert (1-F(".334"))/3-F(".03")*F(".334") > F(".21")
assert F("2.3") < 11*F(".21")
assert F("38.5")*F("48.4")+352 < 2216
assert F("24.5")*F("48.4")+352 < 1538
assert 42**2*F("38.5") < 261**2
assert (1+F(1538, 49))*F("3e-9") < F("1e-7")
assert 3163**2 > 10**7 and 31622**2 < 10**9
v = 10000+F(261*3163, 7)
assert v < 150000 and v < 3*7*31622
assert (1+F(2216, 49))*F(".01") < (1-v/(3*7*31622))**2
print("Collision and prime-index constants verified")
