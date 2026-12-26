"""Integer-only interval proof. This also gives a pure Python substitute for ranges.cpp."""
from array import array
from itertools import accumulate


def sieve(limit):
    # Entries at index i refer to y=2i+1. All y<10^8 have at most 7 odd primes.
    phi = array("I", range(1, limit+1, 2))
    err = bytearray([1]) * len(phi)
    for i in range(1, len(phi)):
        p = 2*i+1
        if phi[i] == p:
            for j in range(i, len(phi), p):
                phi[j] = (phi[j] // p) * (p-1)
                err[j] <<= 1
    return phi, err


def bound(L, U, phi, err):
    N = U//2
    hist = array("I", [0]) * (N+1)
    for i in range((N+1)//2):
        y, v = 2*i+1, phi[i]
        # Ceil in two stages. This bound is used only if y <= n/2.
        q = ((L-y)*v + y-1)//y - (err[i]-1)
        root_price = max(v, (q+2)//3)
        # k is the number of even positions on this chain.
        k = (N//y).bit_length()-1
        if k:
            floor_even = (3*L*v-8*y*(2*err[i]-1)+24*y-1)//(24*y)
        if k % 2 == 0:
            hist[root_price] += 1
        for j in range(0, k, 2):
            price = v << j
            if price < floor_even:
                price = floor_even
            if price > root_price:
                price = root_price
            hist[price] += 1
    worst, at = -500*N, -1
    for t, capacity in enumerate(accumulate(hist)):
        # The score decreases between successive occupied prices.
        if hist[t]:
            score = 500*capacity - 499*t
            if score > worst:
                worst, at = score, t
    if worst > 0:
        raise ValueError((L, U, worst, at))
    return (L, U, capacity, worst, at)


def blocks(first, last, denominator):
    phi, err = sieve(last//2)
    L = first
    while L <= last:
        U = min(last, L + L//denominator)
        yield bound(L, U, phi, err)
        L = U+1


if __name__ == "__main__":
    count = 0
    for item in blocks(5001, 199999999, 5):
        print(*item, flush=True)
        count += 1
    print("PASS", 5001, 199999999, count)
