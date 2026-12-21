"""Direct cap for the next power of 2, tail and even contribution."""

from fractions import Fraction as F

from core import B, D, U
from shifts.lifts import _joint

assert __debug__
Q = F(293, 1000)
actual = _joint(2, 0, D, D, B, False, 0)
assert actual < Q
print("Direct q_2 < .293 via", actual)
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
assert F(6315, U) + tail + extra * Q * Q / 4 < F(10800, U)
print("Odd tail < .001025. Total excess after .045 per low speed < .0108.")
