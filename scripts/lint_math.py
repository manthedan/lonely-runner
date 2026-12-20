#!/usr/bin/env python3
"""Lint and format GitHub Flavored Markdown LaTeX across the repository.

Checks:
  - Protected inline math ($`...`$) and unindented fenced display math (```math)
  - Blank lines around ```math blocks
  - Clean indentation, \\tag spacing, and trailing punctuation inside ```math blocks
  - Deprecated TeX font switches ({\\rm ...}, {\\bf ...}, ...)
  - Literal '|' inside math in Markdown tables
  - Balanced braces, \\left/\\right, \\begin/\\end, and unique \\tag values per file
  - Optional MathJax v3 (base + ams) validation (--mathjax)
  - Optional GitHub Markdown API rendering verification (--github-api)
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
from collections import Counter
from pathlib import Path

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", ".lake", "node_modules", ".venv", "__pycache__"}

DEPRECATED_FONT_MAP = {
    "rm": "mathrm",
    "bf": "mathbf",
    "it": "mathit",
    "tt": "mathtt",
    "sf": "mathsf",
    "cal": "mathcal",
}

DEPRECATED_FONT_RE = re.compile(
    r"(?<!\\)\{\\(rm|bf|it|tt|sf|cal)(?![a-zA-Z])\s*([^{}]+?)\s*\}"
)


def discover_markdown_files(paths: list[str]) -> list[Path]:
    files = set()
    for path in map(Path, paths or [ROOT]):
        if path.is_dir():
            files.update(
                f for f in path.rglob("*.md")
                if not SKIP_DIRS.intersection(f.relative_to(path).parts)
            )
        else:
            files.add(path)
    return sorted(files)


def relpath(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(ROOT))
    except ValueError:
        return str(path)


def replace_deprecated_fonts(expr: str, *, inline: bool = False) -> str:
    def _sub(match: re.Match[str]) -> str:
        cmd = DEPRECATED_FONT_MAP[match.group(1)]
        inner = match.group(2)
        updated = f"\\{cmd}{{{inner}}}"
        # Braces may supply an argument to a macro on this or the previous line.
        if inline and match.span() == (0, len(expr)):
            return updated
        return "{" + updated + "}"

    prev = None
    cur = expr
    while cur != prev:
        prev = cur
        cur = DEPRECATED_FONT_RE.sub(_sub, cur)
    return cur


def clean_math_block(body: str) -> str:
    cleaned = []
    for raw_line in body.split("\n"):
        line = replace_deprecated_fonts(raw_line.rstrip())
        line = re.sub(r"[ \t]{2,}(\\tag\{)", r" \1", line)
        line = re.sub(r"([^\\&\s]) +([.,])(?=(?: \\tag\{[^}]+\})?$)", r"\1\2", line)
        line = re.sub(r"([^\\&\s]) +([.,])(\}(?: \\tag\{[^}]+\})?$)", r"\1\2\3", line)
        cleaned.append(line)

    has_env = any(re.search(r"\\begin\{(aligned|cases|array)\}", line) for line in cleaned)
    out: list[str] = []
    if has_env:
        depth = 0
        for idx, line in enumerate(cleaned):
            s = line.lstrip()
            if not s:
                out.append("")
                continue
            starts_end = bool(re.match(r"^\\end\{(aligned|cases|array)\}", s))
            if starts_end:
                depth = max(0, depth - 1)
            indent = "  " * depth
            if depth > 0 and not starts_end and not s.startswith(r"\begin{") and idx > 0:
                prev = cleaned[idx - 1].strip()
                if (
                    prev
                    and not prev.endswith(r"\\")
                    and not prev.endswith(r"\\[0pt]")
                    and not prev.endswith(r"\hline")
                    and not re.search(
                        r"\\begin\{(aligned|cases|array)\}(\{[^}]*\})?$", prev
                    )
                    and "&" not in s
                    and not s.startswith(r"\end{")
                ):
                    indent = "  " * (depth + 1)
            s = re.sub(r"(\\quad|\\qquad) {2,}", r"\1 ", s)
            out.append(indent + s)
            n_beg = len(re.findall(r"\\begin\{(aligned|cases|array)\}", s))
            n_end = len(re.findall(r"\\end\{(aligned|cases|array)\}", s))
            if starts_end:
                depth = max(0, depth + n_beg - (n_end - 1))
            else:
                depth = max(0, depth + n_beg - n_end)
    else:
        for idx, line in enumerate(cleaned):
            s = line.lstrip()
            if not s:
                out.append("")
                continue
            if idx == 0:
                indent = ""
            else:
                prev = cleaned[idx - 1].strip()
                is_boxed_inner = cleaned[0].lstrip().startswith(r"\boxed{")
                starts_cont = bool(
                    re.match(
                        r"^(=|\\le|\\ge|<|>|\\ll|\\gg|\\sim|\\to|\\longrightarrow|"
                        r"\\qquad|\\quad|\\left|\\sup|\\lim|\\frac|\+|-)",
                        s,
                    )
                )
                prev_incomplete = bool(
                    re.search(
                        r"(=|\\le|\\ge|<|>|\+|-|\\left\([^)]*|\\left\[[^\]]*|"
                        r"\\boxed\{\\displaystyle|\\substack\{[^}]*\})$",
                        prev,
                    )
                )
                indent = "  " if (is_boxed_inner or starts_cont or prev_incomplete) else ""
                if s.startswith(r"\right"):
                    indent = ""
            out.append(indent + s)
    return "\n".join(out)


def check_tex_syntax(expr: str) -> list[str]:
    errors: list[str] = []
    depth = 0
    escaped = False
    for ch in expr:
        if escaped:
            escaped = False
            continue
        if ch == "\\":
            escaped = True
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth < 0:
                errors.append("unmatched closing brace '}'")
                break
    if depth > 0:
        errors.append(f"unclosed brace(s) ({depth} unclosed '{{')")

    # Count in order, ignoring pairs of backslashes (TeX row breaks).
    commands = expr.replace(r"\\", " ")
    n_left = n_right = 0
    for command in re.findall(r"\\(left|right)(?![a-zA-Z])", commands):
        if command == "left":
            n_left += 1
        else:
            n_right += 1
            if n_right > n_left:
                break
    if n_left != n_right:
        errors.append(f"unbalanced \\left ({n_left}) and \\right ({n_right})")

    stack: list[str] = []
    for kind, env in re.findall(r"\\(begin|end)\s*\{([^}]+)\}", commands):
        if kind == "begin":
            stack.append(env)
        else:
            if not stack or stack[-1] != env:
                errors.append(f"mismatched \\end{{{env}}}")
                break
            stack.pop()
    if stack:
        errors.append(f"unclosed \\begin{{{stack[-1]}}}")

    if re.search(r"(?<!\\)\$", commands):
        errors.append("unescaped '$' inside math expression")

    return errors


INLINE = re.compile(r"(?<!\\)\$`.*?`\$|(?<!`)(`+)(?!`).*?(?<!`)\1(?!`)")
FONT_SWITCH = re.compile(r"(?<!\\)\\(?:rm|bf|it|tt|sf|cal)(?![a-zA-Z])")
FENCE = re.compile(r"^((?: {0,3}>)* {0,3})(`{3,}|~{3,})(.*)$")


def blocks(lines: list[str]):
    """Yield half-open line ranges. Only a matching fence can end a block."""
    code_lines = None
    i = 0
    while i < len(lines):
        match = FENCE.match(lines[i])
        if match:
            marker = match[2]
            depth = match[1].count(">")
            for j in range(i + 1, len(lines)):
                close = FENCE.match(lines[j])
                if (close and close[1].count(">") == depth
                        and close[2].startswith(marker) and not close[3].strip()):
                    kind = "math" if not depth and match[3].strip() == "math" else "code"
                    yield kind, i, j + 1
                    i = j + 1
                    break
            else:
                yield "unclosed", i, len(lines)
                return
        elif lines[i].startswith(("    ", "\t")):
            # Four spaces can also be prose inside a list or a paragraph.
            if code_lines is None:
                code_lines = {
                    n for token in MarkdownIt().parse("\n".join(lines))
                    if token.type in ("code_block", "fence") and token.map
                    for n in range(*token.map)
                }
            yield "code" if i in code_lines else "text", i, i + 1
            i += 1
        elif lines[i].strip() == "$$":
            j = i + 1
            while j < len(lines) and not FENCE.match(lines[j]):
                if lines[j].strip() == "$$":
                    yield "raw", i, j + 1
                    i = j + 1
                    break
                j += 1
            else:
                yield "text", i, i + 1
                i += 1
        else:
            yield "text", i, i + 1
            i += 1


def fix_inline_line(line: str) -> str:
    # Protect existing $`...`$ and inline code spans while fixing raw $...$
    tokens: list[tuple[str, str]] = []
    pos = 0
    for m in INLINE.finditer(line):
        if m.start() > pos:
            tokens.append(("text", line[pos : m.start()]))
        tok = m.group(0)
        if tok.startswith("$`") and tok.endswith("`$"):
            inner = replace_deprecated_fonts(tok[2:-2].strip(), inline=True)
            tokens.append(("math", f"$`{inner}`$"))
        else:
            tokens.append(("code", tok))
        pos = m.end()
    if pos < len(line):
        tokens.append(("text", line[pos:]))

    if any("`" in value for kind, value in tokens if kind == "text"):
        return line

    raw_inline_re = re.compile(r"(?<!\\)(?<!\$)\$(?!\$|\s)([^$\n]+?)(?<!\s)(?<!\\)\$(?!\$)")
    out_parts: list[str] = []
    for kind, chunk in tokens:
        if kind == "text":
            chunk = raw_inline_re.sub(
                lambda m: f"$`{replace_deprecated_fonts(m.group(1), inline=True)}`$", chunk
            )
        out_parts.append(chunk)
    return "".join(out_parts)


def fix_markdown(text: str) -> str:
    updated = format_once(text)
    # Ambiguous adjacent delimiters can change tokenization after wrapping.
    # Leave these for --check instead of making a different edit on each run.
    if updated != text and format_once(updated) != updated:
        return text
    return updated


def format_once(text: str) -> str:
    # Keep the source line endings, including the final newline. Leave mixed
    # files alone rather than silently rewriting unrelated code or tables.
    nl = "\r\n" if "\r\n" in text else "\n"
    if "\r" in text.replace(nl, "") or "\n" in text.replace(nl, ""):
        return text
    lines = text.removesuffix(nl).split(nl)
    out: list[str] = []
    for kind, start, end in blocks(lines):
        if kind == "text":
            out.append(fix_inline_line(lines[start]))
        elif kind in ("math", "raw"):
            if out and out[-1].strip():
                out.append("")
            # Preserve long delimiters so embedded shorter runs stay inside.
            marker = "```" if kind == "raw" else FENCE.match(lines[start])[2]
            out.append(marker + "math")
            body = "\n".join(lines[start + 1:end - 1])
            if end > start + 2:
                out.extend(clean_math_block(body).split("\n"))
            out.append(marker)
            if end < len(lines) and lines[end].strip():
                out.append("")
        else:
            out.extend(lines[start:end])
    return nl.join(out) + (nl if text.endswith(nl) else "")


def lint_file(path: Path) -> tuple[list[str], list[tuple[str, str, int, str]]]:
    """Return issues and (relpath, kind, line_number, tex_body) entries."""
    rp = relpath(path)
    lines = path.read_text(encoding="utf-8").splitlines()
    issues: list[str] = []
    math_items: list[tuple[str, str, int, str]] = []
    tags: list[tuple[str, int]] = []

    def record(kind, i, body):
        for err in check_tex_syntax(body):
            issues.append(f"{rp}:{i}: {err} in {kind} math")
        for tag in re.findall(r"\\tag\s*\{([^}]+)\}", body):
            tags.append((tag.strip(), i))
        math_items.append((rp, kind, i, body))

    in_table = False
    for kind, start, end in blocks(lines):
        i, line = start + 1, lines[start]
        if kind != "text" or "|" not in line:
            in_table = False
        if kind == "unclosed":
            issues.append(f"{rp}:{i}: unclosed fenced code block")
            continue
        if kind == "code":
            continue
        if kind == "raw":
            issues.append(f"{rp}:{i}: use fenced ```math block instead of $$")
            continue
        if kind == "math":
            if line.rstrip() != "```math":
                issues.append(f"{rp}:{i}: expected unindented ```math block")
            if start and lines[start - 1].strip():
                issues.append(f"{rp}:{i}: missing blank line before ```math block")
            if lines[end - 1].rstrip() != "```":
                issues.append(f"{rp}:{end}: expected unindented closing ``` for math block")
            if end < len(lines) and lines[end].strip():
                issues.append(f"{rp}:{end}: missing blank line after ```math block")
            buf = lines[i:end - 1]
            body = "\n".join(buf)
            if not buf or any(not part.strip() for part in buf):
                issues.append(f"{rp}:{i}: blank line inside ```math block")
            if FONT_SWITCH.search(body):
                issues.append(f"{rp}:{i}: deprecated TeX font switch inside ```math block")
            if clean_math_block(body) != body:
                issues.append(f"{rp}:{i}: unformatted ```math block (run scripts/lint_math.py --fix)")
            record("display", i, body)
            continue

        stripped = INLINE.sub(" ", line)
        if "$$" in stripped:
            issues.append(f"{rp}:{i}: use fenced ```math block instead of $$")
        if "$`" in stripped or "`$" in stripped:
            issues.append(f"{rp}:{i}: unbalanced inline math delimiters")
        if re.search(r"(?<!\\)\$", stripped):
            issues.append(f"{rp}:{i}: unprotected '$' outside $`...`$ inline math")

        # GFM permits omission of the outer pipes.
        if "|" in stripped and i < len(lines) and re.fullmatch(
            r"\s*\|?\s*:?-+:?\s*(?:\|\s*:?-+:?\s*)+\|?\s*", lines[i]
        ):
            in_table = True
        is_table = in_table or line.strip().startswith("|") and line.strip().endswith("|")
        for token in INLINE.finditer(line):
            if not token[0].startswith("$"):
                continue
            inner = token[0][2:-2]
            if not inner:
                issues.append(f"{rp}:{i}: empty inline math")
            if inner != inner.strip():
                issues.append(f"{rp}:{i}: leading/trailing space in inline math {token[0]!r}")
            if "`" in inner:
                issues.append(f"{rp}:{i}: backtick inside inline math {token[0]!r}")
            if is_table and "|" in inner:
                issues.append(f"{rp}:{i}: literal '|' inside table math {token[0]!r} (use \\mid or \\vert)")
            if FONT_SWITCH.search(inner):
                issues.append(f"{rp}:{i}: deprecated TeX font switch in inline math {token[0]!r}")
            record("inline", i, inner)

    counts = Counter(tag for tag, _ in tags)
    for tag, count in counts.items():
        if count > 1:
            lns = ", ".join(str(ln) for t, ln in tags if t == tag)
            issues.append(f"{rp}: duplicate \\tag{{{tag}}} at lines {lns}")

    return issues, math_items


def validate_mathjax(math_items: list[tuple[str, str, int, str]]) -> list[str]:
    node = shutil.which("node")
    if not node:
        return ["mathjax check requested, but 'node' is not on PATH"]

    js = r"""
