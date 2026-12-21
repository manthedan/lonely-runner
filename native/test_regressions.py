"""Independent oracle and tooling controls. Run with python3 -B native/test_regressions.py."""

import itertools
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction
from unittest.mock import patch

import oracle
import query_graph

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import verify_preprints


FAST = "--fast" in sys.argv


class Regressions(unittest.TestCase):
    @unittest.skipIf(FAST, "extended replay")
    def test_extended_replays(self):
        self.assertTrue(oracle.run_extended_checks())

    def test_clearance_and_witness(self):
        # Every tent peak or intersection has reduced denominator <= 2*max(V).
        # Enumerate the whole half-circle independently of the oracle's candidates.
        for size in range(1, 11):
            for speeds in itertools.combinations(range(1, 11), size):
                def clearance(a, b):
                    return Fraction(min(min(a*v % b, -a*v % b) for v in speeds), b)

                expected = max(clearance(a, b) for b in range(2, 2*max(speeds) + 1)
                               for a in range(1, b//2 + 1) if math.gcd(a, b) == 1)
                actual, t = oracle.exact_L(iter(speeds))
                self.assertEqual(actual, expected, speeds)
                self.assertEqual(clearance(t.numerator, t.denominator), expected, speeds)

    def test_invalid_certificates(self):
        for period, labels, colors in [(0, [], 2), (2, [0, 2], 2), (2, [0, 0], 2),
                                       (3, [0, 1], 2), (2, [0, True], 2), (2, [0, 1], 1)]:
            with self.assertRaises(ValueError):
                oracle.verify_coloring_cosine_bound_exact([1], period, labels, colors)
        for args in [([[0, 1]], [1], [0], [1]), ([[]], [1], [1], [1]),
                     ([[1]], [1], [0.1], [0.1]), ([[1]], [1], [1], []),
                     ([[1]], [1], [1], [2]), ([[1]], [1], [1], [-1])]:
            with self.assertRaises(ValueError):
                oracle.verify_lp_dual_exact(*args)

    def test_assurance(self):
        base = next(iter(query_graph.load_claims().values()))
        cards = {i: dict(base, id=i, status="AUDITED", depends_on=deps, killed_by=[])
                 for i, deps in {"A": ["B", "C"], "B": ["D"], "C": [], "D": []}.items()}
        cards["C"]["status"] = "DRAFT_MAIN_REPO"
        cards["D"]["status"] = "PROVED_UNAUDITED"
        result = query_graph.compute_transitive_assurance(cards)
        self.assertEqual(result["A"], ("conditional", ["A", "C"]))
        cards["D"].update(kind="falsified", status="FALSIFIED")
        cards["B"]["status"] = "PROVED_UNAUDITED"
        result = query_graph.compute_transitive_assurance(cards)
        self.assertEqual(result["A"], ("invalid", ["A", "B", "D"]))
        self.assertTrue(query_graph.validate(cards, set()))

    def test_metadata(self):
        card = next(iter(query_graph.load_claims().values()))
        for field, value in [("unknown", 1), ("lifecycle", []), ("citation", " "),
                             ("novelty", "bad"), ("open_tier", "bridge"),
                             ("evidence_paths", ["a", "a"]), ("evidence_paths", ["../a"])]:
            with self.assertRaises(ValueError):
                query_graph.check_claim(dict(card, **{field: value}))
        for field in ("superseded_by", "parent_wall"):
            broken = dict(card, **{field: "MISSING"}, depends_on=[], killed_by=[])
            self.assertTrue(query_graph.validate({card["id"]: broken}, set()))

    def test_objects_json(self):
        import yaml
        raw = (query_graph.DIR / "objects.yaml").read_text(encoding="utf-8")
        self.assertEqual(json.loads(raw), yaml.safe_load(raw))
        with patch.dict(sys.modules, yaml=None):
            self.assertTrue(query_graph.load_object_ids())
        with self.assertRaises(ValueError):
            query_graph.parse_objects('{"a":1,"a":2}')

    def test_ast_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "verify.py"
            cmd = [sys.executable, "-OB", str(query_graph.DIR / "check_verifier_ast.py"), str(path)]
            path.write_text("if 1 != 1: raise ValueError()")
            subprocess.run(cmd, check=True)
            path.write_text("assert True\nx = 1.5\nfloat(1)\neval('1')\nexec('pass')")
            proc = subprocess.run(cmd, capture_output=True, text=True)
            self.assertNotEqual(proc.returncode, 0)
            for line in range(1, 6):
                self.assertIn(f"{path}:{line}:", proc.stdout)

    def test_corrupted_dual(self):
        verify = oracle.verify_lp_dual_exact
        self.assertEqual(verify([[2]], [4], [1], [Fraction(1, 2)]), 2)
        with self.assertRaises(ValueError):
            verify([[2]], [4], [1], [Fraction(1, 2) + Fraction(1, 10**30)])

    def test_graph_schema(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(query_graph, "DIR", Path(tmp)):
            objects = Path(tmp) / "objects.yaml"
            objects.write_text('objects: []\ncounterexamples: [{id: "X", kind: family, '
                               'definition: example, properties: [test]}]\n')
            self.assertEqual(query_graph.load_object_ids(), {"X"})
            objects.write_text("objects: []\nobjects: []\ncounterexamples: []\n")
            with self.assertRaises(ValueError):
                query_graph.load_object_ids()
            claims = Path(tmp) / "claims.jsonl"
            claims.write_text(json.dumps(dict(id="A", status="OPEN")))
            with self.assertRaises(ValueError):
                query_graph.load_claims()

    def test_result_multiplicity(self):
        for name in ("half-seven/check_half.py", "seven-quarter/check_four.py",
                     "seven-quarter/check_seven.py", "pair-spectrum/check_turnover.py"):
            required = verify_preprints.CHECKS[name][1]
            verify_preprints.check_output(name, "\n".join(required))
            with self.assertRaises(SystemExit):
                verify_preprints.check_output(name, "\n".join(dict.fromkeys(required)))


if __name__ == "__main__":
    if FAST:
        sys.argv.remove("--fast")
    unittest.main()
