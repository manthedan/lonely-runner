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
import urllib.error
import urllib.request
from collections import Counter
from pathlib import Path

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
    r"\{\\(rm|bf|it|tt|sf|cal)(?![a-zA-Z])\s*([^{}]+?)\s*\}"
)


def discover_markdown_files(paths: list[str]) -> list[Path]:
    if paths:
        result: list[Path] = []
        for raw in paths:
            p = Path(raw)
            if p.is_dir():
                result.extend(
                    sorted(
                        f
                        for f in p.rglob("*.md")
                        if not any(part in SKIP_DIRS for part in f.parts)
                    )
                )
            else:
                result.append(p)
        return sorted(dict.fromkeys(result))
    return sorted(
        f
        for f in ROOT.rglob("*.md")
        if not any(part in SKIP_DIRS for part in f.parts)
    )


def relpath(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(ROOT))
    except ValueError:
        return str(path)


def replace_deprecated_fonts(expr: str) -> str:
    def _sub(match: re.Match[str]) -> str:
        cmd = DEPRECATED_FONT_MAP[match.group(1)]
        inner = match.group(2)
        return f"\\{cmd}{{{inner}}}"

    prev = None
    cur = expr
    while cur != prev:
        prev = cur
        cur = DEPRECATED_FONT_RE.sub(_sub, cur)
    return cur


def clean_math_block(body: str) -> str:
    cleaned = []
    for raw_line in body.splitlines():
        line = replace_deprecated_fonts(raw_line.rstrip())
        line = re.sub(r"[ \t]{2,}(\\tag\{)", r" \1", line)
        line = re.sub(r"([^\\&\s]) +([.,])(?=(?: \\tag\{[^}]+\})?$)", r"\1\2", line)
        line = re.sub(r"([^\\&\s]) +([.,])(\}(?: \\tag\{[^}]+\})?$)", r"\1\2\3", line)
        cleaned.append(line)

    has_env = any(re.search(r"\\begin\{(aligned|cases|array)\}", l) for l in cleaned)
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

    n_left = len(re.findall(r"\\left(?![a-zA-Z])", expr))
    n_right = len(re.findall(r"\\right(?![a-zA-Z])", expr))
    if n_left != n_right:
        errors.append(f"unbalanced \\left ({n_left}) and \\right ({n_right})")

    stack: list[str] = []
    for kind, env in re.findall(r"\\(begin|end)\{([^}]+)\}", expr):
        if kind == "begin":
            stack.append(env)
        else:
            if not stack or stack[-1] != env:
                errors.append(f"mismatched \\end{{{env}}}")
                break
            stack.pop()
    if stack:
        errors.append(f"unclosed \\begin{{{stack[-1]}}}")

    if re.search(r"(?<!\\)\$", expr):
        errors.append("unescaped '$' inside math expression")

    return errors


def fix_inline_line(line: str) -> str:
    # Protect existing $`...`$ and inline code spans while fixing raw $...$
    tokens: list[tuple[str, str]] = []
    pos = 0
    token_re = re.compile(r"\$`.*?`\$|`[^`]+`")
    for m in token_re.finditer(line):
        if m.start() > pos:
            tokens.append(("text", line[pos : m.start()]))
        tok = m.group(0)
        if tok.startswith("$`") and tok.endswith("`$"):
            inner = replace_deprecated_fonts(tok[2:-2].strip())
            tokens.append(("math", f"$`{inner}`$"))
        else:
            tokens.append(("code", tok))
        pos = m.end()
    if pos < len(line):
        tokens.append(("text", line[pos:]))

    # Convert simple raw $...$ spans in plain text to $`...`$
    raw_inline_re = re.compile(r"(?<!\\)(?<!\$)\$(?!\$|\s)([^$\n]+?)(?<!\s)(?<!\\)\$(?!\$)")
    out_parts: list[str] = []
    for kind, chunk in tokens:
        if kind == "text":
            chunk = raw_inline_re.sub(
                lambda m: f"$`{replace_deprecated_fonts(m.group(1))}`$", chunk
            )
        out_parts.append(chunk)
    return "".join(out_parts)


