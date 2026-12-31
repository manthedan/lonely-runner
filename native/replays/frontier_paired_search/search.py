"""Finite paired optimization and exact truncation of both full price orders."""
from argparse import ArgumentParser
from digit_io import natural, show
from bisect import bisect_left
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt


def require(value, *detail):
    if not value:
        raise ArithmeticError(detail)


def valid(n, m):
    if not (m >= 1 and 4 * m < n):
        raise ValueError("Require 1 <= m < N/4")


def depth_limit(n, price):
    """Discard a terminal range above the last possibly cheap odd sink."""
    require(price >= 1)
    size = (n - 1) // 4
    bits = n.bit_length()
    top = 4096
    while top < 16 * bits or top <= 1024 * price * (2 * top).bit_length():
        top *= 2
    top = min(size, top - 1)
    if top <= 64:
        return top
    # In [a,b] every prime b<=p<2a is usable unless it divides N-d.
    # Ignore enough of the smallest ones for all possible q=N-d.
    isprime = bytearray([1]) * (2 * top)
    for p in range(2, isqrt(2 * top - 1) + 1):
        if isprime[p]:
            start = p*p
            isprime[start::p] = bytearray(1 + (2 * top - 1 - start) // p)
    primes = [p for p in range(3, 2 * top, 2) if isprime[p]]
    sums = [0]
    for p in primes:
        sums.append(sums[-1] + p)

    def last(a, b):
        if b <= 64:
            return b
        if a >= 3:
            lo = bisect_left(primes, b) + (bits-1) // (b.bit_length()-1)
            hi = bisect_left(primes, 2*a)
            if lo < hi and 2*a*(hi-lo-price) > sums[hi]-sums[lo]:
                return 0
        if a == b:
            return a
        mid = (a+b)//2
        return last(mid+1, b) or last(a, mid)
    return last(1, top)


def screened(n, limit, price):
    """All sites with odd sink at most price. Also filters on any raw price."""
    for d in range(1, limit + 1):
        q = n-d
        # Rounded lower bound. Avoid forming harmonic fractions to reject d.
        lower = 0
        for f in range(d | 1, 2*d, 2):
            if gcd(q, f) == 1:
                lower += 2*d-f
                if lower > 2*d*price:
                    break
        else:
            yield d


def orders(n, m, modified=True):
    """Price order, as a sequence of m depths. The full graph is implicit."""
    valid(n, m)
    from paired_flow import minimum
    price = 2*m
    limit = depth_limit(n, price)
    keep = []
    arcs = {}
    incoming = {}
    isolated = set()
    # Visit in reverse order. All incident arcs from still possible larger
    # vertices are included even if we have yet to test the target for isolation.
    for d in range(limit, 0, -1):
        q = n-d
        raw = []
        lower = 0
        cap = price + incoming.get(d, 0)
        for f in range(d | 1, 2*d, 2):
            if gcd(q, f) == 1:
                lower += 2*d-f
                if lower > 2*d*cap:
                    break
        else:
            w = F(0)
            sink = F(0)
            for f in range(d, 2*d):
                if gcd(q, f) == 1:
                    c = F(n*(2*d-f), q*f)
                    w += c
                    if f%2:
                        sink += c
                    else:
                        raw.append((d-f//2, c))
            if sink > cap:
                continue
            if modified and w*w < d:
                if w > price:
                    continue
                isolated.add(d)
            else:
                for e,c in raw:
                    incoming[e] = incoming.get(e, 0) + c
            keep.append(d)
            arcs[d] = (raw, sink)
    keep.sort()
    k = len(keep)
    require(k >= m)
    ids = {d:j+1 for j,d in enumerate(keep)}
    net = {}
    for d in keep:
        raw, sink = arcs[d]
        for e,c in raw:
            if e not in ids or d in isolated or e in isolated:
                sink += c
            else:
                net[ids[d],ids[e]] = c
        net[ids[d],k+1] = sink
    picked = frozenset()
    ans = []
    for j in range(1,price+1):
        nxt = minimum(net,k,j)
        require(picked <= nxt)
        ans.extend(keep[i-1] for i in sorted(nxt-picked))
        if len(ans) >= m:
            return ans[:m]
        picked = nxt
    raise ArithmeticError("Prefix shorter than budget")


def raw_menu(n, d, cap):
    """Enumerate admissible t until the raw single price exceeds cap."""
    q = n-d
    h = F(0)
    count = 0
    f = d
    for t in range(2, (n-1)//(2*d)+1):
        while f < t*d:
            if gcd(q,f) == 1:
                h += F(d, f)
                count += 1
            f += 1
        c = F(2*n,q) * (h - F(count,t))
        if c > cap:
            return
        yield t, c


def clear_width(n, choices, d, f, lo, hi):
    """Remaining length in one oriented scaled original-failure interval."""
    q = n-d
    if gcd(q,f) != 1 or hi <= lo:
        return F(0)
    inv = pow(f,-1,q)
    intervals = []
    for i,u in choices:
        if i == d:
            continue
        j = (u*(d-i)*inv) % q
        if j <= u:
            v = u*(n-i)
            a, b = F(j*n-q,v), F(j*n+q,v)
            if a < hi and lo < b:
                intervals.append((max(lo,a),min(hi,b)))
    total = F(0)
    for a,b in sorted(intervals):
        total += max(F(0), a-lo)
        lo = max(lo,b)
    return total + hi-lo


def paired_price(n, choices):
    """Exact N^2 p_N for a paired placement without constructing the progression."""
    require(len({d for d,t in choices}) == len(choices))
    require(all(1<=d and 2<=t and 2*t*d<n for d,t in choices))
    price = F(0)
    for d,t in choices:
        z = F(1,t)
        measure = F(0)
        for f in range(d, t*d):
            measure += clear_width(n,choices,d,f,z,F(d,f))
        for e,_ in choices:
            if e < d:
                f = n-e
                measure += clear_width(n,choices,d,f,max(z,F(d,f)),F(1))
        price += F(2*n,n-d)*measure
    return price


def best_paired(n,m):
    """An exact optimizer within the paired class. Exponential in the budget."""
    valid(n,m)
    winner = tuple((d,2) for d in range(1,m+1))
    best = paired_price(n,winner)
    cap = min(F(30*m), best+12*(m-1))
    if not cap:
        return best,winner
    if m==1 and n>8 and paired_price(n,((2,2),))==0:
        return F(0),((2,2),)
    ceil_cap = (cap.numerator+cap.denominator-1)//cap.denominator
    limit = depth_limit(n,ceil_cap)
    menus = {}
    for d in screened(n,limit,ceil_cap):
        menu = list(raw_menu(n,d,cap))
        if menu:
            menus[d] = menu
    for depths in combinations(menus,m):
        for mult in product(*(menus[d] for d in depths)):
            if sum((c for t,c in mult),F(0)) > best+12*m*(m-1):
                continue
            trial = tuple((d,w[0]) for d,w in zip(depths,mult))
            value = paired_price(n,trial)
            if value < best:
                best,winner = value,trial
                if best == 0:
                    return best,winner
    return best,winner


if __name__ == '__main__':
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('N', type=natural, help='Decimal, hexadecimal or - for standard input')
    cli.add_argument('m', type=natural)
    cli.add_argument('--mode', choices=['order','original','exact'], default='order')
    args = cli.parse_args()
    valid(args.N,args.m)
    if args.mode == 'exact':
        val,changes = best_paired(args.N,args.m)
        bits = args.N.bit_length()
        print('Paired minimum in N^2 units', show(val))
        print('Depth and multiplier',show(changes))
        print('Unrestricted equality certified by zero or size test',
              val==0 or (bits >= 64 and bits >= 512*bits.bit_length()**2
                         and bits > 131072*args.m*bits.bit_length()))
    else:
        print('Depths in entry order',show(orders(args.N,args.m,args.mode=='order')))
