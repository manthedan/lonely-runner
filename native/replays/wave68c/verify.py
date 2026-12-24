"""Wave 68C. Standalone exact checks for the finite parts of the proof."""
from fractions import Fraction
from math import ceil, floor, gcd, lcm


def check(condition, message):
    if not condition:
        raise ValueError(message)


def units(q):
    return [a for a in range(1, q) if gcd(a, q) == 1]


def returns(N, g, eps: Fraction, J):
    """List every component including every lift of a primitive numerator."""
    rows = []
    mass = Fraction(0)
    for j in range(2, J + 1):
        w = j * g
        mass += eps * len(units(j)) / Fraction(N * j)
        for a in range(w):
            if gcd(j, a) == 1:
                lo = Fraction(a, w) + eps / Fraction(N * w)
                hi = Fraction(a, w) + 2 * eps / Fraction(N * w)
                rows.append((lo, hi, j, a))
    rows.sort()
    check(rows[0][0] > 0 and rows[-1][1] < 1, "wrapped primitive window")
    check(all(x[1] < y[0] for x, y in zip(rows, rows[1:])), "overlap")
    check(sum(hi - lo for lo, hi, _, _ in rows) == mass, "return mass")
    check(mass >= eps * J / Fraction(8 * N), "insufficient mass")
    return rows, mass


def mesh_sum(N, eps: Fraction, K, v, w):
    """Full symmetric off-diagonal overlap from the cyclic difference mesh."""
    L = lcm(v, w)
    x = 2 * eps / Fraction(N * w)
    y = Fraction(K + 1, N * v)
    check(x + y < Fraction(1, 2), "support")
    half = sum(min(2 * x, 2 * y, x + y - Fraction(i, L))
               for i in range(1, floor((x + y) * L) + 1))
    full = 2 * gcd(v, w) * half
    check(0 <= full <= 8 * eps * (K + 1) / Fraction(N**2), "mesh integral")
    return full


def intersections(N, g, K, eps: Fraction, J, rows, mass, v, r, s):
    """Intersect actual arcs independently and test all amplified hits on closed cells."""
    amounts = [Fraction(0)] * (J + 1)
    copies = 0
    step = r * g // s
    check(step * s == r * g, "nonintegral progression")
    # Place v last in a length-N progression to test the extension beyond its end.
    h = v - N * step
    for lo, hi, j, a in rows:
        for b in range(ceil(v * lo - Fraction(K + 1, N)),
                       floor(v * hi + Fraction(K + 1, N)) + 1):
            check(v * a != j * g * b, "coincident center in truncated window")
            left = max(lo, Fraction(N * b - K - 1, v * N))
            right = min(hi, Fraction(N * b + K + 1, v * N))
            check(left <= right, "spurious intersection")
            amounts[j] += right - left
            start = max(lo, Fraction(N * b - K, v * N))
            end = min(hi, Fraction(N * b + K, v * N))
            if start > end:
                continue
            for ell in range(1 + floor(Fraction(1, 2 * r) / eps)):
                v2, b2 = v + ell * r * j * g, b + ell * r * a
                index = N + ell * s * j
                check(v2 == h + step * index and index <= (1 + s) * N, "index")
                check(-(K + 1) <= N * (v2 * start - b2)
                      <= N * (v2 * end - b2) <= K + 1, "amplification")
                copies += int(ell > 0)
    for j in range(2, J + 1):
        check(amounts[j] <= mesh_sum(N, eps, K, v, j * g), "mesh domination")
    check(N * sum(amounts) <= 64 * (K + 1) * mass, "conditional cost")
    return copies, int(sum(amounts) > 0)


