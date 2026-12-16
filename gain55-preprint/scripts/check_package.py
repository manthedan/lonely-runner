#!/usr/bin/env python3
"""Check the release contents and the published transcript without running the proof."""

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def main():
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    hashes = manifest["sha256"]
    for name, digest in hashes.items():
        path = ROOT / name
        require(path.resolve().is_relative_to(ROOT), f"Outside package: {name}")
        require(path.is_file() and not path.is_symlink(), f"Missing file: {name}")
        require(
            hashlib.sha256(path.read_bytes()).hexdigest() == digest, f"Changed: {name}"
        )

    expected = manifest["primary"]["expected"]
    totals = manifest["primary"]["raw_lattice_totals"]
    first, last = expected["finite_integer_range_inclusive"]
    require(
        totals["rows"] == last - first + 1 and totals["count"] == 6 * totals["rows"],
        "Lattice total count",
    )
    require(
        (ROOT / "gain55/lattice.sha256").read_text().strip() == totals["sha256"],
        "Lattice checksum metadata",
    )
    params = (ROOT / "gain55/boxes.txt").read_text(encoding="utf-8").splitlines()
    transcript = (ROOT / "gain55/results.txt").read_text(encoding="utf-8").splitlines()
    begin = (
        next(i for i, line in enumerate(transcript) if line.startswith("J0 J1 ")) + 1
    )
    end = next(
        i
        for i, line in enumerate(transcript)
        if line.startswith("Geometrically excluded:")
    )
    results = transcript[begin:end]
    require(len(results) == len(params) == expected["rectangles"], "Rectangle count")
    margins = []
    for i, (box, row) in enumerate(zip(params, results), 1):
        values = row.split()
        require(box.split()[:4] == values[:4], f"Parameters on row {i}")
        if values[4:] == ["-"]:
            continue
        lower, upper, gap = map(int, values[4:])
        require(lower - upper == gap > 0, f"Comparison on row {i}")
        margins.append((gap, i))
    require(len(margins) == expected["comparisons"], "Comparison count")
    require(
        len(results) - len(margins) == expected["geometric_exclusions"],
        "Exclusion count",
    )
    require(
        min(margins)
        == (expected["minimum_gap_millionths"], expected["critical_row_1_based"]),
        "Minimum gap",
    )
    print(f"Verified {len(hashes)} file hashes and {len(results)} recorded rows.")
    print("To recompute the primary checks run bash gain55/verify.sh --check")


if __name__ == "__main__":
    main()
