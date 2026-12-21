#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

# 1. Verify zero binary float literals and zero assert statements in verify.py
python3 -OB - << 'EOF'
import ast, pathlib
src = pathlib.Path("verify.py").read_text(encoding="utf-8")
tree = ast.parse(src, filename="verify.py")
for node in ast.walk(tree):
    if isinstance(node, ast.Assert):
        raise ValueError(f"assert found at line {node.lineno}")
    if isinstance(node, ast.Constant) and isinstance(node.value, float):
        raise ValueError(f"float literal {node.value!r} found at line {node.lineno}")
    if isinstance(node, ast.Name) and node.id == "float":
        raise ValueError(f"float() reference found at line {node.lineno}")
print("AST CHECK PASS: 0 asserts, 0 float literals, 0 float() calls in verify.py")
EOF

# 2. Run exact int/Fraction verification suite under python3 -OB
python3 -OB verify.py

# 3. Validate merged 29cbb415 + delta DAG under python3 -OB
MERGED="$(mktemp -d "$PWD/.merged_w29b.XXXXXX")"
trap 'rm -rf "$MERGED"' EXIT

cp base_native/query_graph.py "$MERGED/query_graph.py"
cat base_native/claims.jsonl delta_claims.jsonl > "$MERGED/claims.jsonl"

python3 -OB - "$MERGED/objects.yaml" << 'EOF'
import sys, yaml
with open("base_native/objects.yaml", encoding="utf-8") as f:
    base = yaml.safe_load(f)
with open("delta_objects.yaml", encoding="utf-8") as f:
    delta = yaml.safe_load(f)
merged = {
    "objects": list(base["objects"]) + list(delta["objects"]),
    "counterexamples": list(base["counterexamples"]) + list(delta["counterexamples"]),
}
with open(sys.argv[1], "w", encoding="utf-8") as f:
    yaml.safe_dump(merged, f, sort_keys=False)
EOF

python3 -OB "$MERGED/query_graph.py" --validate
echo "REPRODUCE PASS"
