"""Exact companion checks for wave61f."""
import json
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent


def check(ok, label):
    if not ok:
        raise ValueError(label)


def cards(root):
    rows = (root / "delta_claims.jsonl").read_text().splitlines()
    result = {c["id"]: c for c in map(json.loads, rows)}
    check(len(result) == len(rows), "duplicate claim")
    return result


current = cards(HERE)
expected = {
    "THM_W41B_LINEAR",
    "THM_W41B_HEIGHT",
    "THM_W41B_TRIPLES",
    "THM_W41B_SIEVE",
    "BARRIER_W41B_MOMENTS",
    "THM_W41B_ENERGY",
    "THM_W45D_SPARSE",
    "THM_W42B_UNIFORM",
    "THM_W42B_DENSE",
    "THM_W42B_COVER",
    "THM_W42B_PRODUCT",
    "BARRIER_W42B_GRID",
    "THM_W41D_VOID",
    "THM_W41D_EXCESS",
    "THM_W41D_DIL_BOUND",
    "THM_W32A_FIRST",
    "THM_W32A_STRIP",
    "THM_W32A_SPLIT",
    "THM_W32A_BAND",
    "THM_W32A_JITTER",
    "BARRIER_W32A_MOMENTS",
    "THM_W23B_MU_STAR_GT_3Q",
    "THM_W29B_CE_EXACT_FORM",
    "THM_W37A_CUBIC",
    "THM_W37A_SHORT_TRIPLES",
    "THM_W37A_QUADRATIC_FAMILY",
    "THM_VOLUME_ANCHOR",
    "THM_DISPLACEMENT",
}
check(current.keys() == expected and len(expected) == 28, "second opinion scope")
check(all(c["status"] == "DOUBLE_AUDITED" for c in current.values()), "status")

# Wave 41B lower bound used in the sparse shift argument.
base = F(4, 3) - 31*F(362, 72000)
loss = 24*(F(801, 800)**3*F(31, 30)-1)
target = 60*F(7, 2000)
s = F(1, 5)
check(112-288*s > 0 and -20+112*s-144*s*s < 0 and
      base-loss > target, "N=k+1")
for k in range(58, 65):
    ratio = F((k-1)*(k-2), k*k) if k < 64 else 1
    check(base-loss*ratio-F(4, k)-F(48, k*k) > target, "N=k")
check(F(7, 2000)-F(1, 300)-F(2, 30000) > F(1, 12000), "tent gap")

h = F(23, 250)
check(2*h < F(19, 100) < F(1, 5) < 3*h < 4*h < F(41, 100), "shell")
gamma = F(607928, 10**6)
check(gamma*(sum(F(1, j*j) for j in range(1, 2001))+F(1, 2001)) > 1, "tail")
m = F(16049, 10000)
check(F(41, 100)*m+F(132761, 10**6)*m*m < 1, "dilation")
check(F(2, 20) == F(1, 10) < 1, "displacement after scaling by v")
print("PASS wave61f", len(current), "cards")
