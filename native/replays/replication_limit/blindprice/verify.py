"""Exact finite controls for the conditional blind reconstruction."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import gcd
from pathlib import Path
import sys


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


for root in Path(__file__).resolve().parents:
    candidates = (root / "native", root / "base" / "native")
    native = next((p for p in candidates if (p / "oracle.py").is_file()), None)
    if native is not None:
        sys.path.insert(0, str(native))
        break
else:
    for entry in tuple(sys.path):
        native = Path(entry) / "native"
        if (native / "oracle.py").is_file():
            sys.path.insert(0, str(native))
            break
import oracle  # PYTHONPATH may also contain native directly


@lru_cache(maxsize=8192)
def price(n, speeds):
    return n * n * oracle.exact_p_N(speeds, n)


def rows(scale, extra):
    return tuple((a // gcd(a, scale), scale // gcd(a, scale)) for a in extra)


def budget(q, cutoff, reduced):
    return sum((Fraction(1, b) for a, b in reduced
                if b > 1 and a % q == 0 and a < b * q * cutoff), Fraction())


def partners(n, scale, holes, extra):
    t = {}
    for q in holes:
        options = [v // (scale * q) for v in extra if v % (scale * q) == 0]
        if options and 2 * min(options) * (n - q) < n:
            t[q] = min(options)
    matched = {scale * q * v for q, v in t.items()}
    require(len(matched) == len(t) and all(4 * q > 3 * n for q in t), "pair injection")
    require(sum(v % scale != 0 for v in extra) <= len(holes) - len(t), "unpaired count")
    return t


def central(n, scale, q, t, reduced):
    # q > 3N/4, so no retained multiple. All contacts at q use the SAME z.
    d = n - q
    contacts = [(a, b) for a, b in reduced if a % q == 0]
    ds = [max(Fraction(b*q, a) for a, b in contacts if z % b == 0)
          for z in range(scale)]
    units = [f for f in range(d, n) if gcd(q, f) == 1]
    c = Fraction(2*n, q*scale) * sum(max(0, Fraction(d, f) - contact)
                                     for f in units for contact in ds)
    if budget(q, 2, reduced) <= Fraction(1, 2):
        shell = sum(4*f <= 5*d for f in units)
        require(c >= Fraction(3*shell, 10), "shell cost")
    for cutoff in {2, t}:
        w = budget(q, cutoff, reduced)
        require(sum(v > Fraction(1, cutoff) for v in ds) <= scale*w, "exceptional lifts")
        lower = sum(max(0, Fraction(d, f) - Fraction(1, cutoff)) for f in units)
        require(c >= Fraction(2*n, q) * (1-w) * lower, "central lower bound")
    return c


@lru_cache(maxsize=8192)
def distinct(n, u, v):
    # Inclusion-exclusion measures the intersection. Subtract equal centers.
    g = gcd(u, v)
    actual = price(n, (u, v)) - n*n + 4*n - Fraction(2*n*g, max(u, v))
    cap = Fraction(4*n*g*((u+v)//(n*g)), max(u, v))
    require(0 <= actual <= cap <= 8, ("different centers", n, u, v))
    return actual


def lift_loss(scale, q, t, discarded):
    # Enumerate actual equal centers with a wider forbidden arc than the chosen partner.
    u = scale*q
    counts = {sum(any(v < u*t and v*(h+z*q) % u == 0 for v in discarded)
                  for z in range(scale)) for h in range(q) if gcd(h, q) == 1}
    require(len(counts) == 1, "unit residue dependence")
    return Fraction(counts.pop(), scale)


def check_race(n, scale, holes, extra):
    require(0 < len(holes) == len(set(holes)) == len(extra) == len(set(extra)), "cardinality")
    require(all(1 <= q < n for q in holes), "bad omission")
    require(all(v > 0 and (v % scale or v >= scale*n) for v in extra), "bad insertion")
    speeds = tuple(scale*v for v in range(1, n) if v not in holes) + tuple(extra)
    p = price(n, speeds)
    t = partners(n, scale, holes, extra)
    reduced = rows(scale, extra)
    k = sum(b > 1 for a, b in reduced)
    for cutoff in {2, 3, 8, *t.values()}:
        require(sum(budget(q, cutoff, reduced) for q in holes) <= cutoff*k, "lift budget")
    c = sum(central(n, scale, q, v, reduced) for q, v in t.items())
    require(c <= p + 12*len(t)*len(holes), "center premise")
    comparisons = {}
    for s in range(1, len(t)+1):
        for core in combinations(sorted(t), s):
            kept = {q*t[q] for q in core}
            discarded = set(extra) - {scale*v for v in kept}
            normalized = tuple(q for q in range(1, n) if q not in core) + tuple(sorted(kept))
            p0 = price(n, normalized)
            cutoff = max(t[q] for q in core)
            losses = [lift_loss(scale, q, t[q], discarded) for q in core]
            for q, loss in zip(core, losses):
                require(loss <= budget(q, cutoff, reduced), "equal centers")
            cross = sum(distinct(n, scale*q, v) for q in core for v in discarded)
            require(p >= (1 - max(losses))*p0 - cross, ("transfer", n, scale, holes, extra, core))
            require(cross <= 8*s*(len(holes)-s), "transfer allowance")
            comparisons[core] = (p0, max(losses), cross)
    return p, comparisons


def finite_flags():
    # Trial profile only. Average one exact period of the cutoff at 7.
    period = 2*3*5*7
    mass = weight = cost = Fraction()
    for q in range(1, period+1):
        w = Fraction(1)
        for prime in (3, 5, 7):
            if q % prime == 0:
                w *= Fraction(prime-1, prime)
        x = Fraction(9 if q % 3 == 0 else 6, 7)
        require(x < 2*Fraction(6, 7), "nonzero interaction")
        mass += x
        weight += w
        cost += w*x*x
    require(mass == period and 28*cost == 27*weight, "trial saving")
    print("Trial cutoff 7: mass 1, interaction 0, weighted first moment ratio 27/28.")


def main():
    require(oracle.run_all_checks(verbose=False), "oracle suite")
    require(oracle.exact_L((3, 6, 9, 12))[0] == Fraction(1, 5)
            and price(5, (3, 6, 9, 12)) == 0, "strict equality")
    print("Oracle controls passed. Q=3, N=5 full progression has L=1/5 and P=0.")
    finite_flags()
    races = comparisons = 0
    for n in range(5, 11):
        q = n-1
        for scale in (1, 2, 3):
            partner = 2*scale*q
            for r in range(1, q):
                for v in range(1, 2*scale*n+1):
                    if v == partner or (v % scale == 0 and v < scale*n):
                        continue
                    _, checks = check_race(n, scale, (q, r), (partner, v))
                    races += 1
                    comparisons += len(checks)
    print("Anchored small races:", races, "nonempty core comparisons:", comparisons)
    _, edge = check_race(12, 1, (9, 10, 11), (18, 30, 22))
    require(set(edge) == {(11,)}, "strict pairing equality")
    _, shared = check_race(12, 6, (8, 9, 10, 11), (132, 33, 22, 11))
    require(shared[(11,)][1] == Fraction(2, 3), "shared contact")
    _, multi = check_race(21, 3, (16, 19, 20), (96, 120, 80))
    require(multi[(16, 20)][1] == Fraction(1, 3), "multiple divisors")
    _, choice = check_race(25, 1, (21, 22, 23, 24), (42, 63, 69, 48))
    require(len(choice) == 7 and choice[(21, 23, 24)][1] == 0, "smaller multiple")
    print("Strict pairing boundary, shared lift union 2/3, two-site contact and minimum multiplier passed.")
    p, comp = check_race(151, 2, (127, 150), (762, 127))
    p0, loss, cross = comp[(127,)]
    require(loss == Fraction(1, 2) and cross == 0, "pure equal centers")
    require(8101 <= 1000*(p0-p) < 8102, "control must break unqualified transfer")
    print("N=151 Q=2: floor(1000 P), floor(1000 P_core), floor(1000 difference):",
          1000*p//1, 1000*p0//1, 1000*(p0-p)//1)
    print("Dropping exact coincidences fails: difference > 8, coincident lift share 1/2, distinct overlap 0.")
    base = (1, 2, 3, 4, 12)
    require(all(84 % (7*v) == 0 for v in base) and price(7, base) == 7, "period alignment")
    for h in (1, 101):
        p, _ = check_race(7, 1, (5, 6), (12, 84*h))
        require(p == 5, "aligned height")
    print("N=7: heights 84 and 8484 both give P=5. All positive multiples of 84 follow by alignment.")


if __name__ == "__main__":
    main()
