"""Static source contracts and shell control flow. Lean CI checks elaboration."""
import hashlib
import json
import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

from test_arithmetic import ROOT

GAIN = ROOT / "gain55-preprint/lean"
AXIOMS = ["propext", "Classical.choice", "Quot.sound"]
# Fingerprint each whitespace-normalized example, including its proof application.
# Review the corresponding quantifiers and constants before changing a digest.
STATEMENTS = {
    ROOT: {
        "LonelyRunner.uncovered_gap_double": "e62c146d1b442d5e67da8d6101a3a51bdda6c5005a75587f8896af02f7c61a47",
        "LonelyRunner.universal_gap_double": "71737c64c7acb5b9e08c5fe5214ae510e2e977eef0b27f2159a1b34f98c8e1b7",
        "IntegerRace.goodTimes": "417555f4b3212ea0499718bdf317841d28def70e052744ac7218f066c52bb895",
        "IntegerRace.simultaneous": "6d0a752e8b287496f90868660a7fa3882fe5e796d4dcd255fb373e7e79935906",
    },
    GAIN: {
        "LonelyRunner.Gain55.up_to_eight": "a3d3bf59a68ce96d0a58095ff2493dd4c431a45deb740712acd8e39e2bea5369",
        "LonelyRunner.Gain55.productBound": "9e18e52f9a9877c3e9cace72221bf265f9e1f1a9684e1b64a2ee1b2e0c5a0e02",
        "LonelyRunner.Gain55.general": "5d6729c74ae0d78b0f52223e317773bfa9ef853ac97cca179c2c82de4030be6b",
    },
}

# Keep an independent ordered inventory so dropping a theorem from both
# Verify.lean and the manifest still fails this test.
GAIN_AXIOM_ONLY = (
    "necessary",
    "exists_selection",
    "selection_cost_profile",
    "graph_selection",
    "pair_cost",
    "small_prime",
    "log_comparison",
    "selected_bounds",
    "weighted_divisibility",
    "weighted_cap_transfer",
    "Almost.coarse_weighted_cap",
    "Almost.high_weights",
    "priceIncrement_bounds",
    "priceFactor_le_expansion",
    "log_comparison_of_divisors",
    "boxes_cover",
    "small_prime_total",
    "PairingProfile.inverse",
    "interval_pairing",
    "interval_pairing_slower",
    "interval_pairing_later",
    "pairingCharge_eq_row",
    "Almost.pairing_row_bound",
    "quad_variation",
    "quad_trapezoid_error",
    "quad_error_row",
    "quad_error_plus",
    "pairingR_error",
    "pairingRPlus_error",
    "Almost.pairing_integral_bound",
    "tableProfile_quad",
    "tableProfile_lipschitz",
    "tableProfile_var",
    "transport_error_one",
    "transport_error_two",
    "Almost.pairing_error_paid",
    "Almost.pairing_error_slower",
    "Almost.pairing_error_later",
    "shift_exact",
    "Almost.shift_regular",
    "Almost.cap_far",
    "Almost.large_prime_cap",
    "Almost.charge_total_eq",
    "Almost.test_paid",
    "Almost.test_slower",
    "Almost.symmetric_bound",
    "Almost.joint_test_one",
    "Almost.joint_test_two",
    "Almost.table_symmetric",
    "Almost.joint_inequality",
    "Almost.joint_cap",
    "Almost.strip_weighted_cap",
    "ext_row_le",
    "ext_shiftKernel_le",
    "ext_main_kernel",
    "ext_aux_kernel",
    "JointTable.ext_shifted",
    "JointTable.ext_mixed",
    "LargeTable.ext_shifted",
    "EulerProduct.euler_comparison",
    "EulerProduct.omegaLe_tail",
    "EulerProduct.tail_sum_le",
    "EulerParams.omegaLe_of_cover",
    "Almost.highMass_low_lt",
    "Almost.high_mass_first",
    "Almost.high_mass_second",
    "Almost.high_cutoffs",
    "Almost.exc_lower",
    "highGraph_row",
    "Almost.highGraph_row_saving",
    "Almost.highGraph_mixed",
    "highEdge_pos",
    "Almost.highGraph_edge",
    "Almost.high_selection",
    "Almost.selection_with_caps",
    "boxRows_geometry",
    "BoxRow.lower_bound",
    "BoxRow.valid",
    "BoxRow.tailOK",
    "rows_cover",
    "Almost.row_selection",
    "general_of_comparison",
    "lattice_low",
    "lowFinite_small",
    "mixed_transport",
    "mixedContinuous",
    "lattice_mixed",
    "lattice_auxMixed",
    "mixedFinite_small",
    "ArrTest.value_le",
    "mainBounds",
    "auxBounds",
    "largeBounds",
    "jointBounds",
    "Almost.weighted_caps",
    "treeTotal_bound",
    "low_scale",
    "lattice_low_kernel",
    "latticeBounds",
    "mixed_of_size",
    "mixedSmall",
    "lattice_mixed_all",
    "lattice_auxMixed_all",
    "svRow_sound",
    "volumeOK",
    "ScalarLocal.localOK_of_rowE",
    "localOK",
    "scalarOK",
    "rowComparison_of",
    "general_of_product",
)


