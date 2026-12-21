"""Bounded searches by default. INVARIANTS_FULL=1 also runs the published cutoffs."""
import contextlib
import gzip
import importlib.util
import io
import itertools
import json
import math
import os
import subprocess
import sys
import unittest
from decimal import Decimal
from fractions import Fraction as F
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
LEGACY = ROOT / "archive/legacy"
FULL = os.environ.get("INVARIANTS_FULL") == "1"


def load(name):
    path = ROOT / (name + ".py")
    if not path.exists():
        path = LEGACY / (name + ".py")
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def primes(a, b):
    return [n for n in range(a, b+1) if all(n % i for i in range(2, n))]


def run(path, *args):
    return subprocess.check_output([sys.executable, "-IB", LEGACY / path, *map(str, args)],
                                   text=True)


class Certificates(unittest.TestCase):
    odd = load("odd-normal-coverings/check")
    six = load("coprime-six/check")
    replay = load("coprime-six/replay")

    def test_ranks(self):
        # An unordered triple is represented by exactly one sorted cut.
        for checker, ranks, penalty in [
            (self.odd, ((5,5), (7,7), (11,11), (13,13), (8,9)), 10000),
            (self.six, ((11,11), (13,13), (17,17), (19,19), (23,25)), 2000),
        ]:
            self.assertEqual((checker.RANKS, checker.PENALTY), (ranks, penalty))
            with gzip.open(checker.PATH / "ranks.json.gz") as f:
                blocks = json.load(f)
            for (d, h), block in zip(ranks, blocks, strict=True):
                cuts = sorted({tuple(sorted(t)) for t in itertools.product(range(d+1), repeat=3)})
                self.assertEqual(list(checker.rank_cases(d)), cuts)
                self.assertEqual(len(block), len(cuts))
                for index in (0, len(cuts)//2, -1):
                    args = d, h, cuts[index], block[index]
                    verify = [checker.check_rank]
                    if checker is self.six:
                        verify.append(self.replay.verify_ranks)
                    for check in verify:
                        check(*args)
                    block[index][1][0][1] += 1
                    for check in verify:
                        with self.assertRaises(AssertionError):
                            check(*args)

    def test_triple_rows(self):
        # The two piecewise linear costs in the papers, scaled by 8 and 9.
        for checker, unit, slope, intercept in [(self.odd,8,20,12), (self.six,9,18,9)]:
            for d,h in checker.RANKS:
                triples = [t for t in itertools.product(range(d), repeat=3) if sum(t)==h]
                for cuts in itertools.combinations_with_replacement((0,d//2,d), 3):
                    expected = []
                    for t in triples:
                        coeff = {a*d+i: slope if i >= cuts[a] else 5 for a,i in enumerate(t)}
                        rhs = unit + intercept*sum(v == slope for v in coeff.values())
                        expected.append((coeff, rhs))
                    rows = checker.rank_rows(d,h,cuts)
                    self.assertEqual([(c,b) for c,b in rows if len(c)==3], expected)

    def test_rank_constant(self):
        # Change only the constant of a used row. Coefficient equality still holds.
        for checker in (self.odd, self.six):
            with gzip.open(checker.PATH / "ranks.json.gz") as f:
                cert = json.load(f)[0][0]
            d, h = checker.RANKS[0]
            args = d, h, (0,0,0)
            rows = list(checker.rank_rows(*args))
            i = cert[1][0][0]
            rows[i] = rows[i][0], -10**9
            with (
                patch.object(checker, "rank_rows", return_value=rows),
                self.assertRaises(AssertionError),
            ):
                checker.check_rank(*args, cert)

    def test_packing(self):
        self.assertEqual(self.six.M, 35)
        self.assertEqual(self.six.TRIPLES, list(self.replay.triples35()))
        mask, cert = self.six.read("packing")[0]
        self.six.check_packing(mask, cert)
        self.assertEqual(self.replay.verify_packing(self.six.TRIPLES, mask, cert),
                         self.six.orbit(mask))
        # Increasing the denominator breaks the required coverage of the low label.
        cert[0] += 1
        with self.assertRaises(AssertionError):
            self.six.check_packing(mask, cert)
        with self.assertRaises(AssertionError):
            self.replay.verify_packing(self.six.TRIPLES, mask, cert)

        # A larger repeated-entry weight violates only the high-label cap.
        cert[0] -= 1
        cert[1][-1][1] += 1
        with self.assertRaises(AssertionError):
            self.six.check_packing(mask, cert)
        with self.assertRaises(AssertionError):
            self.replay.verify_packing(self.six.TRIPLES, mask, cert)

    def test_independent(self):
        # Restrict the real DFS to a prefix. Include repeated-entry edges (0,1,1).
        n = 12
        triples = [t for t in self.six.TRIPLES if max(t) < n]
        edges = {sum(1 << i for i in set(t)) for t in triples}
        expected = [s for s in range(1 << n) if all(s & e != e for e in edges)]
        with patch.multiple(self.six, M=n, TRIPLES=triples):
            self.assertEqual(sorted(self.six.independent()), expected)

    @unittest.skipUnless(FULL, "full certificate replay")
    def test_full(self):
        self.assertIn("Verified 1,265 integer certificates.", run("odd-normal-coverings/check.py"))
        output = run("coprime-six/check.py")
        self.assertIn("Verified 6,204 integer rank certificates.", output)
        self.assertIn("15,059 integer packings covering all 353,699 nonempty masks", output)
        output = run("coprime-six/replay.py")
        self.assertIn("sampling checked. 6204", output)
        self.assertIn("completeness checked. 15059 353699", output)


class Enumeration(unittest.TestCase):
    def test_thirds(self):
        n = 79 if FULL else 11
        count = sum(math.comb(p+3, 3) for p in range(7, n+1, 2))
        output = run("coprime-thirds/check.py", n)
        self.assertIn(f"All {count:,} cases through size {n} passed.", output)
        self.assertIn("'special': 1", output)

    def test_empty(self):
        for name, limit in [("coprime-thirds", 7), ("primitive-differences", 13)]:
            with self.assertRaisesRegex(SystemExit, f"Cutoff must be at least {limit}"):
                load(name + "/check").main(limit-1)

    def test_small(self):
        out = run("primitive-differences/small.py")
        expected = []
        for q in (5,7,11):
            total = sum(math.comb(3*q//2, q-2-j)*math.comb(3,j) for j in range(1,4))
            expected.append(f"q={q} checked {total} choices")
        self.assertEqual(out.splitlines(), expected)
        small = load("primitive-differences/small")
        with (
            patch.object(small, "required", return_value=[]),
            self.assertRaisesRegex(AssertionError, r"\(5, 1, \(1, 2\)\)"),
        ):
            small.check(5)

    def test_differences(self):
        n = 47 if FULL else 13
        output = run("primitive-differences/check.py", n)
        self.assertEqual([line.split()[0] for line in output.splitlines()],
                         [f"q={q}" for q in primes(13, n)])
        self.assertIn("q=13  survivors=54 ", output)
        # Relax every triple for exactly one transitive option at a time.
        diff = load("primitive-differences/check")
        for bit in (1,2,4):
            with (
                patch.object(diff, "supply", return_value=bit),
                self.assertRaisesRegex(AssertionError, f"13, {bit}, 'lower test failed'"),
            ):
                diff.lower(13)

    def test_prime_bounds(self):
        mod = load("even-normal-coverings/primes")
        self.assertEqual(mod.primes, primes(2,210))
        keys = [(kind, j) for kind, j, _ in mod.estimates()]
        expected = [("square", q) for q in primes(3,199)]
        expected += [("product", q) for q in primes(3,99)]
        expected += [("real", j) for j in range(6,30)]
        self.assertCountEqual(keys, expected)
        with contextlib.redirect_stdout(io.StringIO()):
            mod.main()
        for kind, bound in [("square", F(1,4)), ("product", F(1,5)+F(1,10**9)),
                            ("real", F(3,8))]:
            with (
                patch.object(mod, "estimates", return_value=[(kind, 3, bound)]),
                self.assertRaises(AssertionError),
            ):
                mod.main()


class Matching(unittest.TestCase):
    def test_tables(self):
        m = load("primitive-matching/check_matching")
        self.assertEqual(m.moment_primes, primes(5,97))
        self.assertEqual([(r[0], r[1]) for r in m.rows], list(itertools.pairwise(primes(3,23))))
        paper = (LEGACY / "primitive-matching/README.md").read_text()
        for i, label in [(2, r"\ell"), (3, "c"), (4, "r_0")]:
            self.assertIn(label + "&" + "&".join(str(row[i]) for row in m.rows), paper)
        for p, q, ell, c, r, *margins in m.rows:
            self.assertIn("&".join([str(p), *margins]), paper)
            for x in range(1, p+1):
                lo = m.root(x, ell)
                self.assertTrue(lo**ell <= x < (lo+F(1,10**10))**ell)
            for x in (p, F(p,p-1), F(r), F(c)):
                a, b = m.logs(x)
                self.assertTrue(a <= (Decimal(x.numerator)/x.denominator).ln() <= b)
        self.assertEqual(run("primitive-matching/check_matching.py").count("checked p "), 7)
        with self.assertRaises(AssertionError):
            m.compare(3, 5, 7, ".898", ".62", ".9", ".00060", ".00049")

    def test_many(self):
        m = load("primitive-matching/check_matching_many")
        self.assertEqual(m.steps, tuple(reversed(primes(5,43))))
        paper = (LEGACY / "primitive-matching/matching-many.md").read_text()
        for p, powers in m.powers.items():
            self.assertIn(f"P={p}&" + "&".join(f"{v/10:.1f}" for v in powers), paper)
        lines = run("primitive-matching/check_matching_many.py").splitlines()
        self.assertCountEqual([(int(s.split()[1]), int(s.split()[3])) for s in lines],
                              [(p,k) for p in (5,7,11) for k in range(3, min(7,p)+1)])
        with (
            patch.dict(m.powers, {11:[115]}),
            self.assertRaises(AssertionError),
        ):
            m.run(3)
