#!/usr/bin/env python3
"""
Mechanical repository-hygiene & LLM-native DAG linter (delulu/garden).
Enforces:
  1. README.md stays <= 160 lines (executive dashboard; historical table lives in CATALOG.md).
  2. No unauthorized new top-level directories beyond legacy_dirs.txt + approved root dirs.
  3. native/claims.jsonl + native/objects.yaml pass DAG validation (0 dangling edges, 0 cycles).
  4. native/oracle.py passes all exact-arithmetic adversarial checks.
"""
import hashlib
import json
import pathlib
import subprocess
import sys

NATIVE_DIR = pathlib.Path(__file__).resolve().parent
REPO_ROOT = NATIVE_DIR.parent
MAX_README_LINES = 160
APPROVED_EXTRA_DIRS = {"native", "breakthroughs", ".github"}
LOCAL_DIRS = {".git", ".lake", ".venv", "__pycache__", ".pytest_cache", ".ruff_cache", "build", "dist"}
# Frozen archive at cb98f6d. Adding a name to the file must not authorize it.
LEGACY_SHA256 = "a71f45abcf1a5205434a883a53805bd4e689ad0bef0491538e7b4b134b9212ce"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=REPO_ROOT, text=True)


def sparse_omission(name):
    return (REPO_ROOT / ".git").exists() and git("ls-files", "-t", "--", name).startswith("S ")


def check_readme(errors):
    readme = REPO_ROOT / "README.md"
    if readme.is_file():
        lines = readme.read_text(encoding="utf-8").splitlines()
    elif sparse_omission("README.md"):
        lines = git("show", ":README.md").splitlines()
    else:
        errors.append("Missing README.md at repository root")
        return 0
    if len(lines) > MAX_README_LINES:
        errors.append(
            f"README.md has {len(lines)} lines (max {MAX_README_LINES}). "
            "Put historical entries in CATALOG.md and typed claims in native/claims.jsonl."
        )
    catalog = REPO_ROOT / "CATALOG.md"
    if not catalog.is_file() and not sparse_omission("CATALOG.md"):
        errors.append("Missing CATALOG.md (historical preprint index).")
    return len(lines)


def check_top_level_dirs(errors):
    legacy_file = NATIVE_DIR / "legacy_dirs.txt"
    if not legacy_file.exists():
        errors.append("Missing native/legacy_dirs.txt allowlist.")
        return 0
    legacy = legacy_file.read_text(encoding="utf-8")
    if hashlib.sha256(legacy.encode()).hexdigest() != LEGACY_SHA256:
        errors.append("Unauthorized change to the frozen legacy_dirs.txt allowlist")
    allowed = set(legacy.splitlines()) | APPROVED_EXTRA_DIRS

    dirs = {p.name for p in REPO_ROOT.iterdir() if p.is_dir() and p.name not in LOCAL_DIRS}
    if (REPO_ROOT / ".git").exists():
        dirs.update(filter(None, git("ls-tree", "-dz", "--name-only", "HEAD").split("\0")))
        staged = git("ls-files", "--cached", "-z").split("\0")
        dirs.update(name.split("/", 1)[0] for name in staged if "/" in name)
        if git("diff", "--cached", "--name-only", "--", "native/legacy_dirs.txt"):
            errors.append("Unauthorized staged change to legacy_dirs.txt")

    unauthorized = sorted(d for d in dirs if d not in allowed)
    if unauthorized:
        errors.append(
            f"Unauthorized new top-level directories ({len(unauthorized)}): {unauthorized[:10]}. "
            "Stop creating top-level micro-lemma folders! Put blueprints in native/blueprints/ "
            "and typed cards in native/claims.jsonl (or breakthroughs/ only when an OPEN_BRIDGE falls)."
        )
    return len(dirs)


def check_research_layout(errors):
    for path in (NATIVE_DIR / "blueprints").rglob("*.md"):
        if path.name != "README.md" and len(path.read_text(encoding="utf-8").splitlines()) > 150:
            errors.append(f"Blueprint exceeds 150 lines: {path.name}")

    with open(NATIVE_DIR / "claims.jsonl", encoding="utf-8") as stream:
        cards = [json.loads(line) for line in stream if line.strip()]
    for card in cards:
        for name in card.get("evidence_paths", []):
            try:
                (REPO_ROOT / name).resolve(strict=True).relative_to(REPO_ROOT)
            except (OSError, RuntimeError, ValueError):
                errors.append(f"{card['id']}: missing or external evidence {name!r}")

    # A matching theorem is necessary. Reviewers still check the proof of closure.
    root = REPO_ROOT / "breakthroughs"
    if root.is_dir():
        theorems = {c["id"] for c in cards if c["kind"] == "theorem"}
        for path in root.iterdir():
            if path.is_dir() and path.name not in theorems:
                errors.append(f"Unregistered breakthrough (expected theorem ID): {path.name}")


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
    if not errors:
        check_research_layout(errors)
        check_subcommand("generate_indexes.py", ["--check"], errors)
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
