"""Exact verification of the two bounds for simultaneous pair and triple correlations."""

from fractions import Fraction as F
from itertools import combinations_with_replacement, pairwise
from math import comb, lcm, prod

if not __debug__:
    raise SystemExit("Enable assertions.")


# Lower bound, compare the displayed polynomial on the two expressions.
def fall(x, t):
    return prod(x - j for j in range(t))


def lower():
    d, y = F(8, 23), F(42, 23)
    result = (
        y**3
        - 7 * y * y
        + 20 * y
        - 20
        + 4 * d * (y - 2) ** 2
        + 2 * (y + 1) * d * d
        + d**3 / 20
    )
    assert result == -F(192, 60835)

    def a(n):
        return (n - 1) * ((n - 21) ** 2 + 39)

    # Degree <=3 in each variable. Four evaluations per variable suffice.
    for x in range(4):
        for z in range(4):
            for b in range(4):
                t = x + b + z
                f = (b - 1) * (t - 4) * (t - 5) + (6 - 2 * b) * x * z
                g = (b - 1) * (
                    (b - 4) * (b - 5) + 2 * (b - 4) * (x + z) + fall(x, 2) + fall(z, 2)
                ) + 4 * x * z
                assert f == g
                if b == 0:
                    assert 40 * f + fall(x, 3) + fall(z, 3) == a(x) + a(z) + 160 * (
                        x - 1
                    ) * (z - 1)
    print("Verified the cubic identities and expectation", result)


lower()

# Upper bound, one variable per code. Within each code use both
# orientations with equal probability, even for palindromes.
codes = [
    "000001000000000010",
    "000001000000000011",
    "000001000000000100",
    "000001000000000101",
    "000001000000001000",
    "000001000000001002",
    "000001000000010000",
    "000001000000010002",
    "000001000000100000",
    "000001000021010000",
    "000001000030100000",
    "000001000102001000",
    "000001000111000101",
    "000001000201000101",
    "000001000201001000",
    "000001000210010000",
    "000001001011010000",
    "000001001020001001",
    "000001001110000101",
    "000001001110010000",
    "000001002010001011",
    "000001002010100000",
    "000001010200000210",
    "000001010200001011",
    "000001012001000021",
    "000001110101000021",
    "000001111010000120",
    "000010000000000101",
    "000010000000000102",
    "000010000000001002",
    "000010000000001011",
    "000010000000010000",
    "000010000003000010",
    "000010000102010000",
    "000010000121000001",
    "000010000121000010",
    "000010001021000010",
    "000010002010010002",
    "000010002200000010",
    "000010003010000001",
    "000010010030000110",
    "000010010111001000",
    "000010011011001000",
    "000010011101000010",
    "000010020020001000",
    "000010020020010000",
    "000010020101000201",
    "000010021010000102",
    "000010101101000110",
    "000010101200001101",
    "000010110110001101",
    "000010120000001000",
    "000021010020001200",
    "000100000000001000",
    "000100000001000120",
    "000100000001000201",
    "000100000010000002",
    "000100000012000011",
    "000100000121000010",
    "000100000400000010",
    "000100002110000011",
    "000100002200000010",
    "000100010021001000",
    "000100010120000010",
    "000100011101000100",
    "000100011110001000",
    "000100020020001011",
    "000100040000000100",
    "000100102010001011",
    "000210010110002001",
    "001000000001000201",
    "001000000001000210",
    "001000000001001020",
    "001000000001001101",
    "001000000001001110",
    "001000001120000100",
    "001000003001001002",
    "001000100120000101",
    "001000202000011002",
    "001300000100000013",
    "002010000000001020",
    "002010001101000102",
    "003000003000000010",
    "010000000001000210",
    "010000000001001011",
    "010000000001001101",
    "010000000001001110",
    "010000000010000001",
    "010000000010001002",
    "010000001210000001",
    "010000021101000003",
    "010000210011000102",
    "010000300011000120",
    "010100021001000030",
    "010100110020001020",
    "011000020110000111",
    "011000101110001002",
    "011000110110001002",
    "011100100000000001",
    "012000001020001011",
    "020000020200000021",
    "020000201001000030",
    "020010001100000030",
    "020100100000000001",
    "021000000100000102",
    "100000000001000111",
    "100000000001000201",
    "100100020101001002",
    "102010000000001011",
    "110000111010001011",
    "110100000000001002",
    "110100000000001011",
    "111000000100000021",
    "200000111002000002",
    "200110000000000102",
    "201000000000100102",
    "201100001000000022",
    "202000010000000013",
]
p, q, B = 7, 30, 18
assert len(codes) == 118
W = [tuple(map(int, c)) for c in codes]
attained = False
for w in W:
    assert len(w) == B and min(w) >= 0 and max(w) <= 4
    occ = [i for i, v in enumerate(w) if v]
    assert occ[0] < 6 and occ[-1] >= 12
    assert all(j - i <= 11 for i, j in pairwise(occ))
    attained |= any(j - i == 11 for i, j in pairwise(occ))
