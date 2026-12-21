"""Exact coverage and table verification for the five-adic count tests."""
import argparse
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from math import comb
from pathlib import Path

UPPER = (
    (2, 1, 1, 's', 0, ('51111', '11232', '11322', '11331', '21123',
                        '21132', '21231', '31113', '31122', '31221', '41112')),
    (2, 1, 5, 's', 0, ('11124', '11142', '11223', '11241', '21114')),
    (2, 1, 1, 'a', 0, ('12222', '01111', '21222', '10111', '11133', '00022')),
    (2, 1, 5, 'a', 0, ('00033', '00032', '00033', '00023')),
    (17, 9, 5, 's', 1, ('11115',)),
    (19, 10, 5, 'a', 1, ('11115', '00004')),
)
MISSING = (
    (3, 2, 5, 's', 0, ('11225', '31115', '21125', '21152', '21251',
                        '51113', '51122', '51221')),
    (16, 11, 5, 's', 0, ('11235', '11352', '21135', '21153', '21351', '00522')),
    (16, 11, 5, 'a', 0, ('11522', '00511')),
)


def coefficient(d, f, i):
    return sum((-1)**j * comb(d, j) * comb(f, i-j)
               for j in range(max(0, i-f), min(i, d)+1)) % 5


def local():
    subsets = [tuple(i for i in range(5) if k >> i & 1) for k in range(32)]
    table = {}
    for h, a, b in product(subsets, repeat=3):
        pairs = [(i, j) for i in a for j in b if (i+j) % 5 not in h]
        key = (len(h), len(a), len(b))
        u, d = table.get(key, (5, 5))
        table[key] = (min(u, len({i for i, j in pairs})),
                      min(d, len({(j-i) % 5 for i, j in pairs})))
    assert len(table) == 216
    for (f, a, b), (u, d) in table.items():
        expected = 0 if b == 0 or f == 5 else (a if b > f else max(0, a+b-f-1))
        assert expected == u
        for t in range(d):
            assert any(0 <= t+f-i < b and coefficient(t, f, i)
                       for i in range(a))
    for m in range(5):
        for n in range(5):
            assert bool(coefficient(n, m, m)) == (m != n or m % 2 == 0)
    print('Verified 216 local minima and 25 digit tests.')


def rotations(s):
    return {tuple(int(s[k*i % 5]) for i in range(5)) for k in range(1, 5)}


def jobs(batch, z, v, weak):
    result = set()
    for a, b, _, mode, needed, words in batch:
        if a*v < b*z or needed > weak:
            continue
        h = 1 if mode == 's' else 2
        for j in range(0, len(words), h):
            for k in range(1, 5):
                result.add(tuple(tuple(int(words[l][k*i % 5]) for i in range(5))
                                 for l in (j, j+h-1)))
    return result


def covered(p, q, options):
    return any(all(i <= u and j <= v for i, j, u, v in zip(p, q, a, b))
               for a, b in options)


def common(f):
    return tuple(min(5, x+1) for x in f)


def split(f):
    # Here sum(phi_i) < 1. Only one equal positive increment is possible.
    # If it occurs, there is at most one further positive increment.
    for h in product(range(3), repeat=5):
        if any(x == 5 and y for x, y in zip(f, h)):
            continue
        if h.count(2) > 1 or (2 in h and h.count(1) > 1):
            continue
        p = tuple(x + int(y >= 1) for x, y in zip(f, h))
        q = tuple(x + int(y >= 2) for x, y in zip(f, h))
        yield p, q


def coverage():
    sharp = jobs(UPPER, 2, 1, 0)
    thin = jobs(UPPER, 17, 9, 1)
    thinner = jobs(UPPER, 19, 10, 1)
    broad = jobs(MISSING, 3, 2, 0)
    narrow = jobs(MISSING, 16, 11, 0)
    sparse = rotations('00004')
    counts = [0]*4
    for f in product(range(6), repeat=5):
        p = common(f)
        if sum(f) <= 4:
            if f in sparse:
                assert covered(p, p, thin) and covered(p, f, thinner)
                # t_i=4 exactly on the exceptional digit
                u = tuple(max(1, x) for x in f)
                assert covered(u, u, sharp)
                counts[0] += 1
            elif sum(f) < 4:
                assert covered(p, p, sharp)
                counts[1] += 1
            else:
                for u, v in split(f):
                    assert covered(u, v, sharp)
                    counts[2] += 1
        if 5 in f and sum(f) <= 7:
            if sum(f) <= 6:
                assert covered(p, p, broad)
            else:
                for u, v in split(f):
                    assert covered(u, v, narrow)
                    counts[3] += 1
    print('Counts of sparse, ordinary, split upper and split missing profiles', *counts)


def verify(batch, workers):
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp)/'verify'
        src = Path(__file__).resolve().with_name('count5.cpp')
        subprocess.run(['c++', '-std=c++17', '-O3', '-march=native',
                        src, '-o', exe], check=True)
        commands = []
        for z, v, groups, mode, weak, words in batch:
            size = 1 if mode == 's' else 2
            assert len(words) % size == 0
            for k in range(0, len(words), size):
                pair = words[k:k+size]
                args = [str(z), str(v), str(groups), mode, str(weak)]
                commands.append(([exe, *args, *pair], ' '.join(['PASS', pair[0], pair[-1], *args])+' '))

        def run_one(job):
            command, expected = job
            run = subprocess.run(command, stdout=subprocess.PIPE, text=True, check=False)
            line = run.stdout.strip()
            if run.returncode or len(line.splitlines()) != 1 or not line.startswith(expected):
                raise RuntimeError(f'Expected {expected}but received {line} (exit {run.returncode})')
            return line

        with ThreadPoolExecutor(max_workers=workers) as pool:
            for line in pool.map(run_one, commands):
                print(line, flush=True)
        print('Tables verified', len(commands))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    parser = argparse.ArgumentParser()
    parser.add_argument('--replay', choices=['upper', 'missing', 'all'])
    parser.add_argument('--workers', type=int, default=1)
    args = parser.parse_args()
    local()
    coverage()
    if args.replay:
        verify({'all': UPPER+MISSING, 'upper': UPPER, 'missing': MISSING}[args.replay], args.workers)
