#!/usr/bin/env python3
"""Alternative exterior check for section 9 and specifications for its line tests.

Integrate the clipped linear quantile functions exactly in each ratio
bin. Uses the public profiles, with no imports from the primary verifier.
"""

import sys
from fractions import Fraction as Fr
from functools import cache
from itertools import pairwise
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")
DATA = run_path(str(Path(__file__).resolve().parents[1] / "gain55/data.py"))
U = DATA["U"]
assert U == 10**6


class Profile:
    def __init__(self, profile, r):
        n = len(profile) - 1
        assert profile[0] == 0 < profile[-1] and r in (1, 2)
        self.mass = Fr(profile[-1], U)
        knot = [Fr(2 * j, n) for j in range(n + 1)]
        levels = [Fr(x, U) for x in profile]
        lengths = [v - u for u, v in pairwise(levels)]
        assert min(lengths) >= 0
        slopes = [0] + [n * dx / 2 for dx in lengths] + [0]
        self.variation = sum(abs(x - y) for x, y in pairwise(slopes))
        self.roughness = self.variation + self.mass / r
        # On the vertical interval [F(t_i),F(t_{i+1})], T_* is
        # affine with endpoints v_i and v_{i+1}. The measure here is
        # dF, so its total mass is alpha, including on joint tests.
        values = [(t + r * y / self.mass) / 2 for t, y in zip(knot, levels)]
        self.pieces = [
            (a, b, dx) for (a, b), dx in zip(pairwise(values), lengths) if dx
        ]
        self.mean = sum((a + b) * dx / 2 for a, b, dx in self.pieces)

    def integral(self, ratio):
        """Exact integral of min(1,ratio*T_*) dF."""
        if ratio is None:
            return self.mass
        value = 0
        for a, b, length in self.pieces:
            left, right = ratio * a, ratio * b
            if right <= 1:
                value += length * (left + right) / 2
            elif left >= 1:
                value += length
            else:
                value += length * (1 - (1 - left) ** 2 / (2 * (right - left)))
        return value


@cache
def profile(f, r):
    return Profile(f, r)


@cache
def envelope(f, r, reverse):
    p = profile(f, r)
    bins = 512
    if reverse:
        return [p.integral(Fr(bins, i) if i else None) for i in range(bins)]
    return [p.integral(Fr(i + 1, bins)) for i in range(bins)]


# A component has a profile and a sampling rule. The rule is 1 for
# all indices, p for multiples and -p for nonmultiples.
def row(parts, r, backwards, plus=False):
    count_errors = mesh_errors = mass = moment = 0
    total = [0] * 512
    for f, step in parts:
        p = profile(f, r)
        if step > 0:
            delta, tau = step, step**2
        else:
            q = -step
            delta, tau = 2, Fr(q * (q + 1), q - 1)
        mass += p.mass
        moment += p.mean
        count_errors += delta * (p.variation if backwards else p.mass)
        mesh_errors += tau * (p.variation if plus else p.roughness) / 4
        values = [p.mass] * 512 if plus else envelope(f, r, backwards)
        total = [a + b for a, b in zip(total, values)]
    return mass, moment, count_errors, mesh_errors, total


def exterior(left, right, box, cap, r=1, plus=False, prime=2, shift=Fr(0)):
    """Both arms of the exterior region must fit the same cap."""
    X, Y, x0, y0 = box
    _, m, err1, h1, A = row(left, r, False)
    b, _, err2, h2, B = row(right, r, True, plus)
    peak = max(a + b for a, b in zip(A, B))
    # Solve the two inequalities for the splitting point directly.
    assert cap > peak and m > 0
    minimum_product = (h1 + h2 + shift / (4 * (prime - 1))) / (cap - peak)
    assert minimum_product <= min(X**2, x0 * y0)
    split = minimum_product / Y
    assert b + (split * m + err1 + err2 + 2 * shift / prime) / Y <= cap


def specs():
    for auxiliary, box in ((False, (14, 30, 4, 14)), (True, (14, 18, 14, 18))):
        f = DATA["AUX" if auxiliary else "MAIN"]
        w = [(f, 1)]
        a = profile(f, 1)
        assert min(Fr(y * (len(f) - 1), 2 * i * U) for i, y in enumerate(f) if i) >= Fr(
            "0.4"
        )
        if not auxiliary:
            assert a.mean <= Fr("0.6") and f[4] >= 410000
        minimum_y = min(box[0], box[3])
        assert a.mean + Fr(1, minimum_y) < 1
        assert 1 + a.variation / minimum_y <= (Fr("1.38") if auxiliary else Fr("1.475"))
        assert (1 + Fr(4, 3) * a.mean) / minimum_y <= (
            Fr("0.58") if auxiliary else Fr("0.40")
        )
        exterior(w, w, box, Fr("2.002") if auxiliary else Fr("1.254"), plus=auxiliary)
        yield [4 if auxiliary else 3, 2, *box, len(f) - 1, *f]

    for (p, t), (W, B, E, k, u, d, m, l) in DATA["JOINT"].items():
        r = t + 1
        box = {
            2: (12, 36, 6, 12),
            3: (14, 68, 8, 20),
            5: (20, 88, 12, 30),
            7: (22, 102, 14, 32),
        }[p]
        w = [(W, 1)]
        ordinary, sparse = [(B, 1), (E, 1)], [(B, p), (E, -p)]
        exterior(w, w, box, Fr(2 * u, U), r)
        exterior(w, w, box, Fr(2 * d, U), r, prime=p, shift=Fr(2 * k, U))
        for left, right in ((w, sparse), (sparse, w)):
            exterior(left, right, box, Fr(m, U), r)
        for left, right in (
            (ordinary, ordinary),
            (ordinary, sparse),
            (sparse, ordinary),
        ):
            exterior(left, right, box, Fr(2 * l, U), r)
        yield [t, p, *box, len(W) - 1, *W, *B, *E, k, u, d, m, l]

    for p, (f, k, u, d) in DATA["LARGE"].items():
        box = 14, 16, 14, 16
        w = [(f, 1)]
        exterior(w, w, box, Fr(2 * u, U), plus=True)
        exterior(w, w, box, Fr(2 * d, U), plus=True, prime=p, shift=Fr(2 * k, U))
        yield [2, p, *box, len(f) - 1, *f, k, u, d]


if __name__ == "__main__":
    tests = list(specs())
    assert len(tests) == 19
    if sys.argv[1:] == ["--input"]:
        for spec in tests:
            print(*spec)
    elif len(sys.argv) == 1:
        print("All 19 exterior tests passed by exact quantile integration.")
    else:
        raise SystemExit("Pass --input only when preparing the C++ input.")
