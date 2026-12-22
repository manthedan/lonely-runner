"""Wave 56B finite arithmetic checks. Uniform asymptotic statements are proved on paper."""
import hashlib
import json
import sys
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm
from pathlib import Path

HERE = Path(__file__).resolve().parent
NATIVE = HERE.parents[1] if HERE.parent.name == "replays" else HERE.parent.joinpath("native")
sys.path.insert(0, str(NATIVE))
import oracle
import query_graph as graph


def check(ok, label):
    if not ok:
        raise ValueError(label)


def cards():
    manifest = json.loads(HERE.joinpath("manifest.json").read_text())
    files = manifest["files"]
    check(set(files) == {"blueprint.md", "delta_claims.jsonl", "delta_objects.yaml",
                         "verify.py", "reproduce.sh"}, "file list")
    for name, digest in files.items():
        check(hashlib.sha256(HERE.joinpath(name).read_bytes()).hexdigest() == digest, name)
    claims, ids = graph.load_claims(), graph.load_object_ids()
    objects = json.loads(HERE.joinpath("delta_objects.yaml").read_text())
    check(set(objects) == {"objects", "counterexamples"}, "object sections")
    fresh = set()
    for group, entries in objects.items():
        for obj in entries:
            if group == "objects":
                graph.check_fields(obj, {"id","kind","symbol","definition","status","source"},
                                   {"invariants"})
                check(obj["status"] in graph.OBJECT_STATUSES[obj["kind"]], "object status")
            else:
                graph.check_fields(obj, {"id","kind","definition"}, {"properties"})
                check(obj["kind"] in graph.EXAMPLE_KINDS, "example kind")
            check(obj["id"] not in fresh and obj["id"].startswith(("OBJ_W56B_", "EX_W56B_")),
                  "object ID")
            fresh.add(obj["id"])
    ids.update(fresh)
    added = []
    for line in HERE.joinpath("delta_claims.jsonl").read_text().splitlines():
        card = json.loads(line)
        key = card["id"]
        check(key not in added, "duplicate claim")
        added.append(key)
        claims[key] = card
    check(added == manifest["claim_ids"], "manifest IDs")
    errors = graph.validate(claims, ids)
    check(not errors, errors)
    tiers = graph.compute_transitive_assurance(claims)
    for key in added[:2]:
        check(tiers[key] == ("conditional", [key]), (key, tiers[key]))
        for dep in claims[key]["depends_on"]:
            check(tiers[dep] == ("unconditional", []), dep)
    print("manifest, DAG and assurance paths OK")


def masks(V):
    # Elect once, before sampling.
    seen = set()
    result = {}
    for v in sorted(V):
        selected = {j for j in range(v) if F(j, v) not in seen}
        seen.update(F(j, v) for j in selected)
        check(all(i in selected for j in selected for i in range(v)
                  if gcd(j, v) % gcd(i, v) == 0), "downward closure")
        result[v] = selected
    check(sum(F(len(js), v) for v, js in result.items()) == oracle.exact_k_eff(V),
          "election")
    return result


def prefix(v, w, keep, n):
    # Check both limits at each jump of the exact determinant count.
    g = gcd(v, w)
    L = lcm(v, w)
    a, b = v // g, w // g
    R = F(max(a, b), n)
    bins = [0] * L
    raw = [0] * L
    for j in range(v):
        for m in range(w):
            D = (a*m-b*j) % L
            raw[D] += 1
            bins[D] += int(j in keep[v] and m in keep[w])
    check(set(raw) == {g}, "fibers")
    check(v == w or bins[0] == 0, "unique centers")
    check(bins[1:] == bins[:0:-1], "reflection")
    density = F(len(keep[v])*len(keep[w]), v*w)
    error = total = cross = F(0)
    extent = F(a+b, n)
    for D in range(1, L+1):
        freq = F(bins[D % L], g)
        for val in (total, total+freq):
            error = max(error, abs(val-D*density) * F(1, max(D, R)))
        total += freq
        if D <= extent:
            overlap = min(F(2, n*max(v, w)), F(a+b, n*L)-F(D, L))
            cross += 2*g*freq*overlap
    # On each cell the normalized absolute affine discrepancy takes its
    # maximum at an endpoint or at the change of denominator R.
    partial = sum(F(bins[i], g) for i in range(1, 1+int(R)))
    error = max(error, abs(partial-R*density)*F(1, R))
    check(total == L*density and error <= 1, "prefix endpoints")
    check(abs(cross-F(4, n*n)*density) <= 2*g*F(2, n*max(v,w))*extent*error,
          "trapezoid summation")
    return error, cross


def moments(intervals):
    # Integrate weighted circle intervals, including wraps.
    events = {F(0): F(0), F(1): F(0)}
    for x, radius, weight in intervals:
        for j in (-1, 0, 1):
            lo, hi = max(0, x+j-radius), min(1, x+j+radius)
            if hi > lo:
                events[lo] = events.get(lo, 0)+weight
                events[hi] = events.get(hi, 0)-weight
    mass = square = miss = level = last = F(0)
    for x, change in sorted(events.items()):
        mass += (x-last)*level
        square += (x-last)*level**2
        miss += (x-last)*(level == 0)
        last, level = x, level+change
    check(level == 0, "wrap")
    return mass, square, miss


