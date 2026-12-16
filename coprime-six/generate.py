"""Optional search for integer certificates. Needs NumPy and SciPy.
Run with, for example, OPENBLAS_NUM_THREADS=1 python3 generate.py 4
"""

import gzip
import json
import sys
import warnings
from fractions import Fraction
from math import lcm, gcd
from multiprocessing import Pool

import numpy as np
from scipy.optimize import linprog, OptimizeWarning

import check as c

warnings.filterwarnings("ignore", category=OptimizeWarning, message="Unrecognized options.*")


def save(name, data):
    buf = json.dumps(data, separators=(",", ":")).encode()
    (c.PATH / (name + ".json.gz")).write_bytes(gzip.compress(buf, mtime=0))
    print("Wrote", name, flush=True)


def combinations(weights):
    for limit in (10000, 1000000, 100000000):
        q = [(j, Fraction(float(x)).limit_denominator(limit))
             for j, x in enumerate(weights) if x > 1e-10]
        den = lcm(*(w.denominator for _, w in q))
        yield [den, [[j, int(w * den)] for j, w in q if w]]


def dual(goal, mat, rhs, method):
    res = linprog(goal, -mat, -rhs, bounds=(None, None), method=method,
                  options={"threads": 1})
    assert res.success
    return -res.ineqlin.marginals


def exact(rows, weights, goal):
    # Re-solve the selected dual support over the rationals by elimination.
    keep = [int(j) for j in np.flatnonzero(weights > 1e-9)]
    mat = [dict() for _ in goal]
    for j in keep:
        for i, v in rows[j][0].items():
            mat[i][j] = v
    rhs = list(map(int, goal))
    pivots = {}
    for r, b in zip(mat, rhs):
        while r:
            j = min(r)
            if j not in pivots:
                pivots[j] = (r, b)
                break
            u, v = pivots[j]
            a, t = u[j], r[j]
            r = {k: x * a for k, x in r.items()}
            for k, x in u.items():
                r[k] = r.get(k, 0) - t * x
                if not r[k]:
                    del r[k]
            b = a * b - t * v
            g = gcd(b, *r.values())
            if g > 1:
                r = {k: x // g for k, x in r.items()}
                b //= g
        else:
            if b:
                return
    if len(pivots) < len(keep):
        return
    w = {}
    for j in sorted(pivots, reverse=True):
        r, b = pivots[j]
        w[j] = (Fraction(b) - sum(x * w[k] for k, x in r.items() if k != j)) / r[j]
    den = lcm(*(v.denominator for v in w.values()))
    yield [den, [[j, int(w[j] * den)] for j in keep if w[j]]]


def get_rank(case):
    d, h, cuts = case
    rows = list(c.rank_rows(*case))
    goal = np.array(c.goal(d), dtype=float)
    mat = np.zeros((len(rows), len(goal)))
    for i, (row, rhs) in enumerate(rows):
        for j, w in row.items():
            mat[i, j] = w
    rhs = np.array([v for row, v in rows])
    for method in ("highs-ds", "highs-ipm"):
        for scale in (1, c.PENALTY):
            weights = dual(goal / scale, mat, rhs, method) * scale
            for cert in exact(rows, weights, goal):
                try:
                    c.check_rank(*case, cert)
                    return cert
                except AssertionError:
                    pass
    raise ValueError(case)


TRI = np.array(c.TRIPLES)
INC = np.zeros((len(TRI), c.M))
for j, t in enumerate(c.TRIPLES):
    for i in t:
        INC[j, i] += 1


def get_packing(mask):
    low = np.array([(mask >> i) & 1 for i in range(c.M)])
    n = low[TRI].sum(axis=1)
    assert n.max() <= 2
    active = n > 0
    mat = INC[active].copy()
    mat[n[active] == 1] *= (2 + low)
    # Add the signs of -d_i and s_i as single-variable rows.
    mat = np.vstack((mat, np.diag(1 - 2 * low)))
    goal = 1 + 2 * low
    for method in ("highs-ds", "highs-ipm"):
        weights = np.zeros(len(TRI))
        weights[active] = dual(goal, mat, np.zeros(len(mat)), method)[:-c.M]
        for cert in combinations(weights):
            try:
                c.check_packing(mask, cert)
                return [mask, cert]
            except AssertionError:
                pass
    raise ValueError(mask)


def reps():
    seen = {0}
    for x in c.independent():
        if x not in seen:
            seen.update(c.orbit(x))
            yield x


if __name__ == "__main__":
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 1) as pool:
        if "packing" not in sys.argv:
            ranks = []
            for d, h in c.RANKS:
                ranks.append(pool.map(get_rank, [(d, h, cuts) for cuts in c.rank_cases(d)], 10))
                print(d, h, len(ranks[-1]), flush=True)
            save("ranks", ranks)
        if "ranks" not in sys.argv:
            save("packing", pool.map(get_packing, list(reps()), 20))
