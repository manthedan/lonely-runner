"""Exact certificates for Wave 54E. No solver needed."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
import sys

N = Path(__file__).resolve().parents[2]
if not (N / "oracle.py").exists():
    N = Path(__file__).resolve().parents[1] / "native"
sys.path.insert(0, str(N))
from oracle import verify_lp_dual_exact, exact_p_N


def check(ok, name):
    if not ok:
        raise ValueError(name)


def sieve():
    limit = 10**6
    a = bytearray([1]) * (limit + 1)
    for i in range(2, 1001):
        if a[i]:
            a[i*i::i] = bytes(len(range(i*i, limit + 1, i)))
    primes = [p for p in range(3, limit+1) if a[p]]
    check(len(primes) == 78497 and primes[-1] == 999983, "odd primes")
    scale = 10**16

    def bounds(cutoff, roots):
        lo, hi = scale, scale // limit
        for p in primes:
            if p <= cutoff:
                lo = lo * (p-roots) // p
            else:
                hi += -(-scale // (p*(p-1)))
        return F(lo, scale), F(hi, scale)

    c = F(6, 19*64)
    t = F(1, 1000)
    check(4*t*(F(1, c)+2*t) < 1, "initial bootstrap")
    for cutoff, goal in [(limit, F(1, 16)), (20000, F(1, 10))]:
        r, u = bounds(cutoff, 1)
        g = r*(1-F(u, c*t))
        check(g > goal, ("G", t, g))
        print("G at", c*t, ">=", g, ">", goal)
        t = goal
    eta = F(1, 2048)
    check(c*t > eta, "forced shell")
    d, u = bounds(2048, 2)
    prob = d*(1-4096*u)
    check(prob > F(1087, 100000), "two reflected marks")
    width = F(1, 8)-2*(F(1, 64)+eta)
    price = width*prob*F(1, 6)
    check(price > eta*F(1, 3), "conductor-free separation")
    print("pair probability >=", prob, "price >=", price, "> budget", F(eta, 3))


def contacts():
    # R(w) = (z(w)-1)_+ - 1_{z(w/2)=0}. A nonnegative R
    # pays when w is selected and both reflections are forced.
    for h, w, p, r in product((0, 1), repeat=4):
        charge = max(w+r-1, 0)-int(h+p == 0)
        check(charge >= w*r*p or charge < 0, "charge")
    for first, second in product((0, 1), repeat=2):
        if first+second:
            check((first, second)[int(first == 0)] == 1, "selector")
    for D in range(1, 513, 2):
        a = {v for v in range(2, D+1, 2)}
        b = {v//2 for v in range(2, 2*D+1, 2)}
        check(b-a == set(range(1, D+1, 2)) and a <= b, "zero indicator telescope")
    check(F(1, 4)*F(4, 3) == F(1, 3) and F(1, 8)*F(4, 3) == F(1, 6), "dyadic densities")
    for p in (3, 5, 7, 11, 13, 17, 19, 23):
        total = 0
        for v in range(p):
            counts = [sum((q-w*v)%p != 0 and (2*q-w*v)%p != 0
                          for q in range(1, p)) for w in (1, 2)]
            check(counts == [p-1 if v == 0 else p-3]*2, "conditional pairs")
            total += counts[0]
        check(total == (p-1)*(p-2), "adaptive CRT mean")
    check(sum(gcd(i, 15) == 1 for i in range(15)) == 8, "tail switch")


# Data from Wave 45C and Wave 34B, also available in isolated replays.
NEW = (
    "110011110011000011111010111111110000000010110011000011000011110011111111111111110011000111110000111111111010111100000000000000001001000000000110000000110000001111110000111111000000000011111111000000000001001000110011110000001000000000000000000000000000",
    "010010110111000011111010110110010000000011110011000011000101110100010100000011110011000111110000111111111010111100000000000100110000001100000001001000010100000100000011111000111000110001111111111111111111111111111111111111111000000000000000000000000000",
)
ROWS = """P 0 181319580
P 3 542878200
P 4 542878200
P 5 352330560
P 12 541897020
P 13 444900960
P 14 444900960
P 15 423315000
M 0 1 18 19 0 1 22885285
M 0 1 18 19 1 0 106445727
M 0 2 20 21 1 0 19720284
M 0 1 22 20 1 1 51408636
M 0 1 24 22 0 1 67234235
M 0 1 24 22 1 0 13064805
M 1 2 18 19 1 1 63376704
M 1 2 20 18 0 1 180779310
M 3 1 18 19 1 0 28260094
M 1 2 19 20 1 1 86261989
M 1 2 20 22 1 0 97810218
M 2 3 20 18 1 0 70838398
M 2 3 21 18 0 1 90365850
M 2 3 22 19 1 0 125851197
M 2 3 22 20 1 0 60619458
M 2 3 23 21 0 1 181073250
M 5 6 20 18 1 0 88991370
M 7 5 19 20 1 0 12564900
O 5 6 27 25 0 1 95273820
M 6 7 20 18 1 0 113636790
O 6 7 24 22 1 0 83939535
O 8 6 23 24 1 0 125932590
O 6 7 26 23 1 1 4123440
O 6 7 24 25 1 0 490590
O 7 8 22 20 1 0 14464125
O 7 8 22 24 1 0 194008680
O 8 9 22 19 1 0 145506510
O 8 9 22 23 1 0 125932590
O 9 10 18 16 1 0 199920600
O 9 10 18 16 1 1 48988620
O 11 9 17 18 1 0 45059760
O 10 11 16 14 1 0 96226020
O 10 11 16 14 1 1 490590
O 10 11 16 17 0 1 32205060
O 10 11 18 16 1 0 152192610
O 14 10 16 17 0 1 1962360
O 12 10 17 18 0 1 125156340
O 11 12 15 17 1 0 23337180
O 11 12 16 17 0 1 32205060
O 11 12 16 18 1 0 100645470
O 11 12 16 18 1 1 146965860
O 13 11 16 17 1 0 981180
O 13 14 16 18 0 1 47622420
O 13 14 18 16 1 1 48988620
O 15 13 16 17 0 1 1751220
O 14 15 17 15 1 1 5362680
O 16 14 16 17 1 0 32409990
O 16 14 16 17 1 1 54351300
O 15 16 15 16 1 1 6737160"""

MASK = (
    (
        "110011110110000111100011111111000000001111110000000000000111111111111111111110000100"
        "011111111111111111111111111111000000000000000000000000000000000000000011111111001111"
        "110000000000000000000000000000000000000000000000000000000000000000000000000000000000"
        "000000001111000000000000001100000001000000000001111111110000000000000000111100000000"
        "000011111111111111111111111111111111111111111111111111111111111111111111111111111111"
        "111111111111111111111111111110000000000000000000000000000000000000000000000000000000"
    ),
    (
        "010011110110000111100011111110000000001111100000000000000111111111111111111110000100"
        "011111111111111111111111111111000000000000000000011100000111000000000011111111001111"
        "110000000000000000000000000000000000000000000000000000000000000000000000000000000000"
        "000000000011010000000000011100000111000000110000000011110000000001111100111100000001"
        "000011111111111111111111111111111111111111111111111111111111111111111111111111111111"
        "111111111111111111111111111110000000000000000000000000000000000000000000000000000000"
    ),
)
PRIMAL = (
    "202200002220222200022222000000002222222222002200222220222220202200000000000000002201"
    "222201012222010101012222010101022121212101012121212121212121212121212222222201012222"
    "010101222222222201010101222222222222212222011101212121210100000000000000000000000000"
    "000000000000000000000000000000000000000000000000101000000000000000002020202000000000"
    "212122202220020101010101010101012121222222222222022202220222022202220222121222022202"
    "222212122222121212121212121222000000000000000000000000000000000000000000000000000000"
)
DUAL = (4,8,13,15,19,23,31,41,53,68,76,90,115,141,148,164,190,213,231,248,
        275,295,315,340,366,385,400,446,473,480,528,549,575,599)


def frames():
    bc_text = (N / "oracle.py").read_text().split("def binary_contact():")[1]
    signed = bc_text.split('"""')[3]
    for line in signed.splitlines():
        key, *args = line.split()
        i, *p, a, b, w = map(int, args)
        check(w > 0, "positive weight")
        if key == "Q":
            k_top = 2 if i < 7 else 3
            images = [(j, 0, j * i, j * (i + 1)) for j in range(1, k_top + 1)]
        elif key == "D":
            num, den = p
            images = [
                (j, -k, j * i, j * (i + 1))
                for j in range(1, 70 // i + 1)
                for k in range(j + 1)
                if j * i < 70 and 28 * abs(j * num - k * den) < (i + 1) * den
            ]
        else:
            h, s = p
            pairs = (
                [(0, 1), (0, 2)] + [(1, k) for k in range(-3, 4)]
                if i < 56
                else [(j, k) for j in (1, 2) for k in range(-2, 2)]
            )
            images = [
                (j, k, j * h + k * i, j * (h + s) + k * (i + 1)) for j, k in pairs
            ]
        yield key, [((j * a + k * b) % 2, F(l, 28), F(r, 28)) for j, k, l, r in images]


def integrated(z, terms):
    total = F(0)
    for parity, left, right in terms:
        a, b = sorted((224*left, 224*right))
        check(a < b, "nonconstant image")
        for i in range(a//1, -(-b//1)):
            j = max(i, -1-i)
            if j < 504:
                total += z[2*j+parity]*F(min(b, i+1)-max(a, i), b-a)
    return total


def pure(z, m):
    # Stronger common pair/triple list. All images fixed on each sixth.
    for i in range(6*m):
        top = 3 if 3*m <= i < 6*75*m//112 else 2
        for e in (0, 1):
            check(sum(z[2*(i*k//6)+e*k%2] for k in range(1, top+1)) >= 1,
                  ("pure", i, e))


def repair():
    z = [int(x) for pair in zip(*NEW) for x in pair]
    x = [F(int(s), 2) for s in PRIMAL]
    check(len(x) == len(z) == 504 and sum(z) == 223 and sum(x) == 224, "shape")
    check(all(0 <= t <= 1 for t in x) and all(t == 1 for t in x[373:450:2]), "box")
    pure(x, 112)
    count = 0
    for i in range(56, 84):
        for j in range(100, 140):
            for d in (0, 1):
                if 2*i+j+d >= 252 and i+j+d < 224:
                    check(x[2*i]+x[2*j+1]+x[2*(i+j+d)+1] >= 1, "triangle")
                    count += 1
    check(count == 1420, "band")
    deficits = []
    lines = empty = original = 0
    for i in range(224):
        for j in range(224-i):
            if i+j+min(i, j) < 252 or i+j+2 > 224:
                continue
            for e in (0, 1):
                if e and i > j:
                    continue
                lines += 1
                s = 2*(i+j)+1-e
                ids = (2*i+e, 2*j+1, s, s+2)
                weights = (1, 1, F(1, 2), F(1, 2))
                check(sum(x[k]*w for k, w in zip(ids, weights)) >= 1, "primal")
                cost = sum(z[k]*w for k, w in zip(ids, weights))
                if cost == 0:
                    empty += 1
                    original += int(i <= j)
                if cost < 1:
                    row = [0]*504
                    for k, w in zip(ids, weights):
                        if not z[k]:
                            row[k] += w
                    deficits.append((row, 1-cost))
    check((lines, empty, original, len(deficits)) == (6779, 397, 386, 615), "line counts")
    A, b = zip(*(deficits[i] for i in DUAL))
    val = verify_lp_dual_exact(A, b, [1]*504, [1]*len(A))
    check(val == sum(x[i] for i in range(504) if not z[i]) == F(63, 2), "duality")
    check(sum(abs(t-u) for t, u in zip(x, z)) == 62, "distance")
    print(lines, "lines,", len(deficits), "deficits, addition", F(val, 224), "L1", F(62, 224))


def survivor():
    w34 = N / "replays" / "wave34b" / "verify.py"
    w45 = N / "replays" / "wave45c" / "verify.py"
    if w34.exists():
        check(w34.read_text().split('ROWS="""')[1].split('"""')[0].strip() == ROWS, "rows")
    if w45.exists():
        check(all(bits in w45.read_text().split("NEW = (")[1] for bits in NEW), "NEW")
    z = [int(x) for pair in zip(*MASK) for x in pair]
    check(len(z) == 1008 and set(z) == {0, 1} and sum(z) == 446, "mask")
    check(z[896:898] == [1, 1] and not any(z[898:]) and not z[299], "right bins")
    check(F(451, 224) < F(41, 20) and F(225, 112) < F(41, 20), "heights")
    full = z.copy()
    full[898] = full[900] = 1
    check(sum(full) == 448 and full[0] == full[897] == 1, "mass one, no tiling")
    alt = z.copy()
    alt[897], alt[299] = 0, 1  # lower mask for all switches
    check(sum(alt) == 446 and F(446+F(8,15),448) == F(3349,3360), "switch")
    qdl = list(frames())
    check(len(qdl) == 182 and sum(len(t) for _, t in qdl) == 1139, "QDL")
    for mask in (z, alt, full):
        pure(mask, 224)
        check(min(mask[328:340]) == min(mask[680:896]) == 1, "all O")
        check(min(mask[745:896:2]) == 1, "left strip")
        check(sum(mask[:896]) > 448*F(78, 2695) > 448*F(351, 344960), "heavy")
        check(min(integrated(mask, t) for _, t in qdl) >= 1, "QDL prices")
        ps, om = [], []
        for row in ROWS.splitlines():
            kind, *args = row.split()
            if kind == "P":
                ps.append(int(args[0]))
                continue
            l, u, v, w, a, b, _ = map(int, args)
            terms = [(e, F(i, 16), F(j, 16))
                     for e, i, j in [(a,l,u), (b,v,w), ((a+b)%2,l+v,u+w)]]
            check(max(max(t[1:]) for t in terms) <= 2, "below two")
            s = integrated(mask, terms)
            check(1526*s >= 1500 and 1539*s >= 1539, "OM prices")
            om.append(s)
        check(ps == [0,3,4,5,12,13,14,15] and len(om) == 49, "P/OM")
        check(not any(mask[i] for i in (4, 505, 509)), "missing mixed frame")
        check(2*252 == 504 and 3+2*253 < 3*224, "M cell")
        check((sum(mask[:112:2]), sum(mask[112:224:2])) == (26, 48), "prefix")
        check(26+48 > 56, "contact failure")
    print("all O, pure, 182 QDL + 57 rows; masses", F(446,448), F(446+F(8,15),448))


if __name__ == "__main__":
    for d in (1, 2):
        check(exact_p_N([i*d for i in range(1,13)], 12) == 0, "oracle grid")
    contacts()
    sieve()
    repair()
    survivor()
