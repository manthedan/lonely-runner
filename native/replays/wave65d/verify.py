"""Exact replay for Wave 65D: a_6 = 48/35 for six offsets of every diameter.

w(V) is the minimum over phases of the largest cyclic gap over all times, so k Gamma(V) = k w(V)/2.
All arithmetic is int or Fraction. Step numbers refer to blueprint.md.
"""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations, product
from math import gcd, lcm, prod

PAIRS = tuple(combinations(range(6), 2))


def check(ok, message):
    if not ok:
        raise ValueError(message)


# ---------- Exact evaluation of given phases (Step 1) ----------

def gap(points, circle):
    """Largest cyclic gap of integer points on a circle of integer length."""
    p = sorted({v % circle for v in points})
    return max([b - a for a, b in zip(p, p[1:])] + [p[0] + circle - p[-1]])


def largest_gap(V, phases, N):
    """Maximum over all times of the largest gap of phases/N + V t. It is attained when two points meet."""
    best = Fraction(0)
    for i, j in combinations(range(len(V)), 2):
        d = V[j] - V[i]
        check(d > 0, "offsets must increase")
        for q in range(d):
            s = phases[i] - phases[j] + q * N  # points i and j meet at time s/(N d)
            best = max(best, Fraction(gap([f * d + v * s for f, v in zip(phases, V)], N * d), N * d))
    return best


