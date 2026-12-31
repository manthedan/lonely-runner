"""Exact controls and finite transversal certificates. Run with python3 -OB from the source root."""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import dist_to_int, CANONICAL_SETS, exact_L, verify_f_kill_mass, verify_g2_barrier_exact, verify_239_240_exact


def require(test, *details):
    if not test:
        raise ArithmeticError(details)


def oracle_row(n, height, pivot, center, shift=0):
    q = center - pivot if shift else center
    a = pow(-pivot if shift else pivot, -1, q)
    t = F(a*n+shift, n*q)
    # Integer evaluation of strict membership, with a second check by the native oracle.
    u, d = t.numerator, t.denominator
    result = {v for v in range(1, height+1) if min(v*u % d, -v*u % d)*n < d}
    for v in range(1, height+1):
        require((v in result) == (dist_to_int(t*v)*n < 1), n, pivot, center, v)
    return result


def edges(length):
    steps, offset = ((1, 3, 4, 5), 0) if length == 30 else ((1, 3, 7), 5)
    return [(k-d, k, k+d, length+2*k-d, length+2*k, length+2*k+d)
            for d in steps for k in range(d, length-d) if gcd(k+offset, d) == 1]


def feasible(rows, length, budget):
    # Bit i represents uncovered row i. A greedy disjoint family cuts off a branch.
    covers = [sum(1 << i for i, row in enumerate(rows) if v in row)
              for v in range(3*length-1)]
    conflicts = [sum(1 << i for i, other in enumerate(rows) if set(row).intersection(other))
                 for row in rows]

    @lru_cache(maxsize=None)
    def visit(mask, left):
        if mask == 0:
            return ()
        rest = mask
        for _ in range(left):
            rest &= ~conflicts[(rest & -rest).bit_length()-1]
            if not rest:
                break
        if rest:
            return None
        chosen = (mask & -mask).bit_length()-1
        for v in rows[chosen]:
            sub = visit(mask & ~covers[v], left-1)
            if sub is not None:
                return (v,) + sub
        return None

    answer = visit((1 << len(rows))-1, budget)
    visit.cache_clear()
    return answer


