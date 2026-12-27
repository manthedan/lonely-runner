"""Exact checks for the middle class 3 obstruction. Controls adapted from Sprint 5 exterior/middle. Run from the pinned project root."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from rows import N, cost, domain, system
import oracle as O
import query_graph as G


def check(ok, *data):
    if not ok:
        raise ValueError(data)


def saturation_cost(w, r, steps, use_extra):
    # Sprint 4 near-unit finite models, X_i=i, Y_j=-j-1.
    rows = []
    for d in steps:
        for k in range(d, w-d):
            if gcd(k+r, d) == 1:
                row = [k-d, k, k+d]
                if use_extra:
                    row.extend([-2*k-j-1 for j in (-d, 0, d)])
                rows.append(row)
    rows.sort(key=max)
    masks = {v:sum(1 << i for i, e in enumerate(rows) if v in e) for e in rows for v in e}

    @lru_cache(None)
    def cost(left):
        if not left:
            return 0
        row = rows[(left & -left).bit_length()-1]
        return 1 + min(cost(left & ~masks[v]) for v in row)

    return cost((1 << len(rows))-1)


def controls():
    check(O.verify_g2_barrier_exact() and O.verify_f_kill_mass() and O.verify_239_240_exact())
    check(O.exact_L([1, 3, 4, 7])[0] == F(1, 5))
    for V, n in O.CANONICAL_SETS.values():
        check(len(set(V)) == n and 0 <= O.exact_p_N(V, n) <= 1)
    for w, r, D, expect in [(30, 0, (1, 3, 4, 5), (13, 13)), (21, 5, (1, 3, 7), (8, 9))]:
        check(tuple(saturation_cost(w, r, D, m) for m in (True,False)) == expect)
    print("PASS oracle canonical, 1347, G2, F_KILL, 239/240 and near-unit costs (13,13), (8,9)")
    samples = [(22, [1,4,5,6,7,16,25,29,*range(34,48)], 'n22')]
    samples += [(3*m, [*range(1,m),*range(4*m+1,6*m+1)], '3m') for m in range(1,5)]
    samples += [(n, [k*j for j in range(1,n+1)], 'grid') for n in (12,22) for k in (1,2)]
    samples += [(74, [*range(1,70),71,72,73,140], 'tight')]
    for n, V, name in samples:
        check(len(set(V)) == len(V) and max(V) <= 9*n//4)
        miss = [0]*5
        for q in range(1,3*n):
            for a in range(q):
                if gcd(a,q) != 1:
                    continue
                gap = min(min(a*v%q,-a*v%q) for v in V)
                if q <= 2*n:
                    miss[int(q>n)] += int(n*gap >= q)
                if q not in (n,2*n):
                    miss[4] += int(n*gap > q)
                if q <= n:
                    for j in (1,3):
                        b = j*n*a+1
                        z = j*n*q
                        shifted = min(min(b*v%z,-b*v%z) for v in V)
                        miss[2+j//2] += int(n*shifted >= z)
        p = O.exact_p_N(V,n)
        print(name,n,len(V),"P1 P2 S1 S3 ordinary",*miss,"p",p)
        if name in ('grid','tight'):
            check(p == 0 and miss[4] == 0)
        if name in ('grid','n22','3m'):
            check(miss[:3] == [0,0,0])
        if name == '3m':
            check(miss[3] == (1,1,3,3)[n//3-1])
        if name == 'tight':
            check(O.exact_L(V)[0] == F(1,n))


def graph():
    claims = G.load_claims()
    objects = G.load_object_ids()
    delta = G.parse_objects((HERE/'delta_objects.yaml').read_text())
    check(set(delta)=={'objects','counterexamples'} and not delta['counterexamples'])
    for card in delta['objects']:
        G.check_fields(card,{'id','kind','symbol','definition','status','source'},{'invariants'})
        check(card['status'] in G.OBJECT_STATUSES[card['kind']])
        check(card in G.parse_objects((G.DIR/'objects.yaml').read_text())['objects'])
    ids = []
    for line in (HERE/'delta_claims.jsonl').read_text().splitlines():
        card = json.loads(line, object_pairs_hook=G.unique_mapping)
        check(claims[card['id']]==card)
        G.check_claim(card)
        ids.append(card['id'])
    errors=G.validate(claims,objects)
    check(not errors,errors)
    audit=G.compute_transitive_assurance(claims)
    for x in ids:
        check(audit[x]==('unconditional',[]))
        check(all(audit[z][0]=='unconditional' for z in claims[x]['depends_on']))
    print("PASS integrated graph",*ids,"unconditional at self, inputs unconditional")


def certificate():
    pairs, pool = system()
    scale = 10**9
    bounds = []
    used = set()

    def visit(node, enabled):
        check(type(node) is list and len(node)>0)
        if type(node[0]) is list:
            check(len(node)==4)
            a,b,l,r=node
            check(a and b and all(type(i) is int for i in a+b))
            check(all((i,j) in pairs for i in a for j in b))
            visit(l,enabled.union(a))
            visit(r,enabled.union(b))
            return
        check(len(node)%2==0)
        residue=[cost(i)*scale for i in range(N)]
        total=0
        for j,w in zip(node[::2],node[1::2]):
            check(type(j) is int and 0<=j<len(pool))
            check(type(w) is int and w>0)
            key,terms,b=pool[j]
            check(key in enabled,key)
            used.add(j)
            total+=w*b
            for i,c in terms:
                residue[i]-=c*w
        total*=12
        for j,c in enumerate(residue):
            lo,hi=domain(j)
            total+=c*(lo if c>=0 else hi)
        value=F(total,12*scale)
        check(value>96,value)
        bounds.append(value)

    visit(json.loads((HERE/'certificate.json').read_text()),{-1})
    print('PASS variables',N,'rows',len(pool),'used',len(used),'edges',len(pairs)//2,
          'leaves',len(bounds),'minimum',min(bounds),'budget',96)


if __name__ == '__main__':
    controls()
    certificate()
    graph()
