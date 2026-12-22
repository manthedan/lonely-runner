"""Exact companion checks for Wave 59A."""
import hashlib
import json
import sys
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent


def check(ok, label):
    if not ok:
        raise ValueError(label)


def original():
    root = HERE.with_name("wave58a")
    manifest = (root / "manifest.json").read_bytes()
    check(hashlib.sha256(manifest).hexdigest() ==
          "1472f9c6163c0b040d207e926895dafdca9b11aeb7b119410a61744d826a7ab2", "source manifest")
    for name, digest in json.loads(manifest)["files"].items():
        check(hashlib.sha256(root.joinpath(name).read_bytes()).hexdigest() == digest, name)
    sys.path.insert(0, str(root))
    import verify
    return verify


if __name__ == "__main__":
    cards = [json.loads(line) for line in (HERE / "delta_claims.jsonl").read_text().splitlines()]
    proof = original()
    source = (HERE.with_name("wave58a") / "delta_claims.jsonl").read_text()
    ids = {json.loads(line)["id"] for line in source.splitlines()}
    check({c["id"] for c in cards if c["status"] == "AUDITED"}
          == ids, "audit scope")
    low, high, a = F(1, 320), F(1, 300), F(299, 900)
    critical = proof.contact()
    check(critical == F(81224483961, 25088742400000), "price root")
    prefix, tail = F(43971, 512000), F(27074827987, 26214400000000)
    gaps = [F(b * (1 + prefix), 6) + tail - F(b, 2)
            for b in (low, critical, high)]
    check(gaps[0] > gaps[1] == 0 > gaps[2], "price minus budget")
    check(3 - 2*a > 2 + high and 2*a < 1-a and F(a, 2) > F(1, 8), "shell")
    check(min(F(3, 2)*(2-a), 4-5*a) > 2+high, "folds")
    print("PASS excess at low, critical, high", gaps)

    # Supplement only. Reuse the tail certificate on compressed pressure bands.
    from math import isqrt, prod
    scale = F(9, 10)
    span = a + low
    check(high + scale*span < a and scale > F(1, 2), "reflected shell")
    check(scale*span < 1-a and span < 1-high, "unused and pure slots")
    packing = F(1-a, 3) + a
    check(499*scale*tail > 1-packing, "omitted-denominator excess")
    primes = [p for p in range(3, 10001, 2)
              if all(p % d for d in range(3, isqrt(p)+1, 2))]
    avoid = prod(F(p-1, p) for p in primes if p <= 500)
    loss = sum(F(1, p*p) for p in primes if p > 500) + F(1, 10000)
    check(avoid > F(5, 28) and loss < F(1, 2500), "prefix sieve")
    check(avoid*(1-500*loss) > F(1, 7), "Markov")
    excess = high*F(8, 42) + tail - F(high, 2)
    check(excess > 0, "supplementary exclusion at H")
    print("PASS supplementary price excess", excess)
