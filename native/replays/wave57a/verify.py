"""Exact companion checks for Wave 57A."""
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

ORIGINAL = Path(__file__).resolve().parent.with_name("wave56a")


def check(ok, label):
    if not ok:
        raise ValueError(label)


def integrity():
    manifest = ORIGINAL.joinpath("manifest.json").read_bytes()
    check(hashlib.sha256(manifest).hexdigest() ==
          "019a6d50cd1db345daa1d26578dcdf92bbd53a10f8cbe7ca46009a9396ac0b61", "manifest")
    for name, digest in json.loads(manifest)["files"].items():
        check(hashlib.sha256(ORIGINAL.joinpath(name).read_bytes()).hexdigest() == digest, name)


if __name__ == "__main__":
    integrity()
    sys.path.insert(0, str(ORIGINAL))
    import verify as proof

    # Audit the open support and envelope at endpoints and between crossings.
    F = Fraction
    initial = tuple(tuple(F(1 if i <= j else 16) for j in range(5)) for i in range(5))
    profiles = set()
    nodes = 0
    for bounds, i, u in proof.tree(initial, 0, 1):
        nodes += 1
        B = proof.impose(bounds, i, 0, F(u, 5))
        if B:
            profiles.add((F(1, B[0][4]), B[4][0], u*B[0][i], u*B[4][i], i))
    check((nodes, len(profiles)) == (3333, 103), "chain projection")
    cuts = {v for l, h, *_ in profiles for v in (l, h)}
    heights = {c for _, _, c, _, _ in profiles}
    numerators = {d for _, _, _, d, _ in profiles}
    cuts.update(F(d, c) for c in heights for d in numerators if 5 <= F(d, c) <= F(1235, 187))
    ordered = sorted(cuts)
    check(len(cuts) == 519, "critical ratios")
    for e in cuts | {F(a+b, 2) for a, b in zip(ordered, ordered[1:])}:
        active = [(min(c, F(d, e)), i) for l, h, c, d, i in profiles if l < e < h]
        check(bool(active) == (5 < e < F(1235, 187)), e)
        if active:
            peak = max(value for value, _ in active)
            bump = F(49, e) if F(85, 13) < e < F(361, 55) else 0
            check(peak == max(7, F(475, 11*e), min(F(2527, 319), F(89167, 2057*e)), bump), e)
            check(any(v == peak and i in (0, 4) for v, i in active) ==
                  (e >= F(89167, 14399)), ("attainment", e))
    check(proof.first_scaled((79, 228, 300, 396, 518)) == 6*F(553, 444), "integer bump")
    print("Profile cuts and intervening cells checked", len(cuts))
