"""Exact companion checks for Wave 59E."""
import contextlib
import io
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def check(ok, label):
    if not ok:
        raise ValueError(label)


def original():
    root = HERE.with_name("wave58e")
    manifest = (root / "manifest.json").read_bytes()
    check(hashlib.sha256(manifest).hexdigest() ==
          "202ad30f6ced2220f763b6355e74be1e4b5ce0add9186cdfec2a1ee2d3ba9027", "source manifest")
    for name, digest in json.loads(manifest)["files"].items():
        check(hashlib.sha256(root.joinpath(name).read_bytes()).hexdigest() == digest, name)
    sys.path.insert(0, str(root))
    import verify
    return verify


if __name__ == "__main__":
    cards = [json.loads(line) for line in (HERE / "delta_claims.jsonl").read_text().splitlines()]
    proof = original()
    source = (HERE.with_name("wave58e") / "delta_claims.jsonl").read_text()
    ids = {json.loads(line)["id"] for line in source.splitlines()}
    check({c["id"] for c in cards if c["status"] == "AUDITED"}
          == ids, "audit scope")
    for w in range(1, 64, 2):
        r = pow(w, -1, 64)
        for b in (1, 2):
            for z in range(b):
                check((b*r*w-1-z) % 64 == b-1-z, "reflected anchor")
    check(len(list(proof.keys(5))) == 136, "five-row keys")
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        proof.companions(5)
    check(output.getvalue().split()[-5:] == ["5", "136", "1591778", "0", "0"],
          "keys, paths and surviving layers")
    print(output.getvalue().strip())
