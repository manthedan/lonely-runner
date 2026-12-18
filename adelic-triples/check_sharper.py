"""Finite arithmetic for the sharper mixed shell estimate."""

from fractions import Fraction as F
from itertools import product


def check_pairs():
    # Scale (3) by c. Include both sides of the first two cutoffs.
    denominator = 120
    levels = [0, 4, 5, 29, 30, 39, 90, 120]
    count = 0
    for a in product(levels, repeat=6):
        active = 0
        for i in range(6):
            for j in range(i + 1, 6):
                gap = j - i
                mult = 4 if gap == 1 else 4 * gap * (gap + 1)
                if mult * max(a[i], a[j]) >= denominator:
                    active += a[i] * a[j]
        assert 4 * active >= denominator * max(0, sum(a) - denominator)
        count += 1
    return count


def root_lower(x, k):
    target = x * 10 ** (15 * k)
    lo, hi = 0, 1
    while hi**k <= target:
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**k <= target:
            lo = mid
        else:
            hi = mid
    assert lo**k <= target < (lo + 1) ** k
    return F(lo, 10**15)


def check_examples():
    err = F(1, 10**15)
    total = sums = 0
    for k in range(3, 9):
        for p in (2, 3, 5, 7, 11, 13):
            # Q=p^k. Compare both norms to power q.
            volume = 1 - F(1, p**k)
            above = volume + root_lower((1 + F(1, p ** (k - 1))) ** k, k - 1) + err
            below = root_lower(volume, k - 1) * (
                1 + root_lower((1 + F(1, p)) ** k, k - 1)
            )
            assert below > (1 + F(1, 10 * p)) * above
            total += 1

            # Final geometric and Holder estimate after (3).
            beta = [F(1, 15), F(7, 15), F(3, 15), F(4, 15)]
            c = F(k - 2, k)
            ratio = root_lower(F(1, 2 ** (k - 2)), k)
            for gap in (1, 2, 3):
                tau = F(1, 4 if gap == 1 else 4 * gap * (gap + 1))
                scale = (c * tau) ** (-k)
                step = F(1, p ** (k * gap))
                bound = root_lower((scale * (1 + step)) ** (k - 2), k) / (1 - ratio)
                partial = F(0)
                for i in range(4 - gap):
                    threshold = scale * (beta[i] + step * beta[i + gap])
                    for a in range(-10, 11):
                        u = F(2) ** a * p ** (k * i)
                        if u <= threshold:
                            partial += (
                                root_lower(beta[i + gap] ** 2 * u ** (k - 2), k) + err
                            )
                assert partial <= bound
                sums += 1
    return total, sums


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print("threshold vectors", check_pairs())
    two_shell, geometric = check_examples()
    print("two-shell examples", two_shell, "geometric sums", geometric)
