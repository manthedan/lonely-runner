"""Exact companion checks for Wave 59C."""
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
    root = HERE.with_name("wave58c")
    manifest = (root / "manifest.json").read_bytes()
    check(hashlib.sha256(manifest).hexdigest() ==
          "a65cd49c7952c7c4a2375d3fd250851323deef4a053e65db18ab54779bb3f5f4", "source manifest")
    for name, digest in json.loads(manifest)["files"].items():
        check(hashlib.sha256(root.joinpath(name).read_bytes()).hexdigest() == digest, name)
    sys.path.insert(0, str(root))
    import verify
    return verify


if __name__ == "__main__":
    cards = [json.loads(line) for line in (HERE / "delta_claims.jsonl").read_text().splitlines()]
    proof = original()
    source = (HERE.with_name("wave58c") / "delta_claims.jsonl").read_text()
    ids = {json.loads(line)["id"] for line in source.splitlines()}
    check({c["id"] for c in cards if c["status"] == "DOUBLE_AUDITED"}
          == ids, "audit scope")
    # Recompute strict closure with the simplified projection at every late node.
    def tighten(matrix, i, j, bound):
        if matrix[i][j] <= bound:
            return matrix
        if bound * matrix[j][i] <= 1:
            return None
        result = []
        for row in matrix:
            cost = row[i] * bound
            result.append(row if cost >= row[j] else tuple(
                min(old, cost * suffix) for old, suffix in zip(row, matrix[j])))
        return tuple(result)

    initial = tuple(tuple(F(1 if i <= j else 24) for j in range(6)) for i in range(6))
    stack = [(initial, 0, 1)]
    nodes = late = 0
    while stack:
        matrix, i, u = stack.pop()
        nodes += 1
        if u * matrix[0][i] > 6:
            late += 1
            check(u >= 8 and matrix[0][5] <= matrix[0][i]*matrix[i][5] <= matrix[i][5],
                  "closed bounds")
            left = F(1, matrix[0][5])
            check(F(6, u*matrix[i][5]) < left < min(matrix[5][0], F(u, 6)*matrix[5][i]),
                  "strict projection")
        for j in range(6):
            if i == j:
                continue
            w = 8 + 7*max(0, (F(u, matrix[i][j])-1)//7)
            while w-2 < u*matrix[j][i]:
                child = tighten(matrix, i, j, F(u, w-2))
                if child:
                    child = tighten(child, j, i, F(w, u))
                    if child:
                        stack.append((child, j, w))
                w += 7
    check((nodes, late) == (140876, 9935), "chain counts")
    print("PASS all late lower endpoints")
