"""Exhaustive finite tests in nonsplit and split cyclic extensions."""

from itertools import combinations_with_replacement, product


def search(n, r, q):
    """Here n is a prime power, allowing basis normalization modulo its prime."""
    vectors = list(product(range(n), repeat=r))
    lookup = {x: i for i, x in enumerate(vectors)}
    zero_vector = (1 << q) - 1
    # At maximum length the vectors span modulo the prime. Otherwise append
    # a vector outside their span, which cannot participate in a vector zero.
    # Put a basis first and take its actual lifts as the generators e_i.
    # The extension is given by n e_i = c_i times the kernel generator.
    # We range over all choices, and may sort the basis by these carries.
    start = sum(1 << (q * lookup[x]) for x in product(range(2), repeat=r) if any(x))
    cells = list(product(range(len(vectors)), range(q)))
    checked = edges = 0
    best = [-1] * q
    types = 0
    for carries in combinations_with_replacement(range(q), r):
        types += 1
        translations = []
        for i, a in cells[1:]:
            trans = []
            for j, b in cells:
                x = [u + v for u, v in zip(vectors[i], vectors[j])]
                v = tuple(t % n for t in x)
                c = (a + b + sum(h * (t // n) for h, t in zip(carries, x))) % q
                trans.append(1 << (q * lookup[v] + c))
            translations.append(trans)
        states = {start}
        depth = r
        while states:
            following = set()
            checked += len(states)
            for sums in states:
                assert not sums & 1
                k = (sums & zero_vector).bit_count()
                for m in range(k, q):
                    best[m] = max(depth, best[m])
                terms = [i for i in range(1, len(cells)) if sums >> i & 1]
                for trans in translations:
                    val = sums | trans[0]
                    for i in terms:
                        val |= trans[i]
                    edges += 1
                    if not val & 1:
                        assert val > sums
                        following.add(val)
            states = following
            depth += 1
    target = [(r - 1) * (n - 1) + m * n - 1 for m in range(1, q + 1)]
    print(
        "n r q",
        n,
        r,
        q,
        "carry lists",
        types,
        "states",
        checked,
        "extensions",
        edges,
        "maximum lengths",
        best,
        flush=True,
    )
    assert target == best
    return types, checked, edges


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions")
    results = [
        search(*args)
        for args in [
            (2, 3, 2),
            (2, 3, 3),
            (2, 3, 4),
            (2, 3, 5),
            (3, 2, 3),
            (3, 3, 2),
            (4, 2, 2),
        ]
    ]
    print("totals", *(sum(column) for column in zip(*results)))
