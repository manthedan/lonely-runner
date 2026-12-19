"""Rational tests of the prime projection and hidden-word permutation."""

from fractions import Fraction as Q
from math import gcd


def bit(t):
    j = ((t % 1) * 157) // 1
    return int(((j * j + 2 * j + 9) % 41) <= 25)


def hit(t, speed, radius, accept):
    y = t * speed
    m = (y + Q(1, 2)) // 1
    return int(accept[m % speed] and abs(y - m) <= radius)


n_modified = n_projected = n_permutations = n_levels = n_bits = 0
n_mixed = 0
N = 67
for v in range(2, 55):
    for p in (2, 3, 5, 7):
        u = v
        while u % p == 0:
            u //= p
        h = v // u
        smaller = [w for w in range(1, v) if w % 5 in (1, 3)]
        divisors = [v // gcd(v, w) for w in smaller]
        elected = [all(m % d for d in divisors) for m in range(v)]
        edited = [all(m % d for d in divisors if d % p) for m in range(v)]
        assert sum(edited) - sum(elected) <= Q(v, p)
        n_modified += sum(edited) - sum(elected)
        for r in range(13):
            t = Q(r * r + 1, 173 * p)
            for sign in (-1, 1):
                left = sum(
                    hit(t + Q(sign * j, p * h), v, Q(1, N), edited) for j in range(p)
                )
                assert left == hit(p * t, v, Q(p, N), edited)
                n_projected += 1
        pk = p
        while pk <= u:
            a_k = [-n * pow(u, -1, pk) % pk for n in range(u)]
            previous = [a % (pk // p) for a in a_k]
            lifted = [(n + a * u) // pk for n, a in enumerate(a_k)]
            assert sorted(lifted) == list(range(u))
            n_permutations += 1
            n_mixed += int(h > 1)
            for z in (Q(-1), Q(1, 4)):
                delta = original = projected = successes = 0
                choices = [0] * p
                for m in range(v):
                    ell, n = divmod(m, u)
                    digit = (a_k[n] - previous[n]) // (pk // p)
                    dest = ell * u + lifted[n]
                    assert edited[dest] == edited[m]
                    values = []
                    for j in range(p):
                        a = previous[n] + j * (pk // p)
                        t = (ell + (Q(n, u) + a) / pk) / h + z / (N * v)
                        assert t == (dest + z / N) / v + Q(j - digit, p * h)
                        values.append(bit(t))
                    score = p * values[digit] - sum(values)
                    delta += score * edited[m]
                    original += score * elected[m]
                    successes += elected[m] * elected[dest] * values[digit]
                    for j in range(p):
                        choices[j] += elected[m] * (p * int(j == digit) - 1) * values[j]
                    t = (m + z / N) / v
                    projected += edited[m] * (
                        p * bit(t) - sum(bit(t + Q(j, p * h)) for j in range(p))
                    )
                    n_bits += p
                assert delta == projected
                assert abs(delta - original) <= v
                assert p * successes >= delta - 2 * v
                assert sum(choices) == original <= p * max(choices)
                n_levels += 1
            pk *= p

print("changed elections", n_modified, "prime projections", n_projected)
print("permutations", n_permutations, "nonunit cases", n_mixed)
print("level identities", n_levels, "digit tests", n_bits)
