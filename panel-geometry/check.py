"""Finite examples for the auxiliary contraction and signed addition law."""

from itertools import combinations, permutations, product


class Field:
    """Prime fields and F_4 in the polynomial basis 1, X with X^2=X+1."""

    def __init__(self, order):
        assert order in (2, 3, 4, 5)
        self.order = order
        self.prime = 2 if order == 4 else order
        self.scalars = range(order)
        self.add = [[self.plus(a, b) for b in self.scalars] for a in self.scalars]
        self.mul = [[self.times(a, b) for b in self.scalars] for a in self.scalars]
        self.neg = [row.index(0) for row in self.add]
        self.inv = [0] + [row.index(1) for row in self.mul[1:]]
        for a, b, c in product(self.scalars, repeat=3):
            assert (
                self.add[self.mul[a][b]][self.mul[a][c]] == self.mul[a][self.add[b][c]]
            )

    def plus(self, a, b):
        return a ^ b if self.order == 4 else (a + b) % self.order

    def times(self, a, b):
        if self.order != 4:
            return a * b % self.order
        value = (a if b & 1 else 0) ^ (a << 1 if b & 2 else 0)
        return value ^ 7 if value & 4 else value

    def scale(self, a, u):
        return tuple(self.mul[a][x] for x in u)

    def combine(self, u, v):
        return tuple(self.add[x][y] for x, y in zip(u, v, strict=True))

    def point(self, v):
        for x in v:
            if x:
                return self.scale(self.inv[x], v)
        return None

    def pg(self, rank):
        return {v for v in product(self.scalars, repeat=rank) if v == self.point(v)}

    def rank(self, *vectors):
        pivots = {}
        for v in vectors:
            for j in range(len(v)):
                x = v[j]
                if x == 0:
                    continue
                if j not in pivots:
                    pivots[j] = self.scale(self.inv[x], v)
                    break
                v = self.combine(v, self.scale(self.neg[x], pivots[j]))
        return len(pivots)


def powerset(items):
    for size in range(len(items) + 1):
        yield from combinations(items, size)


def support_checks():
    """Test every binary restriction of a rank-four projective frame."""
    field = Field(2)
    points = field.pg(4)
    basis = {v for v in points if sum(v) == 1}
    m = failures = 0
    for extra in powerset(sorted(points - basis)):
        old = basis.union(extra)
        for t, x in permutations(range(4), 2):
            other = [i for i in range(4) if i not in (t, x)]
            # Contract T={t}, then split into classes over D={t,x}.
            classes = {}
            for v in old:
                direction = field.point(tuple(v[i] for i in other))
                if direction is not None:
                    classes.setdefault(direction, []).append(v)
            assert len(classes) <= 3
            for reps in classes.values():
                required = set.intersection(
                    *({i for i in (t, x) if v[i]} for v in reps)
                )
                after = {tuple(v[i] for i in other + [x]) for v in reps}
                axis = (0, 0, 1)
                for z in after:
                    if not z[-1]:
                        continue
                    meet = any(not y[-1] and field.rank(axis, z, y) == 2 for y in after)
                    assert meet == (x not in required)
                    failures += not meet
                    m += 1
    assert 0 < failures < m
    return m, failures


def basis_checks():
    """Reverse a weighted finite rebase and test the row partition."""
    comparisons = changes = 0
    for r in (2, 3, 4):
        field = Field(r)
        plane = sorted(field.pg(3))
        t = (0, 0, 1)
        bases = [(x, y) for x, y in permutations(plane, 2) if field.rank(x, y, t) == 3]
        weights = {x: 1 + (3 * i) % 7 for i, x in enumerate(plane)}
        for price in (1, 2, 5):
            count = dict.fromkeys(bases, 0)
            for x, y in bases:
                old_weight = weights[x] * weights[y]
                for new in bases:
                    new_weight = weights[new[0]] * weights[new[1]]
                    if old_weight <= price * new_weight:
                        count[new] += old_weight
            for (x, y), value in count.items():
                assert value <= price * weights[x] * weights[y] * len(plane) ** 2
                comparisons += 1
        h = (1, 0, 0)
        for y in plane:
            if field.rank(h, y, t) < 3:
                continue
            row = {v for v in plane if v != h and field.rank(h, y, v) == 2}
            assert len(row) == r
            assert len({field.point(v[:2]) for v in row}) == r
            for z in row:
                assert field.rank(h, z, t) == 3
                assert row == {v for v in plane if v != h and field.rank(h, z, v) == 2}
                changes += 1
    return comparisons, changes


def chart_checks():
    """Compare rank to signed sums, and change the affine coordinates."""
    additions = circuits = 0
    for r in (2, 3, 4, 5):
        field = Field(r)
        space = list(product(field.scalars, repeat=2))
        shift = (r - 1, 1)
        image = {}
        for u, v in space:
            if r == 4:  # A nontrivial field automorphism.
                u2, v2 = field.mul[u][u], field.mul[v][v]
            else:
                u2, v2 = u, v
            image[u, v] = field.combine(shift, (field.add[u2][v2], v2))
        assert len(set(image.values())) == len(space)
        for u, v in product(space, repeat=2):
            assert field.combine(image[field.combine(u, v)], shift) == field.combine(
                image[u], image[v]
            )
            additions += 1
        for x, y, z in product(space, repeat=3):
            expected = field.combine(x, field.combine(y, z))
            # Check all completions for the smaller planes, two for order five.
            tests = space if r < 5 else (expected, field.combine(expected, shift))
            for t in tests:
                is_circuit = (
                    field.rank(
                        (1, 0, 0) + x,
                        (0, 1, 0) + y,
                        (0, 0, 1) + z,
                        (1, 1, 1) + t,
                    )
                    == 3
                )
                assert is_circuit == (t == expected)
                circuits += 1
    return additions, circuits


def discrepancy_checks():
    """Compare two autocorrelations with the weighted affine intersection."""
    checked = 0
    for r in (2, 3, 4):
        field = Field(r)
        space = list(product(field.scalars, repeat=2))
        lines = {
            frozenset(field.combine(x, field.scale(t, u)) for t in range(field.prime))
            for x in space
            for u in space[1:]
        }
        marks = []
        for line in lines:
            assert len(line) == field.prime
            for subset in powerset(sorted(line)):
                corr = [
                    sum(field.combine(x, h) in subset for x in subset) for h in space
                ]
                marks.append((line, len(subset), corr))
        for (line, n, a), (other, m, b) in product(marks, repeat=2):
            lhs = sum(x * y for x, y in zip(a, b, strict=True))
            assert lhs * len(line) * len(other) >= len(line & other) * n**2 * m**2
            checked += 1
    return checked


if __name__ == "__main__":
    print("Support tests and necessary indices", *support_checks())
    print("Basis changes and row roots", *basis_checks())
    print("Chart identities and circuit tests", *chart_checks())
    print("Affine discrepancy comparisons", discrepancy_checks())
