"""Finite grid and matching tests for overlapping ratio edits."""


def mask(positions):
    return sum(1 << (p - 1) for p in positions)


def conflicts():
    # D=g=2, so x in [1,M] records an original speed and the
    # ratio r sets below are given in the coordinates Dr.
    M = 12
    lists = proposals = independent = extinguished = 0
    for old in range(1, 1 << M):
        multiples = [
            [x for x in range(u, M + 1, u) if old & mask((x,))] for u in range(1, M + 1)
        ]
        prefixes = {mask(h[:l]) for h in multiples for l in range(1, len(h) + 1)}
        for a, b in (
            ((), (1,)),
            ((), (2,)),
            ((), (1, 2)),
            ((3,), (1, 2)),
            ((1,), (2, 3)),
            ((2,), (1, 3)),
            ((2, 3), (1, 4, 5)),
        ):
            rules = []
            for j in range(1, M // max(a + b) + 1):
                deleted = mask(j * r for r in b)
                added = mask(j * r for r in a)
                if deleted & old == deleted:
                    rules.append((deleted, added))
            if not rules:
                continue
            lists += 1
            proposals += len(rules)
            starts = {mask(h[: len(b) + 1]) for h in multiples if h}
            graph = []
            for i, (d, e) in enumerate(rules):
                blocked = [
                    k
                    for k, (f, g) in enumerate(rules[:i])
                    if (d | e) & (f | g) or any(d & h and f & h for h in starts)
                ]
                graph.append(mask(k + 1 for k in blocked))

            pending = [(0, 0, 0)]
            for i, (d, e) in enumerate(rules):
                pending += [
                    (taken | (1 << i), remove | d, insert | e)
                    for taken, remove, insert in pending
                    if not graph[i] & taken
                ]
            for taken, remove, insert in pending[1:]:
                independent += 1
                new = (old & ~remove) | insert
                assert old.bit_count() - new.bit_count() >= taken.bit_count() * (
                    len(b) - len(a)
                )
                for h in prefixes:
                    if h & ~remove:
                        continue
                    assert (
                        sum(
                            1
                            for i, (d, _) in enumerate(rules)
                            if taken & (1 << i) and h & d
                        )
                        == 1
                    )
                    extinguished += 1
    print(
        f"{lists:,} lists, {proposals:,} proposals, {independent:,} independent selections"
    )
    print(f"{extinguished:,} prefixes with all old hits removed")


def matching():
    families = cuts = antichains = 0
    for support in range(1 << 8):
        v = [i for i in range(8) if support & (1 << i)]
        neighbors = [mask(j + 1 for j in v if j != i and j & i == j) for i in v]
        attainable = {0}
        for nb in neighbors:
            attainable |= {
                used | (1 << j)
                for used in attainable
                for j in v
                if (nb & ~used) & (1 << j)
            }
        flow = max(z.bit_count() for z in attainable)
        cut = len(v)
        for choose in range(1 << len(v)):
            required = 0
            for i, nb in enumerate(neighbors):
                if not choose & (1 << i):
                    required |= nb
            cut = min(cut, choose.bit_count() + required.bit_count())
            cuts += 1
        assert flow == cut
        assert (flow == 0) == all(i & j not in (i, j) for i in v for j in v if i != j)
        families += 1
        antichains += flow == 0

    assert antichains == 20
    print(f"{families:,} families, {cuts:,} cut choices, {antichains:,} antichains")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks")
    conflicts()
    matching()
