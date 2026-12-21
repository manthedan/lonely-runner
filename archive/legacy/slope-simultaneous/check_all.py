"""Finite checks of alias lattice intersections and the exponent comparisons."""

from itertools import combinations_with_replacement, product
from math import factorial, gcd


def rank(vectors):
    """Exact rational rank by integer row operations."""
    rows = []
    for v in vectors:
        for i, w in rows:
            v = tuple(x * w[i] - y * v[i] for x, y in zip(v, w))
        if any(v):
            rows.append((next(i for i, x in enumerate(v) if x), v))
            if len(rows) == len(v):
                break
    return len(rows)


def box_test(points, modulus, kernel, radius):
    s = rank(points)
    if not s:
        assert len(points) == 1
    else:
        # The triangulation proof gives at most s+1 vertices per simplex.
        assert len(points) * modulus ** (s - 1) <= (
            factorial(s + 1) * (2 * radius) ** s * kernel
        )
    return s


def lattice_tests():
    counts = [0, 0, 0, 0]
    for d in (2, 3, 4):
        for q, r in ((2, 1), (3, 2), (4, 3), (5, 2), (7, 3)):
            for c, mode in product((1, 2, 6), range(3)):
                # P is a unimodular shear times diag(1,...,1,c).
                def image(j, c=c):
                    return (j[0] - c * j[-1], *j[1:-1], c * j[-1])

                def cyclic(m, step, d=d):
                    x = tuple((i + step) ** 2 + step for i in range(d))
                    return {tuple(z * t % m for z in x) for t in range(m)}

                sq, sr = cyclic(q, mode), cyclic(r, 2 - mode)
                for radius in (1, 2, 3):
                    singles = []
                    pairs = []
                    for j in product(range(-radius, radius + 1), repeat=d):
                        p = image(j)
                        if tuple(t % q for t in p) in sq:
                            singles.append(j)
                            if tuple(t % r for t in p) in sr:
                                pairs.append(j)
                    box_test(singles, q, gcd(c, q), radius)
                    s = box_test(pairs, q * r, gcd(c, q * r), radius)
                    if s == 1:
                        generator = min(
                            (j for j in pairs if any(j)), key=lambda j: max(map(abs, j))
                        )
                        length = max(map(abs, generator))
                        assert len(pairs) == 1 + 2 * (radius // length)
                        counts[1 if length <= r else 2] += 1
                    else:
                        counts[0 if not s else 3] += 1
    assert min(counts) > 0
    print("Lattice intersections by case", *counts)


def exponents(scale=8):
    # Test the limiting theta=1/2. For the no-parallel and one-parallel
    # branches it suffices to retain one largest alpha and lower all others
    # to zero. Bounds below use the cheapest admissible omitted slot.
    theta = scale // 2
    cases = (
        "small",
        "between",
        "alone",
        "short",
        "intersection",
        "one",
        "two",
        "three-large",
        "three-small",
    )
    counts = dict.fromkeys(cases, 0)
    minima = dict.fromkeys(cases, 10**6)

    def test(name, margin):
        assert margin >= 0, (name, margin)
        counts[name] += 1
        minima[name] = min(minima[name], margin)

    for y in range((scale + theta) // 4 + 1):
        n = scale - y
        for a in range(scale // 2 + 1):
            for loss in range(scale + theta - 4 * y - a + 1):
                e = scale + theta - 4 * y - a - loss
                for b in combinations_with_replacement(range(n + 1), 4):
                    if sum(b[:3]) > 2 * loss or b[2] > loss:
                        continue
                    q = [n - v for v in b]
                    assert q[0] + q[1] >= e
                    for largest in range(4):
                        if any(b[i] > loss for i in range(4) if i != largest):
                            continue
                        for eta in range(max(0, sum(b) - 2 * loss), b[largest] + 1):
                            alpha = [0] * 4
                            alpha[largest] = eta
                            # Drop the common 3u from the no-parallel costs.
                            target = -a + loss + eta

                            def saving(
                                paid,
                                omit,
                                q=q,
                                target=target,
                                e=e,
                                loss=loss,
                                eta=eta,
                                alpha=alpha,
                            ):
                                gains = sum(
                                    q[i] for i in range(4) if i not in (paid, omit)
                                )
                                return target - e + gains - loss - eta + alpha[omit]

                            if e <= q[1]:
                                test("small", saving(1, 3))
                            elif e <= q[0]:
                                test(
                                    "between" if largest else "alone",
                                    saving(0, largest or 3),
                                )
                            else:
                                test("short", saving(1, 3))
                                test(
                                    "intersection",
                                    target - 2 * e + sum(q[:3]) - loss - eta + alpha[3],
                                )
                            for s in range(4):
                                value = max(saving(s, r) for r in range(4) if r != s)
                                test("one", value)
                for u in range(max(a, n - a), scale - a + 1):
                    # Parallel savings are weakest at dimension two.
                    test("two", u - theta + 3 * y)
                    for kappa in range(u // 2 + 1):
                        if kappa >= a:
                            test(
                                "three-large",
                                2 * u - kappa + 3 * a - scale - theta + 4 * y + loss,
                            )
                        else:
                            test(
                                "three-small", 2 * u + kappa + a - scale - theta + 4 * y
                            )
    for name in cases:
        assert counts[name] > 0
        print(name, counts[name], "minimum margin", f"{minima[name]}/{scale}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    lattice_tests()
    exponents()
