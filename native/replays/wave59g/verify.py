"""Exact companion checks for Wave 59G."""
import json
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent


def check(ok, label):
    if not ok:
        raise ValueError(label)


if __name__ == "__main__":
    cards = [json.loads(line) for line in (HERE / "delta_claims.jsonl").read_text().splitlines()]
    check({c["id"] for c in cards if c["status"] == "AUDITED"} ==
          {"THM_LIFT_TAIL", "THM_THETA_SIEVE_INPUT", "THM_RAW_PROJECTION_INPUT"},
          "legacy promotions")
    # Prime-power representatives and a basis of fiber differences.
    for p, q in ((2, 2), (2, 4), (2, 8), (3, 3), (3, 9), (5, 5)):
        directions = [(1, z) for z in range(q)] + [(z, 1) for z in range(0, q, p)]
        for a in range(q):
            for b in range(q):
                sums = {}
                for x, y in directions:
                    dot = a*x+b*y
                    ramanujan = q*(dot % q == 0) - (q//p)*(dot % (q//p) == 0)
                    perpendicular = gcd(a, b, q) == 1 and dot % q == 0
                    key = (x % (q//p), y % (q//p)) if q > p else ()
                    error = ramanujan - q*perpendicular
                    check(sums.setdefault(key, error) == error, "fiber cancellation")
    print("PASS prime-power transform on fiber differences")