def fix_markdown(text: str) -> str:
    ends_with_nl = text.endswith("\n")

    # 1. Convert standalone $$...$$ blocks (outside code fences) to ```math blocks
    lines = text.splitlines()
    stage1: list[str] = []
    in_fence = False
    i = 0
    while i < len(lines):
        line = lines[i]
        if re.match(r"^ *```", line):
            in_fence = not in_fence
            stage1.append(line)
            i += 1
            continue
        if not in_fence and line.strip() == "$$":
            j = i + 1
            while j < len(lines) and lines[j].strip() != "$$":
                j += 1
            if j < len(lines):
                stage1.append("```math")
                stage1.extend(lines[i + 1 : j])
                stage1.append("```")
                i = j + 1
                continue
        stage1.append(line)
        i += 1

    # 2. Clean ```math blocks, ensure blank lines around them, and fix inline math outside fences
    out: list[str] = []
    in_fence = False
    fence_lang = ""
    math_buf: list[str] = []
    for idx, line in enumerate(stage1):
        m = re.match(r"^( *)```(.*)$", line)
        if m:
            if not in_fence:
                in_fence = True
                fence_lang = m.group(2).strip()
                if fence_lang == "math":
                    if out and out[-1] != "":
                        out.append("")
                    out.append("```math")
                    math_buf = []
                else:
                    out.append(line)
            else:
                if fence_lang == "math":
                    out.extend(clean_math_block("\n".join(math_buf)).splitlines())
                    out.append("```")
                    if idx + 1 < len(stage1) and stage1[idx + 1] != "":
                        out.append("")
                    math_buf = []
                else:
                    out.append(line)
                in_fence = False
                fence_lang = ""
            continue

        if in_fence:
            if fence_lang == "math":
                math_buf.append(line)
            else:
                out.append(line)
        else:
            out.append(fix_inline_line(line))

    result = "\n".join(out)
    if ends_with_nl:
        result += "\n"
    return result


