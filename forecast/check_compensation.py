"""Exact path checks for predictable jump products and suppression."""

from fractions import Fraction as F
from itertools import product


def predict(history, i, law):
    # Two possible observed marks at each time, with feedback from the past.
    a = (sum(history) + i + law) % 5
    b = (history.count(2) + law + i * i) % (5 - a)
    return (F(4 - a - b, 4), F(a, 4), F(b, 4))


def run(path, law, limit, threshold):
    density = tilt = probability = F(1)
    integrated = compensated = mass = correction = F()
    history = ()
    for i, mark in enumerate(path):
        probs = predict(history, i, law)
        probability *= probs[mark]
        hit = int(mark > 0)
        g = (F(), F(1 + i, 2), F(2 + sum(history), 3))
        mean = sum(x * y for x, y in zip(g, probs))
        jump = g[mark] - mean
        integrated += density * jump / (1 + mean)
        density *= (1 + g[mark]) / (1 + mean)
        assert density == 1 + integrated
        compensated += jump
        correction += sum(x * y * y for x, y in zip(probs, g)) - mean**2
        a = 1 - probs[0]
        mass += a
        if a <= threshold and mass <= limit:
            tilt *= (1 - hit) / (1 - a)
        history += (mark,)
    return [probability * z for z in (1, density, tilt, compensated**2 - correction)]


def check_unit_path(atoms):
    if 1 not in atoms:
        return 0
    total = sum(atoms)
    if total > 2:
        return 0
    inverse = F(1)
    for a in atoms:
        if a < 1:
            inverse *= 1 - a
    assert inverse >= 2 - total
    return 1


cases = paths = 0
for law in range(5):
    for limit in (F(1, 2), F(7, 4), F(9)):
        for threshold in (F(1, 4), F(2, 3), F(7, 8)):
            values = [
                run(path, law, limit, threshold) for path in product(range(3), repeat=4)
            ]
            assert tuple(map(sum, zip(*values))) == (1, 1, 1, 0)
            cases += 1
            paths += len(values)
print(cases, "feedback laws and cutoffs over", paths, "marked paths")
valid = sum(
    check_unit_path(atoms) for atoms in product([F(i, 5) for i in range(6)], repeat=6)
)
print(valid, "unit-atom suppression bounds")
