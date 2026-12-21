"""Integer tests of (5), including noninjective maps and translated sets."""

from itertools import product


def image(scale, radii, coefficients):
    # The first coordinates lie in a weighted cross-polytope.
    # The last coordinate is the new axis for the translate.
    points = {}
    for a in product(*(range(-s * scale, s * scale + 1) for s in radii)):
        if sum(abs(x) * (6 // s) for x, s in zip(a, radii)) > 6 * scale:
            continue
        for t in range(-scale, scale + 1):
            lift = a + (t,)
            value = sum(x * c for x, c in zip(lift, coefficients))
            points[value] = lift
    return points


def inject(source, target, modulus, coeff):
    roots = {}
    outputs = set()
    for lift in source.values():
        residue = tuple(x % modulus for x in lift)
        base = roots.setdefault(residue, lift)
        diff = tuple((x - y) // modulus for x, y in zip(lift, base))
        out = sum(c * d for c, d in zip(coeff, diff))
        assert out in target
        assert (residue, out) not in outputs
        outputs.add((residue, out))
    assert len(outputs) == len(source) <= len(target) * modulus ** len(coeff)
    return len(outputs)


def run():
    cases = checks = sums = 0
    for radii in [(), (2,), (1, 3), (3, 2), (1, 2, 1)]:
        for basis in [(0, 0, 0), (1, -1, 0), (-7, 14, 21), (5, 21, -83)]:
            for shift in (0, 3, -12, 43):
                coeff = basis[: len(radii)] + (shift,)
                first = image(1, radii, coeff)
                for m in (1, 2, 3, 5):
                    step = image(m, radii, coeff)
                    double = image(2 * m, radii, coeff)
                    checks += inject(step, first, 2 * m, coeff)
                    checks += inject(double, step, 4, coeff)
                    dilates = {a * v for v in first for a in range(1, m + 1)}
                    assert dilates <= step.keys()
                    results = {x + y for x in step for y in dilates}
                    assert results <= double.keys()
                    sums += len(results)
                    cases += 1
    print("cases, residue injections, distinct output tests", cases, checks, sums)


if __name__ == "__main__":
    run()