const fs = require('fs');
const { mathjax } = require('mathjax-full/js/mathjax.js');
const { TeX } = require('mathjax-full/js/input/tex.js');
const { SVG } = require('mathjax-full/js/output/svg.js');
const { liteAdaptor } = require('mathjax-full/js/adaptors/liteAdaptor.js');
const { RegisterHTMLHandler } = require('mathjax-full/js/handlers/html.js');
require('mathjax-full/js/input/tex/base/BaseConfiguration.js');
require('mathjax-full/js/input/tex/ams/AmsConfiguration.js');

const adaptor = liteAdaptor();
RegisterHTMLHandler(adaptor);
const tex = new TeX({
  packages: ['base', 'ams'],
  formatError: (jax, err) => { throw err; },
});
const svg = new SVG({ fontCache: 'none' });
const doc = mathjax.document('', { InputJax: tex, OutputJax: svg });

const items = JSON.parse(fs.readFileSync(0, 'utf8'));
const errors = [];
for (const [file, kind, line, body] of items) {
  try {
    doc.convert(body, { display: kind === 'display' });
  } catch (e) {
    errors.push(`${file}:${line}: MathJax (${kind}): ${e.message || String(e)}`);
  }
}
process.stdout.write(JSON.stringify(errors));
"""
    proc = subprocess.run(
        [node, "-e", js],
        input=json.dumps(math_items),
        text=True,
        capture_output=True,
        check=False,
    )
    if proc.returncode != 0:
        return [
            "MathJax validation failed to run (install mathjax-full and set NODE_PATH if needed):\n"
            + proc.stderr.strip()
        ]
    return json.loads(proc.stdout)


def render_github_markdown(text: str, token: str | None) -> str:
    payload = json.dumps({"text": text, "mode": "gfm"}).encode("utf-8")
    if token:
        req = urllib.request.Request(
            "https://api.github.com/markdown",
            data=payload,
            headers={
                "Accept": "application/vnd.github+json",
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
                "User-Agent": "lonely-runner-lint-math",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.read().decode("utf-8")
    gh = shutil.which("gh")
    if not gh:
        raise RuntimeError(
            "GitHub API check requires GITHUB_TOKEN or an authenticated 'gh' CLI"
        )
    proc = subprocess.run(
        [gh, "api", "/markdown", "--input", "-"],
        input=payload.decode("utf-8"),
        text=True,
        capture_output=True,
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip() or "gh api /markdown failed")
    return proc.stdout


def validate_github_api(files: list[Path]) -> list[str]:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    issues: list[str] = []
    # A full run has thousands of pages. Budget 900 starts/hour in CI.
    interval = 4.0 if len(files) > 900 and os.environ.get("GITHUB_ACTIONS") else 0.5
    next_start = 0.0
    for path in files:
        rp = relpath(path)
        text = path.read_text(encoding="utf-8")
        remaining = next_start - time.monotonic()
        if remaining > 0:
            time.sleep(remaining)
        next_start = time.monotonic() + interval
        try:
            rendered = render_github_markdown(text, token)
        except urllib.error.HTTPError as exc:
            issues.append(f"{rp}: GitHub API render failed: {exc}")
            if exc.code in (403, 429):
                issues.append(
                    "Stopping API checks. "
                    f"Retry-After: {exc.headers.get('Retry-After', 'unspecified')}, "
                    f"rate limit remaining: {exc.headers.get('X-RateLimit-Remaining', 'unknown')}"
                )
                break
            continue
        except (urllib.error.URLError, RuntimeError) as exc:
            issues.append(f"{rp}: GitHub API render failed: {exc}")
            continue
        if text.strip() and not rendered.strip():
            issues.append(f"{rp}: GitHub returned empty HTML")
            continue
        pre_math = re.findall(r'<pre lang="math"[^>]*>', rendered)
        if pre_math:
            issues.append(
                f"{rp}: GitHub rendered {len(pre_math)} ```math block(s) as raw <pre lang=\"math\">"
            )
        no_math = re.sub(r"<math-renderer[^>]*>.*?</math-renderer>", "", rendered, flags=re.DOTALL)
        if re.search(r"\$<code>|</code>\$", no_math):
            issues.append(f"{rp}: GitHub failed to parse $`...`$ inline math (saw $<code>)")
        no_code = re.sub(r"<pre[^>]*>.*?</pre>", "", no_math, flags=re.DOTALL)
        no_code = re.sub(r"<code[^>]*>.*?</code>", "", no_code, flags=re.DOTALL)
        plain = html.unescape(re.sub(r"<[^>]+>", "", no_code))
        if "$" in plain:
            issues.append(f"{rp}: GitHub rendered output has stray '$' outside math/code")
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--check",
        action="store_true",
        help="report issues without modifying files (default)",
    )
    mode.add_argument(
        "--fix",
        action="store_true",
        help="auto-fix formatting issues in place before checking",
    )
    parser.add_argument(
        "--mathjax",
        action="store_true",
        help="validate every math expression with MathJax v3 (base + ams)",
    )
    parser.add_argument(
        "--github-api",
        action="store_true",
        help="verify rendering via GitHub's /markdown API (uses GITHUB_TOKEN or gh)",
    )
    parser.add_argument(
        "paths",
        nargs="*",
        help="optional Markdown files or directories (defaults to all repo .md files)",
    )
    args = parser.parse_args()

    files = discover_markdown_files(args.paths)
    if not files:
        parser.error("No Markdown files found")
    if args.fix:
        fixed = 0
        for path in files:
            orig = path.read_bytes().decode("utf-8")
            updated = fix_markdown(orig)
            if updated != orig:
                path.write_bytes(updated.encode("utf-8"))
                print(f"Fixed {relpath(path)}")
                fixed += 1
        if fixed:
            print(f"Auto-fixed {fixed} file(s).")

    all_issues: list[str] = []
    all_math: list[tuple[str, str, int, str]] = []
    for path in files:
        file_issues, math_items = lint_file(path)
        all_issues.extend(file_issues)
        all_math.extend(math_items)

    if args.mathjax:
        if not all_math:
            parser.error("no math expressions to validate with MathJax")
        all_issues.extend(validate_mathjax(all_math))

    if args.github_api:
        all_issues.extend(validate_github_api(files))

    if all_issues:
        for issue in all_issues:
            print(f"ERROR: {issue}", file=sys.stderr)
        print(
            f"\nFound {len(all_issues)} issue(s) across {len(files)} Markdown file(s).",
            file=sys.stderr,
        )
        return 1

    extras = []
    if args.mathjax:
        extras.append("MathJax base+ams")
    if args.github_api:
        extras.append("GitHub API")
    suffix = f" ({', '.join(extras)})" if extras else ""
    print(
        f"Verified {len(files)} Markdown files and {len(all_math)} math expressions{suffix}."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