class Guards(unittest.TestCase):
    def test_statements(self):
        for root, expected in STATEMENTS.items():
            source = (root / "Verify.lean").read_text()
            source = re.sub(r"^--.*$", "", source, flags=re.MULTILINE)
            prefix, *blocks = re.split(r"(?=^example |^/-- info:)", source, flags=re.MULTILINE)
            header = ("import IntegerRace open MeasureTheory" if root == ROOT
                      else "import Gain55 open MeasureTheory LonelyRunner.Gain55")
            self.assertEqual(" ".join(prefix.split()), header)
            examples = [s for s in blocks if s.startswith("example ")]
            self.assertEqual(len(examples), len(expected))
            for block, (name, digest) in zip(examples, expected.items()):
                normalized = " ".join(block.split())
                self.assertEqual(hashlib.sha256(normalized.encode()).hexdigest(), digest, name)
            names = list(expected)
            if root == GAIN:
                names.extend(f"LonelyRunner.Gain55.{name}" for name in GAIN_AXIOM_ONLY)
                lean = json.loads((GAIN.parent / "manifest.json").read_text())["lean"]
                self.assertEqual(lean["axioms"], AXIOMS)
                self.assertEqual([t["name"] for t in lean["theorems"]], names)
            self.assertEqual([s.strip() for s in blocks if s.startswith("/--")], [
                f"/-- info: '{name}' depends on axioms: [{', '.join(AXIOMS)}] -/\n"
                f"#guard_msgs in\n#print axioms {name}" for name in names
            ])

    def test_shell(self):
        with tempfile.TemporaryDirectory() as tmp:
            for program in ("lean", "lake"):
                stub = Path(tmp) / program
                stub.write_text("""#!/bin/sh
echo "$*" >> "$TRACE"
if [ "$*" = "$FAIL" ]; then exit 37; fi
""")
                stub.chmod(0o755)
            trace = Path(tmp) / "trace"

            def invoke(*args, fail=""):
                trace.write_text("")
                env = dict(os.environ, PATH=tmp+os.pathsep+os.environ["PATH"],
                           TRACE=str(trace), FAIL=fail)
                result = subprocess.run(["bash", script, *args], env=env, capture_output=True, check=False)
                return result.returncode, trace.read_text().splitlines()

            for script, target in [(ROOT / "scripts/verify.sh", "IntegerRace"),
                                   (GAIN / "verify.sh", "Gain55")]:
                initial = ["--version", "build", "env lean Verify.lean"]
                replay = f"env leanchecker -v LonelyRunner DoubleGap {target}"
                fresh = f"env leanchecker -v --fresh {target}"
                self.assertEqual(invoke("--replay", "--fresh"), (2, []))
                self.assertEqual(invoke("--skip-cache"), (0, initial))
                self.assertEqual(invoke("--skip-cache", "--fresh"), (0, initial+[fresh]))
                code, calls = invoke("--replay")
                self.assertEqual(code, 0)
                self.assertRegex(calls[1], r"^exe cache get Mathlib\.")
                self.assertEqual(calls[:1]+calls[2:], initial+[replay])
                for i, command in enumerate(calls):
                    self.assertEqual(invoke("--replay", fail=command), (37, calls[:i+1]))
                self.assertEqual(invoke("--skip-cache", "--fresh", fail=fresh),
                                 (37, initial+[fresh]))

            script = ROOT / "scripts/verify.sh"
            awk = Path(tmp) / "awk"
            awk.write_text("#!/bin/sh\necho Mathlib.Partial\nexit 37\n")
            awk.chmod(0o755)
            self.assertEqual(invoke(), (37, ["--version"]))
            awk.write_text("#!/bin/sh\nexit 0\n")
            self.assertEqual(invoke(), (1, ["--version"]))