def lint_file(path: Path) -> tuple[list[str], list[tuple[str, str, int, str]]]:
    """Return (issues, extracted_math) for a single Markdown file.

    extracted_math entries are (relpath, kind, line_number, tex_body).
    """
    rp = relpath(path)
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    issues: list[str] = []
    math_items: list[tuple[str, str, int, str]] = []
    tags: list[tuple[str, int]] = []

    in_fence = False
    fence_lang = ""
    fence_start = 0
    fence_buf: list[str] = []

    for i, line in enumerate(lines, 1):
        m = re.match(r"^( *)```(.*)$", line)
        if m:
            if not in_fence:
                in_fence = True
                fence_lang = m.group(2).strip()
                fence_start = i
                fence_buf = []
                if fence_lang == "math":
                    if m.group(1):
                        issues.append(
                            f"{rp}:{i}: indented ```math block (GitHub fails to render indented math inside list items with inline math)"
                        )
                    if i > 1 and lines[i - 2].strip() != "":
                        issues.append(f"{rp}:{i}: missing blank line before ```math block")
            else:
                if fence_lang == "math":
                    if m.group(1):
                        issues.append(f"{rp}:{i}: indented closing ``` for math block")
                    if i < len(lines) and lines[i].strip() != "":
                        issues.append(f"{rp}:{i}: missing blank line after ```math block")
                    body = "\n".join(fence_buf)
                    if any(l.strip() == "" for l in fence_buf):
                        issues.append(f"{rp}:{fence_start}: blank line inside ```math block")
                    if DEPRECATED_FONT_RE.search(body):
                        issues.append(
                            f"{rp}:{fence_start}: deprecated TeX font switch inside ```math block"
                        )
                    cleaned = clean_math_block(body)
                    if cleaned != body:
                        issues.append(
                            f"{rp}:{fence_start}: unformatted ```math block (run scripts/lint_math.py --fix)"
                        )
                    for err in check_tex_syntax(body):
                        issues.append(f"{rp}:{fence_start}: {err} in ```math block")
                    for tag in re.findall(r"\\tag\{([^}]+)\}", body):
                        tags.append((tag, fence_start))
                    math_items.append((rp, "display", fence_start, body))
                in_fence = False
                fence_lang = ""
            continue

        if in_fence:
            if fence_lang == "math":
                fence_buf.append(line)
            continue

        # Non-fenced line checks
        stripped_for_dd = re.sub(r"`[^`]*`", "", re.sub(r"\$`.*?`\$", "", line))
        if line.strip() == "$$" or "$$" in stripped_for_dd:
            issues.append(f"{rp}:{i}: use fenced ```math block instead of $$")

        opens = len(re.findall(r"\$`", line))
        closes = len(re.findall(r"`\$", line))
        if opens != closes:
            issues.append(f"{rp}:{i}: unbalanced inline math delimiters ($`={opens}, `$={closes})")

        is_table = line.strip().startswith("|") and line.strip().endswith("|")
        for m_in in re.finditer(r"\$`(.*?)`\$", line):
            inner = m_in.group(1)
            if inner != inner.strip():
                issues.append(f"{rp}:{i}: leading/trailing space in inline math {m_in.group(0)!r}")
            if "`" in inner:
                issues.append(f"{rp}:{i}: backtick inside inline math {m_in.group(0)!r}")
            if is_table and "|" in inner:
                issues.append(
                    f"{rp}:{i}: literal '|' inside table math {m_in.group(0)!r} (use \\mid or \\vert)"
                )
            if DEPRECATED_FONT_RE.search(inner):
                issues.append(
                    f"{rp}:{i}: deprecated TeX font switch in inline math {m_in.group(0)!r}"
                )
            for err in check_tex_syntax(inner):
                issues.append(f"{rp}:{i}: {err} in inline math {m_in.group(0)!r}")
            math_items.append((rp, "inline", i, inner))

        # Strip $`...`$ and `...` to catch unprotected raw $
        stripped = re.sub(r"\$`.*?`\$", "", line)
        stripped = re.sub(r"`[^`]*`", "", stripped)
        if re.search(r"(?<!\\)\$", stripped):
            issues.append(f"{rp}:{i}: unprotected '$' outside $`...`$ inline math")

    if in_fence:
        issues.append(f"{rp}:{fence_start}: unclosed fenced code block")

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
    )
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip() or "gh api /markdown failed")
    return proc.stdout


def validate_github_api(files: list[Path]) -> list[str]:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    issues: list[str] = []
    for path in files:
        rp = relpath(path)
        text = path.read_text(encoding="utf-8")
        try:
            rendered = render_github_markdown(text, token)
        except (urllib.error.URLError, RuntimeError) as exc:
            issues.append(f"{rp}: GitHub API render failed: {exc}")
            continue
        pre_math = re.findall(r'<pre lang="math"[^>]*>', rendered)
        if pre_math:
            issues.append(
                f"{rp}: GitHub rendered {len(pre_math)} ```math block(s) as raw <pre lang=\"math\">"
            )
        no_math = re.sub(r"<math-renderer[^>]*>.*?</math-renderer>", "", rendered, flags=re.S)
        if re.search(r"\$<code>|</code>\$", no_math):
            issues.append(f"{rp}: GitHub failed to parse $`...`$ inline math (saw $<code>)")
        no_code = re.sub(r"<pre[^>]*>.*?</pre>", "", no_math, flags=re.S)
        no_code = re.sub(r"<code[^>]*>.*?</code>", "", no_code, flags=re.S)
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
        default=True,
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
    if args.fix:
        fixed = 0
        for path in files:
            orig = path.read_text(encoding="utf-8")
            updated = fix_markdown(orig)
            if updated != orig:
                path.write_text(updated, encoding="utf-8")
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
