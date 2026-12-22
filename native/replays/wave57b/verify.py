"""Exact companion checks for Wave 57B."""
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

ORIGINAL = Path(__file__).resolve().parent.with_name("wave56b")


def check(ok, label):
    if not ok:
        raise ValueError(label)


def integrity():
    manifest = ORIGINAL.joinpath("manifest.json").read_bytes()
    check(hashlib.sha256(manifest).hexdigest() ==
          "d264fa7a2d8159f45e8dd4eb24cc282d8b2f51fc1b2f3e8100ba1b50d769d531", "manifest")
    for name, digest in json.loads(manifest)["files"].items():
        check(hashlib.sha256(ORIGINAL.joinpath(name).read_bytes()).hexdigest() == digest, name)


if __name__ == "__main__":
    integrity()
    sys.path.insert(0, str(ORIGINAL))
    import verify as proof

    deps = {
        "THM_W56B_BANDS": {"THM_RETAINED_PAIRS", "THM_RETAINED_SIZE", "THM_GAIN55"},
        "THM_W56B_SHIFTED": {"THM_W27A_UNIFORM_PARSEVAL", "THM_W27A_GCD_SUM_ELEMENTARY"},
    }
    cards = proof.graph.load_claims()
    assurance = proof.graph.compute_transitive_assurance(cards)
    for key, inputs in deps.items():
        check(set(cards[key]["depends_on"]) == inputs, key)
        for name in inputs:
            check(assurance[name] == ("unconditional", []), name)
    proof.thinning()
    proof.shifted()
    proof.history()
    # Iterate the minimal delayed history independently through its first zero.
    history = [1, 1]
    for _ in range(7):
        history.append(max(0, history[-1]-Fraction(2, 7)*history[-2]))
    check(min(history[:-1]) > 0 and history[-1] == 0, history)
