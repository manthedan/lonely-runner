"""Exact checks of the affine fiber identities on integral meshes."""

from fractions import Fraction
from itertools import product

if not __debug__:
    raise RuntimeError("Assertions required")


def inverse_matrices(d, p, level):
    # In C use v/p in the pivot column of I, lifting v off that
    # pivot by multiples of level. Then C is I modulo level.
    assert (p - 1) % level == 0
    for i in range(d):
        for rest in product(range(p), repeat=d - i - 1):
            v = (
                (0,) * i
                + (1,)
                + tuple(level * (a * pow(level, -1, p) % p) for a in rest)
            )

            def inverse(x, i=i, v=v):
                return tuple(
                    p * a if j == i else a - v[j] * x[i] for j, a in enumerate(x)
                )

            assert inverse(v) == tuple(p * int(k == i) for k in range(d))
            yield inverse


def compare_fibers():
    solved = transported = 0
    q = 7
    for d in (2, 3):
        for m, a, ratio, p in ((1, 2, 2, 3), (1, 2, 4, 5), (2, 3, 3, 7), (3, 2, 4, 13)):
            level = m * ratio
            assert level % (a * m) == 0
            old = q * a * m
            high = q * a * level
            # Position y=k/q in linear frame coordinates, offset w/(qa).
            k = tuple((-1) ** j * (3 * j + 2) for j in range(d))
            matrices = list(inverse_matrices(d, p, level))
            assert len(matrices) == (p**d - 1) // (p - 1)
            for c in product(range(a * m), repeat=d):
                w0 = tuple((v - q * z) % old for v, z in zip(k, c))
                ws = set()
                for t in product(range(ratio), repeat=d):
                    w = tuple((v - q * z - old * u) % high for v, z, u in zip(k, c, t))
                    assert tuple(x % old for x in w) == w0
                    assert all((v - x - q * z) % old == 0 for v, x, z in zip(k, w, c))
                    ws.add(w)
                    solved += 1
                assert len(ws) == ratio**d
                assert Fraction(len(ws), (a * level) ** d) == Fraction(1, (a * m) ** d)
                for inv in matrices:
                    assert tuple(z % (a * m) for z in inv(c)) == c
                    # Reconstructing the target offset with unchanged residue
                    # agrees with transporting the previously solved offset.
                    assert tuple(x % old for x in inv(w0)) == tuple(
                        (v - q * z) % old for v, z in zip(inv(k), c)
                    )
                    transported += 1
    return solved, transported


if __name__ == "__main__":
    a, b = compare_fibers()
    print(a, "affine lifts")
    print(b, "offset transports")
