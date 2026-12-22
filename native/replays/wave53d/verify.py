"""Exact companion checks for Wave 52D."""
import hashlib
import json
import ast
from collections import Counter
from itertools import combinations_with_replacement
from math import lcm
from fractions import Fraction
from pathlib import Path

ORIGINAL = Path(__file__).resolve().parents[1].joinpath("wave52d")


def check(ok, label):
    if not ok:
        raise ValueError(label)


def integrity():
    manifest = ORIGINAL.joinpath("manifest.json").read_bytes()
    check(hashlib.sha256(manifest).hexdigest() ==
          "3eb20623a687d3cdd94df883cdf7bb22f12c4e28c61d2e0a1e40550a7a7726ee", "manifest")
    for name, digest in json.loads(manifest)["files"].items():
        check(hashlib.sha256(ORIGINAL.joinpath(name).read_bytes()).hexdigest() == digest, name)


def distribution():
    # Parse only the literal, without importing or executing the source.
    tree = ast.parse(ORIGINAL.joinpath("verify.py").read_text())
    literal, = [ast.literal_eval(node.value) for node in tree.body
                if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name)
                and t.id == "WORDS" for t in node.targets)]
    rows = [line.split() for line in literal.strip().splitlines()]
    weights = Counter()
    for word, value in rows:
        p = Fraction(value)
        cells = tuple(word.split("-"))
        check(len(cells) == 6 and all(c and set(c) <= set("0123") for c in cells), word)
        check(p > 0, p)
        for order in (cells, cells[::-1]):
            for j in range(6):
                weights[order[j:]+order[:j]] += Fraction(p, 12)
    check(len(rows) == 84 and len(weights) == 990 and sum(weights.values()) == 1, "law")
    scale = lcm(*(p.denominator for p in weights.values()))
    masses = [int(scale*p) for p in weights.values()]
    check(sum(masses) == scale, "integer weights")
    return weights.keys(), masses, scale


def grid():
    words, masses, scale = distribution()
    m = Fraction(19, 10)
    X, histograms = {}, {}
    for d, mask in ((1, 0), (2, 1), (3, 2), (6, 3)):
        counts = [[sum(int(bit) & mask == mask for bit in cell) for cell in word]
                  for word in words]
        for i in range(6):
            check(all(1 <= sum((row+row)[i:i+d]) <= 5 for row in counts), (d, i))
            for j in range(i+1, 7):
                data = [sum(row[i:j]) for row in counts]
                X[d, i, j] = data
                histogram = Counter()
                for n, w in zip(data, masses):
                    histogram[n] += w
                check(histograms.setdefault(Fraction(j-i, d), histogram) == histogram, "law")
    check(len(histograms) == 15 and max(histograms[1]) == 5, "cap")
    one = [1]*len(words)

    def dot(a, b):
        return sum(w*x*y for w, x, y in zip(masses, a, b))

    for (d, i, j), data in X.items():
        check(dot(data, one) == scale*Fraction(m*(j-i), d), "mean")
        if d == 1:
            check(all(a-b-c+e >= 0 for a, b, c, e in
                      zip(*(X[r, i, j] for r in (1, 2, 3, 6)))), "Boolean atom")
    pairs = 0
    for a, b in combinations_with_replacement(X, 2):
        d, i, j = a
        e, u, v = b
        overlap = max(0, min(j, v)-max(i, u))
        covariance = Fraction(dot(X[a], X[b]), scale)-Fraction(m*m*(j-i)*(v-u), d*e)
        check(covariance == Fraction(m*overlap, lcm(d, e)), (a, b))
        pairs += 1
    check(len(X) == 84 and pairs == 3570, "moment count")
    gram = 0
    for r in (2, 3, 6):
        columns = [(one, one)]
        for (d, i, j), data in X.items():
            other = X.get((r*d, r*i, r*j))
            if other is not None:
                columns.append((data, other))
                columns.append(([max(0, x-1) for x in data], [max(0, x-1) for x in other]))
        for (a, b), (c, e) in combinations_with_replacement(columns, 2):
            check(dot(a, c) == dot(b, e), "Gram")
            gram += 1
    check(gram == 422, gram)
    for d in (1, 2):
        triples = zip(*(X[d, d*i, d*(i+1)] for i in range(3)))
        mass = sum(w for w, t in zip(masses, triples) if t == (4, 1, 5))
        check((mass > 0) == (d == 1), mass)


if __name__ == "__main__":
    integrity()
    m = Fraction(13, 10)
    check(m*m-5*m+5 == Fraction(19, 100) > 0, "cap five obstruction")
    d = 2
    for _ in range(6):
        check(4*d*d > d*d+2*d, d)
        d = 4*d*d
    grid()
    print("53D passed: 990 atoms, 84 means, 3570 covariances, 422 Gram comparisons")
