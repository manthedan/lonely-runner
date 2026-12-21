"""Independent rational replay of the data in Knots.lean. No Lean or third-party packages."""

from fractions import Fraction as Q
from itertools import pairwise
from pathlib import Path
import re


def check(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    here = Path(__file__).resolve().parent
    source = (here / "PoissonGaps/Knots.lean").read_text()

    def integers(name):
        text = source.split("def " + name + " :", 1)[1].split(":=", 1)[1].strip()
        body = text.split("]", 1)[0] if text.startswith("[") else text.splitlines()[0]
        return [int(x) for x in re.findall(r"-?\d+", body)]

    heights = integers("heights")
    (denominator,) = integers("denom")
    check(len(heights) == 189 and denominator > 0, "data dimensions")
    # Accumulate by separation, visiting each pair of indices once.
    knots = [0] * 190
    for j, y in enumerate(heights):
        for i, x in enumerate(heights[:j+1]):
            knots[j-i] += x*y
    check(knots == integers("knots"), "integer autocorrelation")
    k = [Q(x, denominator) for x in knots]
    peak = k[0]
    delta = min(94 - 3*peak, 34 - peak) / 2
    check(peak == Q(*integers("peak")) and delta == Q(*integers("delta")), "constants")
    check(0 < peak <= 30 and 0 < delta <= Q(21, 10), "scalar bounds")
    check(k[47] == 0 and max(k[125:]) == 0, "break and tail")
    for j, value in enumerate(k):
        if j <= 47:
            check(value >= max(j-47, -Q(423, 20)), f"inner knot {j}")
        else:
            check(value <= j-47, f"outer knot {j}")
    for j in range(47, 126):
        for g in range(48):
            t = j + g
            budget = delta + Q(max(13-g, 0), 2) + (t-47 if t < 125 else 0)
            check(k[j]/2 + k[t] <= budget, f"two-gap vertex {(j, t)}")

    gain = -sum(x+y for x, y in pairwise(k[:48])) / 2
    check(-2*gain == Q(*integers("moment")), "integral")
    check(sum(abs(x-y) for x, y in pairwise(k[:48])) <= 70, "variation")
    challenge = (here / "Challenge.lean").read_text()
    fraction = re.search(r"def gain : ℝ :=\s*(\d+) /\s*(\d+)", challenge)
    check(fraction and gain == Q(*map(int, fraction.groups())), "challenge gain")

    def margin(width, cutoff):
        return 1 - 47*width - (cutoff-47*width)**2/2 + gain*width**2

    line = Q("1.52016235")
    circle = Q("1.520148")
    for cutoff, mass, truncation, frequency in (
        (line, Q(59, 10**10), 340000000, Q(87, 10**19)),
        (Q("1.51"), Q(95, 10000), 210, Q(1, 45000)),
    ):
        width = cutoff / 125
        m = margin(width, cutoff)
        check(47*width >= Q(1, 2) and m > mass, "long-gap mass")
        check(m - Q(1, 1+truncation) > frequency*(truncation-Q(1, 2)), "frequency")
        print(f"cutoff {cutoff}, exact margin {m}")

    width = circle / 125
    cost = 1 + (circle-47*width-peak*width)/2 + Q(71, 800000)
    slack = margin(width, circle) - cost/100000
    check(cost > 0 and slack > Q(57, 10**8), "cyclic grid error")
    print(f"exact cyclic slack at k = 100000 (discarding 1/k²) {slack}")


if __name__ == "__main__":
    main()
