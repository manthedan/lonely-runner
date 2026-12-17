"""Integer endpoint certificate for simple nineteen."""

from itertools import combinations

P = 19
K = 6


def states():
    for size in (5, 6, 7):
        for rest in combinations(range(1, 7), size-1):
            for j in range(P):
                yield j, (0,) + rest


def endpoint(j, offsets):
    return (
        int(j == 0) - 13*(j == 0 and len(offsets) == 7)
        - 4*(j == P-1) - 7*(j == P-2)
        - 22*(1 not in offsets) - 19*(2 not in offsets)
    )


def data(j, offsets):
    width = offsets[-1]
    size = len(offsets)
    h = width+1-size
    y = size == 7
    corner = y and j in (0, P-K)
    z = (-j) % P in offsets
    f = 83*(K-size) + 23*(z+3*y-corner)
    neg = (-j-width) % P
    rev = tuple(width-i for i in reversed(offsets))
    a = endpoint(j, offsets) - endpoint(neg, rev)
    return j, offsets, width, h, f, a


def verify():
    active = [data(*x) for x in states()]
    assert len(active) == 418
    # Low inactive rows have f >= 2*83. Other inactive rows pay the mask cost.
    inactive = min(166, min(f+180 for j, u, w, h, f, a in active))
    assert 2*inactive >= 56
    assert 84 + 2*min([166] + [f for j, u, w, h, f, a in active]) >= 56
    for i, U, w, h, f, a in active:
        assert 24*w-12*P + f-a + inactive >= 56
        for j, V, t, k, g, b in active:
            # Greatest possible m <= h+k over all single-point markers.
            # At m=-1 the inequality holds even without testing the marker.
            for m in range(h+k, -2, -1):
                if 24*(w+t) - 48*m - 12*P + f-a + g-b >= 56:
                    break
                marker = (-m-i-j) % P
                assert any(
                    (u+v-m) % P == 0 and (marker or (i+u) % P or (j+v) % P)
                    for u in U for v in V
                )
            else:
                raise AssertionError((i, U, j, V))
    print("Endpoint inequalities at nineteen passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    verify()
