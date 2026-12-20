"""Exact integer mesh of the final inequalities."""


def bounds(D):
    assert D % 6 == 0
    sizes = [0] * 4
    tests = [0] * 4
    for s in range(1, D):
        for gamma in range(s, D):
            for ell in range(1 - gamma, D + s - 3 * gamma + 1):
                top = min(D, ell + 2 * gamma)
                if 3 * gamma <= 2 * D:
                    top = min(top, (ell + 3 * gamma) // 2)
                for theta in range(s, top + 1):
                    j = 1 + (2 * D + ell) // theta
                    C = 3 * theta + 2 * ell + D - 2 * s
                    U = 2 * theta - s
                    assert (j - 1) * theta <= 2 * D + ell < j * theta
                    sizes[0] += 1
                    assert j * U > C
                    # At rank three (18) is impossible. Check each
                    # of the two auxiliary bounds for its rejection.
                    num = 3 * theta**2 - 2 * s * theta - 2 * s**2
                    assert 3 * (theta - s) * D >= num
                    if 2 * s >= theta:
                        assert num <= 3 * (theta - s) * theta
                        tests[0] += 1
                    else:
                        assert 2 * gamma - D < s < D - gamma and 3 * gamma < 2 * D
                        assert 3 * theta < 2 * D
                        assert 9 * (theta - s) * theta > 2 * num
                        tests[1] += 1
                    t = -ell - D // 2
                    sizes[1 + (t > 0)] += 1
                    if t <= 0:
                        continue
                    assert 2 * t < s
                    assert 6 * theta <= 3 * D + 4 * s
                    assert j * (U - t) > C
                    lhs = theta * (3 * D - 3 * theta + 2 * s)
                    rhs = (s + t) * (3 * D // 2 - t)
                    assert lhs > rhs
                    if 2 * s <= D:
                        assert 2 * lhs >= 5 * s * D
                        assert 4 * rhs <= 9 * s * D
                        tests[2] += 1
                    else:
                        assert lhs >= 2 * s * D
                        assert 4 * rhs < 8 * s * D
                        tests[3] += 1
                    sizes[3] += int(3 * s > 2 * D)
    assert all(t > 0 for t in sizes + tests)
    return sizes, tests


if __name__ == "__main__":
    size, cases = bounds(72)
    print("mesh, high and low ell, large s in low ell", *size)
    print("two residue ranges and two plane ranges", *cases)
