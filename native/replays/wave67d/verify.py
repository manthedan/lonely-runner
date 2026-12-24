"""Wave 67D. Exact finite certificates and regression checks for the general proofs."""
from fractions import Fraction
from math import gcd, isqrt, lcm


def check(ok, message):
    if not ok:
        raise ValueError(message)


def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p) + 1))


def units(q):
    return [a for a in range(1, q) if gcd(a, q) == 1]


def gap(x: Fraction) -> Fraction:
    return min(x % 1, (-x) % 1)


def safe(V, n, lo: Fraction, hi: Fraction):
    """Contain the whole closed phase interval in one strict good component."""
    for v in V:
        j = (v * lo) // 1
        check(j * n + 1 < n * v * lo <= n * v * hi < (j + 1) * n - 1,
              f"unsafe component at {v}, {lo}, {hi}")


def prefix(V, q):
    """Sweep one full period. Counts are bad speeds summed over unit shifts.

    All event coordinates have denominator dividing n*q*lcm(V).
    The first count tracks protected blockers, the second all other incidences.
    """
    n = len(V) + 1
    U = units(q)
    scale = n * q * lcm(*V)
    events = {0: [0, 0], scale: [0, 0]}
    for v in V:
        idx = int(v % q != 0)
        step = scale // (n * q * v)
        for a in U if idx else [0]:
            r = a * v % q
            for i in range(v + 1):
                c = n * (i * q - r)
                left, right = max(0, (c - q) * step), min(scale, (c + q) * step)
                if left < right:
                    events.setdefault(left, [0, 0])[idx] += 1
                    events.setdefault(right, [0, 0])[idx] -= 1
    old = protected = other = mass = area = 0
    best = None
    where = None
    for x, (dm, de) in sorted(events.items()):
        if x > old and protected == 0:
            mass += x - old
            area += (x - old) * other
            den = mass * len(U)
            if best is None or area * best.denominator < den * best.numerator:
                best, where = Fraction(area, den), Fraction(x, scale)
        protected += dm
        other += de
        check(min(protected, other) >= 0, "negative sweep count")
        old = x
    check(old == scale and protected == other == 0 and mass > 0, "unfinished sweep")
    return best, where


BASE = [4, 5, 6]
CLUE = [1733, 1747, 1759, 1783, 1831, 1867, 1877, 1879, 1889]
BLOCK = [1877, 1987, 2153, 2213, 2311, 2551, 2719, 2897, 3187]


def check_prime_cases():
    for B in (CLUE, BLOCK):
        V = BASE + B
        check(len(set(V)) == 12 and gcd(*V) == 1, "primitive cardinality")
        check(all(12**3 < p < 2 * 12**3 and prime(p) for p in B), "prime tier")
        check(min(gap(Fraction(v, 12)) for v in V) >= Fraction(1, 4), "clearance")
        for d in range(4, 13, 4):
            if d > max(BASE):
                rho = Fraction(13 - d, 2 * 13 * d * max(V))
                safe(V, 13, Fraction(1, 2) + Fraction(1, d) - rho,
                     Fraction(1, 2) + Fraction(1, d) + rho)
    start = Fraction(1, 52)
    stop = start + Fraction(1, 181688)
    check(4 * start == Fraction(1, 13) and 6 * stop < Fraction(12, 13),
          "first protected component")
    # Odd speeds at the clue may touch the weak threshold.
    for v in [5] + CLUE:
        lo = v * (Fraction(1, 2) + start)
        hi = v * (Fraction(1, 2) + stop)
        j = lo // 1
        check(j * 13 + 1 <= 13 * lo <= 13 * hi <= (j + 1) * 13 - 1, "clue")
    check(prefix(BASE + CLUE, 2)[0] == 0, "clue optimum")
    minima = []
    for q in range(2, 7):
        ratio, t = prefix(BASE + BLOCK, q)
        print(f"prime barrier q={q} inf={ratio} at T={t}")
        check(ratio > 1, "simultaneous prime barrier")
        minima.append((ratio, q, t))
    check(min(minima) == (Fraction(196754020007506184584, 161689645981462706231),
                          3, Fraction(946, 73203)), "exact global minimum")


def wheel(A, B, n, q, D, R, M, X: Fraction, Y: Fraction, J, K):
    """Check the gap criterion and the conclusion by separate tests."""
    check(D % (q * R) == 0 and 2 * q < n and 0 < X < Y, "window data")
    w = Fraction(D, n)
    lo, hi = (1 + X / M) / D, (1 + Y / M) / D
    for v in A:
        check((v % q != 0 or v > w) and v * hi < Fraction(1, q if v % q else 1) - Fraction(1, n),
              "base margin")
    for b in B:
        check(J - 1 < X * b / M - w and Y * b / M + w < K + 1, "tail range")
        check(all(gcd(j, R) != gcd(b, R) for j in range(J, K + 1)), "residue obstruction")
    for a in units(q):
        safe(A + B, n, Fraction(a, q) + lo, Fraction(a, q) + hi)
    return lo, hi