def thinning():
    V = (2, 3, 4, 6, 8, 9, 11)
    N, n = 16, 4
    p = F(n, N)
    keep = masks(V)
    table = {(v,w): prefix(v,w,keep,n) for v in V for w in V}
    weights = {v: p*F(1+v%3, 3) for v in V}
    mass, square, unused = moments((F(j,v), F(1,n*v), weights[v])
                                   for v in V for j in keep[v])
    diag = sum(len(keep[v])*F(2,n*v)*weights[v]**2 for v in V)
    pairs = sum(weights[v]*weights[w]*table[v,w][1] for v in V for w in V)
    check(diag+pairs == square and diag <= p*mass, "enlarged variance")
    avg = goodavg = F(0)
    coeff = {key: F(0) for key in table}
    for bits in product((0,1), repeat=len(V)):
        selected = [v for v, bit in zip(V,bits) if bit]
        prob = p**sum(bits)*(1-p)**(len(V)-sum(bits))
        score = sum(table[v,w][0] for v in selected for w in selected)
        avg += prob*score
        # Finite conditioning identity with a nontrivial grid cap.
        if all(sum(F(len(keep[v]),v) for v in selected if v%d == 0 and v<=8*d)
               <= 2 for d in range(1, max(V)+1)):
            goodavg += prob*score
            for v in selected:
                for w in selected:
                    coeff[v,w] += prob*F(1, p**(1+(v!=w)))
    check(avg == sum(p**(1+(v!=w))*e for (v,w),(e,_) in table.items()),
          "frozen pair scores")
    check(0 < min(coeff.values()) < 1 and
          goodavg >= min(coeff.values())*p*p*sum(e for e,_ in table.values()),
          "conditional transfer")
    print("thinning, determinant prefixes and weighted trapezoids OK")


def changes(keep, N, u):
    # The two real lifts are distinguished even when a center wraps.
    events = {F(0): [], F(1): []}
    for v, js in keep.items():
        r = F(1,N*v)
        for j in js:
            for z in range(-1,3):
                x = F(j,v)+z
                for side, shift in enumerate((F(0),u)):
                    lo, hi = max(0,x-r-shift), min(1,x+r-shift)
                    if hi > lo:
                        item = (side,(v,j,z))
                        events.setdefault(lo,[]).append(item)
                        events.setdefault(hi,[]).append(item)
    left, right = set(), set()
    last = total = both = F(0)
    for t, toggles in sorted(events.items()):
        K = len(left ^ right)
        Z = len(left & right)
        check(K == len(left)+len(right)-2*Z and K<=K*(K-1)+(K==1), "changes")
        if len(left)==len(right)==1:
            check(K in (0,2), "single cover")
        total += (t-last)*K
        both += (t-last)*Z
        for side, key in toggles:
            (left,right)[side].symmetric_difference_update([key])
        last = t
    check(total == 2*sum(len(js)*min(u,F(2,N*v)) for v,js in keep.items()),
          "first change moment")
    check(both == sum(len(js)*max(0,F(2,N*v)-u) for v,js in keep.items()),
          "intersection widths")


def collars():
    for J in (2,3,5,9):
        # Dense clusters, a long tail, and a bridge with tiny weights.
        for step in (1, J, J**2):
            labels = sorted({step**i*(x+1) for i in range(12) for x in range(3)})
            masses = {v: F(1+(i%6), 40) for i,v in enumerate(labels)}
            marks = []
            total = F(0)
            for v in labels:
                total += masses[v]
                if total >= F(len(marks)+1,2):
                    marks.append(v)
            costs = []
            for i in range(1,J+1):
                drop = {v for v in labels for x in marks
                        if J**i*min(v,x)<max(v,x)<=J**(i+1)*min(v,x)}
                costs.append((sum(masses[v] for v in drop), i, drop))
            cost, i, drop = min(costs)
            check(J*cost <= len(marks)*total, "collar cost")
            bands = []
            for x in marks:
                lower, upper = F(x,J**i), x*J**i
                if bands and lower <= bands[-1][1]:
                    lower = bands.pop()[0]
                bands.append((lower,upper))
            groups = [[] for _ in range(2*len(bands)+1)]
            for v in labels:
                if v not in drop:
                    groups[sum((v>=low)+(v>high) for low,high in bands)].append(v)
            for j,G in enumerate(groups):
                if not G:
                    continue
                if j%2:
                    check(G[-1] <= G[0]*J**(2*J*len(marks)), "merged span")
                else:
                    check(sum(masses[v] for v in G) <= F(1,2), "gap mass")
            live = [G for G in groups if G]
            check(all(a[-1]*J <= b[0] for a,b in zip(live,live[1:])), "separation")
    print("quantile collars OK")


