"""Independent oracle and tooling controls. Run with python3 -B native/test_regressions.py."""

import hashlib
import itertools
import json
import math
import os
import shutil
import time
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction
from unittest.mock import patch

import check_state_sync
import check_verifier_ast
import lint_repo
import oracle
import query_graph
import reproduce_all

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
                             ("lifecycle", "superseded"), ("superseded_by", "THM_GAIN55"),
                             ("evidence_paths", ["a", "a"]), ("evidence_paths", ["../a"])]:
            with self.assertRaises(ValueError):
                query_graph.check_claim(dict(card, **{field: value}))
        for field, extra in [("superseded_by", {"lifecycle": "superseded"}), ("parent_wall", {})]:
            broken = dict(card, **{field: "MISSING"}, **extra, depends_on=[], killed_by=[])
            self.assertIn(f"dangling {field} MISSING",
                          "\n".join(query_graph.validate({card["id"]: broken}, set())))

    def test_lookup(self):
        def card(cid, conclusion, **fields):
            return dict(dict(id=cid, kind="theorem", status="AUDITED", hypotheses="h", source="s",
                             conclusion=conclusion, depends_on=[], killed_by=[]), **fields)

        question = dict(kind="open_bridge", status="OPEN")
        cards = {c["id"]: c for c in [
            card("OPEN_WIDE", "Is the first lap short?", **question),
            card("OPEN_NARROW", "Six speeds?", parent_wall="OPEN_WIDE", **question),
            card("THM_NESTED", "Coprime pairs cover.", parent_wall="OPEN_NARROW"),
            card("THM_LOOSE", "Overlapping bands.")]}
        self.assertEqual(query_graph.validate(cards, set()), [])
        # A question also finds what is filed under its narrower questions.
        self.assertEqual(query_graph.under_topic(cards, "OPEN_WIDE"), {"OPEN_NARROW", "THM_NESTED"})
        for topic, words, expected in [
            ("OPEN_NARROW", "", ["OPEN_NARROW", "THM_NESTED"]), ("OPEN_NARROW", "speeds", ["OPEN_NARROW"]),
            (None, "COVER pair", ["THM_NESTED"]), (None, "cover band", []), (None, "lap", ["OPEN_WIDE"]),
            (None, "thm_loose", ["THM_LOOSE"]), (None, "(", []),
        ]:
            with self.subTest(topic=topic, words=words):
                self.assertEqual([c["id"] for c in query_graph.look_up(cards, topic, words)], expected)
        # An answered question leaves the open list, but not while the answer is unaudited.
        cards["OPEN_NARROW"].update(lifecycle="superseded", superseded_by="THM_NESTED")
        self.assertEqual(query_graph.validate(cards, set()), [])
        self.assertEqual([i for i, c in cards.items() if query_graph.is_open(c)], ["OPEN_WIDE"])
        self.assertEqual(query_graph.status_counts(cards), {"OPEN": 1, "OPEN (superseded)": 1, "AUDITED": 2})
        cards["THM_NESTED"]["status"] = "PROVED_UNAUDITED"
        self.assertEqual(query_graph.validate(cards, set()),
                         ["OPEN_NARROW: superseded by THM_NESTED, which is conditional"])
        cards["OPEN_WIDE"]["parent_wall"] = "OPEN_NARROW"
        self.assertTrue(any("parent_wall loop" in e for e in query_graph.validate(cards, set())))

    def test_lookup_output(self):
        claims = query_graph.load_claims()

        def query(*args, code=0):
            cmd = [sys.executable, "-OB", str(query_graph.DIR / "query_graph.py"), *args]
            proc = subprocess.run(cmd, capture_output=True, text=True)
            self.assertEqual(proc.returncode, code, proc.stderr)
            return proc.stdout

        # The start-up command must fit in one tool result and name every open flagship question.
        start = query("--summary", "--topics")
        self.assertLess(len(start), 10_000)
        for cid, card in claims.items():
            if card.get("open_tier") == "flagship":
                self.assertEqual(f"- {cid} " in start, query_graph.is_open(card))
        listed = query("--open")
        for cid, card in claims.items():
            if card["status"] == "OPEN":
                self.assertEqual(f"\n- {cid}: " in listed, query_graph.is_open(card))
        # A long lookup is shortened, says so, and can still list everything.
        for args in [("--topic", "OPEN_CASE1_ALL_CN"), ("--find", "cover")]:
            short, full = query(*args), query(*args, "--all")
            self.assertLess(len(short), 25_000)
            self.assertIn("older cards are left out", short)
            self.assertNotIn("left out", full)
            self.assertGreater(full.count("\n- "), short.count("\n- "))
        dead = query("--topic", "OPEN_CASE1_ALL_CN", "--killed")
        self.assertIn("FALSIFIED CLAIMS", dead)
        self.assertNotIn("THEOREMS", dead)
        self.assertIn("No card matches.", query("--find", "zzzz"))
        shown = query("--show", "THM_GAIN55", "BARRIER_W23B_ALLV_AMPLIFY")
        for cid in ("THM_GAIN55", "BARRIER_W23B_ALLV_AMPLIFY"):
            self.assertIn(json.dumps(claims[cid]["conclusion"], ensure_ascii=False), shown)
        query("--topic", "OPEN_MISSING", code=2)

    def test_lint_link_check(self):
        with patch.object(lint_repo.importlib.util, "find_spec", return_value=None):
            self.assertEqual(lint_repo.start_link_check(), (None, "install markdown-it-py==3.0.0"))
        with tempfile.TemporaryDirectory() as tmp, patch.object(lint_repo, "REPO_ROOT", Path(tmp)):
            self.assertEqual(lint_repo.start_link_check(), (None, "scripts/check_links.py is missing"))
            script = Path(tmp) / "scripts" / "check_links.py"
            script.parent.mkdir()
            script.write_text("raise SystemExit('broken link')")
            links, skipped = lint_repo.start_link_check()
            self.assertEqual((links.communicate()[0].strip(), links.returncode, skipped), ("broken link", 1, ""))

    def test_source_dependencies(self):
        base = dict(next(iter(query_graph.load_claims().values())), killed_by=[], depends_on=[])
        base.pop("superseded_by", None)
        base.pop("parent_wall", None)
        others = {i: dict(base, id=i, source="Self-contained.") for i in ("THM_A", "THM_B", "LEM_C")}

        def errors(source, deps=()):
            card = dict(base, id="THM_X", source=source, depends_on=list(deps))
            return query_graph.validate(dict(others, THM_X=card), set())

        for source, cited in [
            ("x.md Theorem 1 (interfaces with THM_B and LEM_C verified; uses THM_A).", ["THM_A"]),
            ("Uses THM_A, Conditioning.lean, THM_B, and Smith 2024 Thm 2.", ["THM_A", "THM_B"]),
            ("Step 5 reuses the proof of THM_A.", ["THM_A"]),
            ("Bound assuming THM_A/THM_B.", ["THM_A", "THM_B"]),
            ("This depends on THM_A and rests on LEM_C.", ["THM_A", "LEM_C"]),
            ("Repair via THM_A (audited Wave 9; see THM_B), LEM_C.", ["THM_A", "LEM_C"]),
            ("Using the audited THM_A, e.g. THM_B.", ["THM_A", "THM_B"]),
            ("Not only uses THM_A.", ["THM_A"]),
            ("THM_X relies on THM_A | Wave 9 audited THM_B.", ["THM_A"]),
        ]:
            with self.subTest(source=source):
                found = errors(source)
                self.assertEqual(len(found), len(cited), found)
                for cid, error in zip(cited, found):
                    self.assertIn(f"THM_X: source says the proof uses {cid},", error)
                self.assertEqual(errors(source, cited), [])
        for source in [
            "Interface with THM_A Step 6 verified.", "Uses only Fourier series; interfaces with THM_A.",
            "Refines THM_A.", "Supersedes THM_A.", "Contrasts with THM_A.", "Audited THM_A.",
            "Uses Fejer kernels, replaces THM_A.", "Uses Bessel (see THM_A).", "Extends THM_A.",
            "Removed spurious depends_on THM_A.", "No longer uses THM_A.", "Proved without using THM_A.",
            "native/blueprints/THM_A.md via native/blueprints/THM_B.md Step 2.", "Uses THM_UNKNOWN and THM_X.",
            "Uses compactness. THM_A gives a corollary.",
        ]:
            with self.subTest(source=source):
                self.assertEqual(errors(source), [])

        # Dropping an edge that a live source states must fail validation.
        claims, objects = query_graph.load_claims(), query_graph.load_object_ids()
        cid = "THM_POLYNOMIAL_HEIGHT_MAJORITY"
        for dep in ("THM_SHORT_SPAN_INPUT", "THM_TORUS_THIN", "THM_DISPLACEMENT"):
            deps = [d for d in claims[cid]["depends_on"] if d != dep]
            found = query_graph.validate(dict(claims, **{cid: dict(claims[cid], depends_on=deps)}), objects)
            self.assertEqual(found, [f"{cid}: source says the proof uses {dep}, missing from depends_on"])

    def test_literature(self):
        claims = query_graph.load_claims()
        card = claims["INPUT_SZEMEREDI"]
        query_graph.check_claim(card)
        self.assertEqual({i for i, c in claims.items() if c["status"] == "LITERATURE"},
                         {"INPUT_SZEMEREDI", "INPUT_FIVE_SPEEDS", "INPUT_KMY_VARIANCE", "INPUT_SIEGEL_WALFISZ"})
        self.assertIn("10.37236/1602", claims["INPUT_FIVE_SPEEDS"]["citation"])
        direct = claims["THM_W50A_BOUND_DIRECT"]
        self.assertIn("INPUT_FIVE_SPEEDS", direct["depends_on"])
        assurance = query_graph.compute_transitive_assurance(claims)
        for cid in ("THM_W50A_BOUND", "THM_W50A_BOUND_DIRECT"):
            self.assertEqual(assurance[cid], ("unconditional", []))
        reference = card["citation"]
        for change in [
            {"novelty": "new"}, {"depends_on": ["THM_GAIN55"]}, {"evidence_paths": ["STATE.md"]},
            {"kind": "barrier"}, {"citation": "https://arxiv.org/pdf/2604.23906#page=2"},
            {"citation": "Some preprint (2026), Theorem 1.3"}, {"source": "fixed-height/README.md Theorem 2"},
            {"source": "native/blueprints/x"}, {"source": f"Wave 9 audit. {reference}"},
            {"citation": f"{reference}, archive/legacy/grid-span"},
        ]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                query_graph.check_claim(dict(card, **change))
        for missing in ("novelty", "citation"):
            with self.assertRaises(ValueError):
                query_graph.check_claim({k: v for k, v in card.items() if k != missing})
        query_graph.check_claim(dict(card, citation="A. Author, Title, https://doi.org/10.1000/xyz123"))
        # A preprint input stays a blocker, and a literature input does not.
        user = dict(card, id="THM_X", status="AUDITED", depends_on=["INPUT_SZEMEREDI"])
        cards = {"INPUT_SZEMEREDI": card, "THM_X": user}
        self.assertEqual(query_graph.compute_transitive_assurance(cards)["THM_X"], ("unconditional", []))
        cards["INPUT_SZEMEREDI"] = dict(card, status="PROVED_UNAUDITED")
        self.assertEqual(query_graph.compute_transitive_assurance(cards)["THM_X"][0], "conditional")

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

    def test_ast_division(self):
        with tempfile.TemporaryDirectory() as tmp:
            def reasons(code, strict=False, wave="wave50a"):
                target = Path(tmp) / wave / "verify.py"
                target.parent.mkdir(exist_ok=True)
                target.write_text("from fractions import Fraction as F\n" + code)
                return [reason for _, reason in check_verifier_ast.violations(target, strict)]

            for code in ["1 / 2", "-1 / 2", "(1 + 2) / 3", "len(x) / 2", "x = 3\nint(x) / len(y)",
                         "from math import gcd\ngcd(4, 6) / 2", "x.numerator / x.denominator", "2 ** -3",
                         "import math\nmath.sqrt(2)", "import math as m\nm.log(2)", "from math import exp",
                         "import math\nf = math.sin", "from math import cos as c", "import math\nmath.pi",
                         "from math import *", "import oracle\noracle.math.sqrt(2)", "import numpy as np",
                         "from scipy.optimize import linprog", "import statistics", "from statistics import mean",
                         "import cmath", "x = 1j"]:
                with self.subTest(code=code):
                    self.assertEqual(len(reasons(code)), 1, reasons(code))
            for code in ["F(1, 2) / F(3, 4)", "F(1, 2) / 3", "3 / F(1, 2)", "x = F(1)\ny = x / 2\nz = y / x",
                         "def f(x: F, n) -> F:\n    return x / n\nf(F(1), 2) / 3", "x = F(1)\nx /= 2\nx / 5",
                         "7 // 2", "2 ** 3", "import math\nmath.isqrt(9) + math.gcd(4, 6) + math.comb(4, 2)",
                         "from pathlib import Path\nPath('a') / 'b'"]:
                with self.subTest(code=code):
                    self.assertEqual(reasons(code), [])
                    self.assertEqual(reasons(code, strict=True), [])
            # Unknown operands pass in old replays and fail in strict ones.
            for code in ["a / b", "x = g()\nx / 2", "x = F(1)\nx = g()\nx / 2", "for x in y:\n    x / 2",
                         "x = 3\nx /= 2", "def f(x):\n    return x / 2\nx = F(1)"]:
                with self.subTest(code=code):
                    self.assertEqual(reasons(code), [])
                    self.assertEqual(len(reasons(code, strict=True)), 1)
                    self.assertEqual(len(reasons(code, wave="wave51x")), 1)

    def test_ast_replays(self):
        cmd = [sys.executable, "-OB", str(query_graph.DIR / "check_verifier_ast.py"), "--replays"]
        proc = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("AST PASS:", proc.stdout)
        # Each exemption is still needed, and only the three original rules have any.
        checker = check_verifier_ast
        self.assertEqual(set(checker.LEGACY), {checker.ASSERT, checker.FLOAT_LITERAL, checker.FLOAT_CALL})
        for reason, entries in checker.LEGACY.items():
            for entry in entries:
                target = checker.REPLAYS / entry
                files = target.rglob("*.py") if target.is_dir() else [target]
                self.assertTrue(any(r == reason for f in files for _, r in checker.violations(f)), entry)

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

    def test_query_graph_dir_flag(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            shutil.copy2(query_graph.DIR / "claims.jsonl", t / "claims.jsonl")
            shutil.copy2(query_graph.DIR / "objects.yaml", t / "objects.yaml")
            cmd = [sys.executable, "-OB", str(query_graph.DIR / "query_graph.py"),
                   "--dir", str(t), "--validate"]
            proc = subprocess.run(cmd, capture_output=True, text=True, check=True)
            self.assertIn("DAG VALID:", proc.stdout)
            self.assertIn("invalid=0", proc.stdout)

    def test_result_multiplicity(self):
        for name in ("half-seven/check_half.py", "seven-quarter/check_four.py",
                     "seven-quarter/check_seven.py", "pair-spectrum/check_turnover.py"):
            required = verify_preprints.CHECKS[name][1]
            verify_preprints.check_output(name, "\n".join(required))
            with self.assertRaises(SystemExit):
                verify_preprints.check_output(name, "\n".join(dict.fromkeys(required)))

    def test_check_state_sync(self):
        real_root = query_graph.DIR.parent
        report = check_state_sync.run_checks(real_root)
        self.assertTrue(report["ok"], report["errors"])

        def make_fixture(tmp_path):
            (tmp_path / "native").mkdir()
            shutil.copy2(real_root / "native" / "claims.jsonl", tmp_path / "native" / "claims.jsonl")
            shutil.copy2(real_root / "STATE.md", tmp_path / "STATE.md")
            shutil.copy2(real_root / "HISTORY.md", tmp_path / "HISTORY.md")
            shutil.copy2(real_root / "README.md", tmp_path / "README.md")
            shutil.copy2(real_root / "native" / "Lean-claims.md", tmp_path / "native" / "Lean-claims.md")
            # Include sparse-omitted toolchain pins in fixtures without copying Lean sources.
            for doc in ("README.md", "STATE.md", "native/Lean-claims.md"):
                for link in check_state_sync.MD_LINK_RE.findall((tmp_path / doc).read_text()):
                    rel = check_state_sync._normalize_repo_path(link, doc)
                    if not rel:
                        continue
                    target = tmp_path / rel
                    if target.suffix:
                        target.parent.mkdir(parents=True, exist_ok=True)
                        target.touch()
                    else:
                        target.mkdir(parents=True, exist_ok=True)
                    if target.name == "lean" or target.name == "DoubleGap.lean":
                        pin = (tmp_path if target.is_file() else target) / "lean-toolchain"
                        pin.write_text(check_state_sync._read_repo_text(
                            real_root, pin.relative_to(tmp_path).as_posix(), []))

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_fixture(root)
            self.assertEqual(check_state_sync.run_checks(root)["errors"], [])
            live_claims = query_graph.load_claims()
            live_assurance = query_graph.compute_transitive_assurance(live_claims)
            dt = sum(1 for c in live_claims.values() if c["status"] == "DOUBLE_AUDITED")
            dc = sum(1 for cid, (eff, _) in live_assurance.items()
                     if live_claims[cid]["status"] == "DOUBLE_AUDITED" and eff == "conditional")
            at = sum(1 for c in live_claims.values() if c["status"] == "AUDITED")
            ac = sum(1 for cid, (eff, _) in live_assurance.items()
                     if live_claims[cid]["status"] == "AUDITED" and eff == "conditional")
            live_total = len(live_claims)
            live_dc = f"{dc} of {dt}"
            live_ac = f"{ac} of {at}"
            for name, token, replacement in [
                ("STATE.md", f"{live_total} claim cards", "claim cards"),
                ("STATE.md", live_dc, f"{dc - 1} of {dt}"),
                ("STATE.md", live_ac, f"{ac} of {at + 1}"),
                ("STATE.md", "## 4.", "### 4."),
                ("STATE.md", "## 8.", "## 8. LEM_UNKNOWN"),
                ("STATE.md", "| `THM_GAIN55` |", "| `THM_GAIN55` | extra |"),
                ("STATE.md", f"| {dt} |", f"| {dt + 1} |"),
                ("STATE.md", "## 8.", "### Waves 99A–99B\n\n## 8."),
                ("STATE.md", "## 8.", "### External Sprint 9\n\n## 8."),
                ("STATE.md", "- `OPEN_ADELIC_JOINING`:", "- Joining:"),
                ("HISTORY.md", "# History", "# History `THM_FAKE_999`"),
                ("README.md", "| Poisson pair", "| Poisson pair | extra |"),
                ("README.md", "| Problem |", "| Topic |"),
                ("native/Lean-claims.md", "## 2.", "### 2."),
                ("native/Lean-claims.md", "| `OddCubes`", "`OddCubes`"),
                ("native/Lean-claims.md", "v4.37.0", "v4.39.0"),
                ("native/Lean-claims.md", "../DoubleGap.lean", "../Missing.lean"),
                ("native/Lean-claims.md", "All 10", "All 11"),
            ]:
                path = root / name
                original = path.read_text()
                with self.subTest(token=token):
                    self.assertIn(token, original)
                    path.write_text(original.replace(token, replacement, 1))
                    self.assertFalse(check_state_sync.run_checks(root)["ok"])
                path.write_text(original)

        # (a) Wrong claim count in STATE.md
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            make_fixture(t)
            state = t / "STATE.md"
            state.write_text(state.read_text(encoding="utf-8").replace(f"{live_total} claim cards", "999 claim cards"),
                             encoding="utf-8")
            res = check_state_sync.run_checks(t)
            self.assertFalse(res["ok"])
            self.assertTrue(any("total claims count 999" in e for e in res["errors"]), res["errors"])

        # (b) Nonexistent claim ID THM_FAKE_999 in STATE.md
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            make_fixture(t)
            state = t / "STATE.md"
            state.write_text(state.read_text(encoding="utf-8") + "\nSee `THM_FAKE_999`.\n",
                             encoding="utf-8")
            res = check_state_sync.run_checks(t)
            self.assertFalse(res["ok"])
            self.assertTrue(any("THM_FAKE_999" in e for e in res["errors"]), res["errors"])

        # (c) README.md labeling 0.53565/k as bare **Audited**
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            make_fixture(t)
            readme = t / "README.md"
            old_cell = "**Conditional / Unaudited draft** (depends on DRAFT_REPLAYED gain71; see [STATE.md](STATE.md))"
            readme.write_text(readme.read_text(encoding="utf-8").replace(old_cell, "**Audited**"),
                              encoding="utf-8")
            res = check_state_sync.run_checks(t)
            self.assertFalse(res["ok"])
            self.assertTrue(any("overclaim risk" in e and "0.53565" in e for e in res["errors"]), res["errors"])

        # (d) Missing LEAN_VERIFIED card in native/Lean-claims.md
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            make_fixture(t)
            lean_doc = t / "native" / "Lean-claims.md"
            lines = [ln for ln in lean_doc.read_text(encoding="utf-8").splitlines()
                     if not ln.startswith("| `THM_TWO_GRIDS` |")]
            lean_doc.write_text("\n".join(lines) + "\n", encoding="utf-8")
            res = check_state_sync.run_checks(t)
            self.assertFalse(res["ok"])
            self.assertTrue(any("missing LEAN_VERIFIED claim `THM_TWO_GRIDS`" in e for e in res["errors"]),
                            res["errors"])

    def test_overclaim_labels(self):
        claims = {"LEM_NEW": {"status": "AUDITED"}, "THM_NEW": {"status": "DRAFT_OTHER"}}
        assurance = {"LEM_NEW": ("conditional", [])}
        for label in ("DRAFT_NEW", "PROVED_UNAUDITED", "conditional", "LEM_NEW", "THM_NEW"):
            for verdict, valid in (("Audited", False), ("Not conditional", False),
                                   ("[Audited](draft)", False), ("Conditional", True),
                                   ("Unaudited draft", True)):
                errors = []
                check_state_sync._check_readme_overclaim(
                    f"## Best Current Verified\n| Bound | {label} | {verdict} |",
                    claims, assurance, errors)
                self.assertEqual(not errors, valid, (label, verdict, errors))

    def test_manifest_shape_and_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertFalse(reproduce_all.verify_manifests(root)["ok"])
            wave = root / "w"
            wave.mkdir()
            path = wave / "manifest.json"
            self.assertFalse(reproduce_all.verify_manifests(root)["ok"])
            payload = wave / "x"
            payload.write_bytes(b"")
            digest = hashlib.sha256(b"").hexdigest()
            def manifest(files):
                return json.dumps({"wave_id": "w", "files": files}).encode()
            good = manifest({"x": digest})
            for raw in (b"", b"\xff", b"{", b"[]", manifest({}), manifest({"x": digest+"\n"}),
                        manifest({"./x": digest}), manifest({"../x": digest}), manifest({"x"*512: digest}),
                        good.replace(b'"x":', b'"x":"bad","x":'), good.replace(b'"w"', b'"z"')):
                path.write_bytes(raw)
                self.assertFalse(reproduce_all.verify_manifests(root)["ok"], raw)
            path.write_bytes(good)
            extra = wave / "extra"
            extra.touch()
            self.assertFalse(reproduce_all.verify_manifests(root)["ok"])
            extra.unlink()
            outside = root / "outside"
            payload.rename(outside)
            payload.symlink_to(outside)
            self.assertFalse(reproduce_all.verify_manifests(root)["ok"])
            payload.unlink()
            outside.rename(payload)
            path.rename(outside)
            path.symlink_to(outside)
            self.assertFalse(reproduce_all.verify_manifests(root)["ok"])

    @unittest.skipUnless(os.name == "posix", "POSIX process groups")
    def test_wave_isolation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            wave = root / "w"
            wave.mkdir()
            script = wave / "reproduce.sh"
            log = root / "log"
            script.write_text('set -eu\ntest "$PYTHONDONTWRITEBYTECODE" = 1\n'
                              f'pwd > "{log}"\ntest ! -L ../native\ntest -f ../native/oracle.py\n')
            for invalid in ("../w", "w\n", "", "/w"):
                self.assertFalse(reproduce_all.run_wave(invalid, root)["ok"])
            self.assertTrue(reproduce_all.run_from_scratch(root)["ok"])
            self.assertFalse(Path(log.read_text().strip()).exists())
            (root / "alias").symlink_to(wave)
            self.assertFalse(reproduce_all.run_wave("alias", root)["ok"])
            (wave / "link").symlink_to(log)
            self.assertFalse(reproduce_all.run_wave("w", root)["ok"])

    @unittest.skipIf(FAST or os.name != "posix", "extended process group cleanup")
    def test_wave_timeout(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            wave = root / "w"
            wave.mkdir()
            script = wave / "reproduce.sh"
            log = root / "log"
            script.write_text(f'(sleep 2; echo leaked > "{log}") & wait\n')
            self.assertIn("timeout", reproduce_all.run_wave("w", root, timeout=1)["error"])
            time.sleep(2)
            self.assertFalse(log.exists())

    def test_reproduce_manifests(self):
        real_res = reproduce_all.verify_manifests()
        self.assertTrue(real_res["ok"], real_res["errors"])
        self.assertGreaterEqual(real_res["dirs"], 50)

        with tempfile.TemporaryDirectory() as tmp:
            wave = Path(tmp) / "wave_test"
            wave.mkdir()
            data_file = wave / "verify.py"
            data_file.write_text("print('ok')\n", encoding="utf-8")
            digest = hashlib.sha256(data_file.read_bytes()).hexdigest()
            manifest = wave / "manifest.json"
            manifest.write_text(json.dumps({"wave_id": "wave_test", "files": {"verify.py": digest}}),
                                encoding="utf-8")
            self.assertTrue(reproduce_all.verify_manifests(Path(tmp))["ok"])

            # Tampered file (SHA256 mismatch)
            data_file.write_text("print('tampered')\n", encoding="utf-8")
            bad = reproduce_all.verify_manifests(Path(tmp))
            self.assertFalse(bad["ok"])
            self.assertTrue(any("sha256 mismatch" in e for e in bad["errors"]), bad["errors"])

            # Missing file
            data_file.unlink()
            missing = reproduce_all.verify_manifests(Path(tmp))
            self.assertFalse(missing["ok"])
            self.assertTrue(any("missing file" in e for e in missing["errors"]), missing["errors"])

    def test_new_scripts_ast_gate(self):
        cmd = [
            sys.executable, "-OB", str(query_graph.DIR / "check_verifier_ast.py"),
            str(query_graph.DIR / "check_state_sync.py"),
            str(query_graph.DIR / "reproduce_all.py"),
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)


if __name__ == "__main__":
    if FAST:
        sys.argv.remove("--fast")
    unittest.main()
