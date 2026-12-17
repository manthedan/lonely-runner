"""Certificates for the bounds on Z₀ in the numerical comparison of Section 8, for Lean.

For each row the program proposes the breakpoints of a step function above the product of the local
factors, a number C that sets the number of levels, and rounded values of log Y and of the density.
The integer functions are those of lean/Gain55/ScalarVolumeDefs.lean. The Lean kernel checks every
inequality again, so nothing here needs to be trusted."""

import argparse
import math
import re
import sys
import textwrap
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEAN = ROOT / "lean" / "Gain55"
CHUNK = 59
Q = 10**9
WIDTH = 300  # width of the intervals for logarithms
LEVELS = (150, 200, 250, 300, 350, 400, 450, 500, 550, 600, 700, 800)
CUTOFF = 10**9  # largest breakpoint, in tenths


def sub(a, b):
    return a - b if a > b else 0


# The data, read from the checked Lean files.
class Row:
    FIELDS = "line jLo jHi ellLo ellHi lam T d0 Y Ps xi z0 col b0 sLo".split()

    def __init__(self, numbers, theta, cert):
        for key, value in zip(self.FIELDS, numbers):
            setattr(self, key, value)
        self.theta, self.cert = theta, cert
        self.excluded = 945000 + self.jHi - self.ellLo < self.sLo


def integers(text):
    return tuple(map(int, re.findall(r"\d+", text)))


def section(name, start, end):
    text = (LEAN / name).read_text(encoding="utf-8")
    i = text.index(start) + len(start)
    return text[i : text.index(end, i)]


def load():
    cert = [integers(m) for m in re.findall(
        r"\([^()]*\)", section("ScalarDefs.lean", "def scalarCert : List (ℕ × ℕ) :=", "namespace"))]
    text = (LEAN / "RowsData.lean").read_text(encoding="utf-8")
    rows = []
    for head, theta in re.findall(r"⟨([^⟨⟩\[\]]*)\[([^⟨⟩\[\]]*)\]⟩", text):
        head = integers(head)
        rows.append(Row(head, integers(theta), cert[head[0] - 1]))
    if [r.line for r in rows] != list(range(1, 473)) or len(cert) != 472:
        raise ValueError("Expected 472 rows")
    defs = "ScalarVolumeDefs.lean"
    table = [integers(m) for m in re.findall(
        r"\([^()]*\)", section(defs, "def svTable : List (ℕ × ℕ × ℕ) :=", "/--"))]
    caps = [integers(m) for m in re.findall(
        r"\([^()]*\)", section(defs, "def svCapTable : List (ℕ × ℕ × ℕ × ℕ × ℕ) :=", "/--"))]
    return rows, table, {c[0]: dict(zip((2, 3, 5, 7), c[1:])) for c in caps}


ROWS, TABLE, CAPS = load()


