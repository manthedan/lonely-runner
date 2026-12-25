"""Wave 82B. Exact finite regressions for the arguments in the blueprint."""
try:
    import oracle
except ModuleNotFoundError as error:
    if error.name != "oracle":
        raise
    import sys
    from pathlib import Path
    here = Path(__file__).parent
    sys.path[:0] = [str(here), str(here / ".." / "..")]
    import oracle

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product

gcd = oracle.gcd


def check(condition, *details):
    if not condition:
        raise ValueError(details)


def screen():
    check(oracle.verify_g2_barrier_exact(), "pair model")
    check(oracle.verify_f_kill_mass(), "mass model")
    check(oracle.verify_239_240_exact(), "finite barrier")
    for speeds, size in [*oracle.CANONICAL_SETS.values(), ([1, 3, 4, 7], 4)]:
        n = size + 1
        miss = oracle.exact_p_N(speeds, n)
        effective = oracle.exact_k_eff(speeds)
        check(1 - miss <= F(2, n)*effective <= F(2*len(speeds), n), "election", speeds)


def full_box(lengths, steps):
    indices = product(*(range(-m, m+1) for m in lengths))
    form = {a: sum(u*i for u, i in zip(steps, a)) for a in indices}
    check(len(set(form.values())) == len(form), "proper", lengths, steps)
    return {v: a for a, v in form.items() if v > 0}


