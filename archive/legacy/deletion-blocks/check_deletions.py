"""Sweep all open hit arcs and compare gains after simultaneous deletions."""

from itertools import product
from math import gcd, lcm
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")

cell = run_path(str(Path(__file__).with_name("check_cells.py")))["cell"]


def sweep(speeds, N, g):
    # Units of 1/D. Each active real center has integral coordinate.
    D = N * lcm(*speeds)
    changes = {}

    def add(pos, v, z, delta):
        changes.setdefault(pos, []).append((v, z, delta))

    for v in speeds:
        r = D // N // v
        for n in range(v + 1):
            z = n * D // v
            add(max(0, z - r), v, n, 1)
            add(min(D, z + r), v, n, -1)
    state = {}
    prev = 0
    rows = []
    for t, events in sorted(changes.items()):
        if t > prev and state:
            active = frozenset(state)
            den = {v: (v // g) // gcd(n, v // g) for v, n in state.items()}
            centers = {n * D // v for v, n in state.items()}
            if len(centers) == 1:
                assert len(set(den.values())) == 1
            rows.append((t - prev, active, len(centers), den))
        for v, n, delta in events:
            if delta > 0:
                assert v not in state
                state[v] = n
            else:
                assert state.pop(v) == n
        prev = t
    assert not state
    return D, rows


def main():
    arcs = checks = retained = collisions = splits = dropped = 0
    for raw in [
        (1, 2, 3, 4, 6, 9, 12),
        (3, 5, 6, 10, 15, 18, 20, 25),
        (2, 3, 5, 7, 8, 10, 14, 21, 28),
    ]:
        for g, N in product((1, 3), (len(raw), 2 * len(raw) + 1)):
            speeds = [v * g for v in raw]
            D, rows = sweep(speeds, N, g)
            arcs += len(rows)
            for shifts in product(range(2), repeat=2):

                def key(v, s=shifts):
                    return cell(v, (2, 3), (2, 2), s)

                by = {v: key(v // g) for v in speeds}
                crossing = {v: 0 for v in speeds}
                events = []
                for length, A, k, den in rows:
                    B = {v for v in A if by[v] != key(den[v])}
                    for v in B:
                        crossing[v] += length
                    if k != 1:
                        continue
                    if len({by[v] for v in A}) > 1:
                        assert B
                        splits += 1
                    if not B:
                        events.append((length, A))
                        collisions += len(A) > 1
                for v in speeds:
                    h = v // g
                    count = sum(by[v] != key(h // gcd(n, h)) for n in range(h))
                    assert crossing[v] * N * h == 2 * D * count
                for num in (1, 6):
                    # alpha = num/10
                    E = events
                    threshold = num * D
                    while True:
                        cut = None
                        for v, role in product(speeds, (0, 1)):

                            def involved(A, v=v, role=role):
                                return v == min(A) if role else v in A

                            gain = sum(n for n, A in E if involved(A))
                            if gain and gain * 10 * N < threshold:
                                cut = [(n, A) for n, A in E if not involved(A)]
                                dropped += 1
                                break
                        if cut is None:
                            break
                        E = cut
                    lost = sum(n for n, A in events) - sum(n for n, A in E)
                    assert lost * 10 * N <= 2 * threshold * len(speeds)
                    kept = set().union(*(A for _, A in E))
                    cells = sorted({by[v] for v in kept})
                    blocks = [{v for v in kept if by[v] == b} for b in cells]
                    gains = [sum(n for n, A, _, _ in rows if A <= R) for R in blocks]
                    for R, b in zip(blocks, gains):
                        assert b * 10 * N * len(speeds) >= threshold * len(R)
                        retained += 1
                    for bits in product((0, 1), repeat=len(cells)):
                        S = set().union(*(R for R, on in zip(blocks, bits) if on))
                        actual = sum(n for n, A, _, _ in rows if A <= S)
                        linear = sum(b * on for b, on in zip(gains, bits))
                        assert 0 <= linear <= actual
                        assert actual * N <= 2 * D * len(S)
                        extra = actual - linear - sum(crossing[v] for v in S)
                        assert extra * N * N <= 2 * D * len(S) ** 2
                        checks += 1
    print(
        arcs,
        "arcs",
        checks,
        "block deletions",
        retained,
        "retained blocks",
        dropped,
        "pruning steps",
    )
    print(collisions, "noncrossing shared arcs", splits, "split shared arcs")


if __name__ == "__main__":
    main()
