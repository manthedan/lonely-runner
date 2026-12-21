"""Integer identities in the complete product construction."""

from collections import defaultdict
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions to run the checks.")


def anchors():
    abscissae = range(-5, 6)
    slopes = range(-4, 5)
    pivot_count = samples = retained = 0
    for seed in range(5):
        marked = defaultdict(set)
        for x, a, b in product(abscissae, slopes, range(-8, 9)):
            if (x * x + a * b + 3 * x * b + 2 * seed * a + 3 * seed * b) % 11 > 6:
                continue
            marked[x, a * x + b].add((a, b))
        degree = defaultdict(int)
        for lines in marked.values():
            for line in lines:
                degree[line] += 1
        g_sum = g_square = same = fixed = 0
        edges = defaultdict(dict)
        for (x, y), lines in marked.items():
            for x0 in abscissae:
                seen = [
                    (a, b)
                    for a, b in lines
                    if (a, b) in marked.get((x0, a * x0 + b), ())
                ]
                g_sum += len(seen)
                g_square += len(seen) ** 2
                for (a, b), (a0, b0) in product(seen, repeat=2):
                    if a == a0:
                        assert b == b0
                        same += 1
                    elif x == x0:
                        fixed += 1
                    else:
                        u, v = x - x0, a - a0
                        z, w = y - a0 * u, b + a * x0
                        assert z == b0 + a0 * x0 and z - w == u * v != 0
                        edge = edges[x0, a0].setdefault((z, w), {})
                        assert (u, v) not in edge
                        edge[u, v] = (x, y, a, b)
                        samples += 1
        assert g_sum == sum(n * n for n in degree.values())
        assert g_square == same + fixed + sum(
            len(group) for pairs in edges.values() for group in pairs.values()
        )
        for (x0, a0), pairs in edges.items():
            incidences = set()
            for (z, w), group in pairs.items():
                for (u, v), (x, y, a, b) in group.items():
                    assert (x, y) == (u + x0, z + a0 * u)
                    assert (a, b) == (v + a0, w - (v + a0) * x0)
                incidences.add(next(iter(group.values())))
            assert len(incidences) == len(pairs)
            retained += len(incidences)
            pivot_count += 1
    return pivot_count, samples, retained


def completions():
    x = (-4, -1, 2)
    aplus = (-3, 1, 5, 7)
    a = aplus[:-1]
    all_pairs = set(product(x, aplus))
    sum_pairs = set(
        product(
            {u + v for u, v in product(x, repeat=2)},
            {s + t for s, t in product(a, aplus)},
        )
    )
    graphs = paths = missing = recovered = 0
    for mask in range(1, 1 << len(all_pairs)):
        edges = {pair for i, pair in enumerate(sorted(all_pairs)) if mask & (1 << i)}
        walks = {
            (u, v): [(t, s) for s, t in edges if (u, t) in edges and (s, v) in edges]
            for u, v in product(x, a)
        }
        if not all(walks.values()):
            continue
        d = {u * v for u, v in edges}
        triple = {u + v + w for u, v, w in product(d, repeat=3)}
        chosen = set()
        covered = set()
        selected = set()
        for (u, v), options in walks.items():
            translate = {u * v + h for h in triple}
            sums = {(u + s, v + t) for t, s in options}
            assert len(sums) == len(options) and sums <= sum_pairs
            assert all(i * j in translate for i, j in sums)
            if not (covered & translate):
                assert not selected & sums
                selected.update(sums)
                covered.update(translate)
                chosen.add(u * v)
            paths += len(options)
            missing += (u, v) not in edges
        assert len(chosen) * min(map(len, walks.values())) <= len(sum_pairs)
        assert all(any(u * v + h in covered for h in triple) for u, v in product(x, a))
        recovered += len(walks)
        graphs += 1
    assert missing
    return graphs, paths, missing, recovered


if __name__ == "__main__":
    print("pivots, witnesses, retained incidences", *anchors())
    print("graphs, walks, missing edges, recovered products", *completions())