def check_windows():
    B = [257, 263] + [36 * i for i in range(7, 14)]
    V = BASE + B
    check(len(set(V)) == 12 and all(any(v % d == 0 for v in V) for d in range(1, 14)),
          "denominator cover")
    lo, hi = wheel(BASE, B, 13, 2, 12, 6, 252, Fraction(2), Fraction(101, 50), 2, 4)
    check(hi - lo == Fraction(1, 151200), "small window length")
    # Finite samples of both regimes, with endpoints of the bands when admissible.
    for Q, C in [(2, 2), (3, 2), (4, 3), (6, 4)]:
        H = (C + 1) * (Q + 3)
        R = lcm(*range(1, H + 1))
        check(R <= 4**H, "lcm growth")
        for n in [4 * R**2, 4 * R**2 + R - 1, 5 * R**2 + 31]:
            M = n
            B = [v for v in [M, M + 1, M + R, C * M - 1, C * M]
                 if gcd(v, R) == 1 or gcd(v, R) >= H]
            check(len(B) >= 2, "band samples")
            common = set()
            for q in range(2, Q + 1):
                for shared in (False, True):
                    if shared:
                        D = ((Q + 1) * n // (R * R)) * R * R
                        A = list(range(Q + 2, 3 * Q + 1)) + [n - 1]
                    else:
                        D = q * R * ((n - 1) // R)
                        A = list(range(1, 3 * Q + 1)) + [n - R - 2 * Q - 4]
                    ends = wheel(A, B, n, q, D, R, M, Fraction(2 * Q + 5, 2),
                                 Fraction(Q + 3), 2, H - 2)
                    check(ends[1] < Fraction(2, n), "separation")
                    if shared:
                        common.add(ends)
            check(len(common) == 1, "common window")
    print("clue, occupied denominators and joint windows passed")


def check_linear():
    for n in [19, 31, 37]:
        V = list(range(2, n + 1))
        safe(V, n, Fraction(1, n + 2), Fraction(1, n + 2))
        for q in range(2, (n + 1) // 2):
            check(prefix(V, q)[0] > 1, f"linear prefix {n},{q}")
    # Test both constructions of surplus intervals at smaller scale.
    n = 211
    for q in [3, 4, 6, 35, 105]:
        for ell in range(q):
            count = 0
            for v in range((2 * n + 4) // 5, 9 * n // 20 + 1):
                if gcd(v, q) != 1:
                    continue
                for j in range((v + 7) // 8, v // 4 + 1):
                    if gcd(j, v) != 1 or gcd(j + ell * v, q) != 1:
                        continue
                    a = (-j * pow(v, -1, q) - ell) % q
                    u = Fraction(ell, q) + Fraction(j, q * v)
                    t = u + Fraction(a, q)
                    check(gcd(a, q) == 1 and t.denominator == v, "surplus center")
                    radius = Fraction(1, 4 * n * v)
                    check(Fraction(ell, q) < u - radius and u + radius <
                          Fraction(ell + 1, q) - Fraction(1, n), "block position")
                    safe(list(range(q, n + 1, q)), n, t - radius, t + radius)
                    check(2 * v <= n and 2 * v * radius < Fraction(1, n), "double hit")
                    count += 1
            check(count > 0, "missing surplus samples")
    for s in range((5 * n + 3) // 4, 4 * n // 3 + 1):
        if s % 2:
            continue
        for v in range((s + 2) // 3, 5 * s // 12 + 1):
            if gcd(v, s) != 1:
                continue
            r = pow(v, -1, s)
            t = Fraction(max(r, s - r), s)
            radius = Fraction(1, 10 * n**2)
            check(Fraction(1, 2) < t - radius and t + radius < 1 - Fraction(1, n),
                  "parity block position")
            safe(list(range(2, n + 1, 2)), n, t - radius, t + radius)
            for b in (v, s - v):
                check(b % 2 and b <= n and gap(t * b) + b * radius < Fraction(1, n),
                      "odd pair")
    check(2**20 > 2560 * 81, "large-n count at threshold")
    print("linear barriers and both surplus constructions passed")


if __name__ == "__main__":
    check_prime_cases()
    check_windows()
    check_linear()
    print("Wave 67D PASS")
