"""Independent integral certificate replay. Does not import the supplied checker.

Use Python 3.10 or higher with assertions enabled. We expand affine functions
of the row entries directly, then enumerate independent sets by propagating
incompatible vertices and pair closures.
"""
import gzip
import json
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement, pairwise, permutations, product
from math import gcd
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError('Assertions required')


def data(name):
    return json.loads(gzip.decompress((ROOT / (name+'.json.gz')).read_bytes()))


def coefficients(witness, length):
    scale, pairs = witness
    assert type(scale) is int and scale > 0
    weights = [0]*length
    for r,w in pairs:
        assert type(r) is int and 0 <= r < length
        assert type(w) is int and w > 0
        weights[r] += w
    return scale,weights


@cache
def rank_triples(d, total):
    # Same lexicographic order for every cut in the block.
    return [t for t in product(range(d), repeat=3) if sum(t) == total]


def verify_ranks(d, total, cuts, proof):
    # A form is the signed constant at None plus a sum over (row,rank).
    # The symbolic 'z' on each row denotes its mean cost.
    rows = []
    target = {None:-2000}
    for a,u in enumerate(cuts):
        z = a,'z'
        x = [(a,i) for i in range(d)]
        target[z] = 2000
        target[x[0]],target[x[-1]] = 1,-1
        for left,right in pairwise(x):
            rows.append({left:-1,right:1})
        if u:
            rows.extend(({x[0]:1},{None:9,x[u-1]:-13}))
        if u<d:
            rows.extend(({None:-9,x[u]:13},{None:1,x[-1]:-1}))
        rows.append({z:9*d} | dict.fromkeys(x,-5))
        rows.append({z:d,None:d} | dict.fromkeys(x,-2))
    for t in rank_triples(d, total):
        form = {None:-9}
        for a,j in enumerate(t):
            if j >= cuts[a]:
                form[a,j] = 18
                form[None] -= 9
            else:
                form[a,j] = 5
        rows.append(form)
    scale,weights = coefficients(proof,len(rows))
    residue = Counter({key:scale*val for key,val in target.items()})
    for w,row in zip(weights,rows):
        if w:
            for v,c in row.items():
                residue[v] -= w*c
    assert residue.pop(None) >= 0 and not any(residue.values())


def ranks():
    count = 0
    for d,b in zip((11,13,17,19,23),data('ranks'),strict=True):
        for cuts,proof in zip(combinations_with_replacement(range(d+1),3),b,strict=True):
            verify_ranks(d,25 if d==23 else d,cuts,proof)
            count += 1
    # The floor inequality is enough for all p. Cross-check the period as well.
    for p in range(23,46):
        for a,b in product(range(23),repeat=2):
            c = 25-a-b
            if 0<=c<23:
                assert a*p//23+b*p//23+c*p//23 >= p
            # Replacing p by p+23 adds exactly 25 to the rank sum.
        for l in range(1,p+1):
            assert sum(i*p//23<l for i in range(23))*p >= l*23
    print('Rank combinations and sampling checked.',count)


def triples35():
    for a,b,c in combinations_with_replacement(range(35),3):
        if gcd(a,b,c,35)==1 and any((a+b+c-2*r)%35==0 for r in (a,b,c)):
            yield (a,b,c)


def all_independent(triples):
    incompatible = [0]*35
    close = [[0]*35 for _ in range(35)]
    for triple in triples:
        vertices = set(triple)
        assert len(vertices) in (2,3)
        if len(vertices) == 2:
            a,b = vertices
            incompatible[a] |= 1<<b
            incompatible[b] |= 1<<a
        else:
            for a,b,c in permutations(triple):
                close[a][b] |= 1<<c
    def visit(chosen,mask,pool):
        if chosen:
            yield mask
        while pool:
            a = pool.bit_length()-1
            pool ^= 1<<a
            enlarged = pool & ~incompatible[a]
            for b in chosen:
                enlarged &= ~close[a][b]
            yield from visit(chosen+[a],mask|(1<<a),enlarged)
    return visit([],0,(1<<35)-1)


def verify_packing(triples,mask,proof):
    assert type(mask) is int and 0<mask<(1<<35)
    low = {i for i in range(35) if (mask>>i)&1}
    scale,weights = coefficients(proof,len(triples))
    # Calculate target minus sum of rows in the nonnegative variables
    # d_low and s_high. Positivity is verified separately for each.
    margin = [(-3 if i in low else 1)*scale for i in range(35)]
    for w,t in zip(weights,triples):
        if not w:
            continue
        k = sum(i in low for i in t)
        assert k in (1,2)
        for i in t:
            if k==1:
                margin[i] += (3 if i in low else -2)*w
            else:
                margin[i] += (1 if i in low else -1)*w
    assert min(margin)>=0
    return {sum(1<<(u*i%35) for i in low)
             for u in range(1,35) if u%5 and u%7}


def packing():
    triples = list(triples35())
    covered = set()
    count = 0
    for mask,proof in data('packing'):
        orbit = verify_packing(triples,mask,proof)
        assert covered.isdisjoint(orbit)
        covered.update(orbit)
        count += 1
    sizes = Counter()
    maximum = set()
    for mask in all_independent(triples):
        covered.remove(mask)
        sizes[mask.bit_count()] += 1
        if mask.bit_count()>=14:
            maximum.add(mask)
    assert not covered
    assert maximum == {sum(1<<j for j in range(35) if j%5 in (a,5-a)) for a in (1,2)}
    print('Packing combinations and completeness checked.',count,sum(sizes.values()))
    print('Independent masks by cardinality',sorted(sizes.items()))


if __name__=='__main__':
    ranks()
    packing()
