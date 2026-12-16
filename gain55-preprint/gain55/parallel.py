"""Bound all primary checks by one process budget. Emit the reference order."""

import hashlib
import itertools
import os
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import profiles
import scalar

SIZES = range(9, 2100 * 211 // 200 + 1)
PARTS = 96


def run(binary, flag, data=""):
    return subprocess.run(
        [binary, flag], input=data, stdout=subprocess.PIPE, text=True, check=True
    ).stdout


def batch(root, kind, data):
    if kind == "gpu":
        raw = subprocess.run(
            [root / "lattice"], stdout=subprocess.PIPE, text=True, check=True
        ).stdout
        rows = [tuple(map(int, line.split())) for line in raw.splitlines()]
        assert [r[0] for r in rows] == list(SIZES)
        assert all(len(r) == 7 for r in rows)
        return [r[1:] for r in rows]
    if kind == "tails":
        return list(profiles.blocks())
    if kind == "profile":
        return run(root / "profiles", "--one", " ".join(map(str, data)) + "\n")
    if kind == "boxes":
        return [(i, scalar.work(row)) for i, row in data]
    if kind == "continuous":
        return run(root / data, "--continuous")
    assert kind in ("grids", "low")
    raw = run(root / kind, "--rows", "\n".join(map(str, data)) + "\n")
    rows = [tuple(map(int, line.split())) for line in raw.splitlines()]
    assert [r[0] for r in rows] == list(data)
    assert all(len(r) == (6 if kind == "grids" else 2) for r in rows)
    return [(r[0], r[1:]) for r in rows]


def ordered(parts, expected):
    # Detect both omissions and overlaps, including at partition boundaries.
    pairs = sorted(itertools.chain.from_iterable(parts), key=lambda item: item[0])
    assert [i for i, _ in pairs] == list(expected)
    return [row for _, row in pairs]


def peaks(rows):
    # The reference initializes every maximum at value zero, index zero.
    for column in zip(*rows, strict=True):
        value = max(column)
        yield value, SIZES[column.index(value)] if value else 0


def normalize(rows):
    # Use arbitrary-size integers for the last comparisons in (20a,b).
    def up(num, den):
        assert num >= 0 and den > 0
        return (num + den - 1) // den

    grids, low = [], []
    for n, (*s, w) in zip(SIZES, rows, strict=True):
        p, q = 211, 200 * n
        assert len(s) == 5 and min(*s, w) >= 0
        losses, maxima = [], []
        for v, goal in zip(s, (1000, 450, 160, 30, 750), strict=True):
            loss = p * p * v - goal * q * q
            assert loss <= 5000 * p * q, (n, s)
            losses.append(up(max(0, loss), p * q))
            maxima.append(up(p * p * v, q * q))
        grids.append(losses + maxima)
        assert w <= 40300 * (25 * q) ** 2, (n, w)
        low.append((up(w, (25 * q) ** 2),))
    return grids, low


def compare(cpu, gpu):
    for n, c, g in zip(SIZES, cpu, gpu, strict=True):
        assert c == g, ("CPU/GPU mismatch", n, c, g)


def check_digest(rows):
    digest = hashlib.sha256()
    for n, row in zip(SIZES, rows, strict=True):
        digest.update((" ".join(map(str, (n, *row))) + "\n").encode("ascii"))
    expected = Path(__file__).with_name("lattice.sha256").read_text().strip()
    if digest.hexdigest() != expected:
        raise ValueError("Unrounded lattice totals differ from the published SHA-256")


def verify(root, workers, mode, check):
    assert mode in ("cpu", "gpu", "gpu-audit") and workers >= 1
    specs = list(profiles.blocks(tail=False))
    assert len(specs) == 19
    boxes = scalar.prepare()
    indexed = list(enumerate(boxes))
    # Strided ranges distribute expensive large n. Adjacent rectangles reuse
    # cached bounds. Interleave the queues and start the large profiles early.
    ranges = [] if mode == "gpu" else [SIZES[i::PARTS] for i in range(PARTS)]
    groups = {
        "gpu": [] if mode == "cpu" else [None],
        "tails": [None],
        "continuous": ["grids", "low"],
        "profile": specs,
        "grids": ranges,
        "low": ranges,
        "boxes": [indexed[i : i + 4] for i in range(0, len(boxes), 4)],
    }
    jobs = {k: [None] * len(v) for k, v in groups.items()}
    workers = min(workers, sum(map(len, groups.values())))
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for i in range(max(map(len, groups.values()))):
            for kind, inputs in groups.items():
                if i < len(inputs):
                    jobs[kind][i] = pool.submit(batch, root, kind, inputs[i])
        result = {k: [job.result() for job in v] for k, v in jobs.items()}

    assert result["tails"] == [specs]
    if mode == "gpu":
        rows = result["gpu"][0]
    else:
        mixed = ordered(result["grids"], SIZES)
        aux = ordered(result["low"], SIZES)
        rows = [a + b for a, b in zip(mixed, aux, strict=True)]
    if mode == "gpu-audit":
        compare(rows, result["gpu"][0])
    grids, low = normalize(rows)
    if check:
        check_digest(rows)
    results = ordered(result["boxes"], range(len(boxes)))
    print("All analytic tail comparisons passed.")
    for spec, line in zip(specs, result["profile"], strict=True):
        profile_type, prime, knots = spec[:3]
        assert line.startswith(f"type {profile_type} p {prime} knots {knots}: ")
        print(line, end="")
    print(result["continuous"][0], end="")
    stats = list(peaks(grids))
    for i in range(5):
        (loss, n), (peak, m) = stats[i], stats[i + 5]
        print(f"factor /N {i}: {loss} n={n}; peak {peak} n={m}")
    print(result["continuous"][1], end="")
    [(peak, n)] = peaks(low)
    print(f"AUX low sum, n >= 9, N < 2100: peak {peak}/100000 at n={n}")
    scalar.report(boxes, results)


if __name__ == "__main__":
    assert os.environ["OMP_NUM_THREADS"] == os.environ["OMP_THREAD_LIMIT"] == "1"
    assert sys.argv[4] in ("yes", "no")
    verify(
        Path(sys.argv[1]).resolve(), int(sys.argv[2]), sys.argv[3], sys.argv[4] == "yes"
    )
