"""Exact companion checks for Wave 59H."""
import json
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent


def check(ok, label):
    if not ok:
        raise ValueError(label)


if __name__ == "__main__":
    cards = [json.loads(line) for line in (HERE / "delta_claims.jsonl").read_text().splitlines()]
    from collections import Counter
    groups = Counter(c["id"].split("_")[1] for c in cards)
    check(groups == {"W56A": 2, "W56B": 2, "W56E": 1, "W45D": 4,
                     "W46C": 4, "W44C": 6, "W42D": 7, "W43C": 4}, "groups")
    check(len({c["id"] for c in cards}) == 30 and
          all(c["status"] == "DOUBLE_AUDITED" and c["id"] not in
              {"FALSE_W56B_SEVEN", "THM_W45D_SPARSE"} for c in cards), "scope")
    check(all(F(v, 2) % 1 == F(1, 2) for v in (1, 3, 5)), "primitive translation")
    for k in range(2, 20):
        for h in range(1, k+1):
            q = F(2, k)
            history = [F(1)] * h
            for i in range(1, k+1):
                history.append(history[-1] - q*history[-h])
                if i <= h:
                    check(history[-1] == 1-i*q, "initial delay window")
    print("PASS 30 second opinions and boundary checks")
