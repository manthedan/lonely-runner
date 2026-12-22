"""Wave 51: exact mean clearance of a 12-set below 32/99.

For f_V(t) = min over v in V of the distance from v*t to the integers, computes
Lbar(V) = integral of f_V over [0,1] by two methods that share only the summation step,
and compares both with the closed Farey sum on V = {1,...,k}. Uses int and Fraction only.
"""
import json
from fractions import Fraction
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
WITNESS = (1, 6, 7, 10, 11, 13, 16, 17, 19, 23, 27, 29)
VALUE = Fraction(6409391227, 19884636200)
OLD_RECORD = Fraction(32, 99)
HALF = Fraction(1, 2)


def check(condition, message):
    if not condition:
        raise ValueError(message)


def distance(x: Fraction) -> Fraction:
    r = x % 1
    return min(r, 1 - r)


def clearance(speeds, t):
    return min(distance(v * t) for v in speeds)


def integral(points) -> Fraction:
    """Integral over [0,1] from the graph on [0,1/2], linear between given points."""
    total = Fraction(0)
    for (a, fa), (b, fb) in zip(points, points[1:]):
        check(a < b, "points out of order")
        total += (b - a) * (fa + fb)
    return total


def graph_by_breakpoints(speeds):
    """Sample f_V on every t in [0,1/2] with 2*v*t or (u+v)*t or (u-v)*t an integer."""
    moduli = {2 * v for v in speeds}
    moduli |= {u + v for u in speeds for v in speeds if u < v}
    moduli |= {v - u for u in speeds for v in speeds if u < v}
    times = sorted({Fraction(a, m) for m in moduli for a in range(m // 2 + 1)} | {HALF})
    points = [(t, clearance(speeds, t)) for t in times]
    for (a, fa), (b, fb) in zip(points, points[1:]):
        for w in (Fraction(1, 2), Fraction(1, 3)):
            check(clearance(speeds, a + w * (b - a)) == fa + w * (fb - fa), "cell is not linear")
    return points


def graph_by_envelope(speeds):
    """Add one tent function at a time and solve for the crossing inside each cell."""
    points = [(Fraction(0), HALF), (HALF, HALF)]
    for v in speeds:
        old = dict(points)
        times = sorted(set(old) | {Fraction(a, 2 * v) for a in range(v + 1)})
        merged, i = [], 0
        for t in times:
            while points[i + 1][0] < t:
                i += 1
            (a, fa), (b, fb) = points[i], points[i + 1]
            merged.append((t, fa + (fb - fa) * Fraction(t - a, b - a), distance(v * t)))
        points = []
        for (a, ga, ha), (b, gb, hb) in zip(merged, merged[1:]):
            points.append((a, min(ga, ha)))
            left, right = ga - ha, gb - hb
            if left * right < 0:
                w = Fraction(left, left - right)
                points.append((a + w * (b - a), ga + w * (gb - ga)))
        points.append((merged[-1][0], min(merged[-1][1:])))
    return points


def mean(speeds):
    check(len(set(speeds)) == len(speeds) and all(type(v) is int and v > 0 for v in speeds), "bad speeds")
    first = integral(graph_by_breakpoints(speeds))
    check(first == integral(graph_by_envelope(speeds)), f"methods disagree on {speeds}")
    return first


def farey_mean(k):
    """THM_W22B_FAREY_MEAN: half the sum of 1/(q r (q+r)), q,r <= k coprime, q+r > k."""
    return HALF * sum(Fraction(1, q * r * (q + r)) for q in range(1, k + 1) for r in range(1, k + 1)
                      if q + r > k and gcd(q, r) == 1)


def check_controls():
    for k in range(1, 13):
        check(mean(tuple(range(1, k + 1))) == farey_mean(k), f"Farey formula, k={k}")
    check(5 * mean((1, 2, 3, 4, 5)) == Fraction(185, 504), "[5]")
    check(Fraction(185, 504) > OLD_RECORD, "[5] is above the old record")
    check(mean((1, 3, 4, 5, 7)) == Fraction(32, 495), "old record set")
    check(5 * mean((1, 3, 4, 5, 7)) == OLD_RECORD, "old record value")
    check(8 * mean((1, 5, 6, 7, 8, 11, 13, 19)) == Fraction(337642, 1044225), "Wave 22B 8-set")
    check(mean((2, 6, 8, 10, 14)) == mean((1, 3, 4, 5, 7)), "dilation invariance")
    # The inequality is sensitive to the witness: raising the top speed by one loses it.
    check(12 * mean(WITNESS[:-1] + (30,)) > OLD_RECORD, "perturbed witness")
    for bad in ((0, 1), (1, 1), (1, Fraction(2))):
        try:
            mean(bad)
        except ValueError:
            continue
        raise ValueError(f"accepted {bad}")
    print("[PASS] Farey formula for k=1..12; [5] gives 185/504; {1,3,4,5,7} gives 32/99")


def check_witness():
    points = graph_by_breakpoints(WITNESS)
    value = 12 * mean(WITNESS)
    check(value == VALUE, f"witness value {value}")
    check(value < OLD_RECORD, "not below 32/99")
    check(OLD_RECORD - value == Fraction(161693357, 178961725800), "gap")
    check(value > Fraction(26775, 100000), "the 0.26775 target is not refuted")
    best = max(f for _, f in points)
    check(best == clearance(WITNESS, Fraction(11, 43)) == Fraction(4, 43), f"L(V)={best}")
    print(f"[PASS] k*Lbar(V)={value} < 32/99, gap {OLD_RECORD - value}, {len(points)} points on [0,1/2]")
    print(f"[PASS] L(V)={best}, R(V)={best * 12 * Fraction(1, value)}, doubled cap {2 * value}")


def check_cards():
    cards = {c["id"]: c for c in map(json.loads, (HERE / "delta_claims.jsonl").read_text().splitlines())}
    check(set(cards) == {"FALSE_W51_MEAN_32_99", "BARRIER_W22B_MEAN_ROUTE", "OPEN_W22B_MEAN_FLOOR",
                         "OPEN_W22B_MEAN_WINDOW"}, "card IDs")
    check(all(str(VALUE) in c["conclusion"] + c["source"] for c in cards.values()), "card value")
    check(cards["FALSE_W51_MEAN_32_99"]["killed_by"] == ["EX_W51_MEAN_BELOW_32_99"], "killer")
    example, = json.loads((HERE / "delta_objects.yaml").read_text())["counterexamples"]
    check(example["id"] == "EX_W51_MEAN_BELOW_32_99", "example ID")
    check("{" + ",".join(map(str, WITNESS)) + "}" in example["definition"], "example set")
    check(any(str(VALUE) in p for p in example["properties"]), "example value")
    print("[PASS] delta cards state the computed value")


if __name__ == "__main__":
    check_controls()
    check_witness()
    check_cards()
    print("WAVE 51 EXACT CHECKS PASSED")
