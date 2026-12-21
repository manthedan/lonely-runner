"""Replay window certificates with integer arithmetic."""

import gzip
from itertools import pairwise, product
from pathlib import Path


def paths():
    def mode(i):
        return int(i >= 7) + 2 * int(i < 4 or i >= 11)

    paths = [(j,) for j in range(14)]
    for _ in range(3):
        paths = [
            path + (j,)
            for path in paths
            for child in [26 - 2 * path[-1] if path[-1] >= 7 else 2 * path[-1]]
            for j in [child, child + 1]
        ]
    contexts = sorted({tuple(map(mode, p[:-1])) for p in paths})
    idx = {c: i for i, c in enumerate(contexts)}
    types = [c[1] for c in contexts]
    end = len(types)
    arcs = set()
    for p in paths:
        a = idx[tuple(map(mode, p[:-1]))]
        b = idx[tuple(map(mode, p[1:]))]
        arcs.add((a, b))
        if p[2] >= 12:
            arcs.add((a, end))
    return types, sorted(arcs)


def replay(name, q, h, length, target, unit):
    types, arcs = paths()
    end = len(types)
    assert end == 22 and len(arcs) == 48 and 0 < q <= 4 and 0 < h < 5

    def stream():
        with gzip.open(Path(name), "rt") as f:
            for s in f:
                yield int(s)

    data = stream()
    den = next(data)
    z = next(data)
    assert den > 0 and unit * z == target * den
    digits = range(5)
    independent = q == 4
    width = 6 if independent else 5
    sites = tuple(range(-2, width - 2))
    scales = [2**i for i in range(length)]
    allowed = {a: {j for j in range(-4, 5) if (q + h * a * j) % 5 != 4} for a in scales}
    if independent:
        assert scales == [1, 2] and h == 1
        assert all(offsets == set(range(-4, 5)) - {0} for offsets in allowed.values())
        print("Two orientations", flush=True)
    else:
        print("Terms", sorted({a * j for a in scales for j in allowed[a]}), flush=True)

    bridges = {a: [] for a in scales}
    for a, b in pairwise(scales):
        if independent:
            continue
        shared = sorted({a * i for i in sites} & {b * j for j in sites})
        count = 4 ** len(shared)
        table = {
            arc: [[next(data) for _ in range(count)] for _ in digits] for arc in arcs
        }
        bridges[a].append((1, [w // a for w in shared], table))
        bridges[b].append((-1, [w // b for w in shared], table))

    incoming = {(a, t, r): [] for a, t, r in product(scales, range(end), digits)}
    outgoing = {key: [] for key in incoming}
    pairs = {}
    order = {}
    for a in scales:
        for r in digits:
            pairs[a, r] = [
                (i, j)
                for i, j in product(sites, repeat=2)
                if i - j in allowed[a] and ((r + i) % 5 or (q - h * a * (r + j)) % 5)
            ]
            order[a, r] = list(dict.fromkeys(i + j for i, j in pairs[a, r]))
        for r, t, b in product(digits, range(end), scales):
            if max(a, b) > 2 * min(a, b) or (independent and a != b):
                continue
            shifts = (-a, 0, a) if a == b else (0,)
            for delta in shifts:
                right = types[t] % 2
                sign = 1 - 2 * right
                phase = (
                    (right * q + 2 * sign * r * a * h - delta * h) * pow(b * h, -1, 5)
                ) % 5
                slots = []
                for layer, offsets in enumerate((sites, sorted(order[a, r]))):
                    for i in offsets:
                        v = (2 - layer) * sign * a * i + delta
                        if v % b == 0 and v // b in sites:
                            slots.append((layer, i, right ^ layer, v // b))
                if {u[0] for u in slots} != {0, 1}:
                    continue
                g = [next(data) for _ in range(1 << len(slots))]
                for mask, val in enumerate(g):
                    assert val >= 0
                    for bit in range(len(slots)):
                        assert val <= g[mask | (1 << bit)]
                outgoing[a, t, r].append((g, [u[:2] for u in slots]))
                incoming[b, t, phase].append((g, [u[2:] for u in slots]))

    def lookup(tables, mark):
        return sum(
            g[sum(1 << i for i, w in enumerate(slots) if w in mark)]
            for g, slots in tables
        )

    sums = {arc: [0] * 16 for arc in arcs}
    checks = 0
    for a in scales:
        bank = []
        u = a * h % 5
        qnorm = q * pow(u, -1, 5) % 5
        for r, bits in product(digits, product(range(2), repeat=2 * width)):
            A, B = dict(zip(sites, bits[:width])), dict(zip(sites, bits[width:]))

            def cut(indices, first=A, second=B):
                return sum(
                    vals[i] << (len(indices) * t + j)
                    for t, vals in enumerate((first, second))
                    for j, i in enumerate(indices)
                )

            prefix, suffix = cut(sites[:-1]), cut(sites[1:])
            free = {
                (t, i) for t, vals in enumerate((A, B)) for i in sites if not vals[i]
            }
            mark = set()
            for i, j in pairs[a, r]:
                if A[i] and B[j]:
                    mark.update(((0, i), (1, i + j)))
            pure = mark | {(0, i) for i in sites if A[i]}
            f = [
                lookup(outgoing[a, t, r], pure if types[t] >= 2 else mark)
                for t in range(end)
            ]
            g = [lookup(incoming[a, t, r], free) for t in range(end)]
            projects = [j for layer, j in mark if layer == 1]
            joins = [(s, cut(ids), tab) for s, ids, tab in bridges[a]]
            bank.append((r, A[0] - 1, B[0], prefix, suffix, g, f, projects, joins))
        for arc in arcs:
            o, t = arc
            alpha, beta = [[next(data) for _ in digits] for _ in range(2)]
            grad = [[next(data) for _ in range(4 ** (width - 1))] for _ in digits]
            constant = next(data)
            d = {}
            if t == end:
                d = {(r, j): next(data) for r in digits for j in order[a, r]}
                assert min(d.values()) >= 0
            v = [0] * 16
            for j in digits:
                v[j * u % 5] += alpha[j]
                v[5 + (j * u % 5)] += beta[j]
            v[10] = constant
            for (r, j), w in d.items():
                v[11 + ((q - (2 * r + j) * u) % 5)] += w
            sums[arc] = [x + y for x, y in zip(sums[arc], v)]
            for r, aa, bb, pre, suf, g, f, projects, joins in bank:
                lhs = alpha[r] * aa + beta[(qnorm - r) % 5] * bb + constant + g[o]
                lhs += grad[r][pre] - grad[(r + 1) % 5][suf]
                lhs += sum(s * tab[arc][r * u % 5][w] for s, w, tab in joins)
                rhs = f[t] if t < end else sum(d[r, j] for j in projects)
                assert lhs <= rhs
                checks += 1
    for (_, t), v in sums.items():
        law = [z] + [den] * 4
        expect = 2 * law + [0]
        assert v == expect + (law if t == end else [0] * 5)
    assert next(data, None) is None
    print("Verified", checks, "inequalities. Denominator", den)
    return checks


def main():
    if not __debug__:
        raise RuntimeError("Run the checker with assertions enabled")
    total = 0
    for length, (target, unit) in enumerate(((67, 48), (77, 54), (13, 9)), 2):
        for q, h in ((1, 1), (2, 2), (3, 1)):
            name = Path(__file__).with_name(f"{length}{q}.gz")
            print("Testing", name.name, flush=True)
            total += replay(name, q, h, length, target, unit)
    special = Path(__file__).with_name("1111.gz")
    print("Testing", special.name, flush=True)
    total += replay(special, 4, 1, 2, 78, 55)
    assert total == 8601600
    print("Verified all ten certificates and", total, "word inequalities.")


if __name__ == "__main__":
    main()
