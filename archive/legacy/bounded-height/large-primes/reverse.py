"""Optional second check of the tables. Requires NumPy. Run without -O."""

from functools import lru_cache
from math import comb
from pathlib import Path
import numpy as np


@lru_cache(None)
def binomial(n, p, sign=1):
    return np.array([sign**i * comb(n, i) % p for i in range(n+1)],
                    dtype=np.int64)


def polynomial(p, n, k):
    q = p*p
    K = (q*k+n-1)//n
    bounds = np.zeros((n+1, n+1), dtype=np.int64)
    first = 1+(n*np.arange(2*q+4)+q-1)//q
    for d in range(q):
        c = np.convolve(binomial(K, p), binomial(d, p, -1))
        left = np.flatnonzero(c % p)
        right = K+d-left
        for i, j, v in [(left, right, d), (left+1, right, d+1),
                        (left, right+1, d+1)]:
            a, b = first[i], first[j]
            good = (a <= n) & (b <= n)
            np.maximum.at(bounds, (a[good], b[good]), v*n//q)
    return np.maximum.accumulate(np.maximum.accumulate(bounds, axis=0), axis=1)


def verify(p, h, k, t):
    n = p*h
    a, b, f, g = np.ogrid[:n+1, :n+1, :2, :2]
    loss = a+b-n+t*(f+g-1)
    d = np.maximum(np.maximum(a, b)-k-1, a+b-k-2*h-1).clip(0, n)
    if p < 31:
        d = np.maximum(d, polynomial(p, n, k)[:, :, None, None])
    second = np.where(a+b > n+k, 0, n-d)
    flag2 = (a+b <= n+k).astype(int)
    first = np.minimum(n, n-a+np.where(b > k, 0, np.minimum(k, k+h+1-b)))
    flag1 = 1-(b > k)*f
    assert first.min() >= 0 and second.min() >= 0
    potential = np.minimum(np.minimum(a+t*f, b+t*g), n-second+(1-flag2)*t)
    lower = np.maximum(0, loss)

    # Start at the upper bound and decrease until every edge is satisfied.
    for step in range(201):
        slack = potential-loss
        for axis in range(4):
            np.minimum.accumulate(slack, axis=axis, out=slack)
        new = np.minimum(potential, slack[first, second, flag1, flag2])
        new = np.minimum(new, new.transpose(1, 0, 3, 2))
        assert np.all(new >= lower)
        if np.array_equal(new, potential):
            return step
        potential = new
    raise AssertionError((p, h, k, t))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run this check with assertions enabled.')
    count = 0
    for line in Path(__file__).with_name('weights.txt').read_text().splitlines():
        p, h, step, *weights = map(int, line.split())
        rounds = [verify(p, h, h+i*step, t)
                  for i, t in enumerate(weights, 1)]
        print('Base', p, 'checked', len(rounds), 'max changes', max(rounds))
        count += len(rounds)
    assert count == 183
