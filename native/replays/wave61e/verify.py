"""Exact companion checks for wave61e."""
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent


def check(ok, label):
    if not ok:
        raise ValueError(label)


def cards(root):
    rows = (root / "delta_claims.jsonl").read_text().splitlines()
    result = {c["id"]: c for c in map(json.loads, rows)}
    check(len(result) == len(rows), "duplicate claim")
    return result


current = cards(HERE)

source = HERE.with_name("wave60e")
manifest = (source / "manifest.json").read_bytes()
check(hashlib.sha256(manifest).hexdigest() ==
      "e224cbea7d79949d88e8efe706498a22065bb9be66e21d3bf543fff9c3b44c69", "source manifest")
for name, digest in json.loads(manifest)["files"].items():
    check(hashlib.sha256(source.joinpath(name).read_bytes()).hexdigest() == digest, name)
before = cards(source)
check(current.keys() == before.keys(), "audit scope")
for cid, card in current.items():
    status = "AUDITED"
    check(card["status"] == status, cid)
    for field in ("kind", "hypotheses", "conclusion", "depends_on"):
        check(card[field] == before[cid][field], field)

m, D, B, M = 226, 8, 51, 12
r = F(1, m+1)
H = sum(F(1, j) for j in range(1, D+1))
Z = 1 + F(sum(F(1, j*j) for j in range(1, D+1)), 2*H*H)
G = B - F(m, 2*H*Z)
q = 1 - 4*(M*M-1)*r*r
C = (D + 10*B*r*r*D*(D+1))/H
check(G > 0 and q > 0 and m*C*C < M*q*Z*G*G, "positive mean")
cutoff = max(j for j in range(B+1) if max(B-j, 0))
check(2*cutoff+M-1 == 111 < 113 < (m+2)//2 == 114, "degree")
print("PASS wave61e", len(current), "cards")
