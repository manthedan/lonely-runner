"""Finite illustrations for weighted.md. All assertions use integers."""

from math import gcd


def frames():
    frame_count = point_count = gap_count = 0
    for n in (6, 9, 12, 19):
        for q in range(1, n + 1):
            for r in range(n + 1 - q, n + 1):
                if min(q, r) * 8 < n or gcd(q, r) != 1:
                    continue
                left = -pow(r, -1, q) % q
                den = 4 * q * r
                for shift in range(5):
                    frame_count += 1
                    num = 4 * r * left + shift
                    rows = [[] for _ in range(4)]
                    for k in range(1, 15 * n):
                        m = (k * num + den // 2) // den
                        y = n * (k * num - m * den)
                        if abs(y) >= den or gcd(m, k) != 1:
                            continue
                        point_count += 1
                        j = (1 + k // n).bit_length() - 1
                        assert (1 << j) * n <= n + k < (2 << j) * n
                        assert 8 * k >= (1 << j) * n
                        rows[j].append((k, y))

                    for j, shell in enumerate(rows):
                        size = 1 << j
                        for index, (k, y) in enumerate(shell):
                            for l, z in shell[:index]:
                                determinant = abs(k * z - l * y)
                                assert determinant and determinant % (n * den) == 0
                                gap_count += 1

                        for i in range(j + 2):
                            d = 1 << i
                            count = sum(abs(y) * d <= den for k, y in shell)
                            assert (count - 1) * d <= 64 * size
    print(
        f"{frame_count} Farey frames, {point_count} primitive hits, {gap_count} determinant gaps"
    )


def multiples():
    # For alpha=1/4 and beta=1/2 take fourth powers of the
    # single-summand bounds. Use delta=1/8, as in frames().
    small = large = 0
    for t in range(1, 513):
        totals = {}
        for a in range(1, 16 * t + 1):
            k = min(a * a, a + t)  # a times the minimum
            if a * a <= t:
                small += 1
                assert k == a * a
                # ((1+t/a)/(1+t))^(3/4) <= (2/a)^(3/4)
                assert (a + t) ** 3 <= 8 * (1 + t) ** 3
                continue
            large += 1
            size = 1 << ((1 + t // a).bit_length() - 1)
            totals[size] = totals.get(size, 0) + 1
            assert 2 * k >= a * size
            # (1+t/a)^(5/4)/min^(1/2) <= 2^(7/4) size^(3/4)
            assert (a + t) ** 5 <= 128 * size**3 * a**3 * k**2
        for size, count in totals.items():
            assert size * count <= 17 * t
    print(f"{small} small and {large} large multiplier bounds")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    frames()
    multiples()
