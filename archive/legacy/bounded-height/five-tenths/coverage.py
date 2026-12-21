"""Check which missing-class words still need a paired calculation."""

from itertools import product

STATIONARY = ["11225", "31115", "21125", "21152", "21251"]
ALTERNATING = [("11252", "00151"), ("11522", "00511")]
PAIRED = [("15113", "05002"), ("11513", "00502"), ("11153", "00052")]


def cover():
    cases = [(s, s) for s in STATIONARY] + ALTERNATING + PAIRED
    seen = set()
    n = 0
    for x in product(range(3), repeat=4):
        if sum(x) != 2:
            continue
        f = x + (5,)
        p = tuple(min(5, d + 1) for d in f)
        matches = {
            (a, b)
            for a, b in cases
            for h in range(1, 5)
            if all(
                p[j] <= int(a[h * j % 5]) and f[j] <= int(b[h * j % 5])
                for j in range(5)
            )
        }
        assert matches
        seen.update(matches)
        n += 1
    assert n == len(cases) and seen == set(cases)
    print("Covered", n, "profiles.")


if __name__ == "__main__":
    cover()
