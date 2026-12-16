"""Exercise the release checker separately from the mathematical comparisons."""
import contextlib
import hashlib
import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path
from unittest.mock import patch

from test_arithmetic import FULL, ROOT, load, primes

PACKAGE = ROOT / "gain55-preprint"
with patch.object(sys, "path", [str(PACKAGE / "gain55"), *sys.path]):
    import parallel
    import scalar


class Package(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.checker = load("gain55-preprint/scripts/check_package")
        self.checker.ROOT = self.root
        self.file = self.root / "manifest.json"
        self.original = (PACKAGE / "manifest.json").read_text()
        self.file.write_text(self.original)
        for name in json.loads(self.original)["sha256"]:
            (self.root / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(PACKAGE / name, self.root / name)

    def reject(self, obj, error):
        self.file.write_text(json.dumps(obj))
        with self.assertRaisesRegex(SystemExit, error):
            self.checker.main()

    def test_inventory(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.checker.main()
        self.file.write_text('{"sha256": {},' + self.original[1:])
        with self.assertRaisesRegex(SystemExit, "Duplicate manifest key"):
            self.checker.main()
        obj = json.loads(self.original)
        (self.root / "extra.txt").touch()
        self.reject(obj, "Package inventory")
        (self.root / "extra.txt").unlink()
        del obj["sha256"]["gain55.pdf"]
        self.reject(obj, "Package inventory")
        (self.root / "gain55.pdf").unlink()
        self.reject(obj, "Package inventory")

    def test_metadata(self):
        for path, value, error in [
            ("claim.radius_times_n.numerator", 210, "Claim constants"),
            ("primary.transcript_line_count", 509, "Transcript length"),
            ("primary.raw_lattice_totals.count", 13241, "Lattice total count"),
            ("primary.raw_lattice_totals.sha256", "0"*64, "Lattice checksum metadata"),
            ("expected.finite_integer_range_inclusive", [8,2214], "Lattice range"),
            ("expected.profile_tests", 18, "Profile count"),
            ("expected.point_line_incidences", 19154623, "Profile totals"),
            ("expected.mixed_continuous_upper_millionths", [9247], "Mixed continuous"),
            ("expected.low_continuous_upper_millionths", 401400, "low_continuous"),
            ("expected.low_finite_upper_millionths", 398649, "low_finite"),
            ("expected.critical_upper_millionths", 132356, "Critical comparison"),
            ("expected.critical_row_1_based", 233, "Minimum gap"),
        ]:
            with self.subTest(path=path):
                obj = json.loads(self.original)
                target = obj["primary"] if path.startswith("expected.") else obj
                *keys, key = path.split(".")
                for k in keys:
                    target = target[k]
                target[key] = value
                self.reject(obj, error)

    def test_transcript(self):
        name = "gain55/results.txt"
        path = self.root / name
        original = path.read_text()
        for old, new, error in [
            ("type 3 p 2", "type 4 p 2", "Profile labels"),
            ("132445 132355 90", "132445 132355 91", "Comparison on row 234"),
            ("23125 23437 20000 25000", "23126 23437 20000 25000", "Parameters on row 234"),
        ]:
            obj = json.loads(self.original)
            path.write_text(original.replace(old, new, 1))
            self.reject(obj, "Changed: gain55/results.txt")
            # Ensure the semantic guard fires even after updating the digest.
            obj["sha256"][name] = hashlib.sha256(path.read_bytes()).hexdigest()
            self.reject(obj, error)


class Gain(unittest.TestCase):
    def test_partition(self):
        self.assertEqual(parallel.SIZES, range(9,2216))
        parts = [[(n,n) for n in parallel.SIZES[i::parallel.PARTS]] for i in range(parallel.PARTS)]
        self.assertEqual(parallel.ordered(parts, parallel.SIZES), list(parallel.SIZES))
        for bad in (parts[:-1], parts + [parts[0]]):
            with self.assertRaises(AssertionError):
                parallel.ordered(bad, parallel.SIZES)

    def test_lattice(self):
        rows = [(0,)*6]*len(parallel.SIZES)
        rows[-1] = (0,)*5 + (40300*(25*200*2215)**2,)
        self.assertEqual(parallel.normalize(rows)[1][-1], (40300,))
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            parallel.check_digest(rows)
        for col, bound in enumerate((1000,450,160,30,750,40300)):
            q, p = 200*2215, 211
            top = (bound*q*q+5000*p*q)//(p*p) if col < 5 else bound*(25*q)**2
            row = [0]*6
            row[col] = top+1
            bad = rows[:-1]+[tuple(row)]
            with self.assertRaisesRegex(AssertionError, "2215"):
                parallel.normalize(bad)
            with self.assertRaisesRegex(AssertionError, "CPU/GPU mismatch"):
                parallel.compare(rows, bad)

    def test_boxes(self):
        self.assertEqual((scalar.P0, scalar.PBASE), (2048, 2010))
        self.assertEqual(scalar.PRIMES, primes(2,2048))
        boxes = scalar.prepare()
        self.assertEqual(scalar.work(boxes[233]), (132445,132355,90))
        source = (PACKAGE / "gain55/boxes.txt").read_text()
        with (
            patch.object(Path, "read_text", return_value=source.replace("0 40000", "1 40000", 1)),
            self.assertRaises(AssertionError),
        ):
            scalar.read_boxes()

    def test_enclosures(self):
        for j in range(1, 57):
            x = Decimal(j)/8
            for (a, b), exact in [(scalar.lg(j,8), x.ln()),
                                  (scalar.exp_bounds(j*scalar.Q//8), x.exp())]:
                self.assertTrue(a <= exact*scalar.Q <= b)

    @unittest.skipUnless(FULL, "full CPU transcript and raw lattice digest")
    def test_primary(self):
        proc = subprocess.run(["bash", "gain55/verify.sh", "--check", "--jobs", "4"],
                              cwd=PACKAGE, capture_output=True, text=True, check=False)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("All finite checks passed and reproduced results.txt.", proc.stdout)
