"""Rebuild the integer certificates for the mod-25 finite question."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from itertools import product
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def jobs():
    for line in (ROOT / 'jobs.txt').read_text().splitlines():
        z, u, groups, *patterns = line.split()
        require(int(groups) in (1, 2, 5), line)
        require(1 <= int(u) <= int(z) <= 2 * int(u), line)
        for word in patterns:
            require(len(word) == 5 and all(i in '012345' for i in word), word)
            yield z, u, groups, word


def check_coverage(work):
    # If g dominates f, enlarge the omitted set of first-digit counts f to
    # one with counts g after multiplication by a unit. The stronger tilt at g
    # can be reduced to the target tilt by interpolation with the uniform law.
    targets = {16: Fraction(1, 4), 17: Fraction(4, 15),
               18: Fraction(3, 11), 21: Fraction(1, 3)}
    laws = {}
    for z, u, _, word in work:
        g = tuple(map(int, word))
        tilt = Fraction(int(z), int(z)+4*int(u))
        for t in range(1, 5):
            q = tuple(g[t*j % 5] for j in range(5))
            laws[q] = max(laws.get(q, 0), tilt)
    for k, target in targets.items():
        for f in product(range(6), repeat=5):
            if sum(f) == 25-k:
                require(any(tilt >= target and all(a >= b for a, b in zip(g, f))
                            for g, tilt in laws.items()), f'uncovered {k} {f}')
    extra = sum((targets[max(j for j in targets if j <= k)] - Fraction(1, 5))
                for k in range(16, 26))
    require(extra == 1+Fraction(1, 660), 'wrong barycenter allowance')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers', type=int, default=1)
    args = parser.parse_args()
    work = list(jobs())
    check_coverage(work)
    print(f'Coverage verified, replaying {len(work)} tables.', flush=True)
    with tempfile.TemporaryDirectory() as tmp:
        binary = Path(tmp) / 'check'
        subprocess.run(['c++', '-std=c++17', '-O3', '-march=native',
                        ROOT / 'check.cpp', '-o', binary], check=True)

        def verify(job):
            z, u, groups, word = job
            text = subprocess.run([binary, *job], text=True, check=True,
                                  stdout=subprocess.PIPE).stdout.strip()
            require(text.split()[:5] == ['PASS', word, z, u, groups], job)
            print(text, flush=True)

        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            list(pool.map(verify, work))
    print('Mod 25 passed.')


if __name__ == '__main__':
    main()