def graph_test():
    for length, full_cost, first_cost in [(30, 13, 13), (21, 8, 9)]:
        rows = edges(length)
        groups = [row for row in rows if row[1]-row[0] == 1 and row[1] % 3 == 1]
        require(len(groups)*3 == length and len({v for r in groups for v in r}) == 2*length)
        require(all(sum(v < length for v in r) == 3 for r in rows))
        for width, cost in [(6, full_cost), (3, first_cost)]:
            sub = [r[:width] for r in rows]
            require(feasible(sub, length, cost-1) is None, length, width)
            witness = feasible(sub, length, cost)
            require(witness is not None and len(set(witness)) == cost)
            require(all(set(witness).intersection(r) for r in sub))
            print("block", length, "rows", len(rows), "width", width,
                  "packing=fractional", length//3, "tau", cost, "witness", sorted(witness))
    require(13*F(1, 30)*(1-F(29, 2000))*F(999, 1000) > F(5, 12))
    require((8+F(7, 8)-9*F(20, 2000))*F(999, 21000) > F(5, 12))


def block_test():
    cases = [(30, 87, 1, 261), (30, 250, 1, 562), (30, 400, 7, 1200),
             (21, 120, 1, 270), (21, 350, 5, 787), (21, 505, 11, 1136)]
    seen_rows = cases_checked = 0
    for length, n, x, height in cases:
        offset = 0 if length == 30 else 5
        used = set()
        starts = []
        for j in range(n+1, 2*n-(length-1)*x):
            if (j-offset*x) % length or gcd(j, x) != 1:
                continue
            labels = ([j+i*x for i in range(length)] +
                      [2*j+i*x for i in range(2*length-1)])
            require(len(set(labels)) == len(labels) and not used.intersection(labels))
            used.update(labels)
            starts.append(j)
        require(starts)
        for j in sorted({starts[0], starts[-1]}):
            cases_checked += 1
            for r in edges(length):
                d = r[1]-r[0]
                h = j+r[1]*x
                require(n < h < 2*n and gcd(d*x, h) == 1)
                labels = {j+i*x if i < length else 2*j+(i-length)*x for i in r}
                want = {d*x} | {v for v in labels if v <= height}
                got = oracle_row(n, height, d*x, h)
                require(want == got, n, height, j, x, d, h, got, want)
                seen_rows += 1
    print("ordinary progression sample blocks", cases_checked, "native exact rows", seen_rows)


def pair_family(n, x, y, branch):
    H, L = 9*n//4, 5*n//4
    if branch == 1:
        parts = [(x, n, min(L, n+x), None, 1), (x, L+2*x, 2*n, 0, 0),
                 (y, max(L+x+y, H-y), 2*n, 1, 0)]
    else:
        parts = [(s, n*i//8, n*(i+1)//8, parity, shifted) for s, i, parity, shifted in
                 [(x, 9, None, 1), (x, 10, 1, 0), (x, 14, 0, 0), (x, 15, None, 0), (y, 14, 1, 0)]]
    used, counts = set(), []
    for s, start, end, parity, shifted in parts:
        count = 0
        for h in range(start+1, end+1):
            if gcd(h, s) > 1 or (parity is not None and h % 2 != parity):
                continue
            if (shifted and (h > n+s or 2*h+s <= H)) or (not shifted and h <= n+s):
                continue
            got = oracle_row(n, H, s, h, shifted)
            want = {s, h, h+s, 2*h if shifted else h-s}
            require(got == {v for v in want if v <= H} and {v for v in got if v <= n} == {s})
            high = got-{s}
            if used.intersection(high):
                continue
            used.update(high)
            count += 1
        counts.append(count)
    require(12*sum(counts) > 5*n, n, x, y, counts)
    print("two-hole greedy packing", n, x, y, counts, "total", sum(counts))
    return counts


def pair_test():
    require(pair_family(400, 101, 149, 1) == [99, 49, 24])
    require(pair_family(400, 101, 298, 2) == [50, 23, 24, 49, 23])
    require(pair_family(400, 101, 292, 2) == [50, 23, 24, 49, 21])
    a = oracle_row(400, 900, 101, 402, 1)
    b = oracle_row(400, 900, 101, 703)
    require(a.intersection(b) == {101, 804})
    print("unguarded parity reuses", 804)


def chain_test():
    checks = 0
    for n in range(8, 181):
        for endpoint in range((3*n+7)//8, n//2+1):
            cap = direct = 0
            for u in range(1, n//2+1, 2):
                chain = []
                v = u
                while v <= n:
                    chain.append(v)
                    v *= 2
                cap += sum(v > 2*endpoint or i % 2 == 0 for i, v in enumerate(chain))
                a, b = 0, 1
                for v in chain[1:]:
                    a, b = max(a, b), 1+(a if v <= 2*endpoint else max(a, b))
                direct += max(a, b)
            require(cap == direct, n, endpoint)
            checks += 1
    for i, d in [(12, 1), (10, 3), (10, 5)]:
        require(2**i*d <= 20*256 and 2**(i+1)*d >= 24*256)
    print("exact partial-chain maxima", checks)


def order_test():
    # S3 unit vacancies, terminal parity and odd-only ranges at the partial-chain endpoint.
    count = vacancies = 0
    for n in (29, 40, 63):
        H = 9*n//4
        for q in range(1, n+1):
            for a in range(q):
                if gcd(a, q) != 1:
                    continue
                t = F(3*n*a+1, 3*n*q)
                got = {v for v in range(1, H+1) if dist_to_int(v*t)*n < 1}
                want = {q, 2*q} | {v for v in range(3*(n-q)+1, H+1) if (v*a+1) % q == 0}
                require(got == want, n, q, a, got, want)
                count += 1
                if 8*q < 3*n and any((v*a+1) % q == 0 for v in range(H-q+1, 3*(n-q)+1)):
                    require(got == {q, 2*q})
                    vacancies += 1
    n = 160
    H = 9*n//4
    for x in (79, 77):
        used = set()
        for q in range(2*n-x+1, 2*n):
            if gcd(q, x) != 1:
                continue
            high = oracle_row(n, H, x, q)-{x}
            require(high == {v for v in (q-x, q, q+x) if v <= H} and not used.intersection(high))
            used.update(high)
        for v in range(n+1, 3*n//2+1):
            if (v+x) % 4 == 0 and 2*n-x < v+x < 2*n and gcd(x, v) == 1:
                require({v, v+x}.issubset(used))
    for q in range(5*n//4+1, 11*n//8, 2):
        z = 20
        if gcd(q, z) == 1:
            require(oracle_row(n, H, z, q) == {z, q, q-z, q+z})
    print("third shifts", count, "vacant units", vacancies, "terminal controls", n)


def sharp_test():
    for j in (2, 3, 4):
        n = 4**j+7
        V = {v for v in range(n//2+1, 2*n) if v % 2}
        V.update(v for v in range(1, 3*n//4+1) if (v & -v).bit_length() % 2 == 0)
        require(len(V) == n-1 and all(q in V or 2*q in V for q in range(1, 3*n//8+1)))
        require(all(y not in V and 2*y not in V for y in range(3*n//4+1, n+1) if y % 2 == 0))
        counts = []
        for shift in (0, 1):
            count = 0
            for q in (range(1, n+1) if shift else range(n+1, 2*n+1)):
                for a in range(q):
                    if gcd(a, q) > 1:
                        continue
                    if shift:
                        x = n-(n+pow(a, -1, q)) % q
                        h = x+q
                        c = x if x > n//2 and x % 2 else h if h % 2 else h+x
                    else:
                        u = q if q % 2 else pow(a, -1, q)
                        c = u if u > n//2 else q-u
                    require(c in V and n*dist_to_int(F(c*(a*n+shift), n*q)) < 1, n, q, a)
                    count += 1
            counts.append(count)
        print("endpoint control", n, "size", len(V), "P2,S1 hits", counts)


def main():
    require(verify_f_kill_mass() and verify_g2_barrier_exact() and verify_239_240_exact())
    require(exact_L([1, 3, 4, 7])[0] == F(1, 5))
    for values, n in CANONICAL_SETS.values():
        require(len(set(values)) == n)
    print("native oracle controls", len(CANONICAL_SETS), "canonical sets and four named examples")
    graph_test()
    block_test()
    pair_test()
    chain_test()
    order_test()
    sharp_test()
    print("PASS finite certificates and controls only")


if __name__ == "__main__":
    main()
