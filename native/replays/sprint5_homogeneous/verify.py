"""Exact directed bounds for Sprint 5 homogeneous profiles. Run from the project root."""
from collections import Counter
from fractions import Fraction as F
from itertools import accumulate, product
from math import isqrt, prod

from controls import require, run_controls


PRIMES = tuple(p for p in range(3, 10001, 2)
               if all(p % j for j in range(3, isqrt(p) + 1, 2)))
UNITS = 10**20
BINS = 8000
GRID = 1000
LIMIT = 4096
CUT = 12
CHOICES = (251, 53, 29, 23)


def density(P, lost=1):
    return prod(F(p - lost, p) for p in PRIMES if p <= P)


def tail(P):
    """Outward bound for the sum of reciprocal squares over primes > P."""
    scale = 10**10
    require(2 <= P <= 10000)
    return F(sum((scale + p*p - 1) // (p*p) for p in PRIMES if p > P),
             scale) + F(1, 10000)


def cdf(P):
    """Upper bounds at j/1000 for the limiting product over primes > P."""
    mass = [0] * BINS + [UNITS]
    for p in PRIMES:
        if P < p <= LIMIT:
            # Each arrival goes to an already processed bin. Bin 0 is absorbing.
            for i in range(1, BINS + 1):
                if mass[i]:
                    move = (mass[i] + p - 1) // p
                    mass[i] -= move
                    mass[i * (p - 1) // p] += move
            require(min(mass) >= 0 and sum(mass) == UNITS, P, p)
    cumulative = list(accumulate(mass))
    upper = []
    for j in range(GRID + 1):
        i = min(BINS, (j * BINS * LIMIT) // (GRID * (LIMIT - CUT)))
        upper.append(min(F(1), F(cumulative[i], UNITS) + F(2, 2**CUT)))
    require(upper == sorted(upper) and upper[-1] == 1, P)
    return upper


def bounds(full):
    require(len(PRIMES) == 1228 and PRIMES[-1] == 9973)
    # exp(x) <= 1+x/(1-x/2). The full inverse-square moment tail costs <= 500/497.
    x = F(LIMIT, 2 * (LIMIT - 1))
    require(x < F(51, 100) and 1 + F(102, 149) < 2)
    second = F(500, 497) * prod(1 + F(2*p - 1, p*(p - 1)**2)
                                for p in PRIMES if p <= 500)
    require(second < F(1783, 1000) < 2)
    # For P=ceil(20/z), 0<z<=.01, w_P/z>C and S_P/z<.026.
    C = F(14 * 1999, 2001)
    require(density(2000) > F(14, 100))
    require(F(1, 3998) < F(1, 1000) and F(100, 3998) < F(26, 1000))
    require(C * F(974, 1000) > 3)
    require(C * (F(21, 100) - F(1, 8) - F(27, 1000)) > F(3, 4))
    require(F(2, 3) * F(7, 10) < F(1, 2))
    require(full[600] < F(1, 8) and 1 - full[870] > F(443, 1000) > F(870, 2000))
    # d in [j,j+1]/1000. The CDF is evaluated at the larger 1-d.
    lower, worst = min((1 - full[GRID - j] - F(j + 1, GRID), j)
                       for j in range(3, 700))
    require(lower > F(13, 100))
    print("inverse square moment < 1783/1000, small-parameter bounds passed")
    print("F(.600) upper, 1-F(.870) lower in millionths",
          -((-full[600]*10**6) // 1), ((1 - full[870])*10**6) // 1)
    print("697 d cells, minimum lower bound for 1-F(1-d)-d in millionths",
          (lower*10**6) // 1, "at j", worst)


def cells(full):
    # Astra E3-E7. Every rejection uses strict inequality on the closed cell.
    tables = [(P, density(P), tail(P), cdf(P)) for P in CHOICES]
    pair, loss = density(19, 2), 2 * tail(19)
    counts = Counter()
    worst = None
    for k in range(10, 300):
        overlap = max(0, (GRID * pair * (1 - loss * F(GRID, k))) // 1)
        for j in range(300, 500):
            high = min(3, 2*GRID - 4*j - 3*k)
            if high < -(k + 1):
                counts["size"] += 1
                continue
            arg = 2*j + 2 - overlap
            require(0 <= arg <= GRID and j + high >= 0, j, k, arg, high)
            if F(j + k, GRID) > full[arg]:
                counts["overlap"] += 1
                continue
            base = F((j + high) * (GRID - j - 1), GRID**2) - F(1, 8)
            upper = F(k + 1 + high, 2 * GRID)
            gap, cutoff = max((w * (base - s - law[GRID-k]) - upper, P)
                              for P, w, s, law in tables)
            require(gap > F(225, 100000), j, k, high, overlap, cutoff, gap)
            counts[cutoff] += 1
            record = (gap, j, k, high, overlap, cutoff)
            if worst is None or record < worst:
                worst = record
    require(sum(counts.values()) == 58000 and worst is not None)
    require(counts == {"size": 22185, "overlap": 31745, 251: 1242,
                       53: 1905, 29: 755, 23: 168}, counts)
    print("58000 closed cells excluded, size overlap 251 53 29 23",
          *(counts[key] for key in ("size", "overlap", *CHOICES)))
    print("minimum coupling gap floored in billionths", (worst[0]*10**9) // 1,
          "at j k high overlap P", *worst[1:])


def endpoint():
    for word in product("AB", repeat=5):
        adjacent = any(word[i] == word[i+1] == "A" for i in range(4))
        separated = any(word[i] == word[i+2] == "B" for i in range(3))
        require(adjacent or separated, word)
    require(all(15 % p == 0 or p > 5 for p in PRIMES))
    require(all(2*j != 15 for j in range(16)))
    print("endpoint checked for 32 words and 15 odd classes mod 30")


def transitions():
    # Step 12. Apply the numerator matrix to the centered basis e_v - e_0.
    rows = 0
    for p in PRIMES:
        if p > max(CHOICES):
            break
        half = pow(2, -1, p)
        for u in range(p):
            row = [int((u + v)*half % p != 0) for v in range(p)]
            require(sum(row) == p-1, p, u)
            for v in range(1, p):
                require(row[v] - row[0] == int(u == 0) - int(u == p-v), p, u, v)
            rows += 1
    print("conditioned sum transition rows through prime 251", rows)


if __name__ == "__main__":
    run_controls()
    endpoint()
    transitions()
    full_law = cdf(2)
    bounds(full_law)
    cells(full_law)
    print("Homogeneous parity replay passed.")
