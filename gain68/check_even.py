"""Direct cap for the next power of 2, tail and even contribution."""

from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

assert __debug__
U = 10**6
D = F(68, 1000)
B = F(81183, U)
MU = 1 + D
assert B - 2 * B * B > D + F(1, U)
data = run_path(str(Path(__file__).with_name("triple") / "data.py"))["TRIPLE"]
(row,) = (row for row in data if row[0] == 2 and row[-5] == 373328)
p, box, *values = row
K, u, d, m, l = [F(i, U) for i in values[-5:]]
W, H, mass = [], [], F(0)
for i in (0, 3, 6):
    w, b, e = [F(z[-1], U) for z in values[i : i + 3]]
    W.append(w)
    H.append(max(0, 2 * b - w, 2 * e - w))
    mass += b + e
assert sum(W) == 1 and K + d + l > m
Q = F(364, 1000)
smallest = 1
for J in (0, D):
    v = D - J
    for C in (0, v, D, D + v):
        charge = D + W[0] * v + H[0] * C + (H[1] + H[2]) * min(D, C)
        for q in (Q, D + B + F(1, 2)):
            a = MU - q
            difference = (
                a
                + q * mass
                + K * (a - D - a * a + max(C - v, 2 * (v - C)))
                - d * a * a
                - m * a * q
                - l * q * q
                - B * B * (max(0, u - d) + K)
                - charge
                - F(7, U)
            )
            assert difference > 0
            smallest = min(smallest, difference)
print("Direct q_2 < .364. Minimum vertex difference", smallest)

c = F(375, 1000)
extra = F(16, 100)
x = F(4, 63)
a = 1 - c * (2 - x)
assert 1 - (c + extra) * (2 - x) < 0
zeta = sum(F(1, i * i) for i in range(1, 101)) + F(1, 101)
assert F(1) / zeta < F("0.608")
tail = (
    F("0.608") * F(8, 9 * 40) * a * a * (1 + 1 / (F("0.4") - c * x)) / (2 * (2 - 3 * x))
)
assert tail < F(1025, U)
assert F(6315, U) + tail + extra * Q * Q / 4 < F(12700, U)
print("Odd tail < .001025. Total excess after .045 per low speed < .0127.")
