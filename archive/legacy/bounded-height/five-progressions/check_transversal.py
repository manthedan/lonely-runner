"""The elementary five-slope polynomial tests used in transversal.md."""
from itertools import product


def obstruction(exponents):
    coeff = [1]
    for i, h in enumerate(exponents):
        for _ in range(h):
            coeff.append(0)
            for j in range(len(coeff)-1, 0, -1):
                coeff[j] = (coeff[j] + i*coeff[j-1]) % 5
    degree = sum(exponents)
    return not any(v for j, v in enumerate(coeff)
                   if j < 5 and degree-j < 5)


def canonical(h):
    return min("".join(str(h[i*u % 5]) for i in range(5)) for u in range(1, 5))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    bad = set()
    count = 0
    for h in product(range(5), repeat=5):
        if sum(h) <= 8:
            count += 1
            if obstruction(h):
                assert sum(h) == 8
                bad.add(canonical(h))
    assert bad == {"01223", "01331", "10133", "10322", "20213", "20231", "30122", "30311"}
    print("Verified", count, "exponent vectors and", len(bad), "exceptional orbits")
