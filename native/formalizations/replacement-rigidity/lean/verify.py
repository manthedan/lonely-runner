"""After lake build, run python3 verify.py [path/to/v0.4.schema.json]."""

import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.request import urlopen

import jsonschema
import yaml


SCHEMA = "https://raw.githubusercontent.com/mathlib-initiative/formalization.yaml/main/schema/v0.4.schema.json"
MATHLIB = "b19a33db3379b26e9dd8e640ee93c4f0548fca0a"
AXIOMS = ["propext", "Classical.choice", "Quot.sound"]


def ensure(ok, reason):
    if not ok:
        raise RuntimeError(reason)


def output(*args, **kwargs):
    return subprocess.check_output(args, text=True, **kwargs).strip()


def project():
    ensure(output("lake", "env", "lean", "--version").startswith("Lean (version 4.37.0,"), "Lean version")
    ensure(Path("lean-toolchain").read_text().strip() == "leanprover/lean4:v4.37.0", "Toolchain pin")
    deps = json.loads(Path("lake-manifest.json").read_text())["packages"]
    ensure([d["rev"] for d in deps if d["name"] == "mathlib"] == [MATHLIB], "Mathlib revision")
    ensure(output("git", "-C", ".lake/packages/mathlib", "rev-parse", "HEAD") == MATHLIB,
           "Installed Mathlib revision")
    config = json.loads(Path("comparator.json").read_text())
    names = config["theorem_names"]
    ensure(len(set(names)) == len(names) > 0, "Duplicate or missing theorem target")
    ensure(config["definition_names"] == [] and config["enable_nanoda"] is True, "Comparator settings")
    ensure(sorted(config["permitted_axioms"]) == sorted(AXIOMS), "Comparator axioms")
    ensure(config["challenge_module"] == "Challenge" and config["solution_module"] == "Solution",
           "Comparator modules")
    files = [*Path.cwd().glob("*.lean"), *Path("ReplacementRigidity").rglob("*.lean")]
    lengths = []
    for file in files:
        code = file.read_text()
        challenge = file.name == "Challenge.lean"
        lengths.append(len(code.splitlines()))
        ensure(code.startswith("module\n") and lengths[-1] <= (210 if challenge else 350), file)
        if challenge:
            imports = re.findall(r"^(?:public )?import (.+)$", code, re.M)
            ensure(imports and all(s.startswith("Mathlib.") for s in imports), "Challenge imports")
            heads = re.split(r"^theorem ", code, flags=re.M)[1:]
            ensure(["ReplacementRigidity." + h.split()[0] for h in heads] == names, "Challenge coverage")
            ensure(all(h.count(":= by\n  sorry\n") == 1 for h in heads), "Challenge holes")
            code = code.replace(":= by\n  sorry\n", "")
        ensure(not re.search(r"\b(sorry|admit|axiom|native_decide|unsafe|implemented_by|extern)\b", code), file)
    challenge_lines = len(Path("Challenge.lean").read_text().splitlines())
    print(f"{len(files)} Lean files, {sum(lengths)} lines, longest {max(lengths)}, "
          f"Challenge {challenge_lines}")
    data = yaml.safe_load(Path("formalization.yaml").read_text())
    if len(sys.argv) == 2:
        schema = json.loads(Path(sys.argv[1]).read_text())
    else:
        with urlopen(SCHEMA, timeout=30) as src:
            schema = json.load(src)
    ensure(schema["$id"] == SCHEMA, "Schema identifier")
    jsonschema.validate(data, schema)
    ensure(data["version"] == "v0.4", "Metadata version")
    ensure(data["project"]["authors"] == ["Daniel Dubats"], "Author metadata")
    ensure(data["project"]["license"] == "MIT" and Path("LICENSE").read_text().startswith("MIT License"),
           "License metadata")
    ensure(data["status"]["axioms"] == AXIOMS and data["status"]["sorry_count"] == 0,
           "Project status")
    results = data["status"]["main_results"]
    ensure(names == [r["declaration"] for r in results], "Metadata and comparator targets differ")
    ensure(all(r["axioms"] == AXIOMS and r["sorry_count"] == 0 for r in results), "Result status")
    ensure(all(r["file"] == "Solution.lean" and r["comparator_config"] == "comparator.json"
               for r in results), "Result paths")
    readme = Path("README.md").read_text()
    definitions = re.findall(r"^def (\w+)", Path("Challenge.lean").read_text(), re.M)
    ensure(len(definitions) == 20, "Shared definition count")
    for name in [*names, *definitions]:
        ensure(name.split(".")[-1] in readme, f"Missing README entry for {name}")
    for doc in (Path("README.md"), Path("../README.md")):
        body = doc.read_text()
        ensure("MIT" in body, f"Missing license in {doc}")
        for link in re.findall(r"\]\(([^)]+)\)", body):
            if not link.startswith("https://"):
                ensure((doc.parent / link).is_file(), f"Broken link in {doc}: {link}")
    print("Palomar v0.4 schema and source checks passed")
    return names


