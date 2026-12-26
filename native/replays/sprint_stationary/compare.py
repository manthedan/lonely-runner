"""Exact scalar endpoint checks for the prior implication and the four-window argument."""
from fractions import Fraction as F


def require(ok):
    if not ok:
        raise ArithmeticError('inequality failed')


for u in (F(0),F(1,3)):
    e=F(7,9)-u
    w=2*u+F(1,160)
    require(e+w+max(e,w)<2)
    require(min(1-w/2,2-2*w)>e)
print('prior-implication affine endpoints checked')
