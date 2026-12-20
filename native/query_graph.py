#!/usr/bin/env python3
"""Query and validate the LLM-native LRC claim/obstruction DAG (requires PyYAML)."""
import argparse
import json
import pathlib
import re
from collections import Counter, deque

import yaml

DIR = pathlib.Path(__file__).resolve().parent


CLAIM_STATUSES = {
    "theorem": {"LEAN_VERIFIED", "DRAFT_REPLAYED", "DRAFT_MAIN_REPO",
                "AUDITED", "DOUBLE_AUDITED", "PROVED_UNAUDITED"},
    "barrier": {"AUDITED", "DOUBLE_AUDITED", "PROVED_UNAUDITED"},
    "falsified": {"FALSIFIED"},
    "open_bridge": {"OPEN"},
}
OBJECT_STATUSES = {
    "core_invariant": {"core"},
    "proto_definition": {"lean_verified", "audited", "double_audited",
                         "open_investigation", "proved_unaudited"},
}
EXAMPLE_KINDS = {"finite_set", "finite_tuple", "finite_family", "family",
                 "point_process", "profinite_function"}


def unique_mapping(pairs):
    result = {}
    for key, value in pairs:
        if not isinstance(key, str) or key in result:
            raise ValueError(f"Invalid or duplicate key {key!r}")
        result[key] = value
    return result


class CardLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        return unique_mapping(self.construct_pairs(node, deep=deep))


def check_fields(card, strings, arrays):
    if not isinstance(card, dict) or card.keys() != strings | arrays:
        raise ValueError(f"Expected fields {sorted(strings | arrays)}")
    for field in strings:
        if not isinstance(card[field], str) or not card[field].strip():
            raise ValueError(f"Expected nonempty string for {field}")
    for field in arrays:
        values = card[field]
        if not isinstance(values, list) or any(not isinstance(v, str) or not v.strip() for v in values):
            raise ValueError(f"Expected string array for {field}")
        if len(set(values)) != len(values):
            raise ValueError(f"Duplicate entries in {field}")
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", card["id"]):
        raise ValueError(f"Invalid ID {card['id']!r}")


def check_claim(card):
    check_fields(card, {"id", "kind", "status", "hypotheses", "conclusion", "source"},
                 {"depends_on", "killed_by"})
    if card["status"] not in CLAIM_STATUSES.get(card["kind"], set()):
        raise ValueError(f"{card['id']}: invalid kind/status")


def load_claims():
    claims = {}
    with open(DIR / "claims.jsonl", encoding="utf-8") as f:
        for lineno, line in enumerate(f, 1):
            if not line.strip():
                continue
            try:
                card = json.loads(line, object_pairs_hook=unique_mapping)
                check_claim(card)
                cid = card["id"]
                if cid in claims:
                    raise ValueError(f"Duplicate claim id {cid}")
            except ValueError as exc:
                raise ValueError(f"claims.jsonl:{lineno}: {exc}") from exc
            claims[cid] = card
    if not claims:
        raise ValueError("Empty claim graph")
    return claims


def load_object_ids():
    with open(DIR / "objects.yaml", encoding="utf-8") as f:
        groups = yaml.load(f, Loader=CardLoader)
    if not isinstance(groups, dict) or groups.keys() != {"objects", "counterexamples"}:
        raise ValueError("Expected objects and counterexamples sections")
    ids = set()
    for section, cards in groups.items():
        if not isinstance(cards, list):
            raise ValueError(f"{section} must be a list")
        for card in cards:
            if section == "objects":
                check_fields(card, {"id", "kind", "symbol", "definition", "status", "source"},
                             {"invariants"})
                if card["status"] not in OBJECT_STATUSES.get(card["kind"], set()):
                    raise ValueError(f"{card['id']}: invalid object kind/status")
            else:
                check_fields(card, {"id", "kind", "definition"}, {"properties"})
                if card["kind"] not in EXAMPLE_KINDS:
                    raise ValueError(f"{card['id']}: invalid counterexample kind")
            if card["id"] in ids:
                raise ValueError(f"Duplicate object id {card['id']}")
            ids.add(card["id"])
    return ids


def validate(claims, obj_ids):
    errors = [f"Duplicate claim/object ID: {cid}" for cid in claims.keys() & obj_ids]
    for cid, card in claims.items():
        try:
            check_claim(card)
            if card["id"] != cid:
                errors.append(f"{cid}: claim key and ID differ")
        except ValueError as exc:
            errors.append(f"{cid}: {exc}")
    if errors:
        return errors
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

    try:
        claims = load_claims()
        obj_ids = load_object_ids()
    except (OSError, ValueError, yaml.YAMLError) as exc:
        p.error(str(exc))
    errors = validate(claims, obj_ids)
    if errors:
        p.error("\n".join(errors))
    if args.deps and args.deps not in claims:
        p.error(f"Unknown claim id: {args.deps}")
    if args.validate or args.summary or not any([args.open, args.killed, args.barriers, args.deps]):
        counts = Counter(c["status"] for c in claims.values())
        print(f"DAG VALID: {len(claims)} claims, {len(obj_ids)} objects/counterexamples, 0 dangling references, 0 cycles | {dict(counts)}")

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
