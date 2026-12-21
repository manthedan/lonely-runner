"""Exact finite interval checks of the private-hit digit test. Python 3.10+."""

from collections import defaultdict
from itertools import product
from math import gcd, lcm, prod


def require(condition):
    if not condition:
        raise AssertionError


def prime_part(v, p):
    d = 1
    while v % p == 0:
        v //= p
        d *= p
    return d


def prime_powers(q):
    factors = {}
    for p in range(2, q + 1):
        if q % p == 0:
            factors[p] = prime_part(q, p)
            q //= factors[p]
    require(q == 1)
    return factors


def pieces(lo, hi, period):
    require(0 < hi - lo <= period)
    first = lo % period
    last = first + (hi - lo)
    if last <= period:
        yield first, last
    else:
        yield first, period
        yield 0, last - period


def sweep(arcs, period):
    events = defaultdict(list)
    events[0] = []
    events[period] = []
    for a, b, token in arcs:
        for lo, hi in pieces(a, b, period):
            events[lo].append((1, token))
            events[hi].append((-1, token))
    active = set()
    previous = 0
    for x in sorted(events):
        if x > previous:
            yield previous, x, active
        for sign, token in sorted(events[x], key=lambda e: e[0]):
            if sign < 0:
                active.remove(token)
            else:
                require(token not in active)
                active.add(token)
        previous = x
    require(not active)


def experiment(N, V, q):
    require(len(V) <= N and 2 <= q <= N // 2)
    scale = N * q * lcm(*V)
    factors = prime_powers(q)
    primes = list(factors)
    indices = list(product(*(range(factors[p]) for p in primes)))
    require(len(indices) == q)
    shifts = {}
    raw = []
    for v in V:
        shifts[v] = [
            sum(
                j * (scale // (factors[p] * prime_part(v, p)))
                for p, j in zip(primes, idx)
            )
            for idx in indices
        ]
        require(all((q * v * h) % scale == 0 for h in shifts[v]))
        require(len({(q * v * h // scale) % q for h in shifts[v]}) == q)
        width = scale // (N * v)
        for m in range(v):
            center = m * (scale // v)
            raw.append((center - width, center + width, v))
    private = []
    holes = []
    for a, b, active in sweep(raw, scale):
        if not active:
            holes.append((a, b, None))
        if len(active) == 1:
            (v,) = active
            m = (v * (a + b) + scale) // (2 * scale)
            require(max(abs(v * a - m * scale), abs(v * b - m * scale)) <= scale // N)
            private.append((a, b, v, m))
    eta = sum(b - a for a, b, _, _ in private)
    epsilon = sum(b - a for a, b, _ in holes)
    require(eta > 0)
    divisors = [r for r in range(2, q + 1) if q % r == 0]
    for r in divisors:
        # Merge all centers before taking the second moment.
        widths = {}
        for v in V:
            width = r * (scale // (N * v))
            for m in range(v):
                center = m * (scale // v)
                widths[center] = max(width, widths.get(center, 0))
        enlarged = [(c - w, c + w, c) for c, w in widths.items()]
        second = sum(
            (b - a) * len(active) ** 2 for a, b, active in sweep(enlarged, scale)
        )
        require(second <= scale * (2 * r + 4 * r * r))

    lifts = regions = extra = 0
    for j, J in enumerate(indices):
        images = list(holes)
        for a, b, v, m in private:
            # Evaluate T in real units with the midpoint of the private arc.
            h = shifts[v][j]
            k = (q * v * (a + b - 2 * h) + scale) // (2 * scale)
            require(k == q * m - q * v * h // scale)
            for l, ell in enumerate(indices):
                if j == l:
                    continue
                data = {}
                for p, u, z in zip(primes, J, ell):
                    g = gcd(z - u, factors[p])
                    data[p] = ((z - u) // g, factors[p] // g)
                r = prod(rp for _, rp in data.values())
                require(r in divisors)
                shift = shifts[v][l] - h
                C = (r * m * (scale // v) + r * shift) % scale
                require(v * C % scale == 0)
                # Recovery uses the lift nearest r*s, including wrapped arcs.
                for left, right in pieces(a + shift, b + shift, scale):
                    c = C + scale * (
                        (r * (left + right) - 2 * C + scale) // (2 * scale)
                    )
                    require(
                        max(abs(v * (r * t - c)) for t in (left, right))
                        <= r * scale // N
                    )
                    den = scale // gcd(scale, c)
                    for p, idx, z in zip(primes, J, ell):
                        n, rp = data[p]
                        if rp == 1:
                            require(idx == z)
                            continue
                        dp = prime_part(den, p)
                        require(dp == prime_part(v, p))
                        num = dp * c
                        g = gcd(num, scale)
                        digit = (
                            (num // g) * pow((scale // g) * (r // rp), -1, rp)
                        ) % rp
                        require(digit == n % rp)
                        require((idx + digit * (factors[p] // rp)) % factors[p] == z)
                    images.append((left, right, (v, l, r, C)))
                    lifts += 1
        charged = 0
        for left, right, active in sweep(images, scale):
            preimages = [token for token in active if token is not None]
            require(len({v for v, _, _, _ in preimages}) == len(preimages))
            require(len({(r, C) for _, _, r, C in preimages}) == len(preimages))
            if None in active:
                charged += (right - left) * len(preimages)
            regions += 1
        require(charged <= N * epsilon)
        require(charged**2 <= 6 * epsilon * scale * sum(divisors) ** 2)
        extra += charged
    return lifts, regions, extra > 0


if __name__ == "__main__":
    cases = [
        (12, list(range(1, 12)), 6),
        (16, [1, 3, 5, 7, 8, 9, 11, 13, 15], 8),
        (18, [2, 3, 4, 5, 7, 9, 11, 18, 27], 9),
        (24, [2, 3, 4, 6, 9, 11, 14, 16, 24], 12),
        (30, [3, 4, 6, 9, 10, 12, 15, 25], 15),
        (60, [2, 3, 4, 5, 6, 10, 15, 16, 18, 25], 30),
    ]
    results = [experiment(*case) for case in cases]
    lifts, regions, nonzero = map(sum, zip(*results))
    require(0 < nonzero < len(results))
    print(f"Checked {lifts} lifted preimage intervals and {regions} sweep cells")
    print(f"Checked {len(results)} digit tests, {nonzero} with extra acceptances")
