#!/usr/bin/env python3
"""
Mechanical repository-hygiene & LLM-native DAG linter (delulu/garden).
Enforces:
  1. README.md stays <= 160 lines (executive dashboard; historical table lives in CATALOG.md).
  2. No unauthorized new top-level directories beyond legacy_dirs.txt + approved root dirs.
  3. native/claims.jsonl + native/objects.yaml pass DAG validation (0 dangling edges, 0 cycles).
  4. Every script in native/replays passes the exact-arithmetic AST check.
  5. native/oracle.py passes all exact-arithmetic adversarial checks.
  6. scripts/check_links.py finds no broken local link, as in CI. It needs markdown-it-py and
     a full checkout. Without them the result line says that links were not checked.
"""
import hashlib
import importlib.util
import json
import pathlib
import subprocess
import sys

NATIVE_DIR = pathlib.Path(__file__).resolve().parent
REPO_ROOT = NATIVE_DIR.parent
MAX_README_LINES = 160
APPROVED_ROOT_DIRS = {
    ".github",
    "DoubleGap",
    "LonelyRunner",
    "archive",
    "breakthroughs",
    "docs",
    "gain55-preprint",
    "native",
    "odd-cubes",
    "paper",
    "scripts",
    "tests",
}
APPROVED_ARCHIVE_SUBDIRS = {"legacy"}
LOCAL_DIRS = {".git", ".lake", ".venv", "__pycache__", ".pytest_cache", ".ruff_cache", "build", "dist"}
# Frozen archive under archive/legacy/. Adding a name to the file must not authorize it.
LEGACY_SHA256 = "b7e4bb97b3fc37fb0790832c279cec5b5495b7c40d939e7a1a496314cd543b2e"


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


def _collect_child_dirs(rel_prefix):
    """Collect immediate child directory names on disk, in HEAD, and in the git index."""
    base = REPO_ROOT / rel_prefix if rel_prefix else REPO_ROOT
    dirs = set()
    if base.is_dir():
        dirs.update(p.name for p in base.iterdir() if p.is_dir() and p.name not in LOCAL_DIRS)
    if (REPO_ROOT / ".git").exists():
        pathspec = f"{rel_prefix}/" if rel_prefix else ""
        ls_tree_args = ["ls-tree", "-dz", "--name-only", "HEAD"]
        ls_files_args = ["ls-files", "--cached", "-z"]
        if pathspec:
            ls_tree_args.extend(["--", pathspec])
            ls_files_args.extend(["--", pathspec])
        for entry in filter(None, git(*ls_tree_args).split("\0")):
            sub = entry[len(pathspec):] if pathspec else entry
            if sub:
                dirs.add(sub.split("/", 1)[0])
        for entry in filter(None, git(*ls_files_args).split("\0")):
            if not pathspec or entry.startswith(pathspec):
                sub = entry[len(pathspec):] if pathspec else entry
                if "/" in sub:
                    dirs.add(sub.split("/", 1)[0])
    return dirs


def check_top_level_dirs(errors):
    legacy_file = NATIVE_DIR / "legacy_dirs.txt"
    if not legacy_file.exists():
        errors.append("Missing native/legacy_dirs.txt allowlist.")
        return 0
    legacy = legacy_file.read_text(encoding="utf-8")
    if hashlib.sha256(legacy.encode()).hexdigest() != LEGACY_SHA256:
        errors.append("Unauthorized change to the frozen legacy_dirs.txt allowlist")
    legacy_allowed = set(legacy.splitlines())

    if (REPO_ROOT / ".git").exists() and git("diff", "--cached", "--name-only", "--", "native/legacy_dirs.txt"):
        errors.append("Unauthorized staged change to legacy_dirs.txt")

    root_dirs = _collect_child_dirs("")
    unauthorized_root = sorted(d for d in root_dirs if d not in APPROVED_ROOT_DIRS)
    if unauthorized_root:
        errors.append(
            f"Unauthorized new top-level directories ({len(unauthorized_root)}): {unauthorized_root[:10]}. "
            "Stop creating top-level micro-lemma folders! Put blueprints in native/blueprints/ "
            "and typed cards in native/claims.jsonl (or breakthroughs/ only when an OPEN_BRIDGE falls)."
        )

    archive_dirs = _collect_child_dirs("archive")
    unauthorized_archive = sorted(d for d in archive_dirs if d not in APPROVED_ARCHIVE_SUBDIRS)
    if unauthorized_archive:
        errors.append(
            f"Unauthorized directories under archive/ ({len(unauthorized_archive)}): {unauthorized_archive[:10]}. "
            "Only archive/legacy/ is permitted."
        )

    legacy_dirs = _collect_child_dirs("archive/legacy")
    unauthorized_legacy = sorted(d for d in legacy_dirs if d not in legacy_allowed)
    if unauthorized_legacy:
        errors.append(
            f"Unauthorized directories under archive/legacy/ ({len(unauthorized_legacy)}): {unauthorized_legacy[:10]}. "
            "archive/legacy/ is strictly frozen to native/legacy_dirs.txt."
        )
    return len(root_dirs)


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


def start_link_check():
    """Start the link check in the background, or return the reason this checkout cannot run it."""
    script = REPO_ROOT / "scripts" / "check_links.py"
    if not script.is_file():
        return None, "scripts/check_links.py is missing"
    if importlib.util.find_spec("markdown_it") is None:
        return None, "install markdown-it-py==3.0.0"
    if (REPO_ROOT / ".git").exists() and any(row.startswith("S ") for row in git("ls-files", "-t").splitlines()):
        return None, "sparse checkout"
    return subprocess.Popen([sys.executable, "-B", str(script)], cwd=REPO_ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT), ""


def main():
    errors = []
    links, skipped = start_link_check()  # the slowest check, so it runs beside the others
    readme_lines = check_readme(errors)
    n_dirs = check_top_level_dirs(errors)
    check_subcommand("query_graph.py", ["--validate"], errors)
    check_subcommand("check_verifier_ast.py", ["--replays"], errors)
    if not errors:
        check_research_layout(errors)
        check_subcommand("generate_indexes.py", ["--check"], errors)
        check_subcommand("check_state_sync.py", ["--check"], errors)
    check_subcommand("oracle.py", [], errors)
    if links:
        output, _ = links.communicate()
        if links.returncode != 0:
            errors.append(f"check_links.py failed:\n{output}".strip())

    if errors:
        print("REPO LINT FAILED:")
        for e in errors:
            print("  -", e)
        sys.exit(1)
    print(
        f"REPO LINT PASSED: README.md={readme_lines} lines (<={MAX_README_LINES}), "
        f"top-level dirs={n_dirs} (0 unauthorized), DAG valid, oracle green, "
        + (f"links NOT checked ({skipped})." if skipped else "links OK.")
    )


if __name__ == "__main__":
    main()
