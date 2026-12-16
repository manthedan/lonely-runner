#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["markdown-it-py==3.0.0", "mdurl==0.1.2"]
# ///
"""Run the finite checks in the top-level preprint directories."""

import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from time import monotonic

from check_links import check_links, preprint_directories
from lint_math import ROOT

# Check coverage independently of exit status. Several defaults are shorter
# than the published runs, and some empty ranges exit successfully.
CHECKS = {
    "bounded-height/check_bounded_height.py": (
        [],
        [
            "Terminal tables (modulus, tested, passing) [(2, 144, 45), (4, 20736, 2557), (8, 390625, 916)]",
            "Nonempty invariant opposite-even patterns 7",
            "Profiles (modulus, tested, surviving dilations)",
            "Signed surplus instances 24575",
            "Residue root counts 4485",
        ],
    ),
    "bounded-height/check_dense.py": (
        [],
        [
            "Nonzero-residue costs, avoidance proportions and active-hole counts passed.",
            "Retained intervals tested: 295649",
            "Small-multiplier exclusion intervals tested: 12626",
        ],
    ),
    "bounded-height/check_rows.py": (
        ["180"],
        ["Counter({'single': 315688, 'ordinary': 169757, 'short': 16119, 'denominators': 1899})"],
    ),
    "coprime-three/check.py": (
        [],
        [
            *(f"Checked coverage at {p} x {q}" for p in (7, 13) for q in (13, 19, 25)),
            "Checked all nine distances modulo 19.",
            "Checked high-label maximum 1271/1296",
            "All 39 eight-pair matchings verified.",
            "All 890 eighteen-pair matchings verified.",
            "All 461 additional twenty-pair matchings verified.",
        ],
    ),
    "coprime-middle/check.py": (
        [],
        [
            f"{value}/1000000 (rounded down), limit {limit}"
            for value, limit in (
                (23392, "1/40"), (11177, "1/50"), (140114, "3/20"),
                (261127, "7/25"), (749430, "39/50"), (153262, "2/5"),
                (4582, "1/100"), (20510, "1/40"), (81233, "3/25"),
                (154573, "17/100"), (381302, "1/2"), (126596, "2/5"),
            )
        ],
    ),
    "coprime-thirds/check.py": (["79"], ["All 941,280 cases through size 79 passed."]),
    "primitive-differences/check.py": (
        ["47"],
        [f"q={q}" for q in (13, 17, 19, 23, 29, 31, 37, 41, 43, 47)],
    ),
    "coprime-thirds/extrema.cpp": (
        ["2", "127"],
        [f"n={n}" for n in range(2, 128) if n % 2 == 0 or n % 3 == 0],
    ),
    "coprime-six/check.py": (
        [],
        [
            "Verified 6,204 integer rank certificates.",
            "Verified 15,059 integer packings covering all 353,699 nonempty masks.",
        ],
    ),
    "coprime-six/replay.py": (
        [],
        [
            "Rank combinations and sampling checked. 6204",
            "Packing combinations and completeness checked. 15059 353699",
        ],
    ),
    "odd-normal-coverings/check.py": ([], ["Verified 1,265 integer certificates."]),
    "even-normal-coverings/primes.py": ([], ["Prime estimates and discrepancy checked exactly."]),
    "primitive-differences/small.py": (
        [],
        [
            "q=5 checked 85 choices",
            "q=7 checked 1035 choices",
            "q=11 checked 80938 choices",
        ],
    ),
    "primitive-matching/check_matching.py": (
        [],
        [
            *(f"checked p {p}" for p in (3, 5, 7, 11, 13, 17, 19)),
            "checked small-prime concentration",
        ],
    ),
    "primitive-matching/check_matching_many.py": (
        [],
        [f"p {p} forms {k} exponent" for k in range(3, 8) for p in (11, 7, 5) if p != 5 or k <= 5],
    ),
    "primitive-matching/stress_exchange.cpp": (
        [],
        [f"modulus {n} nontrivial translations {2**n - 2}" for n in (3, 5, 6, 7, 10, 15, 21, 22)],
    ),
}


def check_output(name, output):
    lines = output.splitlines()
    for expected in CHECKS[name][1]:
        if not any(line == expected or line.startswith(expected + " ") for line in lines):
            raise SystemExit(f"{name}: missing result: {expected}")
    if name == "coprime-thirds/extrema.cpp":
        counts = re.findall(r" examples=(\d+) ", output)
        if len(counts) != 84 or sum(map(int, counts)) != 104:
            raise SystemExit(f"{name}: expected 104 maximizers across 84 orders")


def run(name):
    start = monotonic()
    source = ROOT / name
    args, _ = CHECKS[name]
    with TemporaryDirectory() as tmp:
        if source.suffix == ".cpp":
            binary = Path(tmp) / source.stem
            subprocess.run(
                ["g++", "-std=c++20", "-O3", "-Wall", "-Wextra", source, "-o", binary], check=True
            )
            command = [binary]
        else:
            command = [sys.executable, "-IB", source]
        result = subprocess.run(
            command + args, cwd=source.parent, text=True, stdout=subprocess.PIPE, check=False
        )
        if result.returncode:
            print(result.stdout, file=sys.stderr)
            raise SystemExit(f"{name} failed (exit {result.returncode})")
    check_output(name, result.stdout)
    print(f"Verified {' '.join([name, *args])} ({monotonic() - start:.2f}s)", flush=True)


def main():
    start = monotonic()
    check_links()
    sources = {
        str(path.relative_to(ROOT))
        for directory in preprint_directories()
        for path in directory.iterdir()
        if path.suffix in (".cpp", ".py") and path.name != "generate.py"
        # Optional SAT search, outside the proof and dependent on python-sat.
        and path != ROOT / "coprime-middle/small.py"
    }
    if sources != CHECKS.keys():
        raise SystemExit(f"Update CHECKS for {sorted(sources ^ CHECKS.keys())}")
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(run, CHECKS))
    print(f"Verified {len(CHECKS)} preprint checks in {monotonic() - start:.2f}s.")


if __name__ == "__main__":
    main()
