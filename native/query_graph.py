#!/usr/bin/env python3
"""Query and validate the LLM-native LRC claim/obstruction DAG (stdlib only)."""
import argparse
import json
import pathlib
import re
import sys
from collections import Counter, deque

DIR = pathlib.Path(__file__).resolve().parent


def load_claims():
    claims = {}
    with open(DIR / "claims.jsonl") as f:
        for lineno, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            obj = json.loads(line)
            cid = obj["id"]
            if cid in claims:
                raise ValueError(f"Duplicate claim id {cid} at line {lineno}")
            claims[cid] = obj
    return claims


def load_object_ids():
    ids = set()
    with open(DIR / "objects.yaml") as f:
        for line in f:
            m = re.match(r"^\s*-\s+id:\s*(\S+)", line)
            if m:
                ids.add(m.group(1))
    return ids


def validate(claims, obj_ids):
    errors = []
    for cid, c in claims.items():
        for dep in c.get("depends_on", []):
            if dep not in claims:
                errors.append(f"{cid}: dangling depends_on '{dep}'")
        for killer in c.get("killed_by", []):
            if killer not in obj_ids and killer not in claims:
                errors.append(f"{cid}: dangling killed_by '{killer}'")
    # Acyclicity check (Kahn)
    indeg = {cid: 0 for cid in claims}
    adj = {cid: [] for cid in claims}
    for cid, c in claims.items():
        for dep in c.get("depends_on", []):
            if dep in claims:
                adj[dep].append(cid)
                indeg[cid] += 1
    q = deque([cid for cid, d in indeg.items() if d == 0])
    seen = 0
    while q:
        u = q.popleft()
        seen += 1
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    if seen != len(claims):
        errors.append(f"Cycle detected in claims DAG (visited {seen}/{len(claims)})")
    return errors


def transitive_deps(claims, target):
    if target not in claims:
        raise KeyError(f"Unknown claim id: {target}")
    seen, stack = set(), list(claims[target].get("depends_on", []))
    while stack:
        u = stack.pop()
        if u not in seen:
            seen.add(u)
            stack.extend(claims[u].get("depends_on", []))
    return sorted(seen)


def main():
    p = argparse.ArgumentParser(description="Validate & query LRC LLM-native claims DAG")
    p.add_argument("--validate", action="store_true")
    p.add_argument("--summary", action="store_true")
    p.add_argument("--open", action="store_true")
    p.add_argument("--killed", action="store_true")
    p.add_argument("--barriers", action="store_true")
    p.add_argument("--deps", metavar="CLAIM_ID")
    args = p.parse_args()

    claims = load_claims()
    obj_ids = load_object_ids()

    if args.validate or not any([args.summary, args.open, args.killed, args.barriers, args.deps]):
        errs = validate(claims, obj_ids)
        if errs:
            for e in errs:
                print("ERROR:", e, file=sys.stderr)
            sys.exit(1)
        counts = Counter(c["status"] for c in claims.values())
        print(f"DAG VALID: {len(claims)} claims, {len(obj_ids)} objects/counterexamples | {dict(counts)}")

    if args.open:
        print("\n=== OPEN BRIDGES ===")
        for cid, c in claims.items():
            if c["status"] == "OPEN":
                print(f"- {cid}: {c['conclusion']}")
                print(f"    deps={c['depends_on']} | {c['source']}")

    if args.barriers:
        print("\n=== PROVED BARRIERS ===")
        for cid, c in claims.items():
            if c["kind"] == "barrier":
                print(f"- {cid} [{c['status']}]: {c['conclusion']}")

    if args.killed:
        print("\n=== FALSIFIED CLAIMS (DO NOT REPEAT) ===")
        for cid, c in claims.items():
            if c["status"] == "FALSIFIED":
                print(f"- {cid} (killed_by={c['killed_by']}): {c['conclusion']}")

    if args.deps:
        deps = transitive_deps(claims, args.deps)
        print(f"\n=== TRANSITIVE DEPS OF {args.deps} ({len(deps)}) ===")
        for d in deps:
            c = claims[d]
            print(f"- {d} [{c['status']}]: {c['conclusion']}")


if __name__ == "__main__":
    main()
