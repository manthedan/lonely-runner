"""Verify inequalities (8) and (9) and the integral bounds using rational arithmetic."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from itertools import combinations_with_replacement as cm

if not __debug__:
    raise RuntimeError("Enable assertions")
EDGES = ((0, 1), (0, 2), (1, 2))
E, F0, G, H = (60, 36, 0), (48, 48, 0), (32, 32, 32), (60, 18, 18)
FACETS = ((E, F0, G), (E, G, H), ((60, 0, 0), E, H))


@lru_cache(None)
def vector(B, v, c, low):
    H = v[:3]
    d = v[-1]
    assert d % 60 == 0
    p = d * (20 - c) // 20
    U = [(6 * d * p - 3 * p * x + x * x) * x for x in H]
    A = [12 * d] * 3
    C = [0] * 3
    z = 72 * p * d**3 - 12 * d * sum(U)
    for b, (i, j) in zip(B, EDGES):
        A[i] -= b * H[j]
        A[j] -= b * H[j]
        C[j] += b * (6 * d * p * H[j] - U[i])
        z += b * (
            U[i] * H[j]
            + U[j] * H[j]
            - 6 * d * p * H[j] ** 2
            - 3 * d * (H[i] - H[j]) * H[j] ** 2
        )
    dec = 400 if low else 0
    cut = (1120 - 80 * c) if low else (20 + c) * (8 - c) ** 2
    z = 16000 * z - 72 * d**3 * (
        cut * d + (dec * (20 - c) // 20) * (8 * d // 5 - sum(H))
    )
    out = [z]
    for i, h in enumerate(H):
        a = A[i]
        out.extend(
            [
                16000 * a * h**3,
                16000 * (6 * p * a * (d - h) + C[i]) * h - 72 * p * d**2 * dec * h,
                16000 * (3 * p * a * (2 * d - h) + C[i]) * h - 72 * p * d**2 * dec * h,
            ]
        )
    return out


def check(B, V, c, low):
    v = [0] * 10
    for j in range(1, 5):
        for pts in combinations(V, j):
            vec = vector(B, tuple(map(sum, zip(*pts))), c, low)
            v = [a + (-1) ** (4 - j) * b for a, b in zip(v, vec)]
    return v[0] + sum(min(0, v[j]) + min(0, v[j + 1], v[j + 2]) for j in [1, 4, 7]) > 0


def verify():
    for lo, hi, B in [(0, 1, (12, 9, 3)), (1, 4, (12, 9, 3)), (4, 8, (12, 12, 0))]:
        tests = 0
        for facet in FACETS:
            vertices = [v + (60,) for v in [(0, 0, 0), *facet]]
            for quartet in cm(vertices, 4):
                for c in (lo, hi):
                    assert check(B, quartet, c, lo == 0)
                    tests += 1
        assert tests == 210
        print(f"20c in [{lo}, {hi}]: {tests} endpoint tests")


def integrate():
    n = 100
    step = F(2, 5 * n)
    u = [step * k for k in range(1, n + 1)]

    def f(y, h):
        return 4 * y / (3 + 4 * y * h)

    assert step * sum(min(y, f(y, F(8, 5))) for y in u) < F(69, 1000)
    assert step * sum(f(y, F(23, 20)) ** 2 for y in u) < F(19, 1000)
    assert f(F(7, 20), F(8, 5)) >= F(26, 100)
    print("Integral and derivative bounds passed")


if __name__ == "__main__":
    verify()
    integrate()
