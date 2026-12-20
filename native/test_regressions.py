"""Independent oracle and tooling controls. Run with python3 -B native/test_regressions.py."""

import itertools
import json
import math
from pathlib import Path
import sys
import tempfile
import unittest
from fractions import Fraction
from unittest.mock import patch

import oracle
import query_graph

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import verify_preprints


class Regressions(unittest.TestCase):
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
    unittest.main()
