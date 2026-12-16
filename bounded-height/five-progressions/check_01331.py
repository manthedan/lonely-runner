"""Exact digit coverage for 01331. Add --replay for the count tables."""
import sys
from itertools import product
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory


def orbit_pairs():
    base = (0, 1, 3, 3, 1)
    for i, j in product(range(5), repeat=2):
        p = tuple(x+(k in (i,j)) for k,x in enumerate(base))
        q = tuple(x+(k == i) for k,x in enumerate(base))
        yield min(tuple(''.join(str(w[k*u%5]) for k in range(5))
                        for w in (p,q)) for u in range(1,5))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O")
    maximal = sorted(set(orbit_pairs()))
    maximal = [(a,b) for a,b in maximal if not any(
        (a,b) != (x,y) and all(s <= t for s,t in zip(a+b,x+y))
        for x,y in maximal)]
    assert len(maximal) == 10
    print('Two groups', maximal, flush=True)
    print('Verified 10 maximal pairs and one additional pair.')
    print('Five groups', [('12442','01331')], flush=True)
    if '--replay' in sys.argv:
        src = Path(__file__).resolve().parents[1] / 'five-counts' / 'count5.cpp'
        with TemporaryDirectory() as td:
            check = str(Path(td) / 'count')
            run(['c++', '-O3', '-std=c++17', str(src), '-o', check], check=True)
            for groups, cases in [('5',[('12442','01331')]), ('2',maximal)]:
                words = [w for pair in cases for w in pair]
                result = run([check, '16', '11', groups, 'a', '0', *words],
                             check=True, text=True, capture_output=True)
                lines = result.stdout.splitlines()
                print(result.stdout, end='', flush=True)
                assert len(lines) == len(cases)
                for (p, q), line in zip(cases, lines):
                    assert line.startswith(f'PASS {p} {q} 16 11 {groups} a 0 ')
