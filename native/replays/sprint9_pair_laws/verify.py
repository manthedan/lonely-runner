"""Two laws on one actual deletion. Run from the pinned project root."""
from fractions import Fraction
from math import gcd, isqrt, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import dist_to_int, exact_p_N


def require(ok, label):
    if not ok:
        raise ValueError(label)


def prime(x):
    return x >= 2 and all(x % d for d in range(2, isqrt(x)+1))


n = 211
g = 13
W = 2*n*n*(n-1) + 1
h = Fraction(1, 2*W)
anchor = Fraction(1, n*g)
base = [i for i in range(1, n) if i not in (2, 3)]
labels = [i*g for i in base] + [W, W*g]
pair = (125, 127)
grids = (
    (31, 103, 1, 0), (37, 103, 30, 10), (41, 83, 37, 8), (43, 103, 26, 31),
    (47, 103, 42, 38), (53, 103, 47, 45), (59, 83, 52, 1), (61, 83, 4, 51),
    (67, 73, 42, 35), (71, 73, 61, 55), (73, 83, 51, 18), (79, 83, 35, 22),
    (83, 103, 44, 25), (89, 103, 70, 78), (97, 103, 29, 82), (101, 103, 69, 52),
)
keep = Fraction(n-2, n)


def inputs():
    require(prime(n) and prime(g) and gcd(g, W) == 1 and 2*g < n, 'lift')
    require(len(set(labels)) == n-1 and all(n*dist_to_int(v*anchor) >= 1 for v in labels),
            'anchor')
    require({g, (n-1)*g}.issubset(labels) and g*anchor == Fraction(1, n)
            and g*(n-1)*anchor == 1-Fraction(1, n), 'isolated from opposite ties')
    # Oracle on the normalized stationary portion only.
    print('n g W', n, g, W, 'anchor', anchor, 'erased', tuple(g*i for i in pair))
    print('normalized core strict length', exact_p_N(base, n))
    require(len({p for p, k, a, b in grids}) == len(grids) == 16, 'distinct p')
    for p, k, a, b in grids:
        require(prime(p) and prime(k) and p < k and 2*k < n and 0 <= a < p
                and 0 <= b < p and a != b, 'grids')
        for j, owner in zip((a, b), pair):
            y = Fraction(k+n*j, n*p)
            require((k+n*j) % p != 0, 'nonzero center residue')
            contacts = [i for i in base if n*n*dist_to_int(i*y) <= n+1]
            require(contacts == [owner] and owner % p, 'unique moving owner')
            require(all(dist_to_int(i*y)-i*h > Fraction(1, n) for i in base
                        if i != owner), 'all displacements safe on nonowners')
            require(dist_to_int(owner*y)+owner*h < Fraction(1, n), 'private owner')
    print('moving positions', 2*len(grids), 'all private on core for entire displacement')


def lift_check():
    # Center the full W*(Y+delta) phase cycle at zero, renumbering lifts.
    # A cell has endpoints scaled by n. Test cells and every boundary separately.
    pts = sorted({s*t for s in (-1, 1) for t in (1, g)} |
                 {Fraction(-n, 2), Fraction(n, 2)})
    stages = {}
    for left, right in zip(pts, pts[1:]):
        for t, length in ((left, 0), (Fraction(left+right, 2), Fraction(right-left, n))):
            x = Fraction(t, n)
            hits = sum(n*dist_to_int(Fraction(x+W*r, g)) < 1 for r in range(g))
            require(hits == int(n*dist_to_int(x) < g), 'first lift ban')
            final = n*dist_to_int(x) >= 1
            stages[hits, final] = stages.get((hits, final), 0) + length
    require(stages == {(0, True): Fraction(n-2*g, n), (1, True): Fraction(2*g-2, n),
                       (1, False): Fraction(2, n)}, 'conditional lift slices')
    local = Fraction(stages[1, True])/keep
    global_lift = Fraction((g-1)*(2*g-2), g*(n-2*g)+(g-1)*(2*g-2))
    require(local != global_lift, 'conditioning order')
    print('accepted first-ban fraction local', local, 'global', global_lift)
    f_high = Fraction(1, 3) + Fraction(2, 3*(g-1))
    require(f_high <= Fraction(2, 5), 'nonmultiples of g')
    print('g does not divide output, all-law upper', f_high)


