"""Independent finite checks for the three-times-a-prime result.

Run with Python 3.10 or later. Standalone use needs only the standard library.
The preprint runner requests the compiled compatibility search.
The lower test permits a primitive member to cover *all* the geometric
series cases of Eberhard--Mellon, Lemma 3.2, even with non-prime-power
bases. It does not assume the restricted-differences inequality.
"""
import subprocess
import sys
from math import comb, gcd, isqrt
from pathlib import Path
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("enable assertions")


def bits(m):
    while m:
        b = m & -m
        yield b.bit_length() - 1
        m ^= b


def upper(q):
    # Generate partitions in increasing order, pruning as soon as a
    # proper subset sum yields one of the chosen intransitive members.
    n = 3*q
    a = q % 3
    sizes = {a, n-a, q, 2*q, *range(3, n, 3)}
    assert len(sizes) == q + 3
    assert (n-1-len(sizes))//2 + 1 == q-1
    allowed = sum(1 << j for j in sizes | {0, n})
    survivors = 0

    def visit(left, parts, used):
        nonlocal survivors
        if left == 0:
            if len(parts) % 2:
                survivors += 1
                # A three-block system of block size q. The induced
                # block permutation has cycle type 3, 2+1, or 1+1+1.
                if all(j % 3 == 0 for j in parts):
                    return
                # Keep the sum of parts assigned to a fixed block.
                # Remaining parts must be even for a swap.
                fixed = {0}
                # Or allocate to three fixed blocks of size q.
                triple = {(0, 0, 0)}
                for j in parts:
                    fixed = {x+j for x in fixed if x+j <= q} | (
                        fixed if j % 2 == 0 else set())
                    triple = {(x+j, y, z) for x,y,z in triple if x+j <= q} | {
                        (x, y+j, z) for x,y,z in triple if y+j <= q} | {
                        (x, y, z+j) for x,y,z in triple if z+j <= q}
                assert q in fixed or (q,q,q) in triple, parts
            return
        lo = parts[-1] if parts else 1
        for j in range(lo, left+1):
            nxt = used | (used << j)
            if not (nxt & ~allowed):
                visit(left-j, parts+(j,), nxt)
    visit(n, (), 1)
    return survivors


def geometric(n):
    for p in range(2, n):
        powers = [0, 1]
        while powers[-1] < n:
            powers.append(powers[-1]*p+1)
        if powers[-1] == n:
            for i in range(1, len(powers)-1):
                u, v = powers[i], powers[-1-i]
                yield tuple(sorted((u,v,n-u-v)))


def supply(n, a, b, c, geo):
    # Bit 1 is block size three, bit 2 block size n/3,
    # bit 4 any of the possible primitive groups.
    if gcd(a,b,c) > 1:
        return 7  # relax away this triple
    mask = 4 if (a,b,c) in geo else 0
    for bit, block in [(1,3), (2,n//3)]:
        for u,v,w in ((a,b,c),(b,c,a),(c,a,b)):
            if w % block == 0:
                orbit = (u+v)//block
                if u % orbit == v % orbit == 0:
                    mask |= bit
    return mask


def lower(q, solver=None):
    n = 3*q
    geo = set(geometric(n))
    # Vertices are complementary pairs of labels omitted by the
    # intransitive subgroups. A hyperedge cannot be wholly omitted.
    edges = []
    for a in range(1,n//3+1):
        for b in range(a,(n-a)//2+1):
            c = n-a-b
            edge = {min(x, n-x)-1 for x in (a,b,c)}
            edges.append((sorted(edge), supply(n,a,b,c,geo)))
    nodes = 0
    v = n//2
    if solver is not None and v < 128:
        # Send exactly the same edges and thresholds to the shared DFS.
        # Each row contains a supply mask and one to three vertex indices.
        lines = [f"{v} {len(edges)}"]
        lines.extend(" ".join(map(str, [mask, len(edge), *edge])) for edge, mask in edges)
        lines.extend(str(v + trans.bit_count() - (q-2)) for trans in range(1,8))
        result = subprocess.check_output([solver], input="\n".join(lines)+"\n", text=True)
        counts = list(map(int, result.split()))
        assert len(counts) == 7
        for trans, count in enumerate(counts, 1):
            assert count > 0, (q,trans,"lower test failed")
        return sum(counts)

    allbits = (1 << v)-1
    for trans in range(1,8):
        need = v + trans.bit_count() - (q-2)
        graph = [allbits ^ (1 << j) for j in range(v)]
        blocked = [[0]*v for _ in range(v)]
        pool = allbits
        for edge, mask in edges:
            if mask & trans:
                continue
            if len(edge) == 1:
                pool &= ~(1 << edge[0])
            elif len(edge) == 2:
                x,y = edge
                graph[x] &= ~(1 << y)
                graph[y] &= ~(1 << x)
            else:
                for j in range(3):
                    x,y,z = edge[j],edge[j-1],edge[j-2]
                    blocked[x][y] |= 1 << z
                    blocked[y][x] |= 1 << z

        def visit(pool, graph, need, trans=trans, blocked=blocked):
            nonlocal nodes
            nodes += 1
            if need == 0:
                raise AssertionError((q,trans,"lower test failed"))
            if pool.bit_count() < need:
                return
            # Greedily color the compatible-pair graph. The remaining
            # possible vertices must form a clique. Choosing one more
            # vertex activates the pair constraints from its triples.
            order = []
            rest, colors = pool, 0
            while rest:
                colors += 1
                avail = rest
                while avail:
                    b = avail & -avail
                    x = b.bit_length()-1
                    rest ^= b
                    order.append((x,colors))
                    avail &= rest & ~graph[x]
            for x, colors in reversed(order):
                if colors < need:
                    break
                pool ^= 1 << x
                sub = pool & graph[x]
                if sub.bit_count() < need-1:
                    continue
                g = graph.copy()
                for j in bits(sub):
                    g[j] &= ~blocked[x][j]
                visit(sub,g,need-1)
        visit(pool, graph, need)
    return nodes


def coefficients(q):
    # Expand the polynomial directly in the homogeneous top degree.
    for size in range(2, (q+1)//2 + 1):
        k = size-2
        value = sum(w * (-1)**(k+1-j) * comb(2*k, k+1-j)
                    for j,w in enumerate([2,5,2]) if 0 <= k+1-j <= 2*k)
        assert value % q != 0
        assert value*(size-1) == (-1)**k*comb(2*k,k)*(size+3)


def main(limit, solver=None):
    if limit < 13:
        raise SystemExit("Cutoff must be at least 13")
    for q in range(13,limit+1):
        if all(q % p for p in range(2,isqrt(q)+1)):
            coefficients(q)
            print(f"q={q}  survivors={upper(q)}  search_nodes={lower(q, solver)}",
                  flush=True)


if __name__ == "__main__":
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 31
    if sys.argv[2:] == ["--native"]:
        with TemporaryDirectory() as folder:
            solver = Path(folder)/"lower"
            source = Path(__file__).with_name("lower.cpp")
            subprocess.run(["g++", "-std=c++20", "-O3", "-Wall", "-Wextra",
                            "-march=native", source, "-o", solver], check=True)
            main(limit, solver)
    else:
        main(limit)