def oracle_checks():
    for test in (oracle.verify_239_240_exact, oracle.verify_g2_barrier_exact,
                 oracle.verify_f_kill_mass, oracle.verify_coprime_window_barriers):
        check(test(),test.__name__)
    for V,_ in list(oracle.CANONICAL_SETS.values())+[([1,3,4,7],5)]:
        V = sorted(V)
        k = len(V)
        keep = masks(V)
        mu, square, miss = moments((F(j,v), F(1,k*v), F(1)) for v in V for j in keep[v])
        check(mu == F(2,k)*oracle.exact_k_eff(V) and square >= mu*mu, "moments")
        check(miss == oracle.exact_p_N(V,k), "union")
        check((miss > 0) == (oracle.exact_L(V)[0] > F(1,k)), "strict clearance")
        if V == [1,3,4,7]:
            check(oracle.exact_L(V)[0] == F(1,5), "coprime tight example")
        for u in (F(1,2*k*V[-1]), F(1,k*V[0])):
            changes(keep,k,u)
    for n in range(3,10):
        for m in range(1,5):
            powers = [n**j for j in range(m)]
            check(oracle.exact_p_N(powers,n) == (1-F(2,n))**m, "digit miss")
            check(oracle.exact_k_eff(powers) == 1+(m-1)*(1-F(1,n)), "digit mass")
    print("canonical sets, designated barriers, election, changes and digit witnesses OK")


def shifted():
    for V in combinations(range(1,10),5):
        d = F(1,len(V))
        U,W = V[:2],V[3:]
        for phases in ([F(0)]*5, [F(i*i+1,11) for i in range(5)]):
            def good(length):
                return moments((((j+phase)*F(1,v))%1, d*F(1,v), F(1))
                               for v,phase in zip(V[:length],phases) for j in range(v))[2]
            old, before, after = (good(i) for i in (2,3,5))
            if phases[0] == 0:
                check(after == oracle.exact_p_N(V,5), "zero phase")
            energy = sum(F(1,lcm(v,w)) for v in W for w in W)
            for delta in (F(1,1024),F(1,10),F(1,2)):
                excess = max(0,before-after-2*d*len(W)*(old+delta))
                check(delta*excess**2 <= d*d*sum(U)*energy, "block bound")
    print("252 exact shifted and unshifted interval tests OK")


def smoothing():
    # Piecewise linear shift-average on a circle, integrated by exact quadrature.
    for W in [(2,4,6), (3,7,11), (4,6,9,12)]:
        d = F(1,10)
        arcs = [((j+F(v+1,17))*F(1,v),d*F(1,v)) for v in W for j in range(v)]
        for eps in (F(1,200),F(1,16),F(1,5)):
            mesh = sorted({F(0),F(1)} | {(x+s*r+t*eps)%1 for x,r in arcs
                                         for s,t in product((-1,1),repeat=2)})
            def value(y):
                return F(1,2*eps)*sum(max(0,min(y+eps,x+j+r)-max(y-eps,x+j-r))
                                      for x,r in arcs for j in (-1,0,1))
            ys = [value(y) for y in mesh]
            mass = square = F(0)
            for x,y,a,b in zip(mesh,mesh[1:],ys,ys[1:]):
                mass += (y-x)*(a+b)*F(1,2)
                square += (y-x)*(a*a+a*b+b*b)*F(1,3)
            bound = raw = F(0)
            for v,w in product(W,repeat=2):
                z = 2*eps*lcm(v,w)
                f = z%1
                bound += f*(1-f)*F(1,z*z)
                raw += F(1,z)
            check(mass == 2*d*len(W) and
                  square-mass**2 <= 4*d*d*bound <= 4*d*d*raw, "smoothed covariance")
    print("shift-average variance and mixed common frequencies OK")


def history():
    q = F(251,1000)
    delta = F(1,1024)
    check(F(1,2**34*delta) == F(1,2**24), "gap scale")
    for k in range(2000,2008):
        check(2*((k+7)//8) <= q*k and 8*(k//8+1)>=k, "rounding")
    P = [F(1),F(1)]
    for i in range(8):
        P.append(P[-1]-q*P[-2])
    check(min(P)>0 and P[-1]==F(3720322001,200000000000), "positive history")
    check(P[-1]-6*(q*delta+F(1,4096)) == F(1566606313,100000000000)>F(1,100),
          "survival margin")
    for j in range(1,9):
        S = [F(1),F(1)]
        for i in range(1,9):
            S.append(S[-1]-q*S[-2]+(i==j))
        check(S[-1]-P[-1] == P[8-j], "impulse")
    S = [F(1), F(1), F(5,7), F(3,7), F(11,49), F(5,49), F(13,343), F(3,343), F(0)]
    check(all(0<=c<=b and c>=b-F(2,7)*a for a,b,c in zip(S,S[1:],S[2:])),
          "seven-block witness")
    check(S[-2]-F(2,7)*S[-3] == F(-5,2401), "last step")
    print("seven-block obstruction and eight-block strict margin OK")


if __name__ == "__main__":
    cards()
    oracle_checks()
    thinning()
    collars()
    smoothing()
    shifted()
    history()