def isolated(temp, names):
    # Keep only the cached dependency libraries. Lean also knows its own sysroot.
    paths = output("lake", "env", "printenv", "LEAN_PATH").split(os.pathsep)
    packages = Path(".lake/packages").resolve()
    deps = [str(Path(p).resolve()) for p in paths if Path(p).resolve().is_relative_to(packages)]
    env = dict(os.environ, LEAN_PATH=os.pathsep.join([str(temp), *deps]))
    lean = output("lake", "env", "which", "lean")
    for file in ("Challenge.lean", "CheckStatements.lean"):
        shutil.copyfile(file, temp / file)
    log = output(lean, "-o", "Challenge.olean", "Challenge.lean", cwd=temp, env=env)
    warnings = [s for s in log.splitlines() if "warning:" in s]
    ensure(len(warnings) == len(names) and all("declaration uses `sorry`" in s for s in warnings), log)
    tests = Path("CheckStatements.lean").read_text()
    ensure(re.findall(r"^import (.+)$", tests, re.M) == ["Challenge"], "Statement test imports")
    ensure({"ReplacementRigidity." + n for n in re.findall(r"^#check \((\w+)", tests, re.M)} == set(names),
           "Statement test coverage")
    output(lean, "-DwarningAsError=true", "CheckStatements.lean", cwd=temp, env=env)
    print("Fresh statement audit passed")


def replay(temp, names):
    print(f"Nanoda with {len(names)} roots", flush=True)
    export = temp / "solution.jsonl"
    with export.open("wb") as dest:
        subprocess.run(["lake", "env", "leanexport", "Solution", "--", *names], stdout=dest, check=True)
    config = temp / "nanoda.json"
    config.write_text(json.dumps(dict(
        export_file_path=str(export), num_threads=8, stack_size_bytes=268435456,
        nat_extension=True, string_extension=True, permitted_axioms=AXIOMS,
        unpermitted_axiom_hard_error=True, print_success_message=True, pp_to_stdout=True,
    )))
    subprocess.run(["lake", "env", "nanoda_bin", str(config)], check=True)


def main():
    names = project()
    with tempfile.TemporaryDirectory(dir=".lake") as directory:
        temp = Path(directory).resolve()
        isolated(temp, names)
        roots = temp / "roots.txt"
        print(output("lake", "env", "lean", "-DwarningAsError=true", "--run",
                     "CheckSignatures.lean", str(roots)), flush=True)
        axioms = output("lake", "env", "lean", "-DwarningAsError=true", "CheckAxioms.lean")
        print(axioms)
        ensure(axioms.splitlines() == [
            f"'{n}' depends on axioms: [{', '.join(AXIOMS)}]" for n in names
        ], "Axiom audit")
        extended = sorted(set(roots.read_text().splitlines()))
        ensure(set(names) < set(extended), "Extended theorem coverage")
        replay(temp, names)
        replay(temp, extended)


if __name__ == "__main__":
    main()
