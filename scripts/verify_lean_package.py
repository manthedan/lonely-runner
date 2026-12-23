#!/usr/bin/env python3
"""Build and check one standalone Lean package.

Usage: verify_lean_package.py PACKAGE_DIR SCHEMA_JSON [--skip-cache]

SCHEMA_JSON is a local copy of the formalization.yaml v0.4 schema. A package
with its own verify.py is checked by that file. A package with comparator.json
has its metadata schema, statements, signatures and axiom lists checked, then
its comparator targets replayed in Nanoda. A package without one has no
Challenge/Solution pair: its targets are the main_results of formalization.yaml,
which are checked for schema, statements and axioms and replayed from the
library named in lakefile.toml. Stdlib-only apart from the metadata checks.
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys

AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def ensure(ok, reason):
    if not ok:
        raise RuntimeError(reason)


def run(package, *args, **kwargs):
    print("+ " + " ".join(args), flush=True)
    return subprocess.run(args, cwd=package, check=True, **kwargs)


def check_schema(package, schema):
    import jsonschema
    import yaml

    jsonschema.validate(yaml.safe_load((package / "formalization.yaml").read_text()),
                        json.loads(schema.read_text()))


def check_axioms(package, targets):
    report = run(package, "lake", "env", "lean", "CheckAxioms.lean",
                 stdout=subprocess.PIPE, text=True).stdout
    print(report, flush=True)
    source = (package / "CheckAxioms.lean").read_text()
    audited = set(re.findall(r"^#print axioms (\S+)$", source, re.M))
    ensure(targets <= audited, f"Missing audit targets: {sorted(targets - audited)}")
    for name in sorted(audited):
        if f"'{name}' does not depend on any axioms" in report:
            continue
        match = re.search(rf"'{re.escape(name)}' depends on axioms:\s*\[([^\]]*)\]", report)
        ensure(match, f"Missing axiom report for {name}")
        ensure(set(re.split(r",\s*", match[1])) <= AXIOMS,
               f"Unexpected axioms for {name}: {match[1]}")


def replay(package, targets, module="Solution"):
    lake_dir = package / ".lake"
    export = lake_dir / "exports.jsonl"
    with export.open("wb") as dest:
        run(package, "lake", "env", "leanexport", module, "--", *targets, stdout=dest)
    config = lake_dir / "nanoda.json"
    config.write_text(json.dumps(dict(
        export_file_path=str(export), num_threads=4, stack_size_bytes=268435456,
        nat_extension=True, string_extension=True, permitted_axioms=sorted(AXIOMS),
        unpermitted_axiom_hard_error=True, print_success_message=True, pp_to_stdout=True,
    )))
    run(package, "lake", "env", "nanoda_bin", str(config))


def check_without_comparator(package, schema):
    import tomllib
    import yaml

    ensure(not (package / "Challenge.lean").exists(), "Challenge.lean without comparator.json")
    check_schema(package, schema)
    status = yaml.safe_load((package / "formalization.yaml").read_text())["status"]
    results = status["main_results"]
    targets = [r["declaration"] for r in results]
    ensure(targets and len(set(targets)) == len(targets), "Duplicate or missing main result")
    ensure(all(e["sorry_count"] == 0 and set(e["axioms"]) <= AXIOMS for e in [status, *results]),
           "Metadata sorry count or axioms")
    library = tomllib.loads((package / "lakefile.toml").read_text())["defaultTargets"][0]
    run(package, "lake", "env", "lean", "CheckStatements.lean")
    check_axioms(package, set(targets))
    replay(package, targets, library)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=pathlib.Path)
    parser.add_argument("schema", type=pathlib.Path)
    parser.add_argument("--skip-cache", action="store_true", help="Mathlib is already built")
    args = parser.parse_args()
    package = args.package.resolve()
    schema = args.schema.resolve()

    if not args.skip_cache:
        run(package, "lake", "exe", "cache", "get")
    run(package, "lake", "build")

    if (package / "verify.py").is_file():
        run(package, sys.executable, "verify.py", str(schema))
        return

    if not (package / "comparator.json").is_file():
        check_without_comparator(package, schema)
        return

    config = json.loads((package / "comparator.json").read_text())
    targets = config["theorem_names"] + config["definition_names"]
    ensure(targets, "No comparator targets")
    ensure(set(config["permitted_axioms"]) <= AXIOMS, "Comparator axioms")
    check_schema(package, schema)
    if (package / "CheckStatements.lean").is_file():
        run(package, "lake", "env", "lean", "CheckStatements.lean")
    run(package, "lake", "env", "lean", "--run", "CheckSignatures.lean")
    check_axioms(package, set(targets))
    replay(package, targets)


if __name__ == "__main__":
    main()
