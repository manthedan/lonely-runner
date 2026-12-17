"""Folded rank bound for primitive differences with a symmetric target."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path


def cases():
    for sign_x in product([0, 1], repeat=7):
        if any(sign_x > tuple(sign_x[i*d % 7] for i in range(7)) for d in range(2, 7)):
            continue
        for sign_y in product([0, 1], repeat=4):
            yield sign_x + sign_y


def fold(i):
    return min(i % 7, -i % 7)


def system(signs):
    d = [12 if s else 1 for s in signs]
    box = [(0, 1) if s else (-1, 0) for s in signs]
    cons = []

    def add(terms, limit):
        row = [0]*11
        for i, a in terms:
            row[i] += a
        cons.append((row, limit))

    X = d[:7] + [0]*4
    Y = [0]*7 + [d[7+i]*(2 if i else 1) for i in range(4)]
    obj = [2*x+y for x, y in zip(X, Y)]
    cons.append(([-5*x for x in X], -56))
    cons.append(([-5*y for y in Y], -56))
    for i in range(7):
        for j in range(i, 7):
            if i or j:
                add([(i, 1), (j, 1), (fold(i-j)+7, 1)], 1)
    return obj, box, cons


def check(signs, weights):
    row, box, cons = system(signs)
    upper = 21
    for j, a in weights.items():
        assert 0 <= j < len(cons) and a >= 0
        terms, b = cons[j]
        row = [x-a*y for x, y in zip(row, terms)]
        upper += a*b
    upper += sum(x*(lo if x < 0 else hi) for x, (lo, hi) in zip(row, box))
    assert upper <= Q(15, 13)*91


def verify():
    need = set(cases())
    for line in Path(__file__).with_name("rank2.dat").read_text(encoding="ascii").splitlines():
        n, *pairs = line.split()
        signs = tuple(map(int, n))
        need.remove(signs)
        weights = {int(i): Q(w) for i, w in (t.split(":") for t in pairs)}
        check(signs, weights)
    assert not need
    print(len(list(cases())), "symmetric difference checks passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    verify()
