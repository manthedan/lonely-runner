#!/usr/bin/env python3
"""Check the release contents and the published transcript without running the proof."""

import hashlib
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def unique_keys(pairs):
    result = dict(pairs)
    require(len(pairs) == len(result), "Duplicate manifest key")
    return result


def inventory():
    # Skip generated dependencies without descending into a Mathlib build.
    files = set()
    for directory, dirs, names in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in (".git", ".lake", ".venv", "__pycache__")]
        for name in names:
            path = (Path(directory) / name).relative_to(ROOT).as_posix()
            if path != "manifest.json" and not path.endswith(".pyc"):
                files.add(path)
    return files


def check_summary(lines, expected):
    profiles = [re.fullmatch(
        r"type (\d+) p (\d+) knots (\d+): \d+ lines, (\d+) points, (\d+) rising edges",
        line,
    ) for line in lines if line.startswith("type ")]
    require(len(profiles) == expected["profile_tests"] == 19 and all(profiles),
            "Profile count or format")
    labels = [(3, 2, 16), (4, 2, 8)]
    labels += [(t, p, 18) for p, t in [(2, 0), (2, 1), (3, 0), (3, 1), (5, 1), (7, 1)]]
    labels += [(2, p, 18) for p in (11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)]
    require([tuple(map(int, m.groups()[:3])) for m in profiles] == labels, "Profile labels")
    require(sum(int(m[4]) for m in profiles) == expected["point_line_incidences"]
            and sum(int(m[5]) for m in profiles) == expected["rising_edges"],
            "Profile totals")
    mixed = expected["mixed_continuous_upper_millionths"]
    goals = [10000, 4500, 1600, 300, 7500]
    require(len(mixed) == len(goals) and all(
        0 <= bound <= goal and f"{i} continuous {bound}/1000000, goal {goal}" in lines
        for i, (bound, goal) in enumerate(zip(mixed, goals))
    ), "Mixed continuous bounds")
    for key, prefix in [
        ("low_continuous_upper_millionths", "AUX low sum, N >= 2100: "),
        ("low_finite_upper_millionths", "AUX low sum, n >= 9, N < 2100: peak "),
    ]:
        bound = expected[key]
        require(0 <= bound <= 403000 and bound % 10 == 0 and
                any(line.startswith(f"{prefix}{bound // 10}/100000") for line in lines), key)


def main():
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"),
                          object_pairs_hook=unique_keys)
    hashes = manifest["sha256"]
    # Count separately so deleting both a file and its entry also fails.
    require(len(hashes) == 122 and hashes.keys() == inventory(), "Package inventory")
    for name, digest in hashes.items():
        path = ROOT / name
        require(path.resolve().is_relative_to(ROOT), f"Outside package: {name}")
        require(path.is_file() and not path.is_symlink(), f"Missing file: {name}")
        require(
            hashlib.sha256(path.read_bytes()).hexdigest() == digest, f"Changed: {name}"
        )

    expected = manifest["primary"]["expected"]
    totals = manifest["primary"]["raw_lattice_totals"]
    claim = manifest["claim"]
    require(claim["n_min"] == 2
            and claim["radius_times_n"] == {"numerator": 211, "denominator": 400}
            and claim["gain_over_one_over_2n"] == {"numerator": 211, "denominator": 200}
            and claim["event_measure"] == {
                "operator": ">", "numerator": 1, "denominator": 10**14,
            }, "Claim constants")
    first, last = expected["finite_integer_range_inclusive"]
    require((first, last, expected["continuous_N_min"]) == (9, 2215, 2100),
            "Lattice range")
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
    require(len(transcript) == manifest["primary"]["transcript_line_count"], "Transcript length")
    check_summary(transcript, expected)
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
    _, critical = min(margins)
    rectangle = expected["critical_rectangle_millionths"]
    require(list(map(int, results[critical-1].split()[:6])) == [
        *rectangle["J"], *rectangle["low_mass"],
        expected["critical_lower_millionths"], expected["critical_upper_millionths"],
    ], "Critical comparison")
    print(f"Verified {len(hashes)} file hashes and {len(results)} recorded rows.")
    print("To recompute the primary checks run bash gain55/verify.sh --check")


if __name__ == "__main__":
    main()
