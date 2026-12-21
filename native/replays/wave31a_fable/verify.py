#!/usr/bin/env python3
"""Wave 31A exact replay: shifted lonely runner L_shift(V) = inf_alpha max_t min_i ||v_i t + alpha_i||.

Exact int/Fraction only (no binary floats anywhere). Run: python3 -OB verify.py [--deep]
Imports ../native/oracle.py unmodified (exact_L, exact_p_N, dist_to_int). Checks raise ValueError (-O safe).
--deep adds the exact lower bounds L_shift([6]) >= 9/67 and L_shift({2,3,4,5,6,8}) >= 2/15 (about 35 s more).
"""
import json
import pathlib
import re
import sys
from fractions import Fraction as Fr
from functools import reduce
from itertools import combinations, product
from math import gcd, lcm

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
NATIVE = HERE.parent / "native"
sys.path.insert(0, str(NATIVE))
import oracle  # noqa: E402

HALF = Fr(1, 2)
dist = oracle.dist_to_int


def check(cond, msg):
    if not cond:
        raise ValueError(msg)


def L0(V):
    return oracle.exact_L(V)[0]


# ---------- N1: exact shifted loneliness L(V; alpha) ----------

def L_alpha(V, alpha):
    """max_t min_i ||v_i t + alpha_i||. A maximum has a runner at 1/2 or two runners crossing with opposite slopes."""
    k = len(V)
    cands = set()
    for i in range(k):
        for n in range(V[i]):
            cands.add((HALF + n - alpha[i]) / V[i])
        for j in range(i + 1, k):
            s = V[i] + V[j]
            for n in range(s):
                cands.add((n - alpha[i] - alpha[j]) / s)
    best = Fr(-1)
    for t in cands:
        cur = HALF
        for i in range(k):
            x = dist(V[i] * t + alpha[i])
            if x < cur:
                cur = x
                if cur <= best:
                    break
        if cur > best:
            best = cur
    return best


def gauge_rho(V, alpha):
    """min_n max_{i<j} |v_j y_i - v_i y_j|/(v_i+v_j), y = n + 1/2 - alpha, over the window n_i in [-1, v_i]."""
    k = len(V)
    best = None
    for n in product(*[range(-1, v + 1) for v in V]):
        y = [n[i] + HALF - alpha[i] for i in range(k)]
        cur = max(abs(V[j] * y[i] - V[i] * y[j]) / (V[i] + V[j]) for i in range(k) for j in range(i + 1, k))
        if best is None or cur < best:
            best = cur
    return best


# ---------- N2: touching-tree decision engine ----------
# Closed bad combs B_i = {t : ||v_i t + alpha_i|| <= d'} cover R/Z for some alpha  <=>  L_shift(V) <= d'.
# If a cover exists, one exists whose touching graph (an arc of comb i ends where an arc of comb j starts)
# contains a spanning tree, so offsets come from a finite list. d' = d - eps uses pairs (X, Y) = X + Y*eps
# compared lexicographically (eps a positive infinitesimal): no cover at d - eps  <=>  L_shift(V) >= d.

_TREES = {}


def trees(k):
    if k not in _TREES:
        out = []
        for tail in product(range(k), repeat=k - 1):
            par = (None,) + tail
            depth = {0: 0}
            order = []
            pend = list(range(1, k))
            moved = True
            while pend and moved:
                moved = False
                for i in list(pend):
                    if par[i] in depth:
                        depth[i] = depth[par[i]] + 1
                        order.append(i)
                        pend.remove(i)
                        moved = True
            if not pend:
                out.append((par, order))
        _TREES[k] = out
    return _TREES[k]


def covers(arcs, U):
    arcs.sort()
    l0, reach = arcs[0]
    for _, r in arcs:  # copies shifted by one period cover a prefix of the window
        rr = (r[0] - U, r[1])
        if rr > reach:
            reach = rr
    for l, r in arcs:
        if l > reach:
            return False
        if r > reach:
            reach = r
    return reach >= (l0[0] + U, l0[1])


