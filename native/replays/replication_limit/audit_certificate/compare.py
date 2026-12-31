"""Optional cross-check of the frozen binary subdivision. Run verify.py independently."""

from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd
from pathlib import Path
import sys

import verify as v


def checked_submission():
    digest = "310088368130598ffbc2b872dad3433c3f277428c7189d27b25a4cc3449026ba"
    folder=Path(__file__).resolve().parents[1]
    path=folder.joinpath("bounded","verify.py")
    v.require(sha256(path.read_bytes()).hexdigest()==digest)
    sys.path.insert(0,str(folder))
    from bounded import verify as submitted
    v.require(Path(submitted.__file__).resolve()==path.resolve())
    return submitted


def crosscheck(s):
    candidates = s.sieve()
    fine = [t for t in candidates if t <= 17 or s.secondary(t) >= F(258, 1000)]
    independent = v.screen()
    v.require(set(fine) <= set(independent))
    even = odd = leaves = 0
    worst = near = far = F(1)
    for m, t in product(v.masks, fine):
        for j in range(1, t):
            u, w = F(j, t).as_integer_ratio()
            if w == 2:
                continue
            v.require(s.even(m, u, w) >= v.even(m, gcd(u, 1155), gcd(w, 1155), v.z(u, 11)), m, u, w)
            even += 1
            if w % 2:
                for k in (1, 2):
                    v.require(s.odd(m, u, w)[k - 1] >= v.odd(m, u, w, k), m, u, w, k)
                    odd += 1
        ss = s.far(m, t)
        vv = v.margin(m, t, v.Y, None)
        v.require(min(ss, vv) > v.eps)
        far = min(far, vv)
        worst = min(worst, vv - ss)
        todo = [(F(0), v.Y, 0)]
        while todo:
            l, r, depth = todo.pop()
            sg = s.gap(m, t, l, r)
            if sg <= v.eps:
                v.require(depth < 15)
                mid = F(l + r, 2)
                todo.extend([(l, mid, depth + 1), (mid, r, depth + 1)])
            else:
                vg = v.margin(m, t, l, r)
                v.require(vg > v.eps, m, t, l, r, sg, vg)
                near = min(near, vg)
                leaves += 1
                worst = min(worst, vg - sg)
    v.require(worst >= 0)
    print(
        "Submitted t, even bounds, odd moments, near leaves, far cases",
        len(fine),
        even,
        odd,
        leaves,
        len(fine) * len(v.masks),
    )
    print(
        "Independent lower bounds on submitted partition in billionths", near * 10**9 // 1, far * 10**9 // 1
    )
    print("Smallest improvement over submitted leaf bound in trillionths", worst * 10**12 // 1)


if __name__ == "__main__":
    crosscheck(checked_submission())