def boxes():
    for m in range(1, 7):
        digits = full_box((m, m), (1, 2*m+1))
        n = len(digits)+1
        check(list(sorted(digits)) == list(range(1, n)), "tiling")
        check(oracle.exact_p_N(digits, n) == 0, "digit box miss")
        check(2*oracle.exact_k_eff(digits) <= 2*(n-1)-(n-1)//2, "digit loss")
    trials = [((m, m), (1, m*m+1)) for m in range(3, 7)]
    trials += [((1, 1, 1), (1, 5, 25)), ((1, 2, 2), (1, 5, 35))]
    lost = F(0)
    for lengths, steps in trials:
        box = full_box(lengths, steps)
        n = len(box)+1
        effective = oracle.exact_k_eff(box)
        check(oracle.exact_p_N(box, n) > 0, "full directions", n)
        ray_mass = F(0)
        for v, index in box.items():
            l = gcd(*index)
            z = v//l
            check(all(j*z in box for j in range(1, l+1)), "full ray")
            ray_mass += F(oracle.euler_phi(l), l)
            for num in range(v):
                earlier = [w for w in box if w < v and num*w % v == 0]
                check(any(w % z == 0 for w in earlier) == (gcd(num, l) > 1), "ray election")
                check(all(num*w % z == 0 for w in earlier), "multiply center")
        doubled = sum(all(i % 2 == 0 for i in index) for index in box.values())
        check(effective <= ray_mass <= len(box)-F(doubled, 2), "ray upper bound")
        lost += ray_mass-effective
    check(lost > 0, "finite cross-ray loss")
    check(2*oracle.exact_k_eff(full_box((5, 5), (1, 26))) > F(188*61, 125), "supercritical")
    # A bounded relation in the first two indices survives in rank three.
    # Projection onto the first digit block and the last index is onto.
    for m in (2, 3):
        base = 2*m+1
        radius = 2*m*(m+1)
        high = m*(radius+1)
        wide = full_box((m, m, m), (1, base, high))
        compressed = full_box((radius, m), (1, high))
        check(wide.keys() == compressed.keys(), "projected label set")
        for v, (i, j, k) in wide.items():
            check((i+base*j, k) == compressed[v], "small lift")
        check(oracle.exact_p_N(wide, len(wide)+1) > 0, "bounded kernel")
    return len(trials)+2


def fibres():
    # Check the scaled fibre criterion for every q and both orientations.
    count = holes = 0
    for I, J in ((2, 3), (3, 2), (3, 4)):
        K = 2*I*J
        for v in range(2*I+1, 6*I+2):
            for u in range(1, 1+v*J//I):
                if gcd(u, v) > 1:
                    continue
                box = full_box((I, J), (u, v))
                C, D = F(u, 2*J), F(v, 2*I)
                for q in range(1, K+1):
                    X, Q = F((pow(u, -1, v)*q) % v, I), F(q, K)
                    observed = set()
                    for l in range(1, max(box)//q+1):
                        residue = (l*X) % (2*D)
                        for x in (residue, residue-2*D):
                            if abs(x) <= 1 and abs(l*Q-C*x) <= D:
                                observed.add(l*q)
                    check(observed == {w for w in box if w % q == 0}, "fibre", I, J, u, v, q)
                    count += 1
                    if not observed and q < len(box)+1:
                        holes += 1
                        check(min(min(w % q, (-w) % q) for w in box) >= 1, "rational hole")
    check(holes > 0, "no rational witness tested")
    return count, holes


def ownership():
    count = 0
    for u in ((3, 10, 70), (5, 12, 48), (2, 7, 51)):
        for indices in product(range(-2, 3), repeat=3):
            z = sum(a*b for a, b in zip(indices, u))
            if z <= 0 or gcd(*indices) > 1:
                continue
            for j in range(3):
                s = sum(a*b for a, b in zip(indices[:j], u[:j]))
                D = gcd(s, *u[j:])
                check(z % D == 0 and gcd(s//D, *(b//D for b in u[j:])) == 1, "content")
                for w in range(1, 3*z+1):
                    d = z//gcd(z, w)
                    f = D//gcd(D, w)
                    check(d % f == 0 and (z//D) % (d//f) == 0, "denominator split")
                    check(f == D//gcd(D, w % D), "short coordinates")
                    count += 1
    return count


def vertical():
    # Cut each auxiliary numerator interval at every boundary of a possible
    # sweep hit. Check canonical reduction on all open cells and endpoints.
    z, N, B = 5, 211, 700
    tested = reductions = negative = 0
    for L in range(1, 5):
        delta = F(1, 12)
        low, high = F(1, L)+delta, F(1, L)+2*delta
        mid = round(F(2*N, low+high))
        labels = [z*L, 17, 43] + [mid+i for i in range(-2, 3)]
        cap = 2*L+2
        larger = {abs(v-j*z) for v in labels for j in range(-cap, cap+1)} | {z}
        larger.discard(0)
        check(high*oracle.exact_k_eff(larger) < N, "positive budget")
        for n in range(z):
            if any(n*w % z == 0 and w % z for w in larger if w <= L*z):
                continue
            left, right = (F(n)+low*F(1, N))*F(1, z), (F(n)+high*F(1, N))*F(1, z)
            points = {left, right}
            pairs = []
            for v in labels:
                for m in range(v+1):
                    a = (F(m)-(1+F(v, B))*F(1, N))*F(1, v)
                    b = (F(m)+F(1, N))*F(1, v)
                    if a <= right and b >= left:
                        points.update((max(left, a), min(right, b)))
                        pairs.append((v, m))
            ordered = sorted(points)
            for t in ordered + [F(1, 2)*(a+b) for a, b in zip(ordered, ordered[1:])]:
                e = N*(z*t-n)
                check(low <= e <= high and e > high*F(1, 2), "auxiliary error")
                tested += 1
                for v, m in pairs:
                    err = N*(v*t-m)
                    if err < -1-F(v, B) or err > 1:
                        continue
                    j = round(err*F(1, e))
                    w, num = v-j*z, m-j*n
                    check(abs(j) <= cap and abs(w) in larger, "shift in box")
                    check(z*num-w*n == z*m-v*n != 0, "determinant")
                    check(2*abs(N*(w*t-num)) <= e, "canonical radius")
                    center = F(num, w)
                    winner = min(x for x in larger if x % center.denominator == 0)
                    check(2*abs(N*winner*(t-center)) <= high, "winner")
                    reductions += 1
                    negative += int(j < 0)
    check(reductions > negative > 0, "both rounding directions")
    return tested, reductions


def mesh():
    tests = 0
    for n in range(1, 8):
        for rates in ([1]*n, list(range(n, 0, -1)), [8]+[1]*(n-1)):
            b = [F(sum(rates[:i]), sum(rates)) for i in range(n+1)]
            inc = [F(0)]+[b[i]-b[i-1] for i in range(1, n+1)]
            for mask in range(1, 1 << n):
                times = [i+1 for i in range(n) if mask >> i & 1]
                weight = sum(inc[i] for i in times)
                s = [b[i-times[0]] for i in times]+[F(1)]
                gaps = [y-x for x, y in zip(s, s[1:])]
                check(all(gaps[j] >= inc[t] for j, t in enumerate(times[1:])), "concavity")
                total = sum(g*g for g in gaps)
                check(total <= (1-weight+max(inc))**2+2*max(inc), "gaps")
                check(2*sum(g*(1-y) for g, y in zip(gaps, s[1:])) == 1-total, "mesh identity")
                tests += 1
    intervals = [(a, b) for a in range(5) for b in range(a, 5)]
    for family in combinations_with_replacement(intervals, 3):
        for mask in range(1, 32):
            times = [i for i in range(5) if mask >> i & 1]
            if any(not any(a <= t <= b for a, b in family) for t in times):
                continue
            first, last = times[0], times[-1]
            full = sum(a == 0 and b == 4 for a, b in family)
            common = sum(a <= first and last <= b for a, b in family)
            transitions = sum(sum(a <= first and prev <= b < t for a, b in family)
                              *sum(first < a <= t <= b for a, b in family)
                              for prev, t in zip(times, times[1:]))
            check(1+max(0, full-1) <= common+transitions, "spanning excess")
            tests += 1
    return tests


def digit_lifts():
    labels = [17, 19, 23, 29]
    nums = [1, 2, 3, 8]
    t = F(3, 19)
    digits = Counter()
    for q in (2, 3, 5, 7, 11, 13, 17, 19):
        for x, n in zip(labels, nums):
            if x % q == 0:
                continue
            j = (-n*pow(x, -1, q)) % q
            digits[q, j] += 1
            s = (t+j)*F(1, q)
            k = (n+j*x)//q
            check(q*(x*s-k) == x*t-n, "digit error")
            check((q*s) % 1 == t and F(k, x) == (F(n, x)+j)*F(1, q), "digit center")
    det = {(i, j): labels[i]*nums[j]-labels[j]*nums[i] for i, j in combinations(range(4), 2)}
    collisions = sum(m*(m-1) for m in digits.values())
    predicted = sum(2 for q in {p for p, _ in digits} for (i, j), d in det.items()
                    if d % q == 0 and labels[i]*labels[j] % q)
    check(collisions == predicted > 0, "collision square")
    prime = dict(zip(det, (5, 7, 107, 11, 47, 97)))
    for edge, p in prime.items():
        check(det[edge] % p == 0 and all(v % p for v in labels), "marked edge")
        check(all(d % p for e, d in det.items() if e != edge), "exclusive prime")
    for i, j, k in combinations(range(4), 3):
        u, v, w = det[i, j], -det[i, k], det[j, k]
        check(u*labels[k]+v*labels[j]+w*labels[i] == 0, "triple")
        check(gcd(u, v, w) == 1, "primitive triple")
    check(det[0, 1]*det[2, 3]-det[0, 2]*det[1, 3]+det[0, 3]*det[1, 2] == 0, "minors")
    return collisions


def common_digit():
    tests = exceptional = 0
    for d, x, n in product(range(2, 19), range(1, 14), range(13)):
        f = gcd(d, x)
        if d == f:
            continue
        e = f//gcd(f, n)
        mod = d//f
        j = (-(n//gcd(f, n))*pow(x//f, -1, mod)) % mod
        for y in range(1, 20):
            if y % e:
                check((y*n) % f != 0, "nonunit obstruction")
                continue
            m = (-j*(y//e)) % mod
            check((x*m-y*n) % d == 0, "star congruence")
            check(f <= gcd(x, y)*gcd(x, n), "pivot loss")
            t = F(11, 17)
            integer = (e*t)//1
            old = m-integer*(y//e)
            adjusted = (j+integer) % mod
            check((old+adjusted*(y//e)) % mod == 0, "carry")
            s = ((e*t) % 1+adjusted)*F(1, mod)
            k = (old+adjusted*(y//e))//mod
            check(mod*((y//e)*s-k) == y*t-m, "rescale")
            tests += 1
            exceptional += int(e > 1 and integer > 0)
    check(0 < exceptional < tests, "nonunit pivot not exercised")
    return tests, exceptional


def scales():
    for n, B, a, h in product((240, 840), (4, 10, 20), (2, 3), (7, 14)):
        L, Y = F(n*a, B), n*h
        R, sigma = F(Y, L), F(1, B*a*a)
        check(sigma == F(n, L)**2*F(1, B**3), "tail normalization")
        for d in (2, 3, 5):
            check(sigma*F(1, d*d) == F(1, B*(a*d)**2), "common digit cost")
            check(sigma*d == F(1, F(B, d)*a*a), "prime lift measure")
        for k in (3, 4, 6):
            check(sigma*Y*L*B**k == n*n*R*B**(k-3), "record count")
    threshold = F(5, 14)
    check(2*threshold-1 < -F(1, 4), "pair range")
    check(F(1, 2)+threshold+F(3, 100) < 1, "arc disjointness")
    check(F(5*3-max(3, 4), 3*5-1) == F(11, 14) > F(1, 2), "height range")
    check(F(1, 2)-threshold == F(1, 7), "precision range")
    return threshold


def main():
    screen()
    print("full boxes", boxes(), "fibres and holes", fibres())
    print("ownership splits", ownership(), "vertical cells and reductions", vertical())
    print("mesh tests", mesh(), "digit collisions", digit_lifts())
    print("common digits and nonunit carries", common_digit(), "graph threshold", scales())
    print("Wave 82B exact finite checks passed")


if __name__ == "__main__":
    main()
