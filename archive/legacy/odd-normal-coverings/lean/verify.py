"""Run after lake build. Optionally pass a local copy of the official v0.4 schema."""

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

import jsonschema
import yaml

SCHEMA = "https://raw.githubusercontent.com/mathlib-initiative/formalization.yaml/main/schema/v0.4.schema.json"
AXIOMS = ["propext", "Classical.choice", "Quot.sound"]


def require(test, message):
    if not test:
        raise ValueError(message)


def audit_statements(directory):
    # Fresh compilation with Mathlib and its dependencies, excluding local oleans.
    paths = subprocess.check_output(["lake", "env", "printenv", "LEAN_PATH"], text=True)
    packages = Path(".lake/packages").resolve()
    deps = [p for p in paths.strip().split(os.pathsep) if Path(p).resolve().is_relative_to(packages)]
    env = dict(os.environ, LEAN_PATH=os.pathsep.join([str(directory), *deps]))
    lean = subprocess.check_output(["lake", "env", "which", "lean"], text=True).strip()
    for file in ["Challenge.lean", "CheckStatements.lean"]:
        shutil.copyfile(file, directory / file)
    subprocess.run([lean, "-o", "Challenge.olean", "Challenge.lean"],
                   cwd=directory, env=env, check=True)
    subprocess.run([lean, "-DwarningAsError=true", "CheckStatements.lean"],
                   cwd=directory, env=env, check=True)


def replay(directory, names):
    print(f"Nanoda replay with {len(names)} roots", flush=True)
    export = directory / "export.jsonl"
    settings = directory / "nanoda.json"
    settings.write_text(json.dumps({
        "export_file_path": str(export),
        "num_threads": 8,
        "stack_size_bytes": 268435456,
        "permitted_axioms": AXIOMS,
        "unpermitted_axiom_hard_error": True,
        "nat_extension": True,
        "string_extension": True,
        "print_success_message": True,
        "pp_to_stdout": True,
    }))
    with export.open("wb") as stream:
        subprocess.run(["lake", "env", "leanexport", "Solution", "--", *names],
                       stdout=stream, check=True)
    subprocess.run(["lake", "env", "nanoda_bin", str(settings)], check=True)


def main():
    config = json.loads(Path("comparator.json").read_text())
    names = config["theorem_names"]
    require(config["definition_names"] == [], "Comparator expects an empty definition list")
    require(config["enable_nanoda"] is True, "Nanoda must be enabled")
    require(sorted(config["permitted_axioms"]) == sorted(AXIOMS), "Unexpected axiom list")
    for file in [*Path(".").glob("*.lean"), *Path("OddNormalCoverings").rglob("*.lean")]:
        source = file.read_text()
        challenge = file == Path("Challenge.lean")
        require(source.startswith("module\n"), f"Missing module header in {file}")
        require(len(source.splitlines()) <= (250 if challenge else 400), f"File too long: {file}")
        if challenge:
            require(re.findall(r"^.*\bimport .*$", source, re.M) == ["public import Mathlib"],
                    "Unexpected challenge import")
            blocks = re.split(r"^theorem ", source, flags=re.M)
            require(["OddNormalCoverings." + b.split()[0] for b in blocks[1:]] == names,
                    "Unlisted challenge target")
            require(all(b.count(":= by sorry") == 1 for b in blocks[1:]), "Missing placeholder")
            source = source.replace(":= by sorry", "")
        match = re.search(r"\b(sorry|admit|axiom|native_decide|unsafe|implemented_by)\b", source)
        require(match is None, f"Disallowed token in {file}: {match}")
    meta = yaml.safe_load(Path("formalization.yaml").read_text())
    if len(sys.argv) > 1:
        schema = json.loads(Path(sys.argv[1]).read_text())
    else:
        with urllib.request.urlopen(SCHEMA, timeout=30) as response:
            schema = json.load(response)
    jsonschema.validate(meta, schema)
    require([r["declaration"] for r in meta["status"]["main_results"]] == names,
            "Metadata and comparator disagree")
    print("Source and v0.4 schema checks passed", flush=True)
    with tempfile.TemporaryDirectory(dir=".lake") as temp:
        directory = Path(temp).resolve()
        audit_statements(directory)
        roots = directory / "support.txt"
        subprocess.run(["lake", "env", "lean", "--run", "CheckSignatures.lean", str(roots)],
                       check=True)
        output = subprocess.check_output(["lake", "env", "lean", "CheckAxioms.lean"], text=True)
        print(output, flush=True)
        for name in names:
            require(f"'{name}' depends on axioms: [{', '.join(AXIOMS)}]" in output, name)
        support = roots.read_text().splitlines()
        require(support, "Expected public support theorems")
        replay(directory, names)
        replay(directory, names + support)


if __name__ == "__main__":
    main()