def check_returns():
    cases = [
        (256, 1, 1, Fraction(1), Fraction(1, 8), 1, 1),
        (512, 2, 1, Fraction(1, 2), Fraction(1, 8), 1, 2),
        (384, 3, 2, Fraction(1), Fraction(1, 6), 2, 3),
        (1024, 6, 1, Fraction(1), Fraction(1, 16), 1, 3),
    ]
    totals = [0, 0, 0, 0]
    for N, g, K, c, eps, r, s in cases:
        J = floor(c * eps * N / Fraction(2 * (K + 1)))
        check(J >= 8 and N > 4 * (K + 1) and 0 < eps < Fraction(1, 4), "parameters")
        rows, mass = returns(N, g, eps, J)
        low = ceil(c * N * g)
        labels = {low + i for i in range(12)}
        labels.update(g * (j * N + i) for j in range(2, J + 1) for i in (0, 1, j))
        labels.update([N * N + 1, N * N * g, N * N * g + 31])
        copies = positive = 0
        for v in sorted(labels):
            check(v >= low, "cutoff")
            count, hit = intersections(N, g, K, eps, J, rows, mass, v, r, s)
            copies += count
            positive += hit
        check(copies and 0 < positive < len(labels), "vacuous regression")
        for i, value in enumerate((len(rows), len(labels), positive, copies)):
            totals[i] += value
    print("return windows, labels, positive overlaps, amplified copies", totals)


def check_elections():
    """Check the mark scaling and the internal least-label election on small bands."""
    count = 0
    for M in range(4, 24):
        for stride in (1, 2, 3):
            S = range(M, 2 * M + 1, stride)
            N = max(8, 2 * len(S))
            winners = {}
            for v in S:
                for n in range(v):
                    center = Fraction(n, v)
                    winners.setdefault(center, v)
                    check(winners[center] <= v, "election")
            intensity = {}
            budget = Fraction(0)
            for v in S:
                y = Fraction(v, M)
                won = sum(w == v for w in winners.values())
                length = Fraction(2, 1) / y
                intensity[length] = y * Fraction(won, v * N)
                budget += Fraction(2 * won, v * N)
                check(length * v == 2 * M, "interval scaling")
            check(sum(intensity.values()) == Fraction(len(winners), N * M), "intensity")
            check(sum(a * m for a, m in intensity.items()) == budget
                  <= Fraction(3, 2), "mean length")
            count += 1
    print("election and mark checks", count)


def safe(V, N, lo: Fraction, hi: Fraction):
    for v in V:
        i = floor(v * lo)
        check(i * N + 1 < N * v * lo <= N * v * hi < (i + 1) * N - 1,
              f"unsafe phase interval for {v}")


def check_fibers():
    for k in range(4, 1028):
        nA = k // 2 - k // 4
        check(4 * (k - nA) <= 3 * (k + 1), "band cardinality")
        check(5 * (k // 4 + 1) >= k + 1, "base cutoff")
    k = 80
    N, M = k + 1, k**3
    A = set(range(k // 4 + 1, k // 2 + 1))
    grid = {12488 * i for i in range(41, 82)}
    fill = set(range(M + 1, M + 21))
    check(grid & fill == {M + 8}, "overlap")
    B = grid | fill
    V = A | B
    check(len(V) == k and M <= min(B) < max(B) <= 2 * M, "mixed band")
    check(all(any(v % d == 0 for v in V) for d in range(2, N + 1)), "occupancy")
    R = lcm(*range(1, 16))
    check(R == 360360 and {1, 2, 3, 4, 56} <= {gcd(v, R) for v in B}, "gcd mix")
    x = Fraction(1, 5)
    rad = Fraction(1, 20 * M * N)
    minima = []
    for q in (2, 3, 4):
        u = x / Fraction(N * q)
        safe([v for v in V if v % q == 0], N, u - rad, u + rad)
        for a in units(q):
            t = Fraction(a, q) + u
            safe(V, N, t - rad, t + rad)
            minima.append(N * min(min(v * t % 1, -v * t % 1) for v in V))
            u2 = t - Fraction(1, 2)
            safe([v for v in V if v % 2 == 0], N, u2 - rad, u2 + rad)
    check(minima == [Fraction(j, 5) for j in (11, 7, 7, 6, 6)], "scaled margins")
    print("occupied cubic example, q=2,3,4, N-scaled center margins", *minima)


if __name__ == "__main__":
    check_returns()
    check_elections()
    check_fibers()
