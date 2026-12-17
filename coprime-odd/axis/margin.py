"""Small arithmetic checks in angles.md."""


def rows():
    k = 10
    for e in (-2, -1, 0, 1):
        for h in range(4-e):
            yield max(0, -e), h, k+e+h-1


def check():
    for d, h, w in rows():
        for a, j, u in rows():
            lhs = min(2*h, max(0, 2*(h+j)-w+1)) + min(2*j, max(0, 2*(h+j)-u+1))
            rhs = 3*(d+a) + 4*((w == 12)+(u == 12))
            assert lhs <= rhs


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check()
    print(len(list(rows()))**2, "ordered pairs of shape counts passed.")
