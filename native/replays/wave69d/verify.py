"""Wave 69D. Standalone exact replay, Python 3.9+ with a C++17 compiler.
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
        + tuple(cen(x * r, d) for x in t[8 - h :])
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
        for b in range(d // 2 + 1) if h else [0]:
            if m & f[b]:
                continue
            w = u + ((b,) if h else ())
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
    for h, counts in enumerate(((84, 69), (629, 360, 9, 1))):
        d = 27
        C = initial(d, h)
        for n in counts:
            check(len(C) == n, (h, d, len(C)))
            C = lift(C, d, h)
            d *= 3
        check(not C, (h, d, len(C)))
        print("Shallow tree", h, counts, 0, flush=True)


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
            for j in range(-1, 4):
                n = 3 if t == (1, 1, 1, 3) and j == 3 else 2
                d = 2 * n
                for u in product(range(d), repeat=4):
                    z = [
                        n * (d * b + v) + (k == j) * (1 - n) * 9 * n
                        for k, (b, v) in enumerate(zip(x, u))
                    ]
                    check(
                        any(
                            all(
                                d <= (v + i * w * d) % (9 * d) <= 8 * d - n
                                for w, v in zip(t, z)
                            )
                            for i in range(9)
                        ),
                        (j, t, x, u),
                    )
    check(count == 6, count)
    print("Four-light coarse misses", count, flush=True)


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
    for h, g in ((0, 0), (1, 0), (0, 1)):
        sets = F + (((1, 2, 5),) if h + g else ())
        for power in range(2, 10):
            Q = 3**power
            for q in (Q, Q // 3, Q // 9):
                if q < 9:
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
                    check(len(vals) == 360, (h, g, a, b, len(vals)))
    for h in (0, 1):
        for q in (9, 27, 81):
            count = sum(
                any(good(q, h, i, N) for N in (A, B)) for i in range(q) if i % 3
            )
            check(9 * count > 2 * (2 * q // 3), (h, q, count))
    print("Pair grids and robust lines passed", flush=True)


def read_boxes(output):
    lines = iter(output.splitlines())
    counts = next(lines)
    check(counts == "3890 15221450", counts)
    tables = {1: defaultdict(set), 4: defaultdict(set)}
    for line in lines:
        d, *b, h = map(int, line.split())
        w, x = zip(*(divmod(v, 108) for v in b))
        tables[d][h, w].add(x)
    print("Five and six lights", counts, flush=True)
    return tables[1], tables[4]


def partners(rows):
    def wanted(h, w):
        t = (1,) + w
        for a in t[: 7 - h]:
            if a % 3:
                r = pow(a, -1, 27)
                yield (
                    h,
                    tuple(sorted(cen(x * r, 27) for x in t[: 7 - h])[1:])
                    + tuple(cen(x * r, 27) for x in t[7 - h :]),
                )

    return {k: v for k, v in rows.items() if all(key in rows for key in wanted(*k))}


def exact(table, D):
    # Width D/27 <= 27 leaves at most one integer in each fixed residue class.
    q = D // 27
    g, f = masks(D)
    H = sum(1 << j for j in range(1, D // 2 + 1) if j % 9)
    failed = set()
    for (h, w), L in table.items():
        for x in L:
            m = g[1]
            rows = []
            for i, (u, v) in enumerate(zip(w, x)):
                a = int(i == 6 - h)
                left = q * v - a * (D // 2)
                b = left + (u - left) % 27
                if b >= left + q:
                    break
                rows.append(b)
                m &= (f if a else g)[cen(b, D)]
            else:
                if not m & H:
                    failed.add((h, tuple(rows)))
    check(len(failed) == 54, (D, len(failed)))
    g, f = masks(3 * D)
    heavy = [g[t * (D // 9)] for t in range(1, 14) if t % 3]
    for h, w in failed:
        choices = [
            [(f if i == 6 - h else g)[cen(u + j * D, 3 * D)] for j in range(3)]
            for i, u in enumerate(w)
        ]
        for a, b, c, d, e, z in product(*choices):
            m = g[1] & a & b & c & d & e & z
            check(all(m & v for v in heavy), (D, h, w))
    print("Grid", D, "misses", len(failed), "after lifting", 0, flush=True)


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


def extend(rows, t):
    m = slab(t, 1, 0, 9 * t, 0, 8)
    out = defaultdict(set)
    for (h, w), L in rows.items():
        for x in L:
            col = [
                [
                    (v, slab(t, v, x[i], 108, int(i == 6 - h), 8))
                    for v in (u, u + t // 3, u + 2 * (t // 3))
                ]
                for i, u in enumerate(w)
            ]
            for (a, A0), (b, B0), (c, C0), (d, D0), (e, E0), (f, F0) in product(*col):
                if not (m & A0 & B0 & C0 & D0 & E0 & F0):
                    out[h, (a, b, c, d, e, f)].add(x)
    print("Translate modulus", t, len(out), sum(map(len, out.values())), flush=True)
    return out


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
    for (h, w), L in rows.items():
        for x in L:
            cols = [
                [slab(t, u, x[i] + 108 * j, 324, int(i == 6 - h), 26) for j in range(3)]
                for i, u in enumerate(w)
            ]
            for a, b, c, d, e, f in product(*cols):
                m = anchor & a & b & c & d & e & f
                check(all(m & v for v in heavy), (h, w, x))
                count += 1
    print("Root boxes", count, flush=True)
    check(count == 189 * 729, count)


def finish(output):
    coarse, fine = read_boxes(output)
    print(
        "Seven-light boxes",
        *[sum(map(len, v.values())) for v in (coarse, fine)],
        flush=True,
    )
    check(
        [sum(map(len, v.values())) for v in (coarse, fine)] == [80847, 6056],
        "seven-light counts",
    )
    exact(coarse, 243)
    exact(coarse, 729)
    z = partners(fine)
    print("All anchors required", len(z), sum(map(len, z.values())), flush=True)
    check((len(z), sum(map(len, z.values()))) == (138, 5931), "partner counts")
    for t, counts in ((81, (49, 935)), (243, (3, 189))):
        z = extend(z, t)
        check((len(z), sum(map(len, z.values()))) == counts, ("extension", t))
    roots(z)
    print("Wave 69D passed", flush=True)


KERNEL = r"""
#include <algorithm>
#include <array>
#include <atomic>
#include <cstdlib>
#include <iostream>
#include <thread>
#include <vector>
using namespace std;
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
constexpr int S=324, T=S+21;
int slope[T], label[T];
Bits row[2][T], fine[2][14][216], extra[2][216];
Long deep[2][14][216];
int loc[1<<21];
bool cover[2][1<<21];
vector<vector<int>> last(1);
vector<Box> coarse[S], refined[S];
atomic<int> job{0};
atomic<long long> total[2]{};
// k=7. Coarse survivors are also needed at D=243,729.
void split(int first, int d, const Box& box){
    int h=box[6];
    const Long anchor=cells<26>(1,0,0,27);
    for(int b=0;b<64;++b){
        Long r=anchor;
        Box y=box;
        for(int i=0;i<6;++i){
            int w=box[i]/108, z=2*(box[i]%108)+((b>>i)&1);
            y[i]=108*w+z;
            r=meet(r,deep[i==6-h][w][27*d+z]);
        }
        if(live(r)) continue;
        if(d==2) split(first,4,y);
        else refined[first].push_back(y);
    }
}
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
    for(int j=lo;j<S;++j){
        U x=(m[0]&row[0][j][0])>>3;
        if(!cover[0][x] || !cover[1][(m[1]&row[0][j][1])>>3]) continue;
        Bits r=meet(m,row[0][j]);
        for(int e:last[loc[x]]){
            int h=e/T,k=e%T;
            if(k>=S || (!h && k<j) || live(meet(r,row[h][k]))) continue;
            idx[4]=j; idx[5]=k;
            Box b{};
            int units=1;
            for(int i=0;i<6;++i){
                int w=slope[idx[i]];
                units+=w%3!=0;
                b[i]=108*w+label[idx[i]];
            }
            if(units<3) continue;
            b[6]=h;
            coarse[idx[0]].push_back(b);
            split(idx[0],2,b);
        }
    }
}
// k=5,6. Anchor label zero in fifty-fourths.
void bisect(int k,int h, const Box& idx,const Box& x, int d, Bits allowed){
    if(d==4){ cerr<<"unresolved small box\n"; abort(); }
    for(int b=0;b<(1<<k);++b){
        if(d==1 && (b&1)) continue;
        Bits r=allowed;
        Box y{};
        for(int i=0;i<k;++i){
            y[i]=2*x[i]+((b>>i)&1);
            r=meet(r,fine[i==k-h][slope[idx[i]]][54*d+y[i]]);
        }
        if(!live(r)) bisect(k,h,idx,y,2*d,allowed);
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
    for(int code:{23,29,53,19}){
        if((code==53 && k==6) || (code==19 && (k==6 || h))) continue;
        Bits tests{};
        for(int i=0;i<8;++i) if((code>>i)&1) tests[i]=(1u<<27)-1;
        if(!live(meet(m,tests))) bisect(k,h,idx,x,1,tests);
    }
    if(k!=6) return;
    for(U bits:m){
        int classes=bool(bits&0x1249249)+bool(bits&0x2492492)+bool(bits&0x4924924);
        if(classes>1) return;
    }
    for(int a=0;a<=1-h;++a)
        for(int z=0;z<216;++z){
            int v=z%72;
            if(v<24 || v>=48 || (!nine && h && 32<=v && v<40)) continue;
            if(!live(meet(m,extra[a][z]))) bisect(k,h,idx,x,1,extra[a][z]);
        }
}
void small(int k,int p,int lo, Bits m,Box& idx, int nine,long long& count){
    if(p==k-1){
        for(int e:last[loc[m[0]>>3]]){
            int h=e/T,j=e%T;
            if(!h && j<lo) continue;
            idx[p]=j;
            inspect(k,h,idx,meet(m,row[h][j]),count);
        }
        return;
    }
    for(int j=lo;j<T;++j){
        int v=nine+(j>=S);
        if(v>k-5) break;
        Bits r=meet(m,row[0][j]);
        if(__builtin_popcount(r[0])>6*(k-1-p)+3*(k-5-v)) continue;
        idx[p]=j;
        small(k,p+1,j,r,idx,v,count);
    }
}
void run(){
    for(;;){
        int i=job++;
        if(i>=T) return;
        Box idx{};
        if(i<S){
            idx[0]=i;
            seven(1,i,meet(cells<8>(1,0,0,9),row[0][i]),idx);
        }
        idx[0]=0;
        idx[1]=i;
        for(int k:{5,6}) if(i<S || k==6){
            long long count=0;
            small(k,2,i,meet(cells<8>(1,0,0,2),row[0][i]),idx,i>=S,count);
            total[k-5]+=count;
        }
    }
}
int main(){
    int s=0;
    for(int w=1;w<=13;++w) if(w!=9)
        for(int z=0;z<27;++z){ slope[s]=w; label[s++]=z; }
    for(int z=0;z<27;++z) if(z%9!=0 && z%9!=8){slope[s]=9; label[s++]=z;}
    if(s!=T) return 1;
    for(int h:{0,1}){
        for(int w=1;w<=13;++w) for(int d:{2,4}) for(int z=0;z<27*d;++z){
            fine[h][w][27*d+z]=cells<8>(w,z,h,d);
            deep[h][w][27*d+z]=cells<26>(w,z,h,d);
        }
        for(int z=0;z<216;++z) extra[h][z]=cells<8>(9,z,h,8);
        for(int i=0;i<T;++i){
            row[h][i]=cells<8>(slope[i],label[i],h,1);
            for(int n:{0,1}){
                U mask=~(row[h][i][n]>>3)&((1u<<21)-1);
                for(U v=mask;;v=(v-1)&mask){
                    if(i<S) cover[n][v]=true;
                    if(!n){
                        if(!loc[v]){ loc[v]=int(last.size()); last.emplace_back(); }
                        last[loc[v]].push_back(h*T+i);
                    }
                    if(!v) break;
                }
            }
        }
    }
    vector<thread> workers;
    for(int i=0;i<10;++i) workers.emplace_back(run);
    for(auto& t:workers)t.join();
    cout<<total[0]<<" "<<total[1]<<"\n";
    for(auto list:{coarse,refined}) for(int i=0;i<S;++i) for(auto& b:list[i]){
        cout<<(list==coarse?1:4);
        for(int v:b) cout<<" "<<v;
        cout<<"\n";
    }
}
"""


def search():
    with TemporaryDirectory(prefix="wave69d-") as tmp:
        exe = Path(tmp) / "boxes"
        run(
            [
                "c++",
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
        return run([str(exe)], check=True, capture_output=True, text=True).stdout


if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=1) as pool:
        boxes = pool.submit(search)
        shallow()
        four()
        intervals()
        pairs()
        finish(boxes.result())
