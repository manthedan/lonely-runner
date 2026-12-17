"""Certificates for the primes above P_s in the numerical comparison of Section 8, for Lean.

The program proposes a table of blocks of primes and, for each row, steps in s with the tilts to
use. The search evaluates the same integer functions as lean/Gain55/ScalarLocalEval.lean. The Lean
kernel checks every inequality again, so nothing here needs to be trusted."""

import argparse
import math
import re
import sys
import textwrap
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEAN = ROOT / "lean" / "Gain55"
OUTPUT = LEAN / "ScalarLocalData.lean"
D = 10**9
LOG2_HI, LOG2_LO = 6931471808, 6931471803  # log 2 in units of 10^-10
P0 = 2048
SINGLE, RATIO = 331, 1.05  # primes below SINGLE form their own blocks
KMAX, AMAX = 45, 20
SHORT = (4, 8, 12, 16)
PRIMES = [p for p in range(59, P0 + 1) if all(p % i for i in range(2, math.isqrt(p) + 1))]


def ceil_div(a, b):
    return -(-a // b)


def exp_table():
    """Upper bounds on D exp(i/16) from e < 2.7182818286, for i < 128."""
    out = []
    for i in range(128):
        target = Fraction(27182818286, 10**10) ** i * D**16
        v = int(math.exp(i / 16) * D)
        while v**16 >= target:
            v -= 1
        while v**16 < target:
            v += 1
        out.append(v)
    return out


EXP = exp_table()


# The rows, read from the checked Lean data.
class Row:
    FIELDS = "line jLo jHi ellLo ellHi lam T d0 Y Ps xi z0 col b0 sLo".split()

    def __init__(self, numbers, cert):
        for key, value in zip(self.FIELDS, numbers):
            setattr(self, key, value)
        self.Z, self.R = cert
        self.sHi = 945000 + self.jHi - self.ellLo
        self.excluded = self.sHi < self.sLo
        ell = Fraction(self.ellLo, 10**6)
        reserve = Fraction(4, 3 * (min(self.Ps, 19 * self.Y // 20) + 1))
        den = Fraction(self.lam, 1000) + max(
            Fraction(10000, 3734) * max(0, Fraction(3, 10) * ell
                - (Fraction(18, 10) * ell + Fraction(8, 10)) / (Fraction(19, 10) * self.Y)),
            Fraction(4, 10) * max(0, ell - reserve))
        gam = Fraction(self.d0, 100) / den
        self.g = ceil_div(gam.numerator * D, gam.denominator)
        self.lY = ((self.Y**64).bit_length() - 1) * LOG2_LO // 640


def read_rows():
    text = re.sub(r"\s+", " ", (LEAN / "RowsData.lean").read_text())
    rows = re.findall(r"⟨([\d, ]+), \[[\d, ]*\]⟩", text)
    text = (LEAN / "ScalarDefs.lean").read_text()
    text = text[text.index("def scalarCert"):text.index("namespace BoxRow")]
    certs = [(int(a), int(b)) for a, b in re.findall(r"\((\d+), (\d+)\)", text)]
    assert len(rows) == len(certs) == 472
    return [Row([int(i) for i in r.split(",")], c) for r, c in zip(rows, certs)]


def typical_cap(p, j1):
    end = 0.1136 + 1 / p
    return min(end - 0.055 + j1, end - 0.11 + 2 * j1 + p / (4 * (p - 1)) * end)


def other_tilts(p):
    if p < 165:
        return (2, 7, 20)
    if p < 229:
        return (1, 6, 20)
    if p < 300:
        return (1, 5, 20)
    if 330 <= p < 1300:
        return (0, 3, 12, 30)
    return (1, 4, 18) if p < 370 else (0, 3, 12)


class Block:
    def __init__(self, primes, rows):
        p, q = self.p, self.q = primes[0], primes[-1]
        self.ps, self.n, self.P = primes, len(primes), p * D
        self.lg = (q**1024).bit_length() * LOG2_HI // 10240 + 1
        end = Fraction(1136, 10000) + Fraction(1, p)
        e1 = (end - Fraction(55, 1000)) * D
        e2 = (end - Fraction(110, 1000) + Fraction(p, 4 * (p - 1)) * end) * D
        self.e1 = ceil_div(e1.numerator, e1.denominator)
        self.e2 = ceil_div(e2.numerator, e2.denominator)
        self.tilts = other_tilts(p)
        self.J = 0
        # The tilt at the cap for a typical row, at s = 0.8, up to a constant.
        r = rows[233]
        c, B, _ = constants(r, self)
        c, B = c / D, B / D
        self.J = round(16 * math.log((p - 1) * c / ((0.8 - c) * B)) + 16 * math.log(0.712 / 0.088))
        assert 53 <= p and max(self.tilts) + KMAX < self.J < 128 and AMAX + KMAX < self.J


def blocks(rows):
    out = [[p] for p in PRIMES if 59 < p < SINGLE]
    start = SINGLE
    while start <= P0:
        start = next((p for p in PRIMES if p >= start), None)
        if start is None:
            break
        end = max(start + 1, math.ceil(start * RATIO))
        group = [p for p in PRIMES if start <= p < end]
        out.append(group)
        start = end
    return [Block(g, rows) for g in out]


# The integer functions of ScalarLocalEval.lean.
def constants(r, b):
    c = min(b.e1 + 1000 * r.jHi, b.e2 + 2000 * r.jHi)
    y = r.g * c * b.lg // D**2 + 1
    i = 16 * y // D
    assert i < 128
    R = EXP[i] * D // (D - (y - i * 62500000)) + 1
    assert D <= R < b.P
    B = D + (R - D) * D // (b.P - R) + 1
    G = r.T * D + r.g * max(0, b.lg - r.lY) // D + 1
    return c, B, G


def line(b, B, i):
    x = max(0, B * EXP[i] - D**2) // b.P + 1
    return x * (6 * D + x) // (6 * D + 4 * x) + 1


def values(b, const, tilts, s0, s1):
    """Bounds on Omega_p at the ends of a step, in units of 10^-21."""
    c, B, G = const
    i, l = tilts[0], line(b, B, tilts[0])
    v0, v1 = s0 * l * 10**6, s1 * l * 10**6
    for j in tilts[1:]:
        assert i < j
        k = line(b, B, j)
        u = 16 * max(0, k - l) // (j - i) + 1
        h = G * u * u // D**2 + 1
        m, d = 10**6 * l, i * u * 62500
        v0 = max(v0, s0 * max(0, h * s0 + m - d))
        v1 = max(v1, s1 * max(0, h * s1 + m - d))
        i, l = j, k
    h, m, d = (G * c * c // D**2 + 1) * 10**12, 10**6 * l, i * c * 62500000000
    return max(v0, h + s0 * m - d), max(v1, h + s1 * m - d)


@lru_cache(4096)
def log_bits(Z, S):
    """The least k with Z^4096 ≤ 2^k S^4096."""
    return (ceil_div(Z**4096, S**4096) - 1).bit_length()


def log_bound(Z, S):
    return log_bits(Z, S) * LOG2_HI // 40960 + 1


def budget(r, s0, s1):
    """What the comparison leaves for the sum over the blocks at both ends."""
    mid = (s0 + s1) // 2
    L = log_bound(r.Z, mid)
    C = (mid + r.R) * D + 17300000000000
    U = (1000 + r.T * r.lam) * 10**6
    return [(r.T * r.b0 * D + s * U - s * L - C) * 10**6 for s in (s0, s1)]


def best_step(r, consts, s0, s1):
    """The best shift K, short tilt a and range A of the short form, as (slack, (s1, K, a, A)).
    Prefer long ranges of the short form among the admissible choices."""
    m0, m1 = budget(r, s0, s1)
    cap = typical_cap(167, r.jHi / 10**6)
    mid = round(16 * math.log(((s0 + s1) / 2e6 - cap) / cap))
    best = None
    for K in range(mid - 2, mid + 3):
        if not 0 <= K <= KMAX:
            continue
        full = [values(b, c, b.tilts + (b.J - K,), s0, s1) for b, c in consts]
        t0 = sum(v[0] * b.n for v, (b, _) in zip(full, consts))
        t1 = sum(v[1] * b.n for v, (b, _) in zip(full, consts))
        for a in SHORT:
            w0, w1, top = t0, t1, 0
            slack = min(m0 - w0, m1 - w1)
            key = (slack > 0, 0, slack)
            if best is None or key > best[0]:
                best = key, (s1, K, a, 0)
            for (b, c), v in zip(consts, full):
                if b.p >= SINGLE:
                    break
                v_ = values(b, c, (a, b.J - K), s0, s1)
                w0, w1, top = w0 + v_[0] - v[0], w1 + v_[1] - v[1], b.p
                slack = min(m0 - w0, m1 - w1)
                key = (slack > 0, b.p if slack > 0 else 0, slack)
                if key > best[0]:
                    best = key, (s1, K, a, top)
    return best[0][0], best[1]


def steps(r, table):
    consts = [(b, constants(r, b)) for b in table if b.q > r.Ps]
    out, s = [], r.sLo
    while s < r.sHi:
        ok, step = best_step(r, consts, s, r.sHi)
        if not ok:
            # Bisect for a long admissible step, in units of 0.001.
            low, high, step = 0, ceil_div(r.sHi - s, 1000), None
            while high - low > 1:
                mid = (low + high) // 2
                ok, trial = best_step(r, consts, s, s + 1000 * mid)
                if ok:
                    low, step = mid, trial
                else:
                    high = mid
            if step is None:
                raise ValueError(f"No certificate for line {r.line}")
        out.append(step + (log_bits(r.Z, (s + step[0]) // 2),))
        s = step[0]
    return out


_STATE = None


def _job(i):
    global _STATE
    if _STATE is None:
        rows = read_rows()
        _STATE = rows, blocks(rows)
    rows, table = _STATE
    return [] if rows[i].excluded else steps(rows[i], table)


def wrap(text, indent="   "):
    return textwrap.fill(text, 100, initial_indent=indent, subsequent_indent=indent,
                         break_long_words=False, break_on_hyphens=False)


def render(workers):
    rows = read_rows()
    table = blocks(rows)
    with ProcessPoolExecutor(max_workers=workers) as jobs:
        hints = list(jobs.map(_job, range(len(rows)), chunksize=4))
    count = [len(h) for h in hints]
    print(f"{len(table)} blocks, {sum(count)} steps, at most {max(count)} per row")
    out = ["""import Gain55.ScalarLocalEval

/-!
Generated by scripts/generate_scalar_local.py. The blocks of primes from 61 to 2048, and for each
row an upper bound on 10⁹γ and the steps in s. ScalarLocalTable and ScalarLocalChecksA/B check them.
-/

namespace LonelyRunner.Gain55.ScalarLocal

/-- Upper bounds on 10⁹ exp(i/16) for i < 128. -/
def exps : List ℕ :="""]
    out.append("  [" + wrap(", ".join(map(str, EXP))).lstrip() + "]\n")
    out.append("/-- The blocks, in increasing order. -/\ndef table : List Block :=")
    items = []
    for b in table:
        i0, *rest = b.tilts
        pre = ", ".join(f"({i}, {EXP[i]})" for i in rest)
        items.append(wrap(f"⟨{b.p}, {b.q}, {b.P}, {b.n}, {b.lg}, {b.e1}, {b.e2}, {b.J}, {i0}, "
                          f"{EXP[i0]}, [{pre}], [{', '.join(map(str, b.ps))}]⟩"))
    out.append("  [" + ",\n".join(items).lstrip() + "]\n")
    out.append("""\
/-- For each line the bound on 10⁹γ and the steps ⟨S, K, a, A, k⟩. Excluded rows have none. -/
def hints : List (ℕ × List Step) :=""")
    items = ", ".join(f"({r.g}, [{', '.join('⟨%d, %d, %d, %d, %d⟩' % s for s in h)}])"
                      for r, h in zip(rows, hints))
    out.append("  [" + wrap(items).lstrip() + "]\n")
    out.append("end LonelyRunner.Gain55.ScalarLocal\n")
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare with the stored Lean data")
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()
    text = render(args.workers)
    if args.check:
        if OUTPUT.read_text() != text:
            sys.exit("The stored Lean data differ from the generated certificates")
        print("The generated certificates match the Lean data.")
    else:
        OUTPUT.write_text(text)


if __name__ == "__main__":
    main()
