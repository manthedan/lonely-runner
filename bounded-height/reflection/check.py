"""Exact price, tail and finite-table checks using only Python 3 and a C++ compiler."""
import argparse
import subprocess
import tempfile
from bisect import bisect_right
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F
from itertools import combinations
from math import isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
GRID = 720
SCALE = 10**10
BOUND = F(13, 20)


def price_check():
    a, r, x = F(6, 7), F(2, 7), F(14, 23)
    gamma = 1 / BOUND - 1
    assert gamma == F(7, 13)
    assert x*(F(5, 2)-a) == 1 and 3*r == a
    assert 4*F(7, 25)/5-F(1, 5) == F(3, 125) > gamma/25
    primes = [p for p in range(11, 1001) if all(p % q for q in range(2, isqrt(p)+1))]
    s = sum(F(1, p*(p-1)) for p in primes)+F(1, 1000)
    assert s < 1 and 1/(1-s) < F(26, 25)
    L = (4*F(7, 5)/5 + F(5, 4)/5)*F(26, 25)
    assert L == F(1781, 1250) and 2*r*x*(L-1) < 1
    C = x*(1+2*r*x)/(1-r*x)/(1-2*r*x*(L-1))
    assert C == F(271250, 232769)
    loss = r*(C+x/(1-r*x))
    assert loss == F(126504, 232769)
    goal = F(7, 6)+F(1, 500)
    assert 1+r*x+min(0, gamma-loss) > goal
    assert 1+gamma-r*x > goal
    assert a*goal == 1+F(3, 1750)
    print("Price and cutoff inequalities passed", flush=True)


def rates():
    ordinary, tagged = {}, {11: []}
    for line in (ROOT/"ordinary.txt").read_text().splitlines():
        p, h, k, t = map(int, line.split())
        assert 11 <= p <= 263 and 0 < h <= 39 and h < k < p*h <= 510 and 0 < t < p*h
        ordinary.setdefault(p, []).append((F(k-h, (p-1)*h), F(t, p*h+t)))
    for line in (ROOT/"tag-rates.txt").read_text().splitlines():
        p, h, step, *ts = map(int, line.split())
        assert p not in tagged and p >= 13 and h > 0 and step > 0 and ts
        tagged[p] = [(F(i*step, (p-1)*h), F(t, 10000)) for i, t in enumerate(ts, 1)]
    assert tagged.keys() == ordinary.keys()
    assert sum(map(len, ordinary.values())) == 434 and sum(map(len, tagged.values())) == 586
    return ordinary, tagged


def budgets(groups):
    scale = 10**22
    m = 5_000_000
    sieve = bytearray([1])*(2*m)
    for p in range(2, isqrt(2*m-1)+1):
        if sieve[p]:
            sieve[p*p::p] = bytes((2*m-1-p*p)//p+1)
    assert groups == [p for p in range(11, 67) if sieve[p]]+[67, 97, 131, 263]
    w = dict.fromkeys(groups, 0)
    product = scale
    for p in range(11, 2*m, 2):
        if not sieve[p]:
            continue
        key = groups[bisect_right(groups, p)-1]
        assert key == p or 67 <= key <= p
        w[key] += -(-product // (p-1)**2)
        product = -(-product*p // (p-1))
    w[groups[-1]] += -(-product // (2*(m-1)))
    return {p: F(v, scale) for p, v in w.items()}


def check():
    ordinary, tagged = rates()
    primes = sorted(ordinary)
    groups = range(len(primes))
    eligible = [i for i in groups if primes[i] <= 61]
    nodes = [tuple(t) for d in range(3) for t in combinations(eligible, d)]
    mask = {sum(1 << i for i in u): u for u in nodes}
    capacity = {u: [0]*GRID for u in nodes}
    gains = {(ch, i, u): F() for ch in 'ac' for u in nodes for i in groups}
    for line in (ROOT / "tree-allocation.txt").read_text().splitlines():
        ch, *data = line.split()
        i, m, level, share = map(int, data)
        assert ch in ('a', 'c') and i in groups and 0 <= level < GRID
        u = mask[m]
        assert all(j < i for j in u) and share > 0
        for v in nodes:
            if v[:len(u)] == u and (v == u or i < v[len(u)]):
                capacity[v][level] += share
        tab = ordinary if ch == 'a' else tagged
        end = F(level+1, GRID)
        rate = max((r for t, r in tab[primes[i]] if t >= end), default=F())
        gains[ch, i, u] += rate * F(share, GRID*SCALE)
    assert all(max(row) <= SCALE for row in capacity.values())
    need = budgets(primes)
    ratios = {}
    for i in groups:
        delivered = {}
        for u in reversed(nodes):
            if u and u[-1] >= i:
                continue
            extra = F()
            if len(u) < 2:
                for j in eligible:
                    if j < i and (not u or u[-1] < j):
                        q = primes[j]
                        extra += F(q, (q-1)**2) * delivered[u+(j,)]
            delivered[u] = gains['a', i, u] + min(gains['c', i, u], extra)
        p = primes[i]
        ratios[p] = need[p] / delivered[()]
    cost = max(ratios.values())
    print("Nodes", len(nodes), "Groups", len(primes))
    print("Budget upper bound", cost)
    assert cost < BOUND
    print("Certified below", BOUND)


def check_and_replay(workers):
    with tempfile.TemporaryDirectory() as folder:
        def compile_table(name):
            exe = Path(folder)/name
            subprocess.run(['c++', '-O3', '-march=native', str(ROOT/(name+'.cpp')), '-o', str(exe)], check=True)
            return exe

        rows = (ROOT/'ordinary.txt').read_text().splitlines()
        tags = (ROOT/'tag-rates.txt').read_text().splitlines()
        # Each tagged prime has its own monotonicity check, so keep its
        # whole line intact. Small ordinary batches balance different grids.
        def verify_tag(i):
            path = Path(folder)/f'tag-{i}.txt'
            path.write_text(tags[i]+'\n')
            count = len(tags[i].split())-3
            proc = subprocess.run([tag, path], check=True, text=True, stdout=subprocess.PIPE)
            assert proc.stdout.splitlines()[-1] == f'Total thresholds checked {count}'
            return count

        def verify_rows(part):
            proc = subprocess.run([ordinary], check=True, text=True,
                                  input='\n'.join(part)+'\n', stdout=subprocess.PIPE)
            assert proc.stdout.strip() == f'Verified {len(part)} rounded potentials.'
            return len(part)

        with ThreadPoolExecutor(max_workers=workers) as pool:
            # Overlap the prime budget sieve with the two fresh builds.
            builds = pool.map(compile_table, ('ordinary', 'tag'))
            pool.submit(check).result()
            ordinary, tag = builds
            tagged = [pool.submit(verify_tag, i) for i in range(len(tags))]
            batches = (rows[i:i+8] for i in range(0, len(rows), 8))
            ordinary_count = sum(pool.map(verify_rows, batches))
            tag_count = sum(job.result() for job in tagged)
        assert ordinary_count == 434 and tag_count == 586
        print("Exact tables checked", ordinary_count, "ordinary and", tag_count, "tagged")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    parser = argparse.ArgumentParser()
    parser.add_argument('--workers', type=int, default=2)
    args = parser.parse_args()
    if args.workers <= 0:
        parser.error('Use a positive worker count')
    price_check()
    check_and_replay(args.workers)
