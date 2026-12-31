#!/usr/bin/env python3
"""Verify lockstep consistency across STATE.md, HISTORY.md, README.md, native/Lean-claims.md, and claims.jsonl.

Stdlib-only and safe under `python3 -OB` (zero asserts, zero binary floats, zero eval/exec).
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys
from collections import Counter

NATIVE_DIR = pathlib.Path(__file__).resolve().parent
REPO_ROOT = NATIVE_DIR.parent
if str(NATIVE_DIR) not in sys.path:
    sys.path.insert(0, str(NATIVE_DIR))

import query_graph  # noqa: E402

CLAIM_ID_BACKTICK_RE = re.compile(r"`((?:THM|LEM|OPEN|BARRIER|FALSE|AUDIT|COR|INPUT)_[A-Z0-9_]+)`")
CLAIM_ID_WORD_RE = re.compile(r"\b((?:THM|LEM|OPEN|BARRIER|FALSE|AUDIT|COR|INPUT)_[A-Z0-9_]+)\b")
TOTAL_CLAIMS_RE = re.compile(r"\b(\d+)\s+claim cards\s+in\s+`native/claims\.jsonl`")
TOTAL_CARDS_ALL_RE = re.compile(r"\bover all\s+(\d+)\s+cards\b")
TIER_ROW_RE = re.compile(r"^\|\s*`([A-Z_]+)`\s*\|.*\|\s*(\d+)\s*\|\s*$")
COND_FRAC_RE = re.compile(r"\*\*(\d+)\s+of\s+(\d+)\*\*\s+`(DOUBLE_AUDITED|AUDITED)`")
MD_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
BACKTICK_PATH_RE = re.compile(r"`([^`\s]+)`")
WAVE_HEADING_RE = re.compile(r"#+ (?:External )?(?:Waves?|Sprints?)\b")

REQUIRED_TIERS = (
    "LEAN_VERIFIED",
    "DOUBLE_AUDITED",
    "AUDITED",
    "LITERATURE",
    "PROVED_UNAUDITED",
    "DRAFT_MAIN_REPO",
    "DRAFT_REPLAYED",
)
DRAFT_STATUSES = {"DRAFT_REPLAYED", "DRAFT_MAIN_REPO", "PROVED_UNAUDITED"}
DRAFT_KEYWORDS = ("0.53565", "0.5355", "gain71")
QUALIFIER_RE = re.compile(r"\b(conditional|unaudited|draft|drafts)\b", re.IGNORECASE)
CHECKED_PREFIXES = ("native/", "archive/legacy/", "gain55-preprint/", "odd-cubes/")
TRACKED_DOCS = ("STATE.md", "HISTORY.md", "README.md", "native/Lean-claims.md")


def _git_stdout(repo_root, *args):
    return subprocess.check_output(["git", *args], cwd=repo_root, text=True)


def _is_sparse_omitted(repo_root, rel_path):
    """Return True if rel_path is tracked in git but sparsely omitted from the working tree."""
    if not (repo_root / ".git").exists():
        return False
    norm = rel_path.rstrip("/")
    try:
        out = _git_stdout(repo_root, "--literal-pathspecs", "ls-files", "-t", "--", norm)
    except subprocess.CalledProcessError:
        return False
    lines = [line for line in out.splitlines() if line]
    if not lines:
        return False
    return all(line.startswith("S ") for line in lines)


def _read_repo_text(repo_root, rel_path, errors):
    """Read a repo-relative UTF-8 file, falling back to the git index only on sparse omission."""
    full = repo_root / rel_path
    if full.is_file():
        return full.read_text(encoding="utf-8")
    if _is_sparse_omitted(repo_root, rel_path):
        try:
            return _git_stdout(repo_root, "show", f":{rel_path}")
        except subprocess.CalledProcessError:
            pass
    errors.append(f"{rel_path}:1: missing required file")
    return None


def _split_md_row(line):
    """Split a Markdown table row on unescaped pipe characters."""
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", stripped)]


def _section_lines(lines, heading_prefix):
    """Return list of (1-based lineno, line) belonging to the matching H2 section."""
    out = []
    inside = False
    for lineno, line in enumerate(lines, 1):
        if line.startswith(heading_prefix):
            inside = True
            continue
        if inside and line.startswith("## "):
            break
        if inside:
            out.append((lineno, line))
    return out


def _check_state_counts(state_text, claims, assurance, errors):
    lines = state_text.splitlines()
    status_counts = Counter(c["status"] for c in claims.values())
    total = len(claims)

    total_hits = set()
    for lineno, line in enumerate(lines, 1):
        for pat in (TOTAL_CLAIMS_RE, TOTAL_CARDS_ALL_RE):
            for match in pat.finditer(line):
                found = int(match.group(1))
                total_hits.add(pat)
                if found != total:
                    errors.append(
                        f"STATE.md:{lineno}: total claims count {found} != live DAG {total}"
                    )
    if len(total_hits) != 2:
        errors.append(
            f"STATE.md:1: missing total claims count (expected '{total} claim cards')"
        )

    sec2 = _section_lines(lines, "## 2. ")
    if not sec2:
        errors.append("STATE.md:1: missing '## 2.' verification tiers section")
        seen_tiers = {}
    else:
        seen_tiers = {}
        for lineno, line in sec2:
            match = TIER_ROW_RE.match(line.strip())
            if match:
                tier, count_str = match.group(1), match.group(2)
                count = int(count_str)
                if tier in seen_tiers or tier not in REQUIRED_TIERS:
                    errors.append(f"STATE.md:{lineno}: duplicate or unexpected tier {tier}")
                seen_tiers[tier] = (lineno, count)
                expected = status_counts.get(tier, 0)
                if count != expected:
                    errors.append(
                        f"STATE.md:{lineno}: tier {tier} count {count} != live DAG {expected}"
                    )
        for tier in REQUIRED_TIERS:
            if tier not in seen_tiers:
                errors.append(f"STATE.md:1: missing tier row for {tier} in Section 2")

    live_cond = {}
    for tier in ("DOUBLE_AUDITED", "AUDITED"):
        live_cond[tier] = (
            sum(
                1
                for cid, (eff, _) in assurance.items()
                if claims[cid]["status"] == tier and eff == "conditional"
            ),
            status_counts.get(tier, 0),
        )
    seen_cond = set()
    for lineno, line in sec2:
        for match in COND_FRAC_RE.finditer(line):
            cond_n = int(match.group(1))
            tot_n = int(match.group(2))
            tier = match.group(3)
            if tier in seen_cond:
                errors.append(f"STATE.md:{lineno}: repeated conditional count for {tier}")
            seen_cond.add(tier)
            exp_cond, exp_tot = live_cond[tier]
            if cond_n != exp_cond or tot_n != exp_tot:
                errors.append(
                    f"STATE.md:{lineno}: transitive conditional count for {tier} is "
                    f"{cond_n} of {tot_n}, expected {exp_cond} of {exp_tot}"
                )
    for tier in ("DOUBLE_AUDITED", "AUDITED"):
        if tier not in seen_cond:
            exp_cond, exp_tot = live_cond[tier]
            errors.append(
                f"STATE.md:1: missing transitive conditional count for {tier} "
                f"(expected '**{exp_cond} of {exp_tot}** `{tier}`')"
            )


def _check_state_scope(state_text, claims, errors):
    """STATE.md holds the current position. The log of waves belongs in HISTORY.md."""
    lines = state_text.splitlines()
    for lineno, line in enumerate(lines, 1):
        if WAVE_HEADING_RE.match(line):
            errors.append(f"STATE.md:{lineno}: move this wave entry to the top of HISTORY.md")
    section = "\n".join(line for _, line in _section_lines(lines, "## 10. "))
    for cid, card in claims.items():
        if card.get("open_tier") == "flagship" and query_graph.is_open(card) and f"`{cid}`" not in section:
            errors.append(f"STATE.md:1: Section 10 does not mention the flagship question `{cid}`")


def _check_claim_ids(doc_texts, claims, errors):
    for rel_path, text in doc_texts.items():
        if text is None:
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            for match in CLAIM_ID_WORD_RE.finditer(line):
                cid = match.group(1)
                if cid not in claims:
                    errors.append(
                        f"{rel_path}:{lineno}: unknown claim ID `{cid}` (not in native/claims.jsonl)"
                    )


def _check_readme_overclaim(readme_text, claims, assurance, errors):
    lines = readme_text.splitlines()
    sec = _section_lines(lines, "## Best Current Verified")
    if not sec:
        errors.append("README.md:1: missing '## Best Current Verified' bounds table")
        return

    rows_checked = 0
    for lineno, line in sec:
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cols = _split_md_row(stripped)
        if len(cols) < 3:
            continue
        if cols[0].lower() == "problem" or all(set(c) <= {"-", ":", " "} for c in cols):
            continue
        rows_checked += 1
        verif = cols[-1]
        reasons = re.findall(r"\b(?:DRAFT_[A-Z0-9_]+|PROVED_UNAUDITED)\b", stripped, re.I)
        if re.search(r"\bconditional\b", " ".join(cols[:2]), re.I):
            reasons.append("conditional")
        for cid in sorted(set(CLAIM_ID_WORD_RE.findall(stripped))):
            if cid not in claims:
                continue
            status = claims[cid]["status"]
            eff = assurance.get(cid, (None, []))[0]
            if eff == "invalid" or status in {"OPEN", "FALSIFIED"}:
                errors.append(f"README.md:{lineno}: invalid support {cid}")
            if status in DRAFT_STATUSES or status.startswith("DRAFT_"):
                reasons.append(f"{cid} [{status}]")
            elif eff == "conditional":
                reasons.append(f"{cid} [conditional {status}]")
        for kw in DRAFT_KEYWORDS:
            if kw in stripped.lower():
                reasons.append(f"keyword '{kw}'")
        label = re.sub(r"\[([^]]*)\]\([^)]+\)", r"\1", verif)
        label = re.sub(r"\b(?:not|no)\s+(?:a\s+)?(?:conditional|drafts?|unaudited)\b", "", label, flags=re.I)
        if reasons and not QUALIFIER_RE.search(label):
            errors.append(
                f"README.md:{lineno}: overclaim risk — row mentions {', '.join(reasons)} "
                f"but Verification column {verif!r} lacks Conditional/Unaudited/draft qualifier"
            )
    if rows_checked == 0:
        errors.append("README.md:1: no data rows found in '## Best Current Verified' table")


def _extract_table_first_col_ids(section_rows):
    """Extract (lineno, claim_id) from first-column backticked claim IDs in Markdown tables."""
    found = []
    for lineno, line in section_rows:
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cols = _split_md_row(stripped)
        if not cols or all(set(c) <= {"-", ":", " "} for c in cols):
            continue
        match = CLAIM_ID_BACKTICK_RE.fullmatch(cols[0])
        if match:
            found.append((lineno, match.group(1)))
    return found


def _check_lean_completeness(state_text, lean_doc_text, claims, errors):
    expected = {cid for cid, c in claims.items() if c["status"] == "LEAN_VERIFIED"}

    if state_text is not None:
        sec8 = _section_lines(state_text.splitlines(), "## 8. ")
        if not sec8:
            errors.append("STATE.md:1: missing '## 8.' Lean-verified claims section")
        else:
            found = _extract_table_first_col_ids(sec8)
            found_set = {cid for _, cid in found}
            for cid in sorted(expected - found_set):
                errors.append(f"STATE.md:1: Section 8 missing LEAN_VERIFIED claim `{cid}`")
            for lineno, cid in found:
                if cid not in expected:
                    status = claims[cid]["status"] if cid in claims else "UNKNOWN"
                    errors.append(
                        f"STATE.md:{lineno}: Section 8 lists `{cid}` with status {status} (expected LEAN_VERIFIED)"
                    )

    if lean_doc_text is not None:
        lines = lean_doc_text.splitlines()
        table1 = _section_lines(lines, "## 1. ")
        if not table1:
            errors.append("native/Lean-claims.md:1: missing '## 1.' LEAN_VERIFIED claims table")
        else:
            found = _extract_table_first_col_ids(table1)
            found_set = {cid for _, cid in found}
            for cid in sorted(expected - found_set):
                errors.append(
                    f"native/Lean-claims.md:1: Table 1 missing LEAN_VERIFIED claim `{cid}`"
                )
            for lineno, cid in found:
                if cid not in expected:
                    status = claims[cid]["status"] if cid in claims else "UNKNOWN"
                    errors.append(
                        f"native/Lean-claims.md:{lineno}: Table 1 lists `{cid}` with status {status} (expected LEAN_VERIFIED)"
                    )


def _normalize_repo_path(raw_target, doc_rel_path):
    """Resolve a Markdown link target or backticked path to a normalized repo-relative string."""
    target = raw_target.strip()
    if not target or target.startswith(("#", "http://", "https://", "mailto:")):
        return None
    if target.startswith("<") and target.endswith(">"):
        target = target[1:-1]
    target = target.split("#", 1)[0].split("?", 1)[0].strip()
    if not target:
        return None
    if any(ch in target for ch in ("*", "<", ">", "{", "}", "$")):
        return None
    if target == "../DoubleGap.lean":
        return "DoubleGap.lean"
    if target.startswith(CHECKED_PREFIXES):
        return target
    # Handle links relative to native/Lean-claims.md (e.g. ../gain55-preprint/lean/)
    if doc_rel_path.startswith("native/"):
        joined = pathlib.PurePosixPath("native") / target
        parts = []
        for part in joined.parts:
            if part in ("", "."):
                continue
            if part == "..":
                if not parts:
                    return None
                parts.pop()
            else:
                parts.append(part)
        resolved = "/".join(parts)
        if resolved.startswith(CHECKED_PREFIXES):
            return resolved
    return None


def _check_paths(repo_root, doc_rel_path, section_rows, errors):
    checked_on_line = set()
    for lineno, line in section_rows:
        candidates = []
        for match in MD_LINK_RE.finditer(line):
            candidates.append(match.group(1))
        for match in BACKTICK_PATH_RE.finditer(line):
            token = match.group(1).rstrip(".,;:")
            if token.startswith(CHECKED_PREFIXES):
                candidates.append(token)
        for raw in candidates:
            rel = _normalize_repo_path(raw, doc_rel_path)
            if rel is None:
                continue
            key = (lineno, rel)
            if key in checked_on_line:
                continue
            checked_on_line.add(key)
            if "\\" in rel or "\x00" in rel or ".." in pathlib.PurePosixPath(rel).parts:
                errors.append(f"{doc_rel_path}:{lineno}: unsafe path {rel!r}")
                continue
            target = repo_root / rel
            if target.exists():
                try:
                    target.resolve(strict=True).relative_to(repo_root.resolve(strict=True))
                except (OSError, RuntimeError, ValueError):
                    errors.append(f"{doc_rel_path}:{lineno}: path escapes repo root: {rel!r}")
            elif not _is_sparse_omitted(repo_root, rel):
                errors.append(f"{doc_rel_path}:{lineno}: missing path `{rel}`")


def _check_structure(repo_root, docs, lean_count, errors):
    packages = set()
    locations = {}
    # Minimum coverage for the published tables, independent of wording edits.
    sections = {
        "STATE.md": [f"## {i}. " for i in range(1, 11)] + ["## References"],
        "README.md": ["## LLM-Native", "## Best Current Verified", "## Active Open Walls",
                      "## Lean 4 verification", "## Credit and License"],
        "native/Lean-claims.md": ["## 1. ", "## 2. ", "## 3. "],
    }
    tables = {
        "STATE.md": [(2, "Tier", 3, len(REQUIRED_TIERS)), (3, "#", 6, 8),
                     (4, "Source", 3, 8), (6, "Statement", 3, 4), (8, "Card", 4, lean_count)],
        "README.md": [(2, "Problem", 3, 17)],
        "native/Lean-claims.md": [(1, "Claim ID", 7, lean_count), (2, "Package", 6, 16)],
    }
    for doc, headings in sections.items():
        lines = (docs[doc] or "").splitlines()
        for heading in headings:
            if sum(line.startswith(heading) for line in lines) != 1 or not any(
                    line.strip() for _, line in _section_lines(lines, heading)):
                errors.append(f"{doc}:1: missing, empty or duplicate section {heading}")
        for index, header, width, minimum in tables[doc]:
            section = _section_lines(lines, headings[index - 1])
            rows = [(n, _split_md_row(line)) for n, line in section if line.strip().startswith("|")]
            if (len(rows) < minimum + 2 or rows[0][1][0] != header
                    or not all(re.fullmatch(r":?-{3,}:?", c) for c in rows[1][1])
                    or rows[-1][0] - rows[0][0] != len(rows) - 1):
                errors.append(f"{doc}:1: missing or incomplete {header} table")
            seen = set()
            for i, (n, cells) in enumerate(rows):
                if len(cells) != width or not all(cells) or cells[0] in seen:
                    errors.append(f"{doc}:{n}: malformed or duplicate {header} row")
                    continue
                seen.add(cells[0])
                if header in ("Card", "Claim ID", "Package") and i >= 2:
                    location = cells[1 if header == "Package" else 2]
                    link = MD_LINK_RE.search(location)
                    package = _normalize_repo_path(link[1], doc) if link else None
                    if (not package or ".." in pathlib.PurePosixPath(package).parts
                            or not (package == "DoubleGap.lean" or package.rstrip("/").endswith("/lean"))):
                        errors.append(f"{doc}:{n}: missing or invalid package link")
                        continue
                    package = package.rstrip("/")
                    if header == "Card":
                        locations[cells[0]] = package
                        continue
                    if header == "Claim ID" and locations.get(cells[0]) != package:
                        errors.append(f"{doc}:{n}: package disagrees with STATE.md")
                    packages.add(package)
                    pin = "lean-toolchain" if package == "DoubleGap.lean" else package + "/lean-toolchain"
                    toolchain = _read_repo_text(repo_root, pin, errors)
                    version = cells[2 if header == "Package" else 3].strip("`")
                    if toolchain is not None and toolchain.strip() != "leanprover/lean4:" + version:
                        errors.append(f"{doc}:{n}: wrong toolchain for {package}")
    lean = docs["native/Lean-claims.md"] or ""
    if len(packages) != 25 or "25 Lean 4 packages total" not in lean or "25-package" not in (docs["README.md"] or ""):
        errors.append("native/Lean-claims.md:1: expected 25 distinct Lean packages")
    counts = re.findall(r"\b(\d+) `LEAN_VERIFIED`", lean)
    if (not counts or any(value != str(lean_count) for value in counts)
            or f"## 1. All {lean_count} `LEAN_VERIFIED`" not in lean):
        errors.append("native/Lean-claims.md:1: incorrect Lean claim count")
    if lean_count == 10 and "## 8. All ten Lean-verified claims" not in (docs["STATE.md"] or ""):
        errors.append("STATE.md:1: incorrect Lean claim count")


def run_checks(repo_root=REPO_ROOT):
    """Run all state-sync checks against repo_root and return a structured dict."""
    repo_root = pathlib.Path(repo_root)
    errors = []

    old_dir = query_graph.DIR
    try:
        query_graph.DIR = repo_root / "native"
        claims = query_graph.load_claims()
        assurance = query_graph.compute_transitive_assurance(claims)
    except (OSError, ValueError, KeyError) as exc:
        return {
            "ok": False,
            "root": str(repo_root),
            "claim_count": 0,
            "lean_verified_count": 0,
            "errors": [f"native/claims.jsonl:1: {exc}"],
        }
    finally:
        query_graph.DIR = old_dir

    doc_texts = {rel: _read_repo_text(repo_root, rel, errors) for rel in TRACKED_DOCS}
    state_text = doc_texts["STATE.md"]
    readme_text = doc_texts["README.md"]
    lean_doc_text = doc_texts["native/Lean-claims.md"]

    if state_text is not None:
        _check_state_counts(state_text, claims, assurance, errors)
        _check_state_scope(state_text, claims, errors)
    lean_ids = [cid for cid, c in claims.items() if c["status"] == "LEAN_VERIFIED"]
    for cid in lean_ids:
        if claims[cid]["depends_on"]:
            errors.append(f"native/Lean-claims.md:1: {cid} now has dependencies")
    _check_structure(repo_root, doc_texts, len(lean_ids), errors)
    _check_claim_ids(doc_texts, claims, errors)
    if readme_text is not None:
        _check_readme_overclaim(readme_text, claims, assurance, errors)
    _check_lean_completeness(state_text, lean_doc_text, claims, errors)

    if readme_text is not None:
        _check_paths(repo_root, "README.md", _section_lines(readme_text.splitlines(), "## Best Current Verified"), errors)
    if state_text is not None:
        sec8 = _section_lines(state_text.splitlines(), "## 8. ")
        _check_paths(repo_root, "STATE.md", sec8, errors)
    if lean_doc_text is not None:
        lean_rows = list(enumerate(lean_doc_text.splitlines(), 1))
        _check_paths(repo_root, "native/Lean-claims.md", lean_rows, errors)

    status_counts = dict(sorted(Counter(c["status"] for c in claims.values()).items()))
    return {
        "ok": len(errors) == 0,
        "root": str(repo_root),
        "claim_count": len(claims),
        "status_counts": status_counts,
        "lean_verified_count": status_counts.get("LEAN_VERIFIED", 0),
        "errors": errors,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Run checks (default)")
    parser.add_argument("--json", action="store_true", help="Emit JSON report")
    parser.add_argument("--root", type=pathlib.Path, default=REPO_ROOT, help="Repository root")
    args = parser.parse_args(argv)

    report = run_checks(args.root)
    if args.json:
        print(json.dumps(report, indent=2, sort_keys=True))
    elif report["ok"]:
        print(
            f"STATE SYNC PASSED: {report['claim_count']} claims, "
            f"{report['lean_verified_count']} LEAN_VERIFIED, "
            "counts/IDs/README/Lean-claims/paths in lockstep."
        )
    else:
        print(f"STATE SYNC FAILED ({len(report['errors'])} errors):")
        for err in report["errors"]:
            print(f"  - {err}")
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
