"""Exact check of the shifted election and tower conditioning."""

from collections import defaultdict
from fractions import Fraction as F
from math import gcd, lcm, prod
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions")


def election(rng, bound):
    shapes = 0
    centers = 0
    for s in range(2, 23):
        vset = sorted(set(rng.sample(range(1, 32), 13)) | {s})
        b = rng.choice([i for i in range(1, s) if gcd(i, s) == 1])
        q = {v: s // gcd(v, s) for v in vset}
        core = [v for v in vset if q[v] == 1]
        winners = {}
        active = defaultdict(list)
        for v in vset:
            for n in range(v):
                winners.setdefault(F(n, v), v)
            Q = q[v]
            if Q == 1:
                continue
            for j in range(v * Q):
                z = F(j, v * Q)
                if not any(w <= bound * v and w % z.denominator == 0 for w in core):
                    active[z].append((v, j))

        profiles = {}
        for z, tests in active.items():
            matched = []
            target = s * z
            t, l = z.as_integer_ratio()
            for m in range(s):
                passing = []
                for v, j in tests:
                    Q = q[v]
                    a = v * b // gcd(v, s)
                    pass1 = (m * a + j) % Q == 0
                    assert gcd(target.denominator, Q) == 1
                    pass2 = (m * b * target.denominator + target.numerator) % Q == 0
                    assert pass1 == pass2 == (v * (s * t + l * m * b) % (s * l) == 0)
                    if pass1:
                        passing.append(v)
                if passing:
                    matched.append(min(passing))
            profile = tuple(sorted(matched))
            assert profiles.setdefault(z.denominator, profile) == profile
            centers += 1
            shapes += len(matched)

        for h in (F(0), F(1, 1500), F(1, 790), F(1, 311)):
            scale = lcm(h.denominator, *(120 * v for v in vset))
            lengths = {
                v: max(0, scale // (60 * v) - (scale // h.denominator) * h.numerator)
                for v in vset
            }
            old = sum(
                lengths[v]
                for z, v in winners.items()
                if q[v] > 1
                and not any(w <= bound * v and w % z.denominator == 0 for w in core)
            )
            new = sum(sum(lengths[v] for v in profiles[z.denominator]) for z in active)
            assert s * old == new
    print(centers, "centers and", shapes, "congruence unions")


def towers(rng):
    prim = (5, 7, 11)
    divs = [5, 25, 7, 11, 35, 77, 55, 175, 385, 275]
    s = lcm(*divs)
    checks = 0
    for _ in range(400):
        a, b, c = (rng.randrange(s) for _ in range(3))
        forbidden = [
            (rng.choice(divs), rng.choice((a, b))) for _ in range(rng.randint(1, 17))
        ]
        req = rng.sample(divs, rng.randint(1, 6))
        B = set(range(s))
        for q, r in forbidden:
            B.difference_update(range(r % q, s, q))
        U = {m for q in req for m in range(c % q, s, q)}
        keep = min(prod(F(p - 2, p) for p in prim if q % p == 0) for q in req)
        assert s * len(B & U) * keep <= len(B) * len(U)
        checks += 1
    print(checks, "finite tower systems")


for ratio in [1, F(3, 2), 2, 12]:
    election(Random(8411), ratio)
towers(Random(4446))
