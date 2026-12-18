"""Exact thresholds for the weighted and modular arguments."""

from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Assertions required.")

beta = F(677, 250)
rho7 = F(82418, 29689)
rho8 = F(2416, 893)
D = 160
data = {
    6: (59497632593, 19880475308456, 4428487292708, F("2.9815")),
    7: (8900296670665, 3586606202358372, 576095161483666, F("2.8338")),
}
c = {}
cp = {}
cutoff = F("0.4949")
assert 2 * cutoff < F("0.99")
for k, (n, w, m, threshold) in data.items():
    assert w > m and 2 * w > k * D * n // 2 + m
    c[k] = (k * D * n - F(5, 2) * m) / (w - m)
    new = (k * D * n - (2 + cutoff) * m) / (w - m)
    assert c[k] < new < threshold
    cp[k] = threshold
    print("Two omissions", k, "margin", threshold - new)
assert c[6] == F(23023254528755, 7725994007874)
assert c[7] == F(8528094367435635, 3010511040874706)
c[8] = F(1019577625654783815, 372499488388604182)
C = sum(c.values())
b = (5 + C) / 5
assert F("2.709974204") < b < F("2.709974205")
assert C > F("8.5")
assert beta > F("2.707") > rho8 > F(8, 3)
assert F("2.707") + F(1, 2) > F(9, 8) * rho7 and rho7 < 4
assert b - 2 + F(1, 4) < F("0.98")
assert b < c[8] < c[7] < c[6] < 3
assert 6 + c[6] + c[7] - 4 * beta < F("0.981")
assert 5 * (b - beta) < F("0.0099")
assert 6 + sum(cp.values()) - 4 * beta + F("0.00005") < F("0.9834")
for a in (F(0), F("0.01")):
    assert F("0.001") + F("2.707") * a - 2 * max(3 * a - F("0.0166"), 0) > 0
assert F("0.99") * c[8] - b > -F("0.001")
assert F("0.99") * c[7] > b
tau = F("0.0066")
assert -F("0.011") + 3 * tau > F("0.003")
assert -F("0.011") + (C - 13) * F("0.01") + 9 * tau > F("0.003")
W = (10 - F(362880, 156190)) / 2
assert 2 * W > 5 + F("0.859")
gap = beta * W - 10 - (beta - 2 - F("0.2499")) * F("0.859")
assert gap > 0
print("Ten-slot margin", gap)
print("Threshold", beta, "fourth-stage exponent", b)
