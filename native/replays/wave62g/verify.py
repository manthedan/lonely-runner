"""Wave 62G. Exact independent illustrations and falsification screens."""

from fractions import Fraction as F
from itertools import product
from math import ceil, lcm
from random import Random


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def first(V):
    """Unscaled wall clock u/(D*v), returned in minimum-speed laps."""
    D, h = len(V) + 1, min(V)
    u, v = 1, h
    for _ in range(10000):
        for w in V:
            j, r = divmod(u * w, D * v)
            if r < v or r > (D - 1) * v:
                u, v = D * (j + (r > v)) + 1, w
                break
        else:
            return F(u * h, D * v)
    raise ValueError(("long walk", V))


def families(k):
    h = 10**6
    primes = (
        2,
        3,
        5,
        7,
        11,
        13,
        17,
        19,
        23,
        29,
        31,
        37,
        41,
        43,
        47,
        53,
        59,
        61,
        67,
        71,
        73,
        79,
        83,
    )
    for a in range(1, 81):
        # Rational geometric and rounded perturbations.
        yield [a ** (k - 1 - i) * (a + 8) ** i for i in range(k)]
        yield [h * (a + 8) ** i // a**i + i for i in range(k)]
        # Prime multiples, Sidon offsets (sum and sum of squares), divisor-rich.
        yield [a] + [a + p * (a // 3 + 1) for p in primes[: k - 1]]
        yield [a * a + 2 * k * k * i + i * i for i in range(k)]
        L = lcm(*range(a, a + k - 1))
        yield [L] + [L + (L // i) * (a * k + 1) for i in range(a, a + k - 1)]
        for b in range(1, k - 1):
            yield [a + i for i in range(b)] + [
                a * (k + a) + 3 * i + 1 for i in range(k - b)
            ]
            # Two interleaved geometric sequences with a prime multiplier.
            yield (
                [1]
                + [2**i * (2 * a + 1) for i in range(b)]
                + [2**i * 167 for i in range(k - 1 - b)]
            )
            # Perturb a nearly consecutive grid at a single speed.
            yield [h] + [j * h + (a if j == b + 1 else 1) for j in range(2, k + 1)]


def search(k):
    R = Random(k)
    D, h = k + 1, 10**6
    V = [h] + [j * h + 1 for j in range(2, k + 1)]
    best = first(V), V
    count = 0
    for i in range(25000):
        if i % 250 == 0:
            V = [h] + [R.randrange(h + 1, 2 * k * h) for _ in range(k - 1)]
            require(len(set(V)) == k, "restart collision")
            t = first(V)
            if t > best[0]:
                best = t, V[:]
        a, b = t.numerator, t.denominator
        j0 = (a * D + k * b) // (D * b)
        j = j0 + R.choice((0, 0, 0, 1, 1, 2, 3, R.randrange(k)))
        w = (D * j - 1) * h * b // (D * a) + 1
        if R.randrange(4) == 0:
            w += R.randrange(1, 1 + 2 * h * b // (D * a))
        require(w not in V, "proposal collision")
        require(w > h, "greedy minimum")
        m = R.randrange(1, k)
        old, V[m] = V[m], w
        tt = first(V)
        count += 1
        if tt >= t or R.randrange(100) == 0:
            t = tt
            if t > best[0]:
                best = t, V[:]
        else:
            V[m] = old
    return count, best


def charge(k, j, L):
    D = k + 1
    a = j * D - 1
    end = a * L
    ans = F(1)
    while a < end:
        ans *= F(min(a + 2, end), a)
        a += D
    return ans


def dense(V, M, Q):
    W = sorted(V)
    return any(a * Q**4 >= b for a, b in zip(W, W[M:]))


def parameters(k, M):
    r = (6 * k + k - 2 * M) // (k + 1 - 2 * M)
    return r, 2 * (k + 1) * r * r, F(2, k + 4 - 2 * M)


def profiles():
    # Logarithms are eliminated by comparing products of right/left endpoints.
    cases = 0
    bonus = 0
    for k in range(3, 81):
        R, L, U = F(k + 2, k), F(2 * k + 1, k), F(2 * k + 3, k)
        for j in range(1, 81):
            require(charge(k, j, L) <= R, ("gap", k, j))
        require(charge(k, 1, L) == R < charge(k, 1, L + F(1, 1000)), "cutoff")
        for m in range(1, k):
            B = R**m
            if B > L and B >= U:
                break
            # First intervals start at z^i/R and end at z^i for i=1..m.
            # Include k-m slow speeds between 1 and k/B.
            W = [1 + F(i, k) * (F(k, B) - 1) for i in range(k - m)]
            z = R - F(1, 10**8)
            X = [F(k + 2, z**i) for i in range(1, m + 1)]
            H = lcm(*(w.denominator for w in X + W))
            require(all(H % w.denominator == 0 for w in X + W), "denominators")
            V = [int(w * H) for w in X + W]
            require(len(set(V)) == k and min(V) == H, "integral scaling")
            require(max(W) * B <= k < min(X) * B, "speed cutoff")
            s = first(V) * (k + 1)
            if B <= L:
                require(z**m <= s < B, ("sharpness", k, m))
                cases += 1
            else:
                require(F(L * z, R) < z**m and B < F(U * z, R) <= s, ("bonus", k, m))
                bonus += 1
                break
    return cases, bonus


def windows():
    # Exact certificate of the two-block identities at the crossing.
    for u, v, w, x, y in product(range(9), repeat=5):
        p = v * (8 - u) + w * (8 - v) + x * (8 - w) + y * (8 - x)
        require(p == 64 + v * (8 - u - w) + (8 - x) * (w + y - 8), "crossing identity")
        if u + w <= 8 <= w + y:
            require(p >= 64, "four steps")
    a = (0, 1, 3, 8, 8, 10)
    p = [v * (10 - u) for u, v in zip(a, a[1:])]
    require(
        p == [10, 27, 56, 16, 20] and max(sum(p[i : i + 3]) for i in range(3)) == 99,
        "three steps",
    )
    count = 0
    for k in range(3, 151):
        D = k + 1
        for M in range(1, k // 2 + 1):
            r, Q, t = parameters(k, M)
            h = D - 2 * M
            require(6 * k <= r * h < 6 * k + h and Q == 2 * D * r * r, "rounding")
            n = ceil((D * t - 1) * r)
            require(
                D * t - 1 > 0 and F(n, Q * r) <= (D * t - 1) * F(1, D), "parent length"
            )
            p0 = F(1, D * t)
            unit = F(2, D) * F(r + 1, r) ** 2
            require(M * unit < 1 and (M - 1) * unit + p0 < 1, "four-window check")
            if k <= 32:
                # Separate clusters by more than Q^4. Every fast speed
                # is divisible by D, so the endpoint d itself fails.
                Z = D * (M * Q**4 + 1)
                V = [
                    i % M + 1 if i < M else D * (i % M + 1) * Z ** (i // M)
                    for i in range(k)
                ]
                require(not dense(V, M, Q), "cluster construction")
                require(F(1, D) < first(V) < t, "cluster arrival")
                count += 1
        if k >= 5:
            m = D // 2 + 1
            R = k**2
            slow = [(Q**4 + 1) ** i for i in range(k - m)]
            N = (m - 1) * R * 2 * m * D + Q**4 * slow[-1] + 1
            shifted = slow + [N + F(j, N) for j in range(m)]
            require(not dense(shifted, m, Q), "shifted occupancy")
            require(
                N >= Q**2 and F(1, 2 * m) + F((m - 1) * R, N) < F(1, D), "shifted delay"
            )
    return count


def experiment():
    best = F(0)
    structures = 0
    for k in range(7, 21):
        top = F(0)
        for V in families(k):
            require(len(set(V)) == len(V) == k and min(V) > 0, "family")
            top = max(top, first(V))
            structures += 1
        count, (t, V) = search(k)
        require(count == 25000 and first(V) == t, "greedy replay")
        best = max(best, t, top)
        print("k", k, "structured", top, "greedy", t)
    require(structures == 44240 and best == F(765625, 665999), "sample maximum")


if __name__ == "__main__":
    require(profiles() == (1130, 39), "profile counts")
    print("Logarithmic cutoff and profile examples passed.")
    print("Four-window tests passed. Cluster cases", windows())
    experiment()
    print("Exact Wave 62G checks passed.")