assert attained


# For a pattern offsets, compute q^d times the centered factorial product.
def charlier(n, k):
    return sum(comb(k, i) * fall(n, i) * q**i * (-p) ** (k - i) for i in range(k + 1))


C = [[charlier(n, k) for k in range(4)] for n in range(5)]


def cols(w):
    values = [1]
    values.extend(C[w[i]][1] for i in range(B // 2))
    for d in (2, 3):
        for tail in combinations_with_replacement(range(B), d - 1):
            if d == 3 and 2 * tail[0] > tail[1]:
                continue
            o = (0,) + tail
            pattern = [(i, o.count(i)) for i in set(o)]
            values.append(
                sum(prod(C[w[j + i]][k] for i, k in pattern) for j in range(B - o[-1]))
            )
    return values


columns = [[x + y for x, y in zip(cols(w), cols(w[::-1]))] for w in W]
n = len(columns)
assert all(len(c) == n for c in columns)
rows = [list(r) + [2 if i == 0 else 0] for i, r in enumerate(zip(*columns))]

# Fraction-free elimination followed by direct substitution.
M = [r[:] for r in rows]
prev = 1
for j in range(n):
    i = next(i for i in range(j, n) if M[i][j])
    M[j], M[i] = M[i], M[j]
    pivot = M[j][j]
    for i in range(j + 1, n):
        first = M[i][j]
        for k in range(j + 1, n + 1):
            z = pivot * M[i][k] - first * M[j][k]
            M[i][k], rest = divmod(z, prev)
            assert not rest
    prev = pivot
x = [F(0)] * n
for i in reversed(range(n)):
    x[i] = (F(M[i][-1]) - sum(M[i][j] * x[j] for j in range(i + 1, n))) / M[i][i]
assert sum(x) == 1 and min(x) > 0
D = lcm(*(v.denominator for v in x))
nums = [int(t * D) for t in x]
assert all(sum(a * t for a, t in zip(r, nums)) == D * r[-1] for r in rows)
print("Verified", n, "positive word probabilities and rank", n)
print("Denominator", D, "minimum numerator", min(nums))

# Directly verify all the ordered factorial moments after averaging the
# anchor, out through two block lengths. Use the full independent block law.
words = [(v, a) for w, a in zip(W, nums) for v in (w, w[::-1])]
cache = {}


def inside(block):
    if block not in cache:
        pat = [(j, block.count(j)) for j in set(block)]
        cache[block] = sum(a * prod(fall(w[i], c) for i, c in pat) for w, a in words)
    return cache[block]


total = 0
for d in (1, 2, 3):
    for tail in combinations_with_replacement(range(2 * B + 1), d - 1):
        s = 0
        for start in range(B):
            blocks = {}
            for t in (0,) + tail:
                b, i = divmod(start + t, B)
                blocks.setdefault(b, []).append(i)
            s += prod(inside(tuple(v)) for v in blocks.values()) * (2 * D) ** (
                d - len(blocks)
            )
        assert q**d * s == B * (2 * D * p) ** d
        total += 1
print("Verified", total, "factorial moment patterns for gap 14/5")
