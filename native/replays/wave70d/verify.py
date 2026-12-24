"""Wave 70D. Standalone exact replay, Python 3.9+ with a C++17 compiler.
The fixed integer kernel below accelerates the exhaustive 27-digit masks.
"""

from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from itertools import combinations_with_replacement as cwr, product
from math import gcd
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory


def check(result, detail):
    if not result:
        raise ArithmeticError(detail)


def cen(x, d):
    return min(x % d, -x % d)


@lru_cache(None)
def masks(d):
    return [
        [
            sum(
                1 << i
                for i in range(1, d // 2 + 1)
                if cen(2 * i * v + h * d, 2 * d) * 9 >= 2 * d
            )
            for v in range(d // 2 + 1)
        ]
        for h in range(2)
    ]


def canon(t, d, h):
    return min(
        tuple(sorted(cen(x * r, d) for x in t[: 8 - h]))
        + tuple(sorted(cen(x * r, d) for x in t[8 - h :]))
        for a in t[: 8 - h]
        if a % 3
        for r in [pow(a, -1, d)]
    )


def initial(d, h):
    g, f = masks(d)
    C = set()
    for t in cwr(range(1, d // 2 + 1), 6 - h):
        u = (1,) + t + (d // 3,)
        m = g[1] & g[d // 3]
        for x in t:
            m &= g[x]
        for b, c in cwr(range(d // 2 + 1), 2):
            if m & f[b] & f[c]:
                continue
            w = u + (b, c)
            if sum(1 for x in w if x % 3) >= 3:
                C.add(canon(w, d, h))
    return C


def lift(C, d, h):
    g, f = masks(3 * d)
    out = set()
    for t in C:
        vv = [
            [(w, m[w]) for w in sorted({x, d - x, d + x})]
            for x, m in zip(t[1:], [g] * (7 - h) + [f] * h)
        ]

        def rec(i, m, u):
            if i == 7:
                if m == 0:
                    out.add(canon(u, d * 3, h))
                return
            for w, mm in vv[i]:
                rec(i + 1, m & mm, u + (w,))

        rec(0, g[1], (1,))
    return out


def shallow():
    d = 27
    C = initial(d, 2)
    for n in (1991, 1263, 45, 35, 87):
        check(len(C) == n, (d, len(C)))
        if d < 2187:
            C = lift(C, d, 2)
            d *= 3
    check(C <= targets(d), C - targets(d))
    print("Shallow leaves", len(C), flush=True)


def four():
    count = 0
    for t in cwr(range(1, 5), 4):
        if (
            t[0] != 1
            or t.count(3) > 1
            or any(tuple(sorted(cen(w * r, 9) for w in t)) < t for r in (2, 4))
        ):
            continue
        for tail in product(range(9), repeat=3):
            x = (0,) + tail
            if any(
                all(1 <= (b + i * w) % 9 < 8 for w, b in zip(t, x)) for i in range(9)
            ):
                continue
            count += 1
            for J in product(range(2), repeat=4):
                if sum(J) > 2:
                    continue
                N = (3,) if t == (1, 1, 1, 3) and J == (0, 0, 0, 1) else (2,)
                for ns in [N, (3, 4)] if not any(J) else [N]:
                    d = 72
                    rows = [
                        {
                            sum(
                                1 << (9 * n + i)
                                for n in ns
                                for i in range(9)
                                if d
                                <= (n * (d * b + v) + h * (1 - n) * 324 + d * i * w)
                                % 648
                                <= 576 - n
                            )
                            for v in range(d)
                        }
                        for b, w, h in zip(x, t, J)
                    ]
                    check(
                        all(a & b & c & e for a, b, c, e in product(*rows)),
                        (t, x, J, ns),
                    )
    check(count == 6, count)
    print("Four light coarse misses", count, flush=True)


def four_heavy():
    for n, H in [(2, (0, 1, 1)), (3, (0, 0, 1))]:
        N = (1, n)
        T = [
            [
                sum(1 << i for i in range(81) if i * n % 9 and good(81, h, i * v, N))
                for v in range(41)
            ]
            for h in H
        ]
        bad = set()
        for a, b, c in product(range(41), repeat=3):
            if not 3 * a % 81 or (not H[1] and not 3 * b % 81):
                continue
            if T[0][a] & T[1][b] & T[2][c]:
                continue
            check(n == 2 and gcd(a, 81) == 3, (a, b, c))
            r = pow(a // 3, -1, 27)
            check(b % 3 == c % 3 == 0, (a, b, c))
            for v in (3, 6, 12):
                bad.add((1, v) + tuple(sorted(cen(x // 3 * r, 27) for x in (b, c))))
        if n == 2:
            for d in [27, 81, 243]:
                bad = {
                    w
                    for w in bad
                    if not any(
                        all(good(d, k >= 2, i * v, L) for k, v in enumerate(w))
                        for i in range(d)
                        for L in [(1, 2), (1, 3, 4)]
                    )
                }
                if d < 243:
                    bad = {
                        (1,) + p
                        for w in bad
                        for p in product(*[(v, d - v, d + v) for v in w[1:]])
                    }
            check(bad == {(1, 6, 1, 4), (1, 3, 1, 4)}, bad)
        # Multiplying a unit numerator by two must still miss, with
        # anchor phase in [0,1/108] at both numerators.
        R = {
            (h, w): [
                sum(
                    1 << i
                    for i in range(27)
                    if all(
                        12 <= (m * z + 54 * h + 4 * i * w * m) % 108 <= 96 - m
                        for m in N
                    )
                )
                for z in range(108)
            ]
            for h in [0, 1]
            for w in range(1, 14)
        }
        for j in (0, 2):
            h = H[j]
            g, k = H[:j] + H[j + 1 :]
            for v, w in product(range(1, 14), repeat=2):
                if j == 2 and (v % 3 or (n == 3 and w % 3)):
                    continue
                if n == 3 and (9 in (v, w) or not (v % 3 or w % 3)):
                    continue
                if n == 2 and v == w == 9:
                    continue
                L = {
                    (b, c)
                    for b, u in enumerate(R[g, v])
                    for c, y in enumerate(R[k, w])
                    if not R[h, 1][0] & u & y
                }
                check(
                    not any(
                        ((2 * b + r) % 108, (2 * c + s) % 108) in L
                        for b, c in L
                        for r, s in product([0, 1], repeat=2)
                    ),
                    (n, j, v, w),
                )
    transfer((1, 3, 1, 4), 243)
    transfer((1, 6, 1, 4), 243)
    print("Four heavy tests passed", flush=True)


def separated():
    anchor = slab(27, 1, 0, 54, 0, 1)
    R = {
        w: {slab(27, w, i, 27, 0, 1) for i in range(27)} for w in (2, 3, 4, 6, 8, 9, 12)
    }
    for w in (3, 4, 6, 9, 12):
        Y = {a & b & c & d & anchor for a, b, c, d in product(R[6], R[8], R[2], R[w])}
        indices = [*range(16), *range(40, 54)] if w in (6, 12) else (9, 45)
        for z in indices:
            check(all(m & slab(27, 1, z, 54, 1, 1) for m in Y), (w, z))
    for h in [0, 1]:
        for r in range(1, 81):
            if r % 3:
                check(
                    any(
                        good(81, 0, i, A) and good(81, h, i * r, [1])
                        for i in range(81)
                        if i % 3
                    ),
                    (r, h),
                )
    print("Separated digit tests passed", flush=True)


def good(q, h, i, N):
    return all(9 * cen(2 * i * n + h * q, 2 * q) >= 2 * q for n in N)


A = (1, 2, 3, 5)
B = (1, 3, 4, 5)
F = (A, B, (1, 3, 5, 6))


def intervals():
    # In units of 1/360, adjacent images are closer than the bad arc length.
    # A successful run of grid points therefore certifies the full interval.
    for lo, hi, shift in ((0, 60, 0), (0, 20, 120), (50, 60, -120)):
        for x in range(lo, hi + 1):
            check(good(360, 1, x + shift, (1, 2)), ("third translate", x, shift))
    for h, windows in ((0, ((40, 64), (80, 106))), (1, ((0, 28), (116, 140)))):
        for lo, hi in windows:
            for x in range(lo, hi + 1):
                check(good(360, h, x, A), ("heavy window", h, x))
        for x in range(40, 65) if h == 0 else range(-28, 29):
            check(good(360, h, x, A + B), ("two lists", h, x))
    for q in (9, 27, 81, 243):
        units = [i for i in range(q) if i % 3]
        check(3 * sum(6 * cen(i, q) <= q for i in units) == len(units), q)
        check(12 * cen(q // 2, q) >= 5 * q, q)
        if q >= 27:
            for h, numerator in ((0, 3), (1, 4)):
                check(
                    9 * sum(not good(q, h, i, (1, 2)) for i in units)
                    == numerator * len(units),
                    (q, h),
                )


def pairs():
    for h, g in ((0, 0), (1, 0), (0, 1), (1, 1)):
        sets = F + (((1, 2, 5), (1, 5, 6)) if h + g == 2 else ())
        for power in range(2, 10):
            Q = 3**power
            for q in (Q, Q // 3, Q // 9):
                if q < 9 or (h + g == 2 and Q == 9):
                    continue
                # Normalize the first unit to 1 and try every signed second unit.
                first = [
                    (i, [j for j, N in enumerate(sets) if good(Q, h, i, N)])
                    for i in range(1, Q // 2 + 1)
                    if i % 3
                ]
                first = [(i, v) for i, v in first if v]
                second = [[good(q, g, i, N) for N in sets] for i in range(q)]
                for r in range(1, q // 2 + 1):
                    if r % 3:
                        check(
                            any(any(second[r * i % q][j] for j in v) for i, v in first),
                            (h, g, Q, q, r),
                        )
        # Closed segments of radius 3/360 with one common N.  The
        # vertex test at each 1/360 guarantees the connecting segments.
        rows = [
            [
                [
                    x
                    for x in range(360)
                    if all(good(360, b, x + t, N) for t in range(-3, 4))
                ]
                for b in (h, g)
            ]
            for N in sets
        ]
        for a in range(1, 18):
            for b in range(1, 18):
                if gcd(a, b) == 1:
                    vals = {
                        (a * x - b * y) % 360 for X, Y in rows for x in X for y in Y
                    }
                    if a == b == 1:
                        good_x, good_y = [
                            [
                                x
                                for x in range(720)
                                if all(good(720, u, x + t, F[2]) for t in range(-3, 4))
                            ]
                            for u in (h, g)
                        ]
                        vals2 = {(x - y) % 720 for x in good_x for y in good_y}
                        check(
                            len(vals2) == 720
                            or all(
                                z in vals2
                                for z in range(720)
                                if any(
                                    (z + e) // 2 % 360 not in vals for e in (-1, 0, 1)
                                )
                            ),
                            (h, g, len(vals2)),
                        )
                    else:
                        check(len(vals) == 360, (h, g, a, b, len(vals)))
    for h in (0, 1):
        for q in (9, 27, 81):
            count = sum(
                any(good(q, h, i, N) for N in (A, B)) for i in range(q) if i % 3
            )
            check(9 * count > 2 * (2 * q // 3), (h, q, count))
    print("Pair grids and robust lines passed", flush=True)


@lru_cache(None)
def slab(t, w, x, d, h, N):
    # One bit per (multiple, digit) for an entire closed box in X.
    m = 0
    for n in range(1, N + 1):
        if n % 9:
            for j in range(t):
                b = (2 * n * x * t + (1 - n) * h * d * t + 2 * j * w * d) % (2 * t * d)
                if 2 * t * d // 9 <= b <= 16 * t * d // 9 - 2 * t * n:
                    m |= 1 << (t * n + j)
    return m


def roots(rows):
    # Work in X, including the half start. Tripling preserves that convention.
    t = 81
    anchor = slab(t, 1, 0, 324, 0, 26)
    heavy = [
        sum(((1 << t) - 1) << (t * n) for n in range(1, 27) if cen(n * u, 27) >= 3)
        for u in range(1, 14)
        if u % 3
    ]
    count = 0
    survive = defaultdict(set)
    for (h, w), L in rows.items():
        for x in L:
            cols = [
                [slab(t, u, x[i] + 108 * j, 324, int(i >= 6 - h), 26) for j in range(3)]
                for i, u in enumerate(w)
            ]
            for a, b, c, d, e, f in product(*cols):
                m = anchor & a & b & c & d & e & f
                if not all(m & v for v in heavy):
                    survive[h, w].add(x)
                count += 1
    print("Root boxes", count, flush=True)
    return survive


FIXED = [
    (1, 6, 8, 16, 28, 54, 1, 2),
    (1, 3, 4, 5, 7, 9, 3, 12),
    (1, 3, 4, 5, 7, 18, 3, 12),
    (1, 3, 4, 5, 9, 14, 3, 12),
    (2, 8, 9, 7, 5, 3, 6, 9),
    (2, 16, 9, 7, 5, 3, 6, 9),
    (1, 6, 14, 16, 18, 60, 1, 2),
]
FREE = [(1, 6, 8, 14, 16, 1, 2), (1, 3, 6, 8, 21, 1, 2)]


def targets(d):
    return {canon(t, d, 2) for t in FIXED} | {
        canon(w[:5] + (v,) + w[5:], d, 2)
        for w in FREE
        for v in range(9, d // 2 + 1, 9)
        if 9 * v % d
    }


def transfer(W, d=2187, free=False):
    N = (1, 2) if len(W) == 4 else (1,)

    def bit(v, z, h):
        return sum(
            1 << i
            for i in range(d)
            if all(
                9 * cen(6 * n * v * i + 2 * d * n * z + 3 * d * h, 6 * d)
                >= 6 * d + 27 * n * v
                for n in N
            )
        )

    T = [[bit(v, z, i >= len(W) - 2) for z in range(3)] for i, v in enumerate(W)]
    G = (
        [bit(v, z, 0) for v in range(9, 38, 9) for z in range(3)]
        if free
        else [(1 << d) - 1]
    )
    for p in product(range(3), repeat=len(W) - 1):
        if not any(p):
            continue
        m = T[0][0]
        for i, z in enumerate(p):
            m &= T[i + 1][z]
        if free:
            run = m
            for j in range(1, 15):
                run &= m >> j
            check(run, (W, p))
        check(all(m & g for g in G), (W, p))


def orbit(w, t):
    for a in w[:-2]:
        if a % 3:
            r = pow(a, -1, t)
            yield tuple(sorted(cen(u * r, t) for u in w[:-2])) + tuple(
                sorted(cen(u * r, t) for u in w[-2:])
            )


def review(output):
    lines = iter(output.splitlines())
    counts = list(map(int, next(lines).split()))
    print("Kernel totals", counts, flush=True)
    check(counts == [8558, 14605371, 29206658, 864932, 220830, 11400], counts)
    exact = {243: set(), 729: set()}
    fine = defaultdict(set)
    tricky = set()
    for line in lines:
        mode, *b, h = map(int, line.split())
        if mode == 1:
            for k in (1, 2, 4):
                raw = (1,) + tuple(b[:4]) + (k * (h // 9),) + tuple(b[4:])
                exact[h].add(canon(raw, h, 2))
            continue
        w, x = zip(*(divmod(v, 108) for v in b))
        if mode == 5:
            tricky.add((h, w))
            if w[4:] == (1, 2) and 8 in w[:4] and 6 in w[:4]:
                if h == 0:
                    check(abs(x[4] - 54 - x[0]) <= 3, (w, x))
        else:
            check(mode == 4, mode)
            fine[2, w].add(x)
    for code, w in tricky:
        check(code in (0, 127), code)
        check(
            any(
                v[4:] == (1, 2)
                and 6 in v[:4]
                and 8 in v[:4]
                and sum(v[:4]) - 15 in ((6, 12) if code else (3, 4, 6, 9, 12))
                for v in orbit(w, 27)
            ),
            (code, w),
        )
    check(len(tricky) == 15, len(tricky))
    print("Initial grid", list(map(len, exact.values())))
    check(list(map(len, exact.values())) == [45, 33], "small grids")
    for d in (243, 729):
        exact.setdefault(3 * d, set()).update(lift(exact[d], d, 2))
    check(len(exact[2187]) == 73, len(exact[2187]))
    check(exact[2187] <= targets(2187), "grid survivors")
    pats = set()
    targets7 = {
        (1, 3, 6, 8, 21, 1, 2),
        (1, 6, 8, 14, 16, 1, 2),
        (1, 6, 8, 16, 28, 1, 2),
        (1, 6, 8, 48, 78, 1, 2),
    }
    twins = {}
    for (h, w), L in fine.items():
        k = next(orbit((1,) + w, 243))
        pats.add(k)
        if k == (1, 2, 2, 2, 2, 1, 2):
            twins[h, w] = L
        if k in targets7:
            for x in L:
                for j, (u, v) in enumerate(zip(w, x)):
                    a = cen(u, 243)
                    z = (v if u == a else 107 - v) - 54 * (j >= 4)
                    # 1/486 = 2/972. Check that the signed discrepancy
                    # cannot have centered magnitude between 2/9 and 1/3.
                    z = (z + 54) % 108 - 54
                    lo, hi = 9 * z - 2 * a, 9 * (z + 1)
                    check(
                        hi < 216
                        and lo > -216
                        or lo > 324
                        and hi < 648
                        or hi < -324
                        and lo > -648,
                        (k, w, x, j, lo, hi),
                    )
    compatible = {k for k in pats if set(orbit(k, 243)) <= pats}
    check(len(compatible) == 14, len(compatible))
    for k in compatible:
        check(set(orbit(k, 243)) & (targets7 | {(1, 2, 2, 2, 2, 1, 2)}), k)
    for W in targets7 - set(FREE):
        check(
            any(
                all(
                    9 * cen(2 * v * i + (j >= 5) * 2187, 4374) >= 4374 + 6 * v
                    for j, v in enumerate(W)
                )
                for i in range(1, 2187)
                if i % 3
            ),
            W,
        )
    print("Seven-light patterns", len(compatible), flush=True)
    check(sum(map(len, twins.values())) == 54, "twin count")
    check(not roots(twins), "twins")


KERNEL = r"""
#include <algorithm>
#include <array>
#include <atomic>
#include <cstdlib>
#include <iostream>
#include <thread>
#include <vector>
using namespace std;
// Arithmetic bounds with the largest admissible parameters.
// Formula in build, cells and grid, including subsequent comparisons.
static_assert(2LL*8*107*243+18LL*486*243+2LL*242*242*486 < (1LL<<30));
static_assert(16LL*486*243+9LL*(2*486*243+16*243) < (1LL<<30));
static_assert(2LL*26*215+2LL*26*13*18+100LL*27*18 < (1LL<<30));
static_assert(9LL*(2*728*364+729) < (1LL<<30));
// All 6-row counts bounded by 6*351^5. At most 324^6 raw
// seven-row boxes. Guard accumulated refinement counts separately.
static_assert(324LL*324*324*324*324*324 < (1LL<<62));
using U=unsigned;
using Box=array<int,7>;
using Bits=array<U,8>;
using Long=array<U,26>;
template<size_t N> array<U,N> meet(array<U,N> a,const array<U,N>& b) {
    for(size_t i=0;i<N;++i) a[i]&=b[i];
    return a;
}
template<size_t N> bool live(const array<U,N>& a) {
    for(U v:a) if(v) return true;
    return false;
}
// z labels X, including any half start, in units 1/(27d).
template<size_t N> array<U,N> cells(int w,int z,int h,int d) {
    array<U,N> a{};
    for(int n=1;n<=int(N);++n) if(n%9)
        for(int i=0;i<27;++i) {
            int b=(2*n*z+2*i*w*d+(100+h*(1-n))*27*d)%(54*d);
            if(6*d<=b && b+2*n<=48*d) a[n-1]|=1u<<i;
        }
    return a;
}
constexpr int S=324, T=S+27;
int slope[T], label[T];
Bits row[2][T], fine[2][14][432], extra[2][216];
Long deep[2][14][216];
int loc[1<<21];

vector<vector<int>> last(1);
vector<Box> coarse[S], refined[S];
atomic<int> job{0};
atomic<long long> total[6]{};
// At the two larger moduli test blocks of 64 digits, stopping on any success.
using Word=unsigned long long;
static_assert(sizeof(Word)==8 && sizeof(U)==4 && sizeof(int)==4);
struct Test {
    Word mask[8][4];
};
Test ext[2][244][108], base;
void build(Test& b,int t,int w,int z,int h,int d){
    for(int n=1;n<=8;n++)for(int i=0;i<t;i++){
        int a=(2*n*z*t+(18+(1-n)*h)*d*t+2*i*w*d)%(2*d*t);
        if(9*a>=2*d*t && 9*(a+2*n*t)<=16*d*t)
            b.mask[n-1][i/64]|=1ULL<<(i%64);
    }
}
vector<Box> finalRows[S];
void extend(int first,int t,Box b){
    // Slope mod t/3 in the quotient and X label in the remainder.
    Test* row[6][3];
    for(int i=0;i<6;i++)for(int u=0;u<3;u++)
        row[i][u]=&ext[i>=4][b[i]/108+u*(t/3)][b[i]%108];
    for(int a=0;a<729;a++){
        int j=a;
        Test* r[6];
        for(int i=0;i<6;i++){r[i]=row[i][j%3];j/=3;}
        bool pass=false;
        for(int n=0;n<8 && !pass;n++)for(int l=0;l<(t+63)/64;l++){
            Word m=base.mask[n][l];
            for(int i=0;i<6;i++)m&=r[i]->mask[n][l];
            if(m){pass=true;break;}
        }
        if(pass)continue;
        Box c=b;
        j=a;
        for(int i=0;i<6;i++){c[i]+=108*(t/3)*(j%3);j/=3;}
        if(t==81) refined[first].push_back(c);
        else finalRows[first].push_back(c);
    }
}
// k=7. Coarse survivors are also needed at D=243,729.
void split(int first, int d, const Box& box){
    int h=box[6];
    const Long anchor=cells<26>(1,0,0,18);
    for(int b=0;b<64;++b){
        Long r=anchor;
        Box y=box;
        for(int i=0;i<6;++i){
            int w=box[i]/108, z=2*(box[i]%108)+((b>>i)&1);
            y[i]=108*w+z;
            r=meet(r,deep[i>=6-h][w][27*d+z]);
        }
        if(live(r)) continue;
        if(d==2) split(first,4,y);
        else {if(++total[4]>1000000)abort(); extend(first,81,y);}
    }
}
// Exact masks for j not divisible by 9 on the small grids.
using Grid=array<Word,6>;
Grid grid[2][2][729];
void exact(int first,const Box& b){
    for(int a:{0,1}){
        int D=a?729:243;
        Box r{};
        Grid m=grid[a][0][1];
        for(int i=0;i<6;++i){
            int left=b[i]%108*(D/27)-(i>=4)*(D/2);
            int v=left+(b[i]/108-left+729)%27;
            if(v>=left+D/27){m={};m[0]=1;break;}
            r[i]=(v+D)%D;
            for(int j=0;j<6;++j)m[j]&=grid[a][i>=4][r[i]][j];
        }
        if(m==Grid{}){r[6]=D;coarse[first].push_back(r);}
    }
}
using Pair=array<int,2>;
vector<vector<Pair>> options(1<<21);
void seven(int p,int lo, Bits m,Box& idx){
    if(p<4){
        for(int j=lo;j<S;++j){
            Bits r=meet(m,row[0][j]);
            if(__builtin_popcount(r[0])>6*(5-p)) continue;
            idx[p]=j;
            seven(p+1,j,r,idx);
        }
        return;
    }
    for(auto [j,k]:options[m[0]>>3]){
            if(m[1]&row[1][j][1]&row[1][k][1]) continue;
            if(live(meet(meet(m,row[1][j]),row[1][k]))) continue;
            idx[4]=j; idx[5]=k;
            Box b{};
            int units=1;
            for(int i=0;i<6;++i){
                int w=slope[idx[i]];
                units+=w%3!=0;
                b[i]=108*w+label[idx[i]];
            }
            if(units<3) continue;
            b[6]=2;
            ++total[3]; exact(idx[0],b);
            split(idx[0],2,b);
    }
}
// k=5,6. Anchor label zero in fifty-fourths.
vector<Box> tricky[T];
void bisect(int k,int h, const Box& idx,const Box& x, int d, Bits allowed,int code){
    if(d==(h==1?8:4)){
        if(k!=6 || h!=2 || code==23)abort();
        Box b{};
        for(int j=0;j<6;j++) b[j]=108*slope[idx[j]]+x[j];
        b[6]=code;
        tricky[idx[1]].push_back(b);
        return;
    }
    for(int b=0;b<(1<<k);++b){
        if(d==1 && (b&1)) continue;
        Bits r=allowed;
        Box y{};
        for(int i=0;i<k;++i){
            y[i]=2*x[i]+((b>>i)&1);
            r=meet(r,fine[i>=k-h][slope[idx[i]]][54*d+y[i]]);
        }
        if(!live(r)) bisect(k,h,idx,y,2*d,allowed,code);
    }
}
void inspect(int k,int h,const Box& idx, Bits m,long long& count){
    int units=0,nine=0;
    Box x{};
    for(int i=0;i<k;++i){
        int w=slope[idx[i]];
        units+=w%3!=0;
        nine+=w==9;
        x[i]=label[idx[i]];
    }
    if(units<3 || nine>k-5) return;
    ++count;
    bool edge=nine && (x[k-1]%9==0 || x[k-1]%9==8) && slope[idx[k-1]]==9;
    for(int i=1;i<k;++i) if(slope[idx[i]]==9 && (x[i]%9==0 || x[i]%9==8)
            && !(h==1 && i==5)) return;
    auto test=[&](int code){
        Bits tests{};
        for(int i=0;i<8;++i) if((code>>i)&1) tests[i]=(1u<<27)-1;
        if(!live(meet(m,tests))) bisect(k,h,idx,x,1,tests,code);
    };
    if(k==5){
        test(23); test(29); test(53);
        if(h==0){test(19);test(49);}
        return;
    }
    if(h==2)test(nine?23:127);
    if(h==1 && edge){test(189);return;}
    if(h==1){test(23);test(29);}
    for(int n=1;n<=8;++n){
        if(n==6 && nine && h==2) continue;
        U bits=m[n-1];
        int classes=bool(bits&0x1249249)+bool(bits&0x2492492)+bool(bits&0x4924924);
        if(classes>1) return;
    }
    int a=2-h;
    for(int z=0;z<216;++z){
            int v=z%72;
            if(v<24 || v>=48 || (!nine && h && 32<=v && v<40)) continue;
            if(!live(meet(m,extra[a][z]))) bisect(k,h,idx,x,1,extra[a][z],0);
        }
}
void small(int H,int k,int p,int lo, Bits m,Box& idx, int nine,long long& count){
    if(p==k-1){
        for(int e:last[loc[m[0]>>3]]){
            int h=e/T,j=e%T;
            if(h!=(H>0) || (H!=1 && j<lo)) continue;
            idx[p]=j;
            inspect(k,H,idx,meet(m,row[h][j]),count);
        }
        return;
    }
    int mover=p>=k-H;
    for(int j=mover?0:lo;j<T;++j){
        int v=nine+(j>=S);
        if(v>k-5) break;
        Bits r=meet(m,row[mover][j]);
        if(__builtin_popcount(r[0])>6*(k-1-p)+3*(k-5-v)) continue;
        idx[p]=j;
        small(H,k,p+1,j,r,idx,v,count);
    }
}
int stage=81;
void run(){
    for(;;){
        int i=job++;
        if(i>=T) return;
        if(stage==243){if(i<S)for(Box b:refined[i])extend(i,243,b);continue;}
        Box idx{};
        if(i<S){
            idx[0]=i;
            seven(1,i,meet(cells<8>(1,0,0,9),row[0][i]),idx);
        }
        idx[0]=0;
        idx[1]=i;
        for(int k:{5,6})for(int H:{0,1,2}) if((k==5?i<S:H!=0)){
            long long count=0;
            small(H,k,2,i,meet(cells<8>(1,0,0,2),row[0][i]),idx,i>=S,count);
            total[k==5?0:H]+=count;
        }
    }
}
int main(){
    int s=0;
    for(int w=1;w<=13;++w) if(w!=9)
        for(int z=0;z<27;++z){ slope[s]=w; label[s++]=z; }
    for(int z=0;z<27;++z) {slope[s]=9; label[s++]=z;}
    if(s!=T) return 1;
    for(int h:{0,1}){
        for(int w=1;w<=13;++w) for(int d:{2,4}) for(int z=0;z<27*d;++z){
            fine[h][w][27*d+z]=cells<8>(w,z,h,d);
            deep[h][w][27*d+z]=cells<26>(w,z,h,d);
        }
        for(int w=1;w<=13;++w)for(int z=0;z<216;++z)fine[h][w][216+z]=cells<8>(w,z,h,8);
        for(int z=0;z<216;++z) extra[h][z]=cells<8>(9,z,h,8);
        for(int i=0;i<T;++i){
            row[h][i]=cells<8>(slope[i],label[i],h,1);
            U mask=~(row[h][i][0]>>3)&((1u<<21)-1);
            for(U v=mask;;v=(v-1)&mask){
                if(!loc[v]){ loc[v]=int(last.size()); last.emplace_back(); }
                last[loc[v]].push_back(h*T+i);
                if(!v) break;
            }
        }
    }
    for(int i=0;i<S;++i)for(int j=i;j<S;++j){
        U mask=~((row[1][i][0]&row[1][j][0])>>3)&((1u<<21)-1);
        for(U v=mask;;v=(v-1)&mask){
            options[v].push_back({i,j});
            if(!v)break;
        }
    }
    for(int a:{0,1}){
        int D=a?729:243;
        for(int h:{0,1})for(int i=0;i<D;++i)for(int j=1;j<=D/2;++j)if(j%9){
            int v=(2*i*j+h*D)%(2*D);
            if(9*min(v,2*D-v)>=2*D)grid[a][h][i][j/64]|=1ULL<<(j%64);
        }
    }
    for(int t:{81,243}){
        job=0;stage=t;
        base={};
        build(base,t,1,0,0,486);
        for(int h=0;h<2;++h)for(int w=1;w<t;++w)for(int z=0;z<108;++z){
            ext[h][w][z]={};
            build(ext[h][w][z],t,w,z,h,108);
        }
        vector<thread> workers;
        for(int i=0;i<16;++i) workers.emplace_back(run);
        for(auto& t:workers)t.join();
    }
    for(auto& r:refined)total[5]+=r.size();
    for(auto& v:total) cout<<v<<" ";
    cout<<"\n";
    for(auto list:{coarse,finalRows,tricky}) for(int i=0;i<(list==tricky?T:S);++i) for(auto& b:list[i]){
        cout<<(list==coarse?1:list==finalRows?4:5);
        for(int v:b) cout<<" "<<v;
        cout<<"\n";
    }
}
"""


def search():
    with TemporaryDirectory(prefix="wave70d-") as tmp:
        exe = Path(tmp) / "boxes"
        run(
            [
                "g++",
                "-std=c++17",
                "-O3",
                "-march=native",
                "-pthread",
                "-x",
                "c++",
                "-",
                "-o",
                str(exe),
            ],
            input=KERNEL,
            text=True,
            check=True,
        )
        return run([str(exe)], check=True, stdout=-1, text=True).stdout


if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=1) as pool:
        result = pool.submit(search)
        shallow()
        four()
        four_heavy()
        intervals()
        pairs()
        separated()
        for w in FIXED:
            transfer(w)
        for w in FREE:
            transfer(w, free=True)
        review(result.result())
    print("Wave 70D passed")