def find_cover(V, d, eps):
    """Offsets [(X_i, Y_i)] of a touching-tree closed cover at radius d (eps=False) or d - eps (eps=True), else None."""
    k = len(V)
    p, q = d.numerator, d.denominator
    Lam = reduce(lcm, V)
    U = Lam * q
    w = [Lam // v for v in V]
    P = [wi * q for wi in w]
    e = 1 if eps else 0
    seen = set()
    X = [0] * k
    Y = [0] * k
    for par, order in trees(k):
        G = [None] + [q * Lam // lcm(V[c], V[par[c]]) for c in range(1, k)]
        cnt = [None] + [P[c] // G[c] for c in range(1, k)]

        def rec(idx):
            if idx == k - 1:
                key = tuple((X[i] % P[i], Y[i]) for i in range(k))
                if key in seen:
                    return None
                seen.add(key)
                arcs = []
                for i in range(k):
                    r = p * w[i]
                    for n in range(V[i]):
                        left = (X[i] + n * P[i] - r) % U
                        arcs.append(((left, Y[i] + e * w[i]), (left + 2 * r, Y[i] - e * w[i])))
                return list(key) if covers(arcs, U) else None
            c = order[idx]
            pc = par[c]
            ww = w[c] + w[pc]
            for sg in ((1,) if idx == 0 else (1, -1)):  # t -> -t symmetry fixes the first sign
                for m in range(cnt[c]):
                    X[c] = X[pc] + sg * p * ww + m * G[c]
                    Y[c] = Y[pc] - sg * e * ww
                    res = rec(idx + 1)
                    if res is not None:
                        return res
            return None

        res = rec(0)
        if res is not None:
            return res
    return None


def cover_alpha(V, d, key):
    """Shift vector of a cover found at exact radius d: comb i centred at time s_i has alpha_i = -v_i s_i."""
    Lam = reduce(lcm, V)
    return [(-v * Fr(x, Lam * d.denominator)) % 1 for v, (x, _) in zip(V, key)]


def certify(V, d, alpha):
    """L_shift(V) = d exactly: witness alpha gives <=, no touching-tree cover at d - eps gives >=."""
    check(L_alpha(V, alpha) == d, f"witness {V} {alpha}")
    check(find_cover(V, d, True) is None, f"cover below {d} for {V}")


def frs(text):
    return [Fr(x) for x in text.split(",")]


def parse_box(blob):
    out = []
    for item in blob.split():
        v, d, a = item.split(":")
        out.append(([int(x) for x in v.split(",")], Fr(d), [Fr(0)] + frs(a)))
    return out


# exact (L_shift, alpha*) for every gcd-1 3-subset of [1,12] and 4-subset of [1,9]; alpha_1 = 0 omitted
BOX3 = (
    "1,2,3:1/4:0,0 1,2,4:2/7:1/7,3/7 1,2,5:2/7:32/35,2/7 1,2,6:2/7:0,0 1,2,7:7/23:2/23,10/23 1,2,8:3/10:19/20,3/10 1,2,9:3/10:0,0 1,2,10:5/16:1/16,7/16 "
    "1,2,11:4/13:138/143,4/13 1,2,12:4/13:0,0 1,3,4:2/7:0,0 1,3,5:5/16:3/4,1/12 1,3,6:1/3:0,0 1,3,7:5/16:27/56,1/2 1,3,8:1/3:5/12,0 1,3,9:9/26:8/13,6/13 "
    "1,3,10:9/26:53/130,5/26 1,3,11:1/3:16/33,0 1,3,12:9/26:23/52,1/2 1,4,5:5/18:11/18,23/36 1,4,6:3/10:1/2,0 1,4,7:7/22:9/22,15/44 1,4,8:1/3:0,0 "
    "1,4,9:9/26:7/26,51/52 1,4,10:5/14:3/14,2/7 1,4,11:11/30:1/6,7/12 1,4,12:3/8:1/8,7/8 1,5,6:2/7:0,0 1,5,7:5/16:27/28,1/2 1,5,8:35/106:1/53,103/106 "
    "1,5,9:1/3:0,7/15 1,5,10:1/3:0,0 1,5,11:11/32:15/16,29/80 1,5,12:6/17:0,0 1,6,7:4/13:0,0 1,6,8:1/3:5/12,0 1,6,9:8/23:13/23,11/23 "
    "1,6,10:27/76:39/76,69/76 1,6,11:6/17:9/17,65/102 1,6,12:1/3:0,0 1,7,8:3/10:3/5,43/70 1,7,9:11/32:1/4,19/28 1,7,10:21/58:3/29,57/58 "
    "1,7,11:7/19:1/19,8/19 1,7,12:7/19:1/19,31/133 1,8,9:3/10:0,0 1,8,10:1/3:0,1/2 1,8,11:7/19:0,0 1,8,12:11/29:17/29,27/29 1,9,10:6/19:0,0 "
    "1,9,11:1/3:16/33,0 1,9,12:5/14:3/7,17/42 1,10,11:13/42:25/42,127/210 1,10,12:9/26:37/39,1/2 1,11,12:4/13:0,0 2,3,4:3/10:1/4,29/30 2,3,5:2/7:0,0 "
    "2,3,6:1/3:0,0 2,3,7:1/3:37/42,1/2 2,3,8:7/22:85/88,9/22 2,3,9:6/17:2/17,16/17 2,3,10:1/3:0,0 2,3,11:5/14:0,0 2,3,12:5/14:13/14,1/2 "
    "2,4,5:6/19:1/19,2/19 2,4,7:8/25:1/25,11/25 2,4,9:7/22:65/66,1/4 2,4,11:12/37:1/37,4/37 2,5,6:9/26:41/52,5/13 2,5,7:7/24:79/112,11/16 "
    "2,5,8:9/26:41/52,21/130 2,5,9:9/28:373/504,13/56 2,5,10:1/3:0,0 2,5,11:9/26:427/572,3/4 2,5,12:6/17:13/17,3/85 2,6,7:9/26:41/91,23/52 "
    "2,6,9:5/14:4/7,27/28 2,6,11:6/17:89/187,12/17 2,7,8:11/30:7/20,23/70 2,7,9:5/16:0,0 2,7,10:6/17:0,0 2,7,11:9/26:157/572,3/4 2,7,12:13/38:35/76,115/266 "
    "2,8,9:4/11:0,0 2,8,11:8/21:2/21,10/21 2,9,10:7/19:0,0 2,9,11:4/13:0,0 2,9,12:5/14:1/2,1/2 2,10,11:8/21:0,0 2,11,12:17/46:127/138,19/46 "
    "3,4,5:1/3:2/9,1/36 3,4,6:1/3:0,0 3,4,7:3/10:0,0 3,4,8:1/3:0,0 3,4,9:5/14:1/6,13/28 3,4,10:9/26:119/130,1/2 3,4,11:1/3:97/99,4/9 3,4,12:3/8:1/8,7/8 "
    "3,5,6:1/3:0,0 3,5,7:1/3:1/9,34/45 3,5,8:4/13:0,0 3,5,9:21/58:1/29,13/29 3,5,10:1/3:0,0 3,5,11:11/32:503/528,19/48 3,5,12:3/8:0,0 3,6,7:1/3:0,0 "
    "3,6,8:1/3:0,0 3,6,10:1/3:0,0 3,6,11:1/3:0,0 3,7,8:7/20:5/6,53/84 3,7,9:27/74:29/37,17/37 3,7,10:4/13:0,0 3,7,11:7/20:5/6,13/105 "
    "3,7,12:18/47:34/47,43/47 3,8,9:4/11:2/3,21/44 3,8,10:4/11:0,0 3,8,11:6/19:0,0 3,8,12:5/13:23/39,12/13 3,9,10:18/49:26/49,29/49 "
    "3,9,11:39/106:28/53,38/53 3,10,11:131/346:373/1038,52/519 3,10,12:5/13:0,0 3,11,12:26/67:38/201,63/67 4,5,6:1/3:1/4,29/30 4,5,7:4/11:0,0 4,5,8:1/3:0,0 "
    "4,5,9:4/13:0,0 4,5,10:1/3:0,0 4,5,11:3/8:0,0 4,5,12:3/8:5/32,1/2 4,6,7:17/47:9/94,187/188 4,6,9:7/19:3/38,15/76 4,6,11:25/67:9/134,107/268 "
    "4,7,8:1/3:0,0 4,7,9:3/8:0,0 4,7,10:6/17:1/34,73/119 4,7,11:11/36:455/528,41/48 4,7,12:3/8:31/32,1/2 4,8,9:1/3:0,0 4,8,11:1/3:0,0 "
    "4,9,10:7/19:61/76,229/342 4,9,11:3/8:25/32,227/288 4,9,12:3/8:25/32,1/2 4,10,11:8/21:2/3,8/15 4,11,12:3/8:19/32,1/2 5,6,7:9/26:31/130,11/390 "
    "5,6,8:5/14:3/14,5/42 5,6,9:4/11:0,0 5,6,10:1/3:0,0 5,6,11:5/16:0,0 5,6,12:1/3:0,0 5,7,8:3/8:1/10,33/40 5,7,9:11/32:7/40,243/280 5,7,10:1/3:0,0 "
    "5,7,11:62/167:91/835,658/835 5,7,12:6/19:0,0 5,8,9:5/14:0,0 5,8,10:1/3:0,0 5,8,11:9/26:1/10,9/13 5,8,12:5/13:0,32/65 5,9,10:1/3:0,0 "
    "5,9,11:11/28:9/10,19/35 5,9,12:27/71:332/355,246/355 5,10,11:1/3:0,0 5,10,12:1/3:0,0 5,11,12:3/8:0,0 6,7,8:9/26:1/4,177/182 6,7,9:20/53:29/159,50/53 "
    "6,7,10:3/8:0,0 6,7,11:13/34:35/204,3/4 6,7,12:1/3:0,0 6,8,9:11/29:10/87,55/58 6,8,11:7/19:0,0 6,9,10:3/8:0,0 6,9,11:28/73:3/73,19/219 6,10,11:8/21:0,0 "
    "6,11,12:1/3:0,0 7,8,9:6/17:29/119,23/952 7,8,10:7/18:1/6,1/12 7,8,11:7/19:27/209,1/19 7,8,12:23/59:68/413,319/413 7,9,10:175/446:23/223,425/446 "
    "7,9,11:7/20:1/5,41/45 7,9,12:3/8:0,0 7,10,11:13/34:1/14,104/119 7,10,12:7/19:0,0 7,11,12:9/23:0,0 8,9,10:6/17:1/4,299/306 8,9,11:13/34:3/16,113/2448 "
    "8,9,12:9/23:31/184,45/46 8,10,11:7/18:1/8,137/144 8,11,12:31/79:43/632,155/158 9,10,11:5/14:31/126,13/630 9,10,12:15/38:1/6,177/190 "
    "9,11,12:9/23:3/23,243/253 10,11,12:5/14:1/4,1/70 "
)
BOX4 = (
    "1,2,3,4:1/5:0,0,0 1,2,3,5:3/14:5/14,17/70,9/14 1,2,3,6:3/14:13/14,13/14,1/2 1,2,3,7:7/31:2/93,3/31,25/31 1,2,3,8:2/9:0,0,0 1,2,3,9:3/13:0,1/13,4/13 "
    "1,2,4,5:2/9:1/3,29/45,5/9 1,2,4,6:1/4:0,0,0 1,2,4,7:1/4:6/7,13/28,0 1,2,4,8:4/15:1/5,1/3,7/15 1,2,4,9:8/31:238/279,134/279,13/31 "
    "1,2,5,6:3/13:8/65,8/13,29/65 1,2,5,7:21/94:53/658,31/47,37/47 1,2,5,8:3/13:49/52,47/104,12/13 1,2,5,9:18/73:23/365,38/73,156/365 1,2,6,7:1/4:0,0,0 "
    "1,2,6,8:8/31:5/93,6/31,10/31 1,2,6,9:1/4:35/36,11/12,1/2 1,2,7,8:4/15:1/5,13/15,74/105 1,2,7,9:3/11:0,0,0 1,2,8,9:27/106:25/318,187/318,24/53 "
    "1,3,4,5:3/14:1/7,1/42,0 1,3,4,6:1/5:19/20,0,1/2 1,3,4,7:1/5:0,0,0 1,3,4,8:5/22:1/11,3/22,49/66 1,3,4,9:6/25:1/25,4/25,2/25 "
    "1,3,5,6:5/22:1/11,6/11,61/110 1,3,5,7:21/88:1/22,19/44,43/44 1,3,5,8:48/199:7/199,89/199,108/199 1,3,5,9:1/4:0,1/2,0 1,3,6,7:15/62:1/31,401/434,29/31 "
    "1,3,6,8:1/4:0,7/8,5/12 1,3,6,9:1/4:0,0,0 1,3,7,8:24/101:5/101,199/303,203/303 1,3,7,9:1/4:0,1/2,0 1,3,8,9:1/4:0,0,0 1,4,5,6:2/9:0,0,0 "
    "1,4,5,7:107/446:275/446,125/223,205/223 1,4,5,8:1/4:7/20,1/2,9/20 1,4,5,9:27/118:611/1062,37/59,17/59 1,4,6,7:1/4:55/84,3/28,0 "
    "1,4,6,8:10/37:24/37,33/37,18/37 1,4,6,9:3/11:7/11,10/11,1/22 1,4,7,8:4/15:2/3,11/60,22/105 1,4,7,9:9/32:19/32,1/4,23/28 "
    "1,4,8,9:9/35:107/315,142/315,3/7 1,5,6,7:5/22:7/11,73/110,41/55 1,5,6,8:3/13:31/78,5/13,163/195 1,5,6,9:23/86:17/43,209/430,13/215 "
    "1,5,7,8:3/13:47/104,457/520,12/13 1,5,7,9:2/7:2/7,5/7,4/35 1,5,8,9:9/34:7/17,29/170,173/680 1,6,7,8:3/13:0,0,0 1,6,7,9:87/358:9/358,10/179,77/179 "
    "1,6,8,9:1/4:23/24,19/36,1/2 1,7,8,9:7/30:2/15,47/210,29/105 2,3,4,5:1/4:3/8,1/4,7/24 2,3,4,6:1/4:0,0,0 2,3,4,7:1/4:3/8,25/84,17/24 "
    "2,3,4,8:8/29:9/29,24/29,14/29 2,3,4,9:1/4:5/24,1/36,5/8 2,3,5,6:5/22:7/44,9/44,52/55 2,3,5,7:5/24:421/1680,13/48,67/240 "
    "2,3,5,8:5/22:83/440,9/44,37/110 2,3,5,9:18/73:32/365,10/73,26/73 2,3,6,7:1/4:3/8,6/7,17/24 2,3,6,8:4/15:1/3,13/15,13/15 2,3,6,9:1/4:0,0,0 "
    "2,3,7,8:4/15:1/3,7/10,18/35 2,3,7,9:1/4:7/24,7/8,7/8 2,3,8,9:1/4:31/48,3/4,15/16 2,4,5,6:1/4:0,0,0 2,4,5,7:1/4:1/4,13/56,1/8 "
    "2,4,5,8:12/43:7/43,42/43,21/43 2,4,5,9:1/4:3/20,1/8,13/40 2,4,6,7:1/4:0,0,0 2,4,6,9:1/4:0,0,0 2,4,7,8:5/18:17/126,3/4,55/126 "
    "2,4,7,9:8/31:7/31,149/279,13/31 2,4,8,9:20/71:11/71,29/71,13/71 2,5,6,7:1/4:0,0,0 2,5,6,8:16/59:3/59,196/295,173/295 2,5,6,9:1/4:13/24,0,3/40 "
    "2,5,7,8:141/542:933/1084,899/1084,163/542 2,5,7,9:5/22:653/924,97/132,3/4 2,5,8,9:3/11:65/66,16/33,1/2 2,6,7,8:7/26:12/13,25/156,487/546 "
    "2,6,7,9:1/4:0,0,0 2,6,8,9:8/29:26/29,77/87,1/29 2,7,8,9:14/53:201/424,36/53,24/53 3,4,5,6:29/114:139/342,2/171,37/38 3,4,5,7:21/83:2/415,27/83,26/415 "
    "3,4,5,8:6/23:9/23,7/92,0 3,4,5,9:7/26:29/78,11/39,37/52 3,4,6,7:7/27:535/567,2/9,70/81 3,4,6,8:5/18:19/54,5/6,35/54 3,4,6,9:1/4:0,0,0 "
    "3,4,7,8:1/4:5/12,1/2,13/28 3,4,7,9:9/37:40/259,7/37,36/37 3,4,8,9:7/26:29/78,53/78,37/52 3,5,6,7:2/7:5/21,6/7,5/7 3,5,6,8:4/15:7/45,1/5,44/45 "
    "3,5,6,9:1/4:0,0,0 3,5,7,8:357/1346:615/673,78/673,1309/1346 3,5,7,9:2/7:5/21,1/21,29/35 3,5,8,9:1/4:0,0,0 3,6,7,8:2/7:0,0,0 3,6,7,9:1/4:0,0,0 "
    "3,6,8,9:1/4:0,0,0 3,7,8,9:5/16:0,0,0 4,5,6,7:171/638:1013/2552,217/1276,287/2552 4,5,6,8:2/7:5/14,3/14,20/21 4,5,6,9:67/262:3139/3144,189/524,85/1048 "
    "4,5,7,8:3/11:17/44,0,10/11 4,5,7,9:9/32:47/128,5/128,237/896 4,5,8,9:9/35:39/40,8/35,117/140 4,6,7,8:27/94:53/188,203/376,11/282 "
    "4,6,7,9:93/338:211/676,685/1352,379/1352 4,6,8,9:11/38:21/76,1/38,105/152 4,7,8,9:2/7:3/14,1/7,19/28 5,6,7,8:2/7:13/35,11/35,17/105 "
    "5,6,7,9:31/106:437/1590,2276/2385,48/265 5,6,8,9:9/31:56/155,148/155,253/310 5,7,8,9:3/10:7/25,137/350,37/700 6,7,8,9:2/7:8/21,0,48/49 "
)

# canonical table: V -> (L_shift, L, alpha*)
TABLE = [
    ([1, 2], "1/3", "1/3", "0,0"),
    ([1, 2, 3], "1/4", "1/4", "0,0,0"),
    ([1, 2, 3, 4], "1/5", "1/5", "0,0,0,0"),
    ([1, 3], "3/8", "1/2", "0,1/2"),
    ([2, 3], "2/5", "2/5", "0,0"),
    ([1, 2, 4], "2/7", "1/3", "0,1/7,3/7"),
    ([1, 3, 4], "2/7", "2/7", "0,0,0"),
    ([1, 3, 5], "5/16", "1/2", "0,3/4,1/12"),
    ([2, 3, 4], "3/10", "1/3", "0,1/4,29/30"),
    ([2, 3, 5], "2/7", "2/7", "0,0,0"),
    ([1, 3, 4, 7], "1/5", "1/5", "0,0,0,0"),
    ([2, 3, 4, 6], "1/4", "1/4", "0,0,0,0"),
    ([1, 2, 4, 7], "1/4", "1/3", "0,6/7,13/28,0"),
    ([1, 3, 4, 5], "3/14", "2/9", "0,1/7,1/42,0"),
    ([1, 3, 4, 6], "1/5", "2/7", "0,19/20,0,1/2"),
    ([1, 2, 3, 4, 5], "15/94", "1/6", "0,46/94,38/94,47/94,72/94"),
]
SIX = ([1, 2, 3, 4, 5, 6], Fr(9, 67), [Fr(x, 67) for x in (0, 39, 37, 51, 62, 54)])
SIX_B = ([2, 3, 4, 5, 6, 8], Fr(2, 15), [Fr(x, 30) for x in (0, 29, 17, 0, 16, 22)])
TIGHT5 = [[1, 2, 3, 4, 6], [1, 2, 3, 4, 7], [1, 2, 3, 5, 6], [1, 3, 4, 5, 6], [2, 3, 4, 5, 6], [2, 3, 5, 6, 7]]


def primitive_subsets(N, k):
    return [list(V) for V in combinations(range(1, N + 1), k) if reduce(gcd, V) == 1]


# ---------- checks ----------

def s1_dictionary():
    """1/2 - L(V; alpha) = min_n max_{i<j} |v_j y_i - v_i y_j|/(v_i+v_j) (Helly in dimension one)."""
    n = 0
    for V in ([1, 2], [2, 3], [1, 2, 3], [1, 3, 4], [2, 3, 5], [1, 2, 4, 7]):
        k = len(V)
        check(L_alpha(V, [Fr(0)] * k) == L0(V), f"L(V;0) {V}")
        for q in (2, 5, 7, 12):
            for a in range(q):
                alpha = [Fr((a * (i + 1) * (i + 2)) % q, q) for i in range(k)]
                check(HALF - L_alpha(V, alpha) == gauge_rho(V, alpha), f"gauge {V} {alpha}")
                n += 1
    return n


def s2_pairs():
    """k=2: L_shift = 1/2 - g/(2(u+v)); alpha=0 is a deep hole iff (u+v)/g is odd."""
    n = 0
    for u, v in combinations(range(1, 15), 2):
        g = gcd(u, v)
        d = HALF - Fr(g, 2 * (u + v))
        hole = [Fr(0), Fr(-(v // g - u // g + 1), 2 * (u // g)) % 1]
        certify([u, v], d, hole)
        check(d >= Fr(1, 3) and ((d == Fr(1, 3)) == (v == 2 * u)), f"pair floor {u},{v}")
        check((L0([u, v]) == d) == (((u + v) // g) % 2 == 1), f"pair parity {u},{v}")
        n += 1
    return n


def s3_table():
    for V, d, L, a in TABLE:
        d, L, a = Fr(d), Fr(L), frs(a)
        check(L0(V) == L and d <= L, f"table L {V}")
        certify(V, d, a)
        k = len(V)
        if k >= 3:  # rational form of the isolated-frequency floor 1/(2k - 4/pi), using pi < 16/5
            check(d * (8 * k - 5) > 4, f"Fourier floor {V}")
    return len(TABLE)


def s4_boxes():
    """Exact L_shift on boxes; floor 1/(k+1) for k=3,4 with the exact list of tight sets."""
    out = {}
    for blob, N, k in ((BOX3, 12, 3), (BOX4, 9, 4)):
        rows = parse_box(blob)
        check(sorted(r[0] for r in rows) == sorted(primitive_subsets(N, k)), f"box {k} coverage")
        rigid = 0
        tight = []
        for V, d, a in rows:
            certify(V, d, a)
            L = L0(V)
            check(Fr(1, k + 1) <= d <= L and d * (8 * k - 5) > 4, f"box bounds {V}")
            rigid += d == L
            if d == Fr(1, k + 1):
                tight.append(V)
        out[k] = (len(rows), rigid, tight)
    check(out[3] == (196, 72, [[1, 2, 3]]), f"3-box census {out[3]}")
    check(out[4] == (125, 24, [[1, 2, 3, 4], [1, 3, 4, 6], [1, 3, 4, 7]]), f"4-box census {out[4]}")
    wide = primitive_subsets(16, 3)  # no closed cover at 1/4 means L_shift > 1/4
    for V in wide:
        check((find_cover(V, Fr(1, 4), False) is None) == (V != [1, 2, 3]), f"3-box[16] {V}")
    # rank-two ceiling: L_shift(V) <= Gamma(V) = 1/2 - g/(4(v_3-v_1)), g = gcd(v_2-v_1, v_3-v_2); it depends on V - V only
    for V, d, _ in parse_box(BOX3):
        check(d <= HALF - Fr(gcd(V[1] - V[0], V[2] - V[1]), 4 * (V[2] - V[0])), f"rank-two ceiling {V}")
    return out, len(wide)


def s5_slrc_fails(deep):
    """sLRC fails at k=5: L_shift([5]) = 15/94 < 1/6. Also k=6. Only [5] is below 1/6 among 5-subsets of [1,7]."""
    V5 = TABLE[-1]
    check(Fr(V5[1]) == Fr(15, 94) and Fr(1, 6) - Fr(15, 94) == Fr(1, 141), "[5] gap")
    for V, d, a in (SIX, SIX_B):
        check(L_alpha(V, a) == d and d < Fr(1, 7), f"k=6 witness {V}")
        if deep:
            check(find_cover(V, d, True) is None, f"deep {V}")
    check(Fr(1, 7) - SIX[1] == Fr(4, 469) and Fr(1, 7) - SIX_B[1] == Fr(1, 105), "k=6 gaps")
    below, tight = [], []
    for V in primitive_subsets(7, 5):
        key = find_cover(V, Fr(1, 6), False)
        if key is None:
            continue
        check(L_alpha(V, cover_alpha(V, Fr(1, 6), key)) <= Fr(1, 6), f"5-box witness {V}")
        (below if find_cover(V, Fr(1, 6), True) is not None else tight).append(V)
    check(below == [[1, 2, 3, 4, 5]] and tight == TIGHT5, f"5-box {below} {tight}")
    # no half-integer shift sees the deep hole of [5] or of {1,2,4}
    for V, want in (([1, 2, 3, 4, 5], Fr(1, 6)), ([1, 2, 4], Fr(3, 10))):
        m = min(L_alpha(V, [Fr(e, 2) for e in eps]) for eps in product((0, 1), repeat=len(V)))
        check(m == want, f"half-lattice {V}")
    return len(primitive_subsets(7, 5))


def top_peaks(V):
    """Global maxima t of min_i ||v_i t|| with their rising and falling active runners."""
    L = L0(V)
    dens = set()
    for i, u in enumerate(V):
        dens.add(2 * u)
        for v in V[i + 1:]:
            dens.add(u + v)
    out = []
    for t in sorted({Fr(a, q) for q in dens for a in range(q)}):
        ds = [dist(v * t) for v in V]
        if min(ds) == L:
            rise = [i for i, v in enumerate(V) if ds[i] == L and (v * t) % 1 == L]
            fall = [i for i, v in enumerate(V) if ds[i] == L and (v * t) % 1 != L]
            out.append((rise, fall))
    return L, out


def s6_origin_local():
    """Near alpha=0 (L<1/2): L(V;alpha) = L(V) + max_peaks min_{i rising, j falling} (v_j a_i - v_i a_j)/(v_i+v_j)."""
    n = simple_n = 0
    sets = primitive_subsets(8, 3) + [r[0] for r in TABLE if len(r[0]) >= 4]
    for V in sets:
        L, peaks = top_peaks(V)
        if L == HALF:
            continue
        k = len(V)
        simple = all(len(r) == 1 and len(f) == 1 for r, f in peaks)
        simple_n += simple
        for u in product((-2, 0, 1, 3), repeat=k - 1):
            alpha = [Fr(0)] + [Fr(x, 10 ** 6) for x in u]
            phi = max(min((V[j] * alpha[i] - V[i] * alpha[j]) / (V[i] + V[j]) for i in r for j in f) for r, f in peaks)
            check(L_alpha(V, alpha) == L + phi, f"local formula {V} {u}")
            check(phi >= 0 or not simple, f"simple peaks must give a local deep hole {V}")
            n += 1
    census = [0, 0, 0, 0]  # 3-box [1,12]: (simple, rigid), (simple, not rigid), (not simple, rigid), (not simple, not rigid)
    for V, d, _ in parse_box(BOX3):
        L, peaks = top_peaks(V)
        simple = L < HALF and all(len(r) == 1 and len(f) == 1 for r, f in peaks)
        census[(0 if simple else 2) + (0 if d == L else 1)] += 1
    check(census == [62, 61, 10, 63], f"simple-peak census {census}")
    L5, p5 = top_peaks([1, 2, 3, 4, 5])
    check(L5 == Fr(1, 6) and p5 == [([0], [4]), ([4], [0])], "[5] has simple top peaks yet is not a global deep hole")
    return n, simple_n


def c_d(d, s):
    return max(Fr(0), 1 - 2 * d - min(2 * d, dist(s)))


def measure_two_point(d, s):
    """Exact measure of {x in R/Z : ||x|| >= d and ||x+s|| >= d} by interval sweep."""
    pts = sorted({Fr(0), Fr(1), d, 1 - d, (d - s) % 1, (-d - s) % 1})
    tot = Fr(0)
    for a, b in zip(pts, pts[1:]):
        m = (a + b) / 2
        if dist(m) >= d and dist(m + s) >= d:
            tot += b - a
    return tot


def second_moment(V, d):
    """int_0^1 prod_v c_d(v s) ds: exact piecewise-polynomial integration."""
    bps = {Fr(0), Fr(1)}
    for v in V:
        for n in range(v + 1):
            for off in (Fr(0), HALF, 2 * d, 1 - 2 * d, -2 * d, 2 * d - 1):
                x = (n + off) / v
                if 0 < x < 1:
                    bps.add(x)
    bps = sorted(bps)
    tot = Fr(0)
    for a, b in zip(bps, bps[1:]):
        p1, p2 = a + (b - a) / 3, a + 2 * (b - a) / 3
        poly = [Fr(1)]
        for v in V:
            y1, y2 = c_d(d, v * p1), c_d(d, v * p2)
            sl = (y2 - y1) / (p2 - p1)
            ic = y1 - sl * p1
            poly = [(poly[i] * ic if i < len(poly) else 0) + (poly[i - 1] * sl if i else 0) for i in range(len(poly) + 1)]
        tot += sum(co * (b ** (i + 1) - a ** (i + 1)) / (i + 1) for i, co in enumerate(poly))
    return tot


def good_measure(V, alpha, d):
    """Exact Lebesgue measure of {t : min_i ||v_i t + alpha_i|| >= d}."""
    pts = {Fr(0), Fr(1)}
    for v, a in zip(V, alpha):
        for n in range(-1, v + 1):
            for off in (d, -d):
                x = (n + off - a) / v
                if 0 < x < 1:
                    pts.add(x)
    pts = sorted(pts)
    tot = Fr(0)
    for a_, b_ in zip(pts, pts[1:]):
        m = (a_ + b_) / 2
        if all(dist(v * m + a) >= d for v, a in zip(V, alpha)):
            tot += b_ - a_
    return tot


PZ = {2: "4/5", 3: "162/191", 4: "15116544/17101925", 5: "4096000000/4554143933",
      6: "118652343750000000/130227048116801783"}


def s7_moments():
    """E_alpha lambda(G_d) = (1-2d)^k, E_alpha lambda^2 = int prod c_d(v s) ds, Paley-Zygmund for Haar shifts."""
    n = 0
    for d in (Fr(1, 3), Fr(1, 4), Fr(1, 5), Fr(1, 7), Fr(2, 5), Fr(3, 10), Fr(9, 20)):
        for j in range(61):
            check(measure_two_point(d, Fr(j, 60)) == c_d(d, Fr(j, 60)), f"c_d {d} {j}")
            n += 1
    # independent direct integration over alpha_2 for V={1,2}, d=1/3 (Simpson is exact: lambda is linear per cell)
    V, d, N = [1, 2], Fr(1, 3), 12
    lam = [good_measure(V, [Fr(0), Fr(j, 2 * N)], d) for j in range(2 * N + 1)]
    m1 = sum((lam[2 * j] + 4 * lam[2 * j + 1] + lam[2 * j + 2]) / 6 for j in range(N)) / N
    m2 = sum((lam[2 * j] ** 2 + 4 * lam[2 * j + 1] ** 2 + lam[2 * j + 2] ** 2) / 6 for j in range(N)) / N
    check(m1 == (1 - 2 * d) ** 2 and m2 == second_moment(V, d) == Fr(5, 324), f"direct moments {m1} {m2}")
    for k in range(2, 7):
        V, d = list(range(1, k + 1)), Fr(1, k + 1)
        m1, m2 = (1 - 2 * d) ** k, second_moment(V, d)
        check(m1 * m1 < m2 <= m1 and m1 * m1 / m2 == Fr(PZ[k]), f"PZ {k}")
        check(oracle.exact_p_N(V, k + 1) == 0 and L0(V) == d, f"alpha=0 on [{k}]")
    check(Fr(PZ[2]) < Fr(PZ[3]) < Fr(PZ[4]) < Fr(PZ[5]) < Fr(PZ[6]) and Fr(PZ[6]) > Fr(9, 10), "PZ monotone")
    V, d = [1, 2, 3, 4, 5, 6], Fr(2, 7)
    pz2 = (1 - 2 * d) ** 12 / second_moment(V, d)
    check(pz2 == Fr(6198727824000000, 33679504201188041) and pz2 > Fr(9, 50), "PZ at 2/(k+1)")
    return n


def s8_schema():
    native = {}
    for line in (NATIVE / "claims.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            c = json.loads(line)
            native[c["id"]] = c
    check(len(native) >= 394, "native claim graph shrank below the pinned base")
    pat = re.compile(r"^\s*- id:\s*([A-Za-z][A-Za-z0-9_]*)\s*$", re.M)
    native_obj = set(pat.findall((NATIVE / "objects.yaml").read_text(encoding="utf-8")))
    ytext = (HERE / "delta_objects.yaml").read_text(encoding="utf-8")
    delta_obj = pat.findall(ytext)
    check(delta_obj and len(delta_obj) == len(set(delta_obj)), "duplicate delta object id")
    check(all(re.match(r"(OBJ|EX)_W31A_", x) for x in delta_obj), "object prefix")
    check(not set(delta_obj) & (native_obj | set(native)), "object id collision")
    check(ytext.count("\nobjects:\n") == 1 and ytext.count("\ncounterexamples:\n") == 1, "sections")
    head, tail = ytext.split("\ncounterexamples:\n")
    check(all(x.startswith("OBJ_") for x in pat.findall(head)) and all(x.startswith("EX_") for x in pat.findall(tail)), "section ids")
    for text, keys in ((head, ("kind", "symbol", "definition", "invariants", "status", "source")), (tail, ("kind", "definition", "properties"))):
        for blockk in re.split(r"\n\s*- id:", text)[1:]:
            got = re.findall(r"^    ([a-z_]+):", blockk, re.M)
            check(tuple(got) == keys, f"object fields {blockk.split()[0]} {got}")
    check(set(re.findall(r"^    status: (\S+)$", head, re.M)) <= {"proved_unaudited", "open_investigation"}, "object status")
    check(set(re.findall(r"^    kind: (\S+)$", tail, re.M)) <= {"finite_set", "finite_family"}, "example kind")
    fields = {"id", "kind", "status", "hypotheses", "conclusion", "depends_on", "killed_by", "source"}
    statuses = {"theorem": {"PROVED_UNAUDITED"}, "barrier": {"PROVED_UNAUDITED"}, "falsified": {"FALSIFIED"}, "open_bridge": {"OPEN"}}
    cards = [json.loads(x) for x in (HERE / "delta_claims.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    ids = [c["id"] for c in cards]
    check(len(ids) == len(set(ids)) and not set(ids) & (set(native) | native_obj | set(delta_obj)), "claim id collision")
    for c in cards:
        check(set(c) == fields, f"fields {c.get('id')}")
        check(re.fullmatch(r"[A-Za-z][A-Za-z0-9]*_W31A_[A-Za-z0-9_]+", c["id"]) is not None, f"id {c['id']}")
        check(c["status"] in statuses.get(c["kind"], set()), f"kind/status {c['id']}")
        check(all(isinstance(c[f], str) and c[f].strip() for f in fields - {"depends_on", "killed_by"}), f"strings {c['id']}")
        check(all(isinstance(c[f], list) and len(set(c[f])) == len(c[f]) for f in ("depends_on", "killed_by")), f"lists {c['id']}")
        check(all(x in native or x in ids for x in c["depends_on"]), f"dangling depends_on {c['id']}")
        check(all(x in native_obj or x in delta_obj or x in native or x in ids for x in c["killed_by"]), f"dangling killed_by {c['id']}")
        check(c["kind"] != "falsified" or c["killed_by"], f"falsified card needs a witness {c['id']}")
    return len(native), len(cards), len(delta_obj)


def main():
    deep = "--deep" in sys.argv[1:]
    print("S1 gauge dictionary: %d shifted evaluations agree" % s1_dictionary())
    print("S2 pairs: %d pairs u<v<=14, L_shift = 1/2 - g/(2(u+v)) >= 1/3" % s2_pairs())
    print("S3 table: %d sets certified (witness + no cover at d - eps)" % s3_table())
    out, wide = s4_boxes()
    print("S4 boxes: k=3 [1,12] %d sets, origin deep hole on %d, tight %s; k=4 [1,9] %d sets, origin deep hole on %d, tight %s; k=3 [1,16] %d sets > 1/4 except [3]"
          % (out[3][0], out[3][1], out[3][2], out[4][0], out[4][1], out[4][2], wide))
    print("S5 sLRC fails: L_shift([5]) = 15/94 < 1/6; k=6 witnesses 9/67, 2/15 < 1/7%s; %d five-subsets of [1,7] screened"
          % (" (exact, deep)" if deep else "", s5_slrc_fails(deep)))
    print("S6 origin local formula: %d perturbations, %d sets with simple top peaks" % s6_origin_local())
    print("S7 moments: %d autocorrelation values, PZ([k],1/(k+1)) = %s" % (s7_moments(), ", ".join(PZ[k] for k in range(2, 6))))
    print("S8 schema: native claims %d (pinned base 394), delta claims %d, delta objects %d" % s8_schema())
    print("WAVE31A VERIFY OK")


if __name__ == "__main__":
    main()
