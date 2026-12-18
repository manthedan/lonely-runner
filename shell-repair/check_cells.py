"""Illustrative exact tests of shell cells and contraction geometry."""

from math import gcd


def cell_cost(mask, d, u):
    """Unit shell divided into d atoms. The resolution width is u/d."""
    paid = residue = 0
    for a in range(0, d, u):
        count = sum((mask >> k) & 1 for k in range(a, a + u))
        # Multiply the two costs u/d and count/u by d.
        if count * d >= u * u:
            paid += u
        else:
            residue += count * (d // u)
    return paid, residue


def intervals(mask, d):
    length = 0
    for a in range(d + 1):
        if (mask >> a) & 1:
            length += 1
        elif length:
            yield length
            length = 0


def cells():
    d = 16
    tests = 0
    for mask in range(1 << d):
        lengths = list(intervals(mask, d))
        for u in (16, 8, 4, 2, 1):
            paid, residues = cell_cost(mask, d, u)
            upper = sum(h + min(2 * u, h * (d // u)) for h in lengths)
            assert sum(lengths) <= paid + residues <= upper
            tests += 1
    series = 0
    for j in range(11):
        d = 1 << j
        for length in range(1, 2 * d + 1):
            # Sum min(2u,ell/u) through u=1/d in units of 1/d.
            terms = (min(2 * (d >> i), length << i) for i in range(j + 1))
            assert sum(terms) ** 2 <= 36 * length * d
            series += 1
    print("Cell choices and interval cost sums", tests, series)


def frames():
    # delta=1/8, X=q/n, Y=r/n, s=i/4. Use exact common
    # denominator den for both coordinates of (x,y).
    tests = 0
    for n in (5, 8, 13):
        for q in range(1, n + 1):
            for r in range(n - q + 1, n + 1):
                if min(q, r) * 8 < n or gcd(q, r) != 1:
                    continue
                den = 4 * n * q * r
                for i in range(5):
                    for m in range(-10, 11):
                        for h in range(-10, 11):
                            x = (m * q - h * r) * 4 * q * r
                            y = n * n * (i * q * m + (4 - i) * r * h)
                            if x <= 0 or abs(y) >= den:
                                continue
                            assert 8 * x >= den
                            for k in (1, 4, 6):
                                divisor = 6400 << k
                                smallest = (divisor - 128) * x - abs(y)
                                largest = (divisor - 64) * x + abs(y)
                                assert (divisor - 192) * x <= smallest
                                assert smallest <= largest <= divisor * x
                                if largest < divisor * den:
                                    continue
                                j = max(
                                    0, (smallest // (den * divisor)).bit_length() - 1
                                )
                                # Smallest possible u for any shell reached.
                                assert divisor * x - smallest < 6400 * (den << j)
                                tests += 1
    print("Active column contraction ranges", tests)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    cells()
    frames()