def planar_gap(P, phases, N):
    """The same maximum over t in the two-dimensional torus. The lines where two points meet cut it into cells on
    which all gaps are affine, so a vertex attains it, and every vertex lies in (1/L)Z^2."""
    steps = [(b[0] - a[0], b[1] - a[1]) for a, b in combinations(P, 2)]
    L = N * lcm(*[abs(a[0] * b[1] - a[1] * b[0]) for a, b in combinations(steps, 2) if a[0] * b[1] != a[1] * b[0]])
    return max(Fraction(gap([f * (L // N) + p[0] * x + p[1] * y for f, p in zip(phases, P)], L), L)
               for x in range(L) for y in range(L))


# ---------- The collision test (Step 11) ----------

class Masks(dict):
    """Bit m of self[step][v][c] tells whether v + step m + e lies in (0, T) modulo Q
    for e in (-1,0), (0,1), (1,2) when c = 0, 1, 2, and for e = 0 when c = 3."""

    def __init__(self, Q, T):
        super().__init__()
        self.Q, self.T = Q, T

    def __missing__(self, step):
        Q, T = self.Q, self.T
        inside = (lambda y: 0 < y <= T, lambda y: y < T, lambda y: y < T - 1 or y == Q - 1, lambda y: 0 < y < T)
        self[step] = [tuple(sum(1 << m for m in range(Q) if test((v + step * m) % Q)) for test in inside)
                      for v in range(Q)]
        return self[step]


class Collision:
    """Points with offsets x, two of them together at time 0, seen at the times (r + H m)/(Q H), r in shifts, m mod Q.

    In units 1/Q a free point starts at a + eps with an integer cell a and 0 < eps < 1. survivor() decides
    whether some phases keep every cyclic gap below T/Q at all these times. Differences of eps are measured in 1/H."""

    def __init__(self, masks, x, H, shifts):
        Q = masks.Q
        self.masks, self.x, self.H, self.shifts = masks, x, H, shifts
        self.frames = [[[divmod(r * (x[l] - x[k]) % (Q * H), H) + ((x[l] - x[k]) % Q,) for l in range(6)]
                        for k in range(6)] for r in shifts]

    def cover(self, k, l, d, below, above):
        """Bits (time, shift) at which l can lie less than T/Q ahead of k, where d is the difference of cells.
        below and above tell whether eps_l < eps_k and eps_l > eps_k are possible. Neither means eps_l = eps_k."""
        Q, out = self.masks.Q, 0
        for n, frame in enumerate(self.frames):
            v, f, step = frame[k][l]
            m = self.masks[step][(v + d) % Q]
            part = 0 if below or above else m[1] if f else m[3]
            if below:
                part |= m[0] | (m[1] if f else 0)
            if above:
                part |= m[1] | (m[2] if f else 0)
            out |= part << n * Q
        return out

    def survivor(self, i, j, cells):
        """Search all cells, those of point l being cells[l] if given. Returns (cells, nodes, bounds on eps) or None."""
        Q, H = self.masks.Q, self.H
        W = Q * len(self.shifts)
        free = sorted((l for l in range(6) if l not in (i, j)), key=lambda l: len(cells.get(l, range(Q))))
        node = [0] * 6
        for n, l in enumerate(free):
            node[l] = n + 1
        # One field of W bits for each of i, j and the four free points. A cell vector needs every bit covered.
        base = self.cover(i, j, 0, False, False) | self.cover(j, i, 0, False, False) << W
        one = [{a: self.cover(i, l, a, False, True) | self.cover(j, l, a, False, True) << W
                | (self.cover(l, i, -a, True, False) | self.cover(l, j, -a, True, False)) << (n + 2) * W
                for a in cells.get(l, range(Q))} for n, l in enumerate(free)]
        two = {(n, o): [self.cover(free[n], free[o], d, True, True) << (n + 2) * W
                        | self.cover(free[o], free[n], -d, True, True) << (o + 2) * W for d in range(Q)]
               for n, o in combinations(range(4), 2)}
        full, ends, memo = (1 << 6 * W) - 1, (1 << 2 * W) - 1, {}
        for a, ma in one[0].items():
            for b, mb in one[1].items():
                mab = base | ma | mb | two[0, 1][(b - a) % Q]
                last = None
                for c, mc in one[2].items():
                    mabc = mab | mc | two[0, 2][(c - a) % Q] | two[1, 2][(c - b) % Q]
                    lack = ends & ~mabc
                    if lack not in memo:
                        memo[lack] = [d for d, md in one[3].items() if md & lack == lack]
                    if memo[lack] and last is None:
                        last = {d: md | two[0, 3][(d - a) % Q] | two[1, 3][(d - b) % Q] for d, md in one[3].items()}
                    for d in memo[lack]:
                        if mabc | last[d] | two[2, 3][(d - c) % Q] == full:
                            at = [0] * 6
                            for l, v in zip(free, (a, b, c, d)):
                                at[l] = v
                            bounds = [[0] * 5] + [[0 if u == v else H for v in range(5)] for u in range(1, 5)]
                            found = self.solve(bounds, self.clauses(at, node))
                            if found:
                                return at, node, found
        return None

    def clauses(self, at, node):
        """For each shift and point k: times at which k is covered for sure, and the masks of the undecided points."""
        out = []
        for frame in self.frames:
            for k in range(6):
                sure, literals = 0, []
                for l in range(6):
                    if l == k:
                        continue
                    v, f, step = frame[k][l]
                    m = self.masks[step][(v + at[l] - at[k]) % self.masks.Q]
                    if node[l] == node[k]:
                        sure |= m[1] if f else m[3]
                    else:
                        literals.append((node[l], node[k], f, m))
                out.append((sure, literals))
        return out

    def solve(self, D, clauses):
        """Branch on eps_u - eps_v < -f, in (-f, H-f), or > H-f, first where the fewest points are undecided.
        D is closed and D[u][v] bounds eps_u - eps_v strictly."""
        H, full, keep, fewest, pick = self.H, (1 << self.masks.Q) - 1, [], 6, None
        for clause in clauses:
            sure, literals = clause
            some, always, undecided = sure, sure, 0
            for literal in literals:
                u, v, f, m = literal
                low, high = -D[v][u], D[u][v]  # low < eps_u - eps_v < high
                first = 0 if low < -f else 1 if low < H - f else 2
                last = 2 if high > H - f else 1 if high > -f else 0
                either, both = m[first] | m[last], m[first] & m[last]
                if last - first == 2:
                    either |= m[1]
                    both &= m[1]
                some |= either
                always |= both
                if either != both:
                    undecided, choice = undecided + 1, literal
            if some != full:
                return None
            if always != full:
                keep.append(clause)
                if undecided < fewest:
                    fewest, pick = undecided, choice
        if not keep:
            return D
        u, v, f, _ = pick
        for branch in (((u, v, -f),), ((v, u, f), (u, v, H - f)), ((v, u, f - H),)):
            E = [row[:] for row in D]
            if all([tighten(E, a, b, bound) for a, b, bound in branch]):
                found = self.solve(E, keep)
                if found:
                    return found
        return None


def tighten(D, a, b, bound):
    """Add eps_a - eps_b < bound to the closed strict system D. False if it becomes infeasible."""
    if D[b][a] + bound <= 0:
        return False
    if bound < D[a][b]:
        for x in range(5):
            y = D[x][a] + bound
            for z in range(5):
                if x != z:
                    D[x][z] = min(D[x][z], y + D[b][z])
    return True


# ---------- Normalization (Step 12) ----------

def placements(x, i, j, e, Q):
    """Shifting the base time by multiples of 1/e keeps i and j together, where e divides the difference of their
    offsets. Together with the reflection of all phases this puts one further point after another into a short arc
    behind i. Returns their allowed cells."""
    cells, step = {}, 1
    while len(cells) < 4:
        q, l = max((e // gcd(e, step * (x[l] - x[i])), l) for l in range(6) if l not in cells and l not in (i, j))
        if cells and q == 1:
            break
        cells[l], step = tuple(range(-(-Q // (q if cells else 2 * q)))), step * q
    return cells


def choices(x, Q, H):
    """Colliding pairs with their allowed cells, most restricted first."""
    out, quarter = [], -(-Q // 4)
    for i, j in PAIRS:
        e = gcd(x[i] - x[j], Q * H)
        cells = placements(x, i, j, e, Q)
        twins = [l for l in range(6) if l not in (i, j) and (x[l] - x[i]) % (Q * H) == 0]
        if e == Q * H and len(twins) == 1:
            cells[twins[0]] = tuple(a % Q for a in range(-quarter, quarter))
        out.append((i, j, cells))
    return sorted(out, key=lambda c: prod(len(c[2].get(l, range(Q))) for l in range(6)))


def four_in_arc(masks, x, M):
    """Settle four equal residues mod Q, which at some time lie in an arc 3/8 that starts with a collision."""
    Q, four = masks.Q, [l for l in range(6) if x.count(x[l]) == 4]
    if M > Q or not four:
        return False
    arc, other = tuple(range(3 * Q // 8 + 1)), next(l for l in range(6) if l not in four)
    cells = {four[2]: arc, four[3]: arc, other: (0,)}
    return Collision(masks, x, 1, (0,)).survivor(four[0], four[1], cells) is None


# ---------- Residue patterns (Steps 13-15) ----------

def normal(x, M):
    """Representative of least spread of the multiset x mod M under units, translations and reordering."""
    best = None
    for u in range(1, M):
        if gcd(u, M) == 1:
            y = [v * u % M for v in x]
            for b in set(y):
                c = tuple(sorted((v - b) % M for v in y))
                best = min(best or (c[-1], c), (c[-1], c))
    return best[1]


def lifts(x, M):
    """Residues mod 2M above x mod M, not all of one parity, up to reordering, translation by M and, for even M, the
    unit 1 + M. For even M the first one is the trivial lift, x itself."""
    seen = set()
    for z in product((0, 1), repeat=6):
        y = tuple(sorted(v + M * a for v, a in zip(x, z)))
        if y not in seen and len({v % 2 for v in y}) == 2:
            for s, u in product((0, 1), (0, 1 - M % 2)):
                seen.add(tuple(sorted(v + M * ((a + s + u * v) % 2) for v, a in zip(x, z))))
            yield y


def killed(masks, x, H, shifts):
    """True if some colliding pair leaves no phases, so that w >= T/Q for all offsets congruent to u x + c mod Q H."""
    test = Collision(masks, x, H, shifts)
    return any(test.survivor(i, j, cells) is None for i, j, cells in choices(x, masks.Q, H))


def dead(masks, x, H, reach=1, final=False):
    """Try the times e/(QH), or j/4 + e/(2H) if Q = 6, with |e| <= reach, always modulo 1/Q.
    Unless the answer has to serve all larger H as well, try all times n/(QH) next."""
    if masks.Q % 2:
        few = {e % H for e in range(-reach, reach + 1)}
    else:
        few = {3 * (j * H // 2 + e) % H for j in (0, 1) for e in range(-reach, reach + 1)}
    return killed(masks, x, H, sorted(few)) or not final and len(few) < H and killed(masks, x, H, range(H))


def residues(limit, Q, H):
    """Integers congruent to the colours modulo the odd part of Q and to the 2-adic limit modulo the rest of QH."""
    odd = Q if Q % 2 else Q // 2
    N = Q * H // odd
    return tuple(p + N * ((c - p) * pow(N, -1, odd) % odd) for c, p in zip(*limit))


def residue_tree(Q, T, roots, settled, limits, top):
    """Follow all patterns mod Q 2^h up to h = top, dropping those that are settled or dead, then all nontrivial lifts
    of the limits for H = 2^h up to the first H from which on nothing changes. Returns the numbers of patterns met and
    left at each level, the numbers of lifts for each H, and the patterns that had to be followed one level further."""
    masks, counts, late, level = Masks(Q, T), [], [], roots
    for h in range(top + 1):
        M, H = Q << h, 1 << h
        known = {normal(residues(limit, Q, H), M) for limit in limits}
        alive = [x for x in sorted(level) if x in known or not settled(masks, x, M) and not dead(masks, x, H)]
        counts.append((len(level), len(alive)))
        level = {normal(y, 2 * M) for x in alive for y in lifts(x, M)} if h < top else ()
    for x in alive:
        if x not in known:
            check(all(dead(masks, y, 2 * H, 2) for y in lifts(x, M)), f"pattern {x} mod {M}")
            late.append((x, M))
    tail = {}
    for limit in limits:
        bound, H, final = (10 if Q % 2 else 30) * (max(limit[1]) - min(limit[1])), 1 << top, False
        while not final:
            H, final = 2 * H, 2 * H > bound
            x = residues(limit, Q, H)
            for y in lifts(x, Q * H // 2):
                if y != tuple(sorted(x)):
                    tail[H] = tail.get(H, 0) + 1
                    if not dead(masks, y, H, 1, final):
                        check(all(dead(masks, z, 2 * H, 2, final) for z in lifts(y, Q * H)), f"tail {y} mod {Q * H}")
                        late.append((y, Q * H))
    return counts, tail, late


# ---------- Rigid groups (Step 19) ----------

def covers(N, half, move):
    """Three rigid arcs, lengths in units 1/144, half-lengths half, centres 0, y, z, where y, z advance by move/N per
    step: for all y, z some step puts the arcs into a closed semicircle. This condition is closed and changes only
    across lines y, z or y - z = 0 mod 3, so one point of each triangle between these lines is enough."""
    good = [(y, z) for y in range(-72, 72) for z in range(-72, 72) if {y % 3, z % 3} == {1, 2}
            and max(half[0], y + half[1], z + half[2]) - min(-half[0], y - half[1], z - half[2]) <= 72]
    step = 144 // N
    return len({((y - n * step * move[0]) % 144, (z - n * step * move[1]) % 144)
                for y, z in good for n in range(N)}) == 2 * 48 * 48


def rigid_groups(masks, x, M):
    """Settle a colour class of four that is constant mod 12, and three pairs of equal residues mod 24."""
    y = [v % 12 for v in x]
    if M % 12 == 0 and 4 in map(y.count, y):
        four = next(v for v in y if y.count(v) == 4)
        return covers(12, (27, 0, 0), [v - four for v in y if v != four])
    y = [v % 24 for v in x]
    if M % 24 == 0 and set(map(y.count, y)) == {2}:
        a, b, c = set(y)
        return any(covers(24, (36, 18, 18), (v - u, w - u)) for u, v, w in ((a, b, c), (b, c, a), (c, a, b)))
    return False


# ---------- Data ----------

def colours(V):
    return tuple(sorted((sum(v % 3 == c for v in V) for c in range(3)), reverse=True))


AP, S456, S346, S347, S567, S367 = (tuple(map(int, word)) for word in "012345 012456 012346 012347 012567 013467".split())
# offsets, phases, denominator, largest gap, colour type
WITNESSES = (
    (AP, (0, 2, 5, 19, 9, 0), 35, Fraction(16, 35), (2, 2, 2)),
    (S456, (0, 4, 6, 20, 9, 0), 26, Fraction(6, 13), (2, 2, 2)),
    (S346, (0, 2, 3, 13, 7, 0), 15, Fraction(7, 15), (3, 2, 1)),
    (S347, (0, 14, 25, 24, 23, 0), 30, Fraction(7, 15), (3, 2, 1)),
    (S567, (0, 4, 9, 9, 4, 0), 17, Fraction(8, 17), (2, 2, 2)),
    (S367, (0, 114, 93, 143, 14, 0), 175, Fraction(86, 175), (3, 3, 0)),
    ((0, 1, 3, 4, 6, 9), (0, 10, 222, 67, 135, 0), 261, Fraction(15, 29), (4, 2, 0)),
    ((0, 1, 2, 3, 6, 9), (0, 34, 370, 9, 462, 0), 909, Fraction(157, 303), (4, 1, 1)),
)
# offsets, Q, T, H, colliding pair: the collision test at the times n/(QH) proves w >= T/Q
LOWER = ((AP, 35, 16, 1, (0, 1)), (S456, 13, 6, 2, (0, 2)), (S346, 15, 7, 2, (0, 5)), (S347, 15, 7, 12, (3, 5)),
         (S567, 17, 8, 2, (0, 1)), (S367, 175, 86, 3, (0, 5)))
# limits (colours, 2-adic pattern): for odd Q the pattern itself, for Q = 6 the patterns of the classes 0 | 1 | 2 mod 3
REPEATED = ((0, 0, 0, 1, 1, 2), (0, 1, 1, 2, 2, 3))
LIMITS6 = tuple(tuple(zip(*((c, int(p)) for c, part in enumerate(text.split("|")) for p in part.split()))) for text in (
    "-1 -1 -1 | 0 0 0", "-1 -1 -1 | 0 0 3", "-1 -1 0 | -1 0 0", "-1 0 0 | -1 0 0", "-1 0 0 | 0 0 1", "-2 -1 0 | -1 0 1",
    "-2 1 1 | 0 0 0", "-3 0 0 | -1 -1 2", "-3 0 0 | -2 -2 1", "-4 -1 2 | -3 0 3", "0 0 0 | -1 0 0",
    "-1 -1 0 0 | -1 0", "-1 0 0 0 | 0 0", "-1 0 0 1 | 0 0", "-2 1 1 1 | 0 0",
    "-1 -1 0 0 | -1 | 0", "-2 -2 1 1 | -1 | 0"))


# ---------- The steps of the proof ----------

def noncollinear():
    """Steps 6-8: the pentagon, line partitions of six points, and sharp examples."""
    def split(edges):
        if not edges:
            return [frozenset()]
        a, rest = edges[0], edges[1:]
        return [s | {frozenset((a, b))} for b in rest if not set(a) & set(b) for s in split([e for e in rest if e != b])]

    standard = [[(1, 4), (2, 3)], [(0, 1), (2, 4)], [(0, 2), (3, 4)], [(0, 3), (1, 2)], [(0, 4), (1, 3)]]
    check(all((sum(a) - sum(b)) % 5 == 0 for a, b in standard), "pentagon classes")
    images = {frozenset(frozenset(tuple(sorted(p[v] for v in e)) for e in pair) for pair in standard)
              for p in permutations(range(5))}
    check(set(split(list(combinations(range(5), 2)))) == images and len(images) == 6, "pentagon labellings")

    def partitions(n, top):
        return [(m,) + rest for m in range(min(n, top), 0, -1) for rest in partitions(n - m, m)] if n else [()]

    odd = {parts for parts in partitions(6, 5) if sum(n * (n - 1) // 2 for n in parts) % 2}
    check(odd == {(4, 2), (3, 1, 1, 1), (2, 2, 2), (2, 1, 1, 1, 1)}, "six points")
    check(set(partitions(5, 4)) == {(4, 1), (3, 2), (3, 1, 1), (2, 2, 1), (2, 1, 1, 1), (1,) * 5}, "five points")
    check(largest_gap((0, 1, 2), (0, 1, 0), 4) == Fraction(3, 4), "three offsets")
    check(largest_gap((0, 1, 3, 4), (0, 1, 3, 0), 8) == Fraction(5, 8), "four offsets")
    check(largest_gap((0, 1, 2, 3, 4), (0, 0, 0, 1, 0), 2) == Fraction(1, 2), "five offsets")
    for P, value in (([(a, b) for a in range(2) for b in range(2)], Fraction(3, 4)),
                     ([(a, b) for a in range(2) for b in range(3)], Fraction(1, 2)),
                     ([(a, b) for a in range(3) for b in range(3 - a)], Fraction(1, 2))):
        check(planar_gap(P, [a * b % 2 for a, b in P], 2) == value, f"planar example {P}")
    print("Steps 6-8: pentagon, line partitions, sharp grids 2x2, 2x3 and triangle")


def exact_values():
    """Steps 16 and 18: witnesses and lower bounds for single sets."""
    for V, phases, N, value, kind in WITNESSES:
        check(largest_gap(V, phases, N) == value and colours(V) == kind, f"witness {V}")
    for V, Q, T, H, (i, j) in LOWER:
        check([w for U, _, _, w, _ in WITNESSES if U == V] == [Fraction(T, Q)], f"value {V}")
        cells = placements(V, i, j, V[j] - V[i], Q)
        check(Collision(Masks(Q, T), V, H, range(H)).survivor(i, j, cells) is None, f"lower bound {V}")
    values = [3 * w for _, _, _, w, _ in WITNESSES]
    check(values == sorted(values) == [Fraction(a, b) for a, b in (
        (48, 35), (18, 13), (7, 5), (7, 5), (24, 17), (258, 175), (45, 29), (157, 101))], "values of 6 Gamma")
    print("Steps 16, 18: 6 Gamma =", *(f"{3 * w} {list(V)}," for V, _, _, w, _ in WITNESSES[:6]), "and upper bounds",
          *(f"{3 * w} {list(V)}" for V, _, _, w, _ in WITNESSES[6:]))


def trees():
    """Steps 13-15 and 20: every V below the threshold T/Q is an affine image of a limit with distinct entries."""
    def roots(Q, wanted):
        return {normal((0,) + rest, Q) for rest in combinations_with_replacement(range(Q), 5) if wanted((0,) + rest)}

    def three_classes(x):
        return len(set(x)) > 2

    def coloured(x):
        return len({v % 2 for v in x}) == 2 and colours(x) in ((3, 3, 0), (4, 2, 0), (4, 1, 1))

    for Q, T, wanted, settled, limits, top, below, met in (
            (13, 6, three_classes, four_in_arc, [(P, P) for P in REPEATED + (AP,)], 3, [AP],
             [(126, 13), (243, 5), (56, 4), (40, 3)]),
            (17, 8, three_classes, four_in_arc, [(P, P) for P in REPEATED + (AP, S346, S347, S456)], 4,
             [AP, S346, S347, S456], [(282, 22), (558, 9), (110, 7), (84, 7), (84, 6)]),
            (6, 3, coloured, rigid_groups, LIMITS6, 3, [S367], [(19, 17), (111, 42), (310, 29), (219, 18)])):
        counts, tail, late = residue_tree(Q, T, roots(Q, wanted), settled, limits, top)
        check(counts == met, f"counts {counts}")
        check([tuple(sorted(p - min(P) for p in P)) for _, P in limits if len(set(P)) == 6] == below, f"limits mod {Q}")
        for y, M in late:
            H = M // 6
            exception = residues(((0, 0, 0, 1, 1, 1), (-1, -1, H - 1, 0, 0, H)), 6, H)
            check(Q == 6 and normal(y, M) == normal(exception, M), f"late pattern {y} mod {M}")
        print(f"Steps 14-15, 20: w < {T}/{Q} only for", *map(list, below), f"with patterns met, left mod {Q}*2^h:", *counts)
        print(f"    nontrivial lifts of {len(limits)} limits dead for H = 2^h: {tail}, one level later: {len(late)}")


def controls():
    """Step 24: the collision test against an exhaustive search and against direct evaluation, and small sets directly."""
    def exhaustive(x, Q, T, H, i, j):
        """A nonempty region cut out by the strict difference inequalities contains phases in (1/(5QH))Z with distinct
        nonzero residues mod 5."""
        R = Q * H
        free = [l for l in range(6) if l not in (i, j)]
        for cells in product(range(R), repeat=4):
            for order in permutations((1, 2, 3, 4)):
                p = [0] * 6
                for l, c, o in zip(free, cells, order):
                    p[l] = 5 * c + o
                if all(gap([a + 5 * n * v for a, v in zip(p, x)], 5 * R) < 5 * T * H for n in range(R)):
                    return True
        return False

    tested = alive = 0
    for Q, T, H, x, chosen in (
            (5, 2, 1, (0, 1, 2, 3, 4, 5), PAIRS[:5]), (5, 2, 1, (0, 1, 1, 2, 2, 3), PAIRS[:7]),
            (5, 2, 1, (0, 1, 1, 1, 2, 3), PAIRS[:7]), (5, 2, 1, (0, 0, 1, 2, 3, 4), PAIRS[:5]),
            (3, 1, 2, (0, 1, 2, 3, 4, 5), PAIRS[:2]), (5, 2, 2, (0, 1, 2, 3, 3, 4), ((0, 1), (1, 2)))):
        for i, j in chosen:
            result = Collision(Masks(Q, T), x, H, range(H)).survivor(i, j, {}) is not None
            check(result == exhaustive(x, Q, T, H, i, j), f"control {Q, T, H, x, i, j}")
            tested, alive = tested + 1, alive + result

    masks, half = Masks(17, 8), Masks(6, 3)
    for V, (i, j) in product((AP, S456, S346, S347), PAIRS):
        test = Collision(masks, V, 2, (0, 1))
        at, node, D = test.survivor(i, j, {})  # turned into rational phases and evaluated directly
        eps = [Fraction(0)]
        for u in range(1, 5):
            eps.append(Fraction(max(eps[v] - D[v][u] for v in range(u)) + min(eps[v] + D[u][v] for v in range(u)), 2))
        phase = [Fraction(at[l] * 2 + eps[node[l]], 34) for l in range(6)]
        for n in range(34):
            p = sorted({(a + Fraction(v * n, 34)) % 1 for a, v in zip(phase, V)})
            widest = max([b - a for a, b in zip(p, p[1:])] + [p[0] + 1 - p[-1]])
            check(widest < Fraction(8, 17), "survivor fails direct evaluation")

    def survives(table, V, levels):
        return all(Collision(table, V, H, range(H)).survivor(i, j, placements(V, i, j, V[j] - V[i], table.Q))
                   for H in levels for i, j in PAIRS)

    small = [V for V in combinations(range(9), 6) if V[0] == 0 and gcd(*V) == 1 and V <= tuple(V[5] - v for v in V[::-1])]
    check([V for V in small if survives(masks, V, (1, 2, 4, 6))] == [AP, S346, S347, S456], "small sets below 8/17")
    check([V for V in small if colours(V) in ((3, 3, 0), (4, 2, 0), (4, 1, 1)) and survives(half, V, (1, 2, 4, 8))]
          == [S367], "small sets below 1/2")
    print(f"Controls: {tested} exhaustive comparisons ({alive} alive), 60 survivors replayed as rational phases,",
          f"{len(small)} sets of diameter at most 8 tested directly")


def main():
    noncollinear()
    exact_values()
    trees()
    controls()
    print("PASS: a_6 = 48/35 exactly, attained only by six-term progressions")


if __name__ == "__main__":
    main()
