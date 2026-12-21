"""Finite checks for uniqueness of a predicting chart."""

from collections import Counter
from itertools import permutations, product


def increments():
    """A nearly full Pexider equation with an error at one argument."""
    p = 307
    good = bad = identities = nonzero_modes = 0
    values = range(p)
    f = [(13 * x + 6 + int(x == 41)) % p for x in values]
    laws = []
    modes = []
    for h in values:
        counts = Counter((f[(x + h) % p] - f[x]) % p for x in values)
        mode, mass = counts.most_common(1)[0]
        assert 100 * mass >= 97 * p
        assert mode == 13 * h % p
        nonzero_modes += int(mode != 0)
        modes.append(mode)
        laws.append(counts)
    for r in (2, 3, 15, 108, 306):
        pairs = [
            [
                f[((1 - r) * x + r * y) % p] == ((1 - r) * f[x] + r * f[y]) % p
                for y in values
            ]
            for x in values
        ]
        count = sum(map(sum, pairs))
        assert count * 100 > 99 * p**2
        good += count
        bad += p**2 - count
        for h in values:
            k = (r - 1) * pow(r, -1, p) * h % p
            common = sum(
                n * laws[k][(r - 1) * pow(r, -1, p) * z % p] for z, n in laws[h].items()
            )
            assert common >= 2 * count - p**2
            identities += 1
    for h, k in product(values, repeat=2):
        assert (modes[h] + modes[k]) % p == modes[(h + k) % p]
    print("increments", good, bad, nonzero_modes, identities, p**2)


def local_maps():
    """Check approximate-value normalization and reanchoring on a finite field."""
    p = 5
    domain = range(p)
    charts = [(0,) + t for t in permutations(range(1, p))]
    seen = Counter()
    for f in charts:
        normalized = tuple(u * pow(f[1], -1, p) % p for u in f)
        seen[normalized] += 1
    assert set(seen.values()) == {p - 1}
    orders = Counter()
    evaluations = 0
    for j, l in product(charts, repeat=2):
        f = tuple(l[j.index(z)] for z in domain)
        for a in domain:
            b = j[a]
            ja = [(j[(x + a) % p] - b) % p for x in domain]
            la = [(l[(x + a) % p] - l[a]) % p for x in domain]
            for t in domain:
                assert (f[(t + b) % p] - f[b]) % p == la[ja.index(t)]
                evaluations += 1

        def ratio(m, x, y, z):
            return (m[z] - m[x]) * pow((m[y] - m[x]) % p, -1, p) % p

        count = sum(
            ratio(j, x, y, z) == ratio(l, x, y, z)
            for x, y, z in permutations(domain, 3)
        )
        linear = all(l[x] * j[1] % p == j[x] * l[1] % p for x in domain)
        assert linear == (count == p * (p - 1) * (p - 2))
        orders[count] += 1
    print("charts", len(charts), len(seen), evaluations, sorted(orders.items()))


def prime_powers():
    """Test finite generation at all subgroups in three cyclic approximations."""
    maps = pairs = trivial = collapsed = 0
    for p, exponent in ((2, 6), (3, 4), (5, 3)):
        n = p**exponent
        for j in range(exponent + 1):
            generator = p**j
            subgroup = range(0, n, generator)
            for image in subgroup:
                f = {0: 0}
                x = 0
                for _ in range(len(subgroup) - 1):
                    f[x + generator] = (f[x] + image) % n
                    x += generator
                assert (f[x] + image) % n == 0
                for x, y in product(subgroup, repeat=2):
                    assert f[(x + y) % n] == (f[x] + f[y]) % n
                    pairs += 1
                c = image // generator
                assert all(f[x] == (c * x) % n for x in subgroup)
                maps += 1
                trivial += int(image == 0)
                collapsed += int(len(set(f.values())) < len(subgroup))
    print("subgroups", maps, pairs, trivial, collapsed)


if __name__ == "__main__":
    increments()
    local_maps()
    prime_powers()
