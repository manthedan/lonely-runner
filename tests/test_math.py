"""Exercise the same scanner through both CLI modes and over bounded documents."""
import itertools
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import lint_math as lint


class Markdown(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.file = Path(tmp.name) / "input.md"

    def cli(self, option):
        return subprocess.run([sys.executable, lint.__file__, option, self.file],
                              capture_output=True, text=True, check=False)

    def test_round_trip(self):
        # Cross every pair of block boundaries, including fence-looking code.
        pieces = [
            ("$x$", "$`x`$"),
            ("| $a$ | `$b$` |", "| $`a`$ | `$b$` |"),
            ("$$\n  x  .\n$$", "```math\nx.\n```"),
            (r"$` {\rm A} `$", r"$`\mathrm{A}`$"),
            (r"$\frac{\rm x}{y}$", r"$`\frac{\mathrm{x}}{y}`$"),
        ]
        for code in ("> ```sh\n> $x$\n> ```", "~~~sh\n$x$\n~~~", "````md\n```math\n$x$\n```\n````",
                     "`` $x$ ` $y$ ``", "    echo $x$", "    ```math\n    x\n    ```", "```sh\n$$\n$$\n```"):
            pieces.append((code, code))
        for pair in itertools.product(pieces, repeat=2):
            src, dst = ("\n\n".join(col) for col in zip(*pair))
            with self.subTest(src=src):
                self.assertEqual(lint.fix_markdown(src), dst)
                self.assertEqual(lint.fix_markdown(dst), dst)
                self.file.write_text(dst)
                self.assertEqual(lint.lint_file(self.file)[0], [])

    def test_idempotent(self):
        for items in itertools.product(("$x$", "$`x`$", "$", "`", " ", "\n", "$$", "` $x$`"), repeat=4):
            src = "".join(items)
            once = lint.fix_markdown(src)
            self.assertEqual(lint.fix_markdown(once), once, src)

    def test_fix_cli(self):
        original = b"```bash\r\n$x$\r\n```\r\n$y$\r\n```math\r\n  z"
        self.file.write_bytes(original)
        for _ in range(2):
            run = self.cli("--fix")
            self.assertEqual(run.returncode, 1)
            self.assertIn("unclosed fenced code block", run.stderr)
            self.assertEqual(self.file.read_bytes(), original.replace(b"$y$", b"$`y`$"))

    def test_empty_directory(self):
        self.file.mkdir()
        run = self.cli("--check")
        self.assertEqual(run.returncode, 2)
        self.assertIn("No Markdown files found", run.stderr)

    def test_empty_validation(self):
        self.file.write_text("Plain text")
        run = self.cli("--mathjax")
        self.assertEqual(run.returncode, 2)
        self.assertIn("no math expressions", run.stderr)
        with patch.object(lint, "render_github_markdown", return_value="  \n"):
            self.assertIn("empty HTML", lint.validate_github_api([self.file])[0])
            self.file.write_text("")
            self.assertEqual(lint.validate_github_api([self.file]), [])

    def test_github_paces_starts_and_stops_on_rate_limit(self):
        self.file.write_text("test")
        limit = lint.urllib.error.HTTPError(
            "https://api.github.com/markdown", 403, "Forbidden", {"Retry-After": "30"}, None
        )
        with (patch.object(lint, "render_github_markdown",
                           side_effect=["first", "second", limit]) as render,
              patch.object(lint.time, "monotonic",
                           side_effect=[2, 2, 2.125, 2.5, 4, 4]),
              patch.object(lint.time, "sleep") as delay):
            issues = lint.validate_github_api([self.file] * 4)
        delay.assert_called_once_with(0.375)
        self.assertEqual(render.call_count, 3)
        self.assertIn("HTTP Error 403", issues[0])
        self.assertIn("Retry-After: 30", issues[1])

    def test_check_cli(self):
        violations = [
            ("$``$", "empty inline math"),
            ("```math\n```", "blank line inside"),
            ("$x$", "unprotected"),
            ("$$x$$", "use fenced"),
            (" ```math\nx\n ```", "unindented ```math"),
            ("```math\nx\n ```", "unindented closing"),
            ("a\n```math\nx\n```", "blank line before"),
            ("```math\nx\n```\nb", "blank line after"),
            ("```math\nx\n\ny\n```", "blank line inside"),
            ("```math\nx  .\n```", "unformatted"),
            ("```math\nx   \\tag{1}\n```", "unformatted"),
            ("```math\n  x\n```", "unformatted"),
            ("$` x`$", "leading/trailing"),
            (r"$`{\rm x_{1}}`$", "deprecated TeX"),
            (r"$`\bf x`$", "deprecated TeX"),
            (r"$`x}`$", "unmatched closing"),
            (r"$`{x`$", "unclosed brace"),
            (r"$`\right)\left(`$", "unbalanced \\left"),
            (r"$`\begin{a}\end{b}`$", "mismatched"),
            (r"$`\begin{a}`$", "unclosed \\begin"),
            (r"$`\tag{1}`$ $`\tag{1}`$", "duplicate \\tag"),
            ("| $`a|b`$ |", "literal '|'"),
            ("a | b\n--- | ---\nc | $`a|b`$", "literal '|'"),
            ("```math\nx", "unclosed fenced"),
        ]
        for src, issue in violations:
            with self.subTest(src=src):
                self.file.write_text(src)
                issues, _ = lint.lint_file(self.file)
                self.assertIn(issue, "\n".join(issues))
        self.file.write_text("\n\n".join(src for src, _ in violations))
        run = self.cli("--check")
        self.assertEqual(run.returncode, 1)
        self.assertIn("unclosed fenced", run.stderr)
