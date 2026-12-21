from fractions import Fraction as F
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
native = next(p for p in (root.parent.parent, root.parent / "repo_ref/native")
              if (p / "oracle.py").is_file())
sys.path.insert(0, str(native))
from oracle import verify_lp_dual_exact


def check(test):
    if not test:
        raise ValueError("certificate failed")


def penalty(j):
    return (j - 1) * (j - 4) + 2 if j >= 5 else 0


# Exhaust the exceptional endpoint range. For D>=3 the charge is
# nonpositive. For D<=2 and max>=7 both endpoints belong to H.
for i in range(1, 7):
    check(penalty(i) == (i - 1)*(i - 4) + 2*int(i not in (1, 4)))
    for j in range(1, 7):
        d = abs(i-j)
        check(d*(3-d) <= 2*(int(i not in (1, 4))+int(j not in (1, 4))))

# Variables E D, E D^2, sum of H probabilities.
u = F(1, 3)
matrix = [[1, 0, 0], [0, -1, 0], [-3, 1, 2]]
rhs = [2*u-2*u*u, -2*u, 0]
cost = [0, 0, 1]
dual = [F(3, 2), F(1, 2), F(1, 2)]
check(verify_lp_dual_exact(matrix, rhs, cost, dual) == F(1, 3))
try:
    verify_lp_dual_exact(matrix, rhs, cost, [2, 1, 1])
except ValueError:
    pass
else:
    raise ValueError("bad dual accepted")

# Four distinct nodes suffice for polynomials of degree at most three.
for y in (0, u, F(1, 2), 1):
    check(2*y-3*y*y == u-3*(y-u)**2)
    check(2*y-3*y*y-2*u == -3*(y-u)**2-u)
    m = 2-y
    check(m*m-4*m+4 == y*y)
    if y == F(1, 2):
        check((1-y)*y*y+(1-2*y)*u == F(1, 8))
print("PASS endpoint charges, exact dual, negative control and polynomial identities")
