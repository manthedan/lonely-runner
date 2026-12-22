"""Exact companion checks for Wave 52B."""
import hashlib
import json
from functools import lru_cache
from math import gcd, lcm
from fractions import Fraction
from pathlib import Path

ORIGINAL = Path(__file__).resolve().parents[1].joinpath("wave52b")


def check(ok, label):
    if not ok:
        raise ValueError(label)


def integrity():
    manifest = ORIGINAL.joinpath("manifest.json").read_bytes()
    check(hashlib.sha256(manifest).hexdigest() ==
          "1930457802753d372afe793eb7da1f2414a96ab8d048e928036c951b27da1810", "manifest")
    for name, digest in json.loads(manifest)["files"].items():
        check(hashlib.sha256(ORIGINAL.joinpath(name).read_bytes()).hexdigest() == digest, name)


def sweep(intervals, radius):
    end = -radius
    for left, right in sorted(intervals):
        if left > end:
            break
        end = max(right, end)
    return end >= radius


def gap():
    delta = Fraction(1, 7)
    for j, v in ((1, 3), (3, 1)):
        check((4*v*j+36) % 48 == 0 and v <= 12, "old row")
        check((4*v % 12 == 0) == (j == 1), "new row")
    lo, mid, hi = Fraction(4, 7), Fraction(7, 12), Fraction(41, 70)
    check(lo < mid < hi, "gap interior")
    for v in (1, 2, 3, 4, 6, 8, 10):
        phase = Fraction(3*(v % 2), 4)
        a, b, c = (v*t+phase for t in (lo, mid, hi))
        k = b//1
        check(k+delta <= a < b < c <= k+1-delta, (v, b))
    check(2*lo % 1 == delta and 10*hi % 1 == 1-delta, "contacts")


def packets():
    cards = json.loads(ORIGINAL.joinpath("delta_objects.yaml").read_text())
    records = next(c["properties"] for c in cards["counterexamples"]
                   if c["id"] == "EX_W52B_LOCAL_PACKETS")
    menu = {}
    rows = stale = 0
    for i, record in enumerate(records, 1):
        n, gain, deleted, groups = json.loads(record)
        labels = {v: (a, h) for a, h, speeds in groups for v in speeds}
        check(len(labels) == sum(len(s) for _, _, s in groups), "unique labels")
        affected = set(deleted) | {v for v in labels if v % 2 == 0}
        check(len(set(deleted)) == len(deleted) and not labels.keys() & set(deleted), n)
        check(max(affected) == 2*n and all(q % 4 == 0 for q in affected), n)
        check(len(affected)-len(labels) == gain == (i if i < 18 else 9), n)
        for speed in affected | labels.keys():
            check(speed > 0, speed)
            for prime in ((2, 3) if i == 18 else (2, 3, 5)):
                while speed % prime == 0:
                    speed //= prime
            check(speed == 1, "support")
        for q in affected:
            for j in (1, 3):
                rows += 1
                spans = []
                invalid = False
                for v, (a, h) in labels.items():
                    if (4*v*j+a*q) % (4*q) or v > 4*q:
                        continue
                    if 4*v % q:
                        invalid = True
                        continue
                    spans.append((Fraction((-4-h)*q, 4*v), Fraction((4-h)*q, 4*v)))
                stale += invalid
                check(sweep(spans, 1), (n, q, j))
        menu[n] = affected, labels
    check((len(menu), rows, stale) == (18, 2188, 738), (rows, stale))
    return menu


def circles(menu, saving):
    @lru_cache(None)
    def certify(n, scale):
        changed, labels = menu[n]
        placed = {v*scale: label for v, label in labels.items()}
        unit = 4*lcm(*placed)
        for q in changed:
            Q = q*scale
            # Integer sweep of the arc around each reduced Farey center.
            # A primitive numerator is coprime to Q (4 divides Q), so a
            # center with denominator Q needs Q dividing 4v for alignment.
            candidates = [(v, a, (-4-h)*Q*(unit//(4*v)), (4-h)*Q*(unit//(4*v)))
                          for v, (a, h) in placed.items() if 4*v % Q == 0]
            for ell in range(1, Q, 2):
                if gcd(ell, Q) == 1:
                    arcs = [(x, y) for v, a, x, y in candidates
                            if (4*v*ell+a*Q) % (4*Q) == 0]
                    check(sweep(arcs, unit), (n, Q, ell))
        return {q*scale for q in changed}, placed.keys()

    for N in range(1, 8001):
        used = set()
        total = 0
        for core in range(1, N//96+1):
            if gcd(core, 30) != 1:
                continue
            scale = core
            while 96*scale <= N:
                n = max(t for t in menu if t*scale <= N)
                removed, installed = certify(n, scale)
                check(max(removed) <= 2*N and used.isdisjoint(removed | installed), N)
                used.update(removed | installed)
                total += len(removed)-len(installed)
                if n != 7776:
                    break
                scale *= 5
        check(total == saving(N), N)
        if N == 7776:
            check(certify(1536, 5)[0] <= used and certify(7776, 1)[0] <= used, N)


def profile(menu):
    H, B = sorted(menu)[:9], sorted(menu)[9:]
    check(5*max(H) <= max(B) == 7776 < 5*min(B), "splice")
    periods = [(m*t, r*t) for m, group in ((6, B), (30, H)) for t in group
               for r in range(1, m) if gcd(m, r) == 1]
    s = sum(Fraction(1, p) for p, _ in periods)
    check(s == Fraction(27209, 2916000), s)
    check(1-s == Fraction(2888791, 2916000) < Fraction(69406489, 69984000), s)

    def saving(N):
        return sum(1+(N-first)//p for p, first in periods)

    check(sum(108*2400//p for p, _ in periods) == 2410, "induction")
    check(sum(112*2400//p for p, _ in periods) == 2458 >= 2400, "divisor 111 increment")
    check(all(saving(112*h) >= h for h in range(2400)), "divisor 111 base cases")
    failures = []
    for h in range(2400):
        if saving(108*h) < h:
            for k in range(107*h, 107*(h+1)):
                if saving(k+h) < h:
                    failures.append(k)
                    check(saving(k+h-1) >= h-1, k)
    expected = [*range(642, 666), *range(2675, 2735), *range(14124, 14148)]
    check(failures == expected and saving(666) == 5, "exceptions and sharpness")
    circles(menu, saving)


if __name__ == "__main__":
    integrity()
    gap()
    profile(packets())
    print("53B passed: 18 packets, 2188 rows, 738 affected, full circles N=1..8000")