def shifted(m, p, k, j):
    # u = g*n*m. Each center has its own residue mod p.
    # Integer period, center, test radius, displacement radius in a common scale.
    d = 2*W*n*p
    center = 2*W*n*((m*(k+n*j)) % p)
    radius = 2*W*p
    shift = m*n*n*p

    def primitive(t):
        a, r = divmod(t+radius, d)
        return a*2*radius + min(r, 2*radius)

    length = primitive(center+shift)-primitive(center-shift)
    # Independent direct intersection, using Y itself for the phase residue.
    require(2*(shift+radius) < d, 'at most one integer in range')
    u = g*n*m
    numerator = u*(k+n*j)
    denominator = g*n*p
    r = numerator % denominator
    require((r*d) % denominator == 0, 'integral scaling')
    c = min(r, denominator-r)*d//denominator
    overlap = max(0, min(c+shift, radius)-max(c-shift, -radius))
    require(length == overlap, 'direct nearest integer intersection')
    return Fraction(length, 2*shift)


def check_laws():
    # Both laws, every u <= n^2, v=u/g integral.
    limit = n*n//g
    require(limit*h < Fraction(1, n), 'tie at a stationary p costs at most half')
    require(all(Fraction(1, p) > Fraction(1, n)+limit*h and n//g < p
                for p, k, a, b in grids), 'anchor-hit shifted clearance through n^2')
    short = max(Fraction(1, 3)/keep, Fraction(1, 3)+Fraction(2, 3*(g-1)))
    require(short <= Fraction(2, 5), 'finite')
    print('both laws through H', n*n, 'upper', short)

    # Five grids. The first two p divide m and both positions resonate.
    m0 = 31*37
    first = [shifted(m0, p, k, j) for p,k,a,b in grids[:2] for j in (a,b)]
    require(first == [Fraction(2*W, n*n*m0)]*4, 'double resonance')
    low = Fraction(1, 3)+Fraction(1, 15)*sum(v-(1-keep) for v in first)/keep
    require(low > Fraction(1, 2), 'finite cannot certify this law at all outputs')
    print('five grids at u', n*g*m0, 'lower', low)

    # All sixteen grids. If n does not divide v, coupling at equal delta
    # costs at most one on each p not dividing v. At most three exceptions
    # until the ordinary interval average suffices.
    cut = 4*W//n
    require(prod(sorted(p for p,k,a,b in grids)[:4]) > cut, 'at most three divisors')
    off = max(Fraction(19, 48)/keep,
              Fraction(2, 3)*(Fraction(2, n)+Fraction(1, 2))/keep)
    require(off < Fraction(2, 5), 'off anchor')
    print('sixteen grids for u=g*v, n does not divide v, split at', cut, 'upper', off)

    # Otherwise finite scan plus the same analytic tail.
    horizon = 50*(n-1)
    top, at = max((sum(shifted(m, p, k, j) for p,k,a,b in grids for j in (a,b)), m)
                  for m in range(1, horizon+1))
    require(at == m0 and top == sum(first), 'largest pre-rejection resonance')
    near = Fraction(1, 3)+Fraction(1, 3*len(grids))*top/keep
    far = Fraction(1, 3)+Fraction(2, 3)*(Fraction(2, n)+Fraction(2*W, n*n*horizon))/keep
    require(max(near, far) < Fraction(2, 5), 'all anchor outputs')
    print('sixteen grids for u=g*n*m, m through', horizon, 'maximum raw sum', top,
          'at', at, 'upper', near, 'tail upper', far)
    print('simultaneous sixteen-grid bound', max(short, off, near, far))


inputs()
lift_check()
check_laws()
print('This run checks the 211-runner example of blueprint Step 13 exactly: the closed anchor, the 32 private positions,')
print('the two conditioning orders, the bound 7/18 through n^2, the failure of the five-grid law at u=3146221 and the bound 211/528 at every output.')
print('It does not check any asymptotic step of the equivalence, the prime estimates or the majority input.')
