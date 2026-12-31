"""Exact controls for the distinction between fixed-site and free optimization."""
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import sys

for directory in Path(__file__).resolve().parents:
    for base in (directory / 'native', directory / 'base' / 'native'):
        if (base / 'oracle.py').is_file():
            sys.path.insert(0, str(base))
            break
from oracle import exact_p_N


def require(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def price(n, h, ts, q=1):
    v = {q*(n-i) for i in range(1, n) if i not in h}
    for d, t in zip(h, ts):
        v.add(q*t*(n-d))
    require(len(v) == n-1 and min(v) > 0, (n, h, ts, q))
    return n*n*exact_p_N(v, n)


def sweep13(h, ts):
    speeds = set(range(1,13)) - {13-d for d in h}
    speeds.update(t*(13-d) for d,t in zip(h,ts))
    require(len(speeds) == 12, speeds)
    cuts = {F(0),F(1)}
    for v in speeds:
        for a in range(v):
            cuts.update((F(13*a+1,13*v), F(13*(a+1)-1,13*v)))
    xs = sorted(cuts)
    spans = []
    for left,right in zip(xs,xs[1:]):
        t = (left+right)*F(1,2)
        if all(F(1,13)<(v*t)%1<F(12,13) for v in speeds):
            spans.append((left,right))
    total = sum((right-left for left,right in spans),F(0))
    require(169*total == price(13,h,ts), (h,ts,spans))
    return total, spans


def run():
    sites = lists = free = forced_wins = free_wins = 0
    for n in range(9, 25):
        for m in range(1, min(3, (n-1)//4)+1):
            free += 1
            doubles, paired = [], []
            optimizers = []
            for h in combinations(range(1, (n-1)//4+1), m):
                sites += 1
                values = []
                menus = []
                for ts in product(*(range(2, 1+(n-1)//(2*d)) for d in h)):
                    require(all(2*d*t < n for d,t in zip(h,ts)), (n,h,ts))
                    values.append(price(n,h,ts))
                    menus.append(ts)
                    lists += 1
                doubles.append(values[0])
                paired.append(min(values))
                optimizers.append((h,menus[values.index(min(values))]))
                forced_wins += int(paired[-1] < doubles[-1])
            free_wins += int(min(paired) < min(doubles))
            if min(paired) < min(doubles):
                print("strict paired win, n,m,omissions and multipliers,best paired,best legal doubles",n,m,optimizers[paired.index(min(paired))],min(paired),min(doubles))
    print('small N, free problems, fixed sets, tested lists', 16, free, sites, lists)
    print('strict finite improvements over doubles, fixed and free', forced_wins, free_wins)
    options = [(sweep13(h,(2,2))[0],h) for h in combinations(range(1,7),2)]
    winner, spans = sweep13((1,3),(3,2))
    require(min(options)==(F(3,286),(1,2)) and winner == F(1,117), (options,winner))
    print('N=13 exhaustive across all doubles, strict lengths',len(options),min(options),winner)
    print('mixed strict intervals',spans)
    h = (2,16)
    gain = price(182,h,(2,2))-price(182,h,(3,2))
    require(gain == F(143,249), gain)
    print('N=182, fixed positions, gain from a triple', gain)
    for q in (1,2,3,7):
        require(price(14,(1,2),(2,3),q)==price(14,(1,2),(2,3)),q)
    print('dilation controls',4)


if __name__ == '__main__':
    run()