# The functions of the checker.
def up(x):
    if x > 1024 * Q:
        return Q * 3 ** (x // Q + 1)
    m = 1024 * Q
    y = (((5 * x + 16 * m) * x + 48 * m**2) * x + 96 * m**3) * x + 96 * m**4
    return ((y // (6 * 10**36) + 1) ** 1024 * Q >> 45056) + 1


def lo(x):
    m = 1024 * Q
    y = ((x + 3 * m) * x + 6 * m**2) * x + 6 * m**3
    return (y // 366210937500000000000000) ** 1024 * Q >> 45056


def cost(a, u, h):
    return up(a * sub(h, u) // Q + 1)


class Checker:
    def __init__(self, row):
        self.row = row
        self.primes = [e for e in TABLE if e[0] <= row.Ps]
        T, Y = row.T, row.Y
        rho = 3 * (min(row.Ps, 19 * Y // 20) + 1)
        self.b = 4 * Q * sub(rho * row.ellLo, 4000000) // (10**7 * rho)
        beta = self.profile(19 * Y)
        d = 10**19 * row.d0
        self.gl = d // (Q * row.lam + 1000 * (beta + 1))
        self.gh = d // (Q * row.lam + 1000 * beta) + 1
        self.ly = int(math.log(Y) * Q) - WIDTH // 2
        if not up(self.ly) <= Q * Y <= lo(self.ly + WIDTH):
            raise ValueError(f"Row {row.line}: log Y")
        self.b0 = sub(T * Q, self.gh * (self.ly + WIDTH) // Q + 1)
        self.b1 = sub(T * Q, self.gl * self.ly // Q)
        self.e = row.d0 - 100
        self.power = 10**700 * (19 * Y) ** self.e

    def profile(self, n):
        l = self.row.ellLo
        first = 10**13 * sub(3 * l * n, 10 * (18 * l + 8000000)) // (37340000000 * n)
        return max(first, self.b if n >= 20 else 0)

    def weight(self, n):
        return Q * Q // lo(self.row.T * self.profile(n)) + 1

    def cap(self, p, e):
        if p <= 7:
            return (1000 * CAPS[self.row.jLo][p],) * 2
        j, q = 1000 * self.row.jHi, 4 * (p - 1)
        return (min(sub(e + j, 55000000), sub(e + 2 * j + p * e // q, 110000000)),
                min(sub(e + 1 + j, 55000000),
                    sub(e + 1 + 2 * j + p * (e + 1) // q + 1, 110000000)))

    def prime(self, entry, t, C):
        """The value of the factor near 0, its jumps and the residual term."""
        p, log, end = entry
        row, b0, b1 = self.row, self.b0, self.b1
        al, ah = self.cap(p, end)
        TQ, TH, X = Q * row.T, Q // 2 * row.T, 10**6 * row.T * row.xi
        h0, h1 = b0 // 2, b1 // 2 + 1
        kappa = self.gh * 744440675 // Q + 1
        g0, g1 = self.gl * log // Q, self.gh * (log + WIDTH) // Q + 1
        u0 = max(sub(max(TQ, b0 + g0), X), TH, g0 + h0)
        u1 = max(sub(max(TQ, b1 + g1), X), TH, g1 + h1)
        et, x = up(10**6 * t), ah * g1 // Q
        u = up(x + 1)
        if u >= p * Q:
            raise ValueError(f"Row {row.line}: the series at {p}")
        J = C * 10**7 // sub(log, x) + 1
        A = cost(ah, u0, max(TQ, b1 + J * g1)) * u // (p**J * (p * Q - u)) + 1
        B, jumps = 0, []
        for j in range(J, 0, -1):
            q, c = p**j, j * g1
            m = max(u1, c + h1)
            F = cost(ah, u0, max(TQ, b1 + c))
            M = cost(ah, u0, max(m, 732 * max(TQ, b1 + c + kappa) // 1000 + 1))
            U = cost(ah, u0, m)
            D = lo(al * sub(max(u0, j * g0 + h0), u1) // Q)
            d1, d2 = et * sub(F, M) // (Q * q) + 1, et * sub(M, U) // (Q * q) + 1
            A += U // q + 1
            B += D // (q * p)
            jumps = sorted([(19 * q, d1), (40 * q, d2)] + jumps[:1]) + jumps[1:]
        V = (p - 1) * Q // p + 1 + et * sub(A, B) // Q + 1 + sum(d for _, d in jumps)
        return V, jumps, sub(u1 * ah**2, t * al * 10**15)

    def density(self, n):
        """I(n/10) from above, and the hint for it."""
        X, d = 19 * self.row.Y, self.row.d0
        if n <= X:
            return n * Q // 10, None
        v = int((X / n) ** (self.e / 100) * 10**7) + 1
        while v**100 * n**self.e > self.power:
            v -= 1
        return 10 * X * sub(10**7 * d, 100 * v) // self.e + 1, v

    def total(self):
        return 19 * self.row.Y * self.row.d0 * Q // (10 * self.e) + 1

    def check(self, factors, ns):
        """The comparisons with the proposed bounds. Returns the hints for the density."""
        W = [Q] + [self.weight(n) for n in ns]
        for V, jumps, _ in factors:
            W = [w * v for w, v in zip(W, values(V, jumps, ns))]
        I = [self.density(n) for n in ns]
        S = sum(sub(W[k], W[k + 1]) * I[k][0] for k in range(len(ns))) + W[-1] * self.total()
        Z, R = self.row.cert
        if (10**6 * S <= Z * 10**18 * Q ** len(factors)
                and 10**6 * sum(f[2] for f in factors) <= R * 10**27):
            return [v for _, v in I if v is not None]
        return None


def values(V, jumps, ns):
    """The values of the step function on the intervals between the breakpoints."""
    out, i = [V], 0
    for n in ns:
        while i < len(jumps) and jumps[i][0] <= n:
            V -= jumps[i][1]
            i += 1
        out.append(V)
    return out


def select(W, I, budget):
    """Few breakpoints with total at most the budget, by dynamic programming with a price mu."""
    n = len(W)

    def path(mu):
        best, after = [0.0] * (n + 1), [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            low, arg = math.inf, None
            for k in range(i + 1, n + 1):
                s = W[i] * (I[k] - I[i])
                if s > low:
                    break
                if s + best[k] < low:
                    low, arg = s + best[k], k
            best[i], after[i] = low + mu, arg
        nodes, k, s = [], 0, 0.0
        while k < n:
            nodes.append(k)
            s += W[k] * (I[after[k]] - I[k])
            k = after[k]
        return s, nodes

    small, large, found = 0.0, budget, None
    for _ in range(16):
        mu = math.sqrt(small * large) if small else large / 1000
        s, nodes = path(mu)
        if s <= budget:
            small, found = mu, nodes
        else:
            large = mu
        if small and large < 1.05 * small:
            break
    return found


def propose(index):
    """The hint of one row with the fewest steps for the checker."""
    row = ROWS[index]
    if row.excluded:
        return 0, "⟨0, 0, [], []⟩"
    c = Checker(row)
    grid = {20}
    if row.ellLo:
        n0 = 10 * (18 * row.ellLo + 8000000) / (3 * row.ellLo)
        grid |= {int(n0 * 1.04**k) for k in range(160)}
    Z, d, x0 = row.cert[0] / 10**6, row.d0 / 100, 1.9 * row.Y
    best = None
    for C in LEVELS:
        factors = [c.prime(e, t, C) for e, t in zip(c.primes, row.theta)]
        ns = sorted(n for n in grid | {n for f in factors for n, _ in f[1]} if n < CUTOFF)
        W = [1.0] + [c.weight(n) / Q for n in ns]
        for V, jumps, _ in factors:
            W = [w * (v / Q) for w, v in zip(W, values(V, jumps, ns))]
        I = [0.0] + [n / 10 if n / 10 <= x0 else
                     x0 / (d - 1) * (d - (10 * x0 / n) ** (d - 1)) for n in ns] + [x0 * d / (d - 1)]
        full = sum(W[k] * (I[k + 1] - I[k]) for k in range(len(W)))
        if full >= Z:
            continue
        nodes = select(W, I, full + 0.98 * (Z - full))
        if nodes is None:
            continue
        ns = [ns[k - 1] for k in nodes if k]
        vs = c.check(factors, ns)
        if vs is None:
            continue
        jumps = sum(len(f[1]) for f in factors)
        steps = 46 * jumps + (3 * len(factors) + 30) * len(ns)
        if best is None or steps < best[0]:
            best = steps, f"⟨{C}, {c.ly}, {ns}, {vs}⟩"
        elif steps > 1.15 * best[0]:
            break
    if best is None:
        raise ValueError(f"Row {row.line}: no certificate found")
    return best


def render(workers):
    with ProcessPoolExecutor(workers) as pool:
        hints = list(pool.map(propose, range(len(ROWS)), chunksize=4))
    print(f"{sum(h[0] for h in hints)} steps")
    out = {}
    for k in range(0, len(ROWS), CHUNK):
        i = k // CHUNK
        text = [f"""import Gain55.ScalarVolumeDefs

/-!
Generated by scripts/generate_scalar_volume.py. The hints for the rows {k + 1} to {k + CHUNK} and
the kernel check of `BoxRow.VolumeOK` on them.
-/

namespace LonelyRunner.Gain55
"""]
        cuts = [k, k + 20, k + 40, k + CHUNK]
        for name, a, b in zip("abc", cuts, cuts[1:]):
            items = [textwrap.fill(h, 96, initial_indent="   ", subsequent_indent="    ").lstrip()
                     for _, h in hints[a:b]]
            text.append(f"private def hints_{name} : List SvHint :=\n  ["
                        + ",\n   ".join(items) + "]\n")
        text.append(f"""theorem svRows{i} : ∃ a b c, SvCheck boxRows{i} a b c :=
  ⟨hints_a, hints_b, hints_c, by decide +kernel, by decide +kernel, by decide +kernel⟩

end LonelyRunner.Gain55
""")
        out[LEAN / f"ScalarVolumeRows{i}.lean"] = "\n".join(text)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare with the stored Lean files")
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()
    out = render(args.workers)
    if args.check:
        stale = [f.name for f, text in out.items()
                 if not f.exists() or f.read_text(encoding="utf-8") != text]
        if stale:
            sys.exit(f"Stale: {', '.join(stale)}. Run scripts/generate_scalar_volume.py.")
        print("The generated certificates match the Lean files.")
    else:
        for f, text in out.items():
            f.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
