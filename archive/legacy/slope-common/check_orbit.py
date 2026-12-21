"""Exact finite checks for the shift and character calculations."""

from collections import Counter, defaultdict
from itertools import product

if not __debug__:
    raise RuntimeError("run with assertions enabled")


def valuation(n, p, cap):
    i = 0
    while i < cap and n % p == 0:
        i += 1
        n //= p
    return i


def check_orbits():
    tested = allowed = extremal = 0
    for p, height in ((2, 5), (3, 3), (5, 2), (7, 2)):
        for a in range(1, height + 1):
            size = p**a
            all_shifts = (1 << size) - 1
            masks = {all_shifts}
            for b in range(1, a + 1):
                modulus = p**b
                for r in range(modulus):
                    excluded = sum(1 << i for i in range(r, size, modulus))
                    masks.add(all_shifts ^ excluded)
            for m, n in product(masks, repeat=2):
                tested += 1
                joint = (m & n).bit_count()
                if joint:
                    assert 4 * joint >= size
                    allowed += 1
                    extremal += 4 * joint == size
            for coefficient in range(1, size):
                depth = valuation(coefficient, p, a)
                order = p ** (a - depth)
                residues = Counter(i * coefficient % size for i in range(size))
                assert len(residues) == order
                assert all(k == size // order for k in residues.values())
    assert extremal > 0
    print("shift pairs, surviving, quarter density", tested, allowed, extremal)


def reduce_roots(histogram, p, f):
    """Reduce an integer sum of roots modulo the prime-power cyclotomic."""
    if not f:
        return (sum(histogram.values()),)
    step = p ** (f - 1)
    return tuple(
        histogram[r + j * step] - histogram[r + (p - 1) * step]
        for r in range(step)
        for j in range(p - 1)
    )


def predicted_ball(p, e, a, g, i, d, W, w, f, depth):
    """Unnormalized lift count for the second valuation at least depth."""
    modulus = p**f
    if d < a:
        if a - d + depth < f:
            return 0, 0
        phase = W * pow(i // p**d, -1, modulus)
        return phase % modulus, p ** (e - a + g - depth)

    count = p ** (e + g - d)
    offset = d - a + w
    if depth <= offset:
        if i % p ** (a + depth):
            return 0, 0
        # Summing over all units gives the elementary Ramanujan sum.
        return 0, (count if f == 0 else 0) - (count // p if f <= 1 else 0)

    if valuation(i, p, d + w + 1) != d + w or f > depth - offset:
        return 0, 0
    unit = i // p ** (d + w)
    phase = (W // p**w) * pow(unit, -1, modulus)
    return phase % modulus, count // p ** (depth - offset)


def check_primitive_character(p, e, a, g, i, W, w):
    b = e - a
    G = p ** (b + g)
    v = p ** (e + g)
    if a:
        lift = [((i + p**a * n) * pow(W, -1, v) % v, n) for n in range(G)]
    else:
        lift = [(m, W * m - i) for m in range(G)]

    groups = defaultdict(list)
    for m, n in lift:
        assert (m * W - n * p**a - i) % v == 0
        d = valuation(m, p, e + g)
        h = valuation(n, p, b + g + w)
        groups[d, h].append(m // p**d)
    characters = zeros = boundary = 0
    for (d, h), units in groups.items():
        if d >= e:
            assert len(units) <= G // p**b
            boundary += 1
            continue
        ell = max(0, d - a)
        for f in range(e - d + 1):
            modulus = p**f
            actual = Counter(pow(x, -1, modulus) for x in units)
            predicted = Counter()
            loss = max(0, f - max(0, a - d))
            for j in range(1 + (h < b + g + w)):
                phase, coeff = predicted_ball(p, e, a, g, i, d, W, w, f, h + j)
                assert abs(coeff) * p ** (ell + loss) <= G
                predicted[phase] += (-1) ** j * coeff
            expected = reduce_roots(predicted, p, f)
            assert reduce_roots(actual, p, f) == expected
            characters += 1
            zeros += not any(expected)
    return characters, zeros, boundary


def check_characters():
    systems = characters = zeros = boundary = 0
    for p, height in ((2, 5), (3, 3), (5, 2)):
        for e in range(1, height + 1):
            for a, g in product(range(e), range(2)):
                for w in range(1 if a else 3):
                    for unit in range(1, p + 2):
                        if unit % p == 0:
                            continue
                        W = unit * p**w
                        for i in range(p ** (e + g + w)):
                            result = check_primitive_character(p, e, a, g, i, W, w)
                            systems += 1
                            characters += result[0]
                            zeros += result[1]
                            boundary += result[2]
    print(
        "lift systems, character sums, zero sums, full-depth groups",
        systems,
        characters,
        zeros,
        boundary,
    )


if __name__ == "__main__":
    check_orbits()
    check_characters()
