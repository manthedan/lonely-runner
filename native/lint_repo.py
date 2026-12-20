#!/usr/bin/env python3
"""
Mechanical repository-hygiene & LLM-native DAG linter (delulu/garden).
Enforces:
  1. README.md stays <= 160 lines (executive dashboard; historical table lives in CATALOG.md).
  2. No unauthorized new top-level directories beyond legacy_dirs.txt + approved root dirs.
  3. native/claims.jsonl + native/objects.yaml pass DAG validation (0 dangling edges, 0 cycles).
  4. native/oracle.py passes all exact-arithmetic adversarial checks.
"""
import pathlib
import subprocess
import sys

NATIVE_DIR = pathlib.Path(__file__).resolve().parent
REPO_ROOT = NATIVE_DIR.parent
MAX_README_LINES = 160
APPROVED_EXTRA_DIRS = {"native", "breakthroughs", ".git", ".github"}


def check_readme(errors):
    readme = REPO_ROOT / "README.md"
    if not readme.exists():
        errors.append("Missing README.md at repository root")
        return 0
    lines = readme.read_text(encoding="utf-8").splitlines()
    if len(lines) > MAX_README_LINES:
        errors.append(
            f"README.md has {len(lines)} lines (max {MAX_README_LINES}). "
            "Put historical entries in CATALOG.md and typed claims in native/claims.jsonl."
        )
    catalog = REPO_ROOT / "CATALOG.md"
    if not catalog.exists():
        errors.append("Missing CATALOG.md (historical preprint index).")
    return len(lines)


def check_top_level_dirs(errors):
    legacy_file = NATIVE_DIR / "legacy_dirs.txt"
    if not legacy_file.exists():
        errors.append("Missing native/legacy_dirs.txt allowlist.")
        return 0
    allowed = {
        line.strip()
        for line in legacy_file.read_text(encoding="utf-8").splitlines()
        if line.strip()
    } | APPROVED_EXTRA_DIRS

    # Use git ls-tree if inside a git repo (works even with sparse-checkout!), else filesystem
    git_dir = REPO_ROOT / ".git"
    dirs = set()
    if git_dir.exists():
        out = subprocess.check_output(
            ["git", "-C", str(REPO_ROOT), "ls-tree", "-d", "--name-only", "HEAD"],
            text=True,
        )
        dirs.update(line.strip() for line in out.splitlines() if line.strip())
    for p in REPO_ROOT.iterdir():
        if p.is_dir():
            dirs.add(p.name)

    unauthorized = sorted(d for d in dirs if d not in allowed)
    if unauthorized:
        errors.append(
            f"Unauthorized new top-level directories ({len(unauthorized)}): {unauthorized[:10]}. "
            "Stop creating top-level micro-lemma folders! Put blueprints in native/blueprints/ "
            "and typed cards in native/claims.jsonl (or breakthroughs/ only when an OPEN_BRIDGE falls)."
        )
    return len(dirs)


def check_subcommand(script_name, args, errors):
    cmd = [sys.executable, str(NATIVE_DIR / script_name)] + args
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        errors.append(f"{script_name} failed:\n{proc.stdout}\n{proc.stderr}".strip())


def main():
    errors = []
    readme_lines = check_readme(errors)
    n_dirs = check_top_level_dirs(errors)
    check_subcommand("query_graph.py", ["--validate"], errors)
    check_subcommand("oracle.py", [], errors)

    if errors:
        print("REPO LINT FAILED:")
        for e in errors:
            print("  -", e)
        sys.exit(1)
    print(
        f"REPO LINT PASSED: README.md={readme_lines} lines (<={MAX_README_LINES}), "
        f"top-level dirs={n_dirs} (0 unauthorized), DAG valid, oracle green."
    )


if __name__ == "__main__":
    main()
