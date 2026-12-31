#!/usr/bin/env python3
"""Query and validate the LLM-native LRC claim/obstruction DAG."""
import argparse
import json
import pathlib
import re
from collections import Counter, deque
from textwrap import shorten

from graphlib import CycleError, TopologicalSorter

DIR = pathlib.Path(__file__).resolve().parent


CLAIM_STATUSES = {
    "theorem": {"LEAN_VERIFIED", "DRAFT_REPLAYED", "DRAFT_MAIN_REPO",
                "AUDITED", "DOUBLE_AUDITED", "PROVED_UNAUDITED", "LITERATURE"},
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

# LITERATURE needs a bibliographic reference, either "(year), first-last page" or a DOI.
# A preprint link alone is not one. Internal drafts, waves and replays never qualify.
PUBLISHED_REF = re.compile(r"\((?:1[6-9]|20)\d\d\),? (?:no\. ?\d+, )?(?:pp\. ?)?\d+[-\u2013]\d+"
                           r"|\bdoi(?:\.org/|: ?)10\.\d{4,}/\S")
INTERNAL_REF = re.compile(r"(?<![\w/])(?:native|archive|breakthroughs|gain55-preprint|odd-cubes|paper)/"
                          r"|\b[\w-]+\.(?:md|py|sh|lean|jsonl)\b|\bREADME\b|\bWave ?\d|\bblueprint"
                          r"|\blonely-runner\b", re.I)

# Dependency cues in a card's source. A cue governs the claim IDs after it, up to the
# next cue, a semicolon, "|" or sentence end. A parenthesis inherits the cue and
# restores it on closing. File names and URLs never count as citations.
_USES = (r"(?:\b(?:re)?us(?:es?|ing)|\bassum(?:es?|ing)|\bdepend(?:s|ing|ent)?[ _]on"
         r"|\brest(?:s|ing)?\ on|\brel(?:y|ies|ying)\ on|\bvia)\b")
SOURCE_TOKEN = re.compile(rf"""
    (?P<path>https?://\S+|(?:[\w.-]+/)*[\w.-]+\.(?:md|py|sh|lean|jsonl?|yaml|tex|pdf|out)\b)
  | (?P<skip>\b(?:not(?!\ only)|never|without|removed|pruned|dropped|spurious)\s+(?:\w+\s+)?{_USES}
      |\bno\s+(?:longer\s+)?{_USES}
      |\binterfac(?:es?|ed|ing)\ with\b|\bcontrast(?:s|ed|ing)?\ with\b
      |\b(?:refin|supersed|replac|compar|improv|generaliz|resolv)(?:es?|ed|ing)\b
      |\b(?:extend|strengthen|sharpen)(?:s|ed|ing)?\b|\bpartial\b|\binstead\ of\b|\brather\ than\b
      |\bsee\b|\bcf\b|\b(?:in)?compatible\ with\b|\baudit(?:s|ed)?\ (?=(?-i:[A-Z][A-Z0-9]*_)))
  | (?P<use>{_USES}(?:\ (?:the|only|now))*(?:\ (?:double-)?audited)?)
  | (?P<id>\b[A-Za-z][A-Za-z0-9]*_\w+)
  | (?P<open>\()
  | (?P<close>\))
  | (?P<end>[;|]|(?<!\be\.g)(?<!\bi\.e)(?<!\bcf)(?<!\bvs)(?<!\bal)(?<!\bThm)(?<!\bProp)(?<!\bSec)[.!?](?=\s))
""", re.X | re.I)


def unique_mapping(pairs):
    result = {}
    for key, value in pairs:
        if not isinstance(key, str) or key in result:
            raise ValueError(f"Invalid or duplicate key {key!r}")
        result[key] = value
    return result


def parse_objects(raw):
    try:
        return json.loads(raw, object_pairs_hook=unique_mapping)
    except json.JSONDecodeError:
        try:
            import yaml
        except ImportError as exc:
            raise ValueError("Non-JSON object cards require PyYAML") from exc

    class CardLoader(yaml.SafeLoader):
        def construct_mapping(self, node, deep=False):
            return unique_mapping(self.construct_pairs(node, deep=deep))

    try:
        return yaml.load(raw, Loader=CardLoader)
    except yaml.YAMLError as exc:
        raise ValueError(str(exc)) from exc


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
    choices = {
        "lifecycle": {"active", "superseded"},
        "open_tier": {"flagship", "bridge", "wave_local"},
        "novelty": {"new", "replay", "literature", "unknown"},
    }
    keys = set(card) if isinstance(card, dict) else set()
    optional = keys & (set(choices) | {"citation", "parent_wall", "superseded_by"})
    check_fields(card, {"id", "kind", "status", "hypotheses", "conclusion", "source"} | optional,
                 {"depends_on", "killed_by"} | (keys & {"evidence_paths"}))
    for field, allowed in choices.items():
        if field in card and card[field] not in allowed:
            raise ValueError(f"Invalid {field}")
    if "open_tier" in card and card["status"] != "OPEN":
        raise ValueError("Only OPEN cards have open_tier")
    if ("superseded_by" in card) != (card.get("lifecycle") == "superseded"):
        raise ValueError("superseded_by and lifecycle=superseded go together")
    for path in card.get("evidence_paths", []):
        if (pathlib.PureWindowsPath(path).anchor or ".." in pathlib.Path(path).parts
                or chr(92) in path or chr(0) in path):
            raise ValueError(f"Invalid evidence path {path!r}")
    if card["status"] not in CLAIM_STATUSES.get(card["kind"], set()):
        raise ValueError(f"{card['id']}: invalid kind/status")
    if card["status"] == "LITERATURE":
        if card.get("novelty") != "literature":
            raise ValueError("LITERATURE requires novelty=literature")
        if card["depends_on"] or card.get("evidence_paths"):
            raise ValueError("LITERATURE is an external input, with no depends_on or evidence_paths")
        if INTERNAL_REF.search(card["source"] + " " + card.get("citation", "")):
            raise ValueError("LITERATURE cannot cite an internal draft or replay")
        if not PUBLISHED_REF.search(card.get("citation", "")):
            raise ValueError("LITERATURE citation needs a published reference: "
                             "journal volume (year), pages, or a DOI")


def source_dependencies(card, claims):
    """Claim IDs that the source text says the proof uses, in order of appearance."""
    found, governed, outer = [], False, []
    for match in SOURCE_TOKEN.finditer(card["source"]):
        kind = match.lastgroup
        if kind == "id":
            cid = match.group()
            if governed and cid in claims and cid != card["id"] and cid not in found:
                found.append(cid)
        elif kind == "open":
            outer.append(governed)
        elif kind == "close":
            governed = outer.pop() if outer else False
        elif kind != "path":
            governed = kind == "use"
    return found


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
        groups = parse_objects(f.read())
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
        for field in ("parent_wall", "superseded_by"):
            if field in c and c[field] not in claims:
                errors.append(f"{cid}: dangling {field} {c[field]}")
        seen, up = {cid}, c.get("parent_wall")
        while up in claims and up not in seen:
            seen.add(up)
            up = claims[up].get("parent_wall")
        if up in seen:
            errors.append(f"{cid}: parent_wall loop through {up}")
        for dep in c.get("depends_on", []):
            if dep not in claims:
                errors.append(f"{cid}: dangling depends_on '{dep}'")
        for dep in source_dependencies(c, claims):
            if dep not in c["depends_on"]:
                errors.append(f"{cid}: source says the proof uses {dep}, missing from depends_on")
        for killer in c.get("killed_by", []):
            if killer not in obj_ids and killer not in claims:
                errors.append(f"{cid}: dangling killed_by '{killer}'")
    if not errors:
        try:
            results = compute_transitive_assurance(claims)
        except CycleError as exc:
            return [f"Cycle detected in claims DAG: {exc}"]
        for cid, (tier, path) in results.items():
            if tier == "invalid":
                errors.append(f"{cid}: invalid via {' -> '.join(path)} [FALSIFIED]")
        for cid, c in claims.items():
            tier = results.get(c.get("superseded_by"), ("unconditional",))[0]
            if c["status"] == "OPEN" and tier != "unconditional":
                errors.append(f"{cid}: superseded by {c['superseded_by']}, which is {tier}")
    return errors


# LITERATURE is a published external theorem. The repository cites it and did not audit it.
VERIFIED = {"LEAN_VERIFIED", "DOUBLE_AUDITED", "AUDITED", "LITERATURE"}


def compute_transitive_assurance(claims):
    """Map proof IDs to (effective tier, shortest blocking path including self)."""
    graph = {cid: c["depends_on"] for cid, c in claims.items()}
    states = {}
    for cid in TopologicalSorter(graph).static_order():
        status = claims[cid]["status"]
        blockers = [(tier, [cid] + path) for tier, path in
                    (states[d] for d in graph[cid]) if path]
        if status not in VERIFIED:
            blockers.append(("invalid" if status == "FALSIFIED" else "conditional", [cid]))
        # A refutation dominates even a closer unaudited premise.
        states[cid] = min(blockers, default=("unconditional", []),
                          key=lambda item: (item[0] != "invalid", len(item[1])))
    return {cid: state for cid, state in states.items()
            if claims[cid]["kind"] in ("theorem", "barrier")}


def is_open(card):
    """An unanswered question. An answered one keeps status OPEN as history, marked superseded."""
    return card["status"] == "OPEN" and card.get("lifecycle") != "superseded"


def status_counts(claims):
    """Cards per status, with superseded questions counted apart from open ones."""
    return Counter("OPEN (superseded)" if c["status"] == "OPEN" and not is_open(c) else c["status"]
                   for c in claims.values())


def assurance_summary(claims, results):
    counts = Counter(tier for tier, _ in results.values())
    audited = sum(tier == "conditional" and claims[cid]["status"] in VERIFIED
                  for cid, (tier, _) in results.items())
    return (f"unconditional={counts['unconditional']}, conditional={counts['conditional']}, "
            f"conditional_audited={audited}, invalid={counts['invalid']}")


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


# A lookup prints matching cards in full while they fit in one tool result. Past that
# it shortens each one, shows the newest few of each kind and says how many it left out.
LOOKUP_CHARS = 15_000
LOOKUP_ROWS = 20
SECTIONS = {
    "open": ("OPEN QUESTIONS", is_open),
    "barriers": ("PROVED BARRIERS", lambda c: c["kind"] == "barrier"),
    "killed": ("FALSIFIED CLAIMS (DO NOT REPEAT)", lambda c: c["status"] == "FALSIFIED"),
    "theorems": ("THEOREMS", lambda c: c["kind"] == "theorem"),
    "superseded": ("SUPERSEDED QUESTIONS", lambda c: c["status"] == "OPEN" and not is_open(c)),
}


def under_topic(claims, topic):
    """IDs filed below a question, directly or through its narrower questions."""
    children = {}
    for cid, c in claims.items():
        children.setdefault(c.get("parent_wall"), []).append(cid)
    found, stack = set(), list(children.get(topic, []))
    while stack:
        cid = stack.pop()
        if cid not in found:
            found.add(cid)
            stack.extend(children.get(cid, []))
    return found


def look_up(claims, topic=None, words=""):
    """Cards under a question (itself included) that have a word starting with each search word."""
    ids = claims.keys() if topic is None else under_topic(claims, topic) | {topic}
    starts = [re.compile(r"(?<![a-z0-9])" + re.escape(w)) for w in words.lower().split()]
    return [c for cid, c in claims.items() if cid in ids and all(
        s.search(f"{cid} {c['hypotheses']} {c['conclusion']} {c['source']}".lower()) for s in starts)]


def print_topics(claims):
    print("\n=== BROAD AND FLAGSHIP OPEN QUESTIONS (look one up with --topic ID) ===")
    for cid, c in claims.items():
        if is_open(c) and ("parent_wall" not in c or c.get("open_tier") == "flagship"):
            below = [claims[i] for i in under_topic(claims, cid)]
            counts = ", ".join(f"{sum(map(keep, below))} {name}" for name, (_, keep) in SECTIONS.items()
                               if name != "superseded")
            tier = f" [{c['open_tier']}]" if "open_tier" in c else ""
            print(f"- {cid}{tier} ({counts}): {shorten(c['conclusion'], 160, placeholder='…')}")
    loose = sum("parent_wall" not in c and c["status"] != "OPEN" for c in claims.values())
    print(f"{loose} claims are filed under no question. --find WORDS searches every card.")


def print_lookup(claims, cards, sections, show_all=False):
    full = sum(len(c["conclusion"]) for c in cards) <= LOOKUP_CHARS
    hidden = 0
    for title, keep in sections:
        rows = [c for c in reversed(cards) if keep(c)]  # newest first
        if rows:
            print(f"\n=== {title} ({len(rows)}) ===")
        shown = rows if full or show_all else rows[:LOOKUP_ROWS]
        hidden += len(rows) - len(shown)
        for c in shown:
            below = len(under_topic(claims, c["id"])) if c["status"] == "OPEN" else 0
            note = f", {below} filed under it" if below else ""
            if "superseded_by" in c:
                note += f", superseded by {c['superseded_by']}"
            text = c["conclusion"] if full else shorten(c["conclusion"], 200, placeholder="…")
            print(f"- {c['id']} [{c['status']}{note}]: {text}")
    if not cards:
        print("No card matches.")
    elif not full:
        print("\nLong results are shortened. --show ID prints a full card."
              + (f" {hidden} older cards are left out: narrow the search or add --all." if hidden else ""))


def main():
    global DIR
    p = argparse.ArgumentParser(description="Validate & query LRC LLM-native claims DAG")
    p.add_argument("--dir", metavar="PATH", help="Directory containing claims.jsonl and objects.yaml")
    p.add_argument("--validate", action="store_true")
    p.add_argument("--summary", action="store_true")
    p.add_argument("--open", action="store_true")
    p.add_argument("--killed", action="store_true")
    p.add_argument("--barriers", action="store_true")
    p.add_argument("--topics", action="store_true", help="List the broad and flagship open questions")
    p.add_argument("--topic", metavar="CLAIM_ID", help="Look up one open question and everything filed under it")
    p.add_argument("--find", metavar="WORDS", help="Look up cards that contain all these words")
    p.add_argument("--all", action="store_true", help="List every match of a long --topic or --find result")
    p.add_argument("--show", metavar="CLAIM_ID", nargs="+", help="Print these cards in full")
    p.add_argument("--deps", metavar="CLAIM_ID")
    p.add_argument("--assurance", action="store_true")
    args = p.parse_args()

    old_dir = DIR
    if args.dir is not None:
        DIR = pathlib.Path(args.dir).resolve()
    try:
        try:
            claims = load_claims()
            obj_ids = load_object_ids()
        except (OSError, ValueError) as exc:
            p.error(str(exc))
    finally:
        DIR = old_dir
    errors = validate(claims, obj_ids)
    if errors:
        p.error("\n".join(errors))
    for cid in filter(None, [args.deps, args.topic, *(args.show or [])]):
        if cid not in claims:
            p.error(f"Unknown claim id: {cid}")
    results = compute_transitive_assurance(claims)
    lookup = args.topic is not None or args.find is not None
    if args.validate or args.summary or not any([
            args.open, args.killed, args.barriers, args.deps, args.topics, lookup, args.show]):
        print(f"DAG VALID: {len(claims)} claims, {len(obj_ids)} objects/counterexamples, 0 dangling references, 0 cycles | {dict(status_counts(claims))}")

        print(assurance_summary(claims, results))

    if args.assurance:
        for cid, (tier, path) in results.items():
            detail = f"{' -> '.join(path)} [{claims[path[-1]]['status']}]" if path else cid
            print(f"{tier}: {detail}")

    if args.topics:
        print_topics(claims)

    if lookup:
        # The kind flags narrow a lookup. Without a lookup they list every card of that kind.
        kinds = [k for k in ("open", "barriers", "killed") if getattr(args, k)] or list(SECTIONS)
        sections = [SECTIONS[k] for k in kinds]
        cards = [c for c in look_up(claims, args.topic, args.find or "")
                 if any(keep(c) for _, keep in sections)]
        print_lookup(claims, cards, sections, args.all)
        args.open = args.barriers = args.killed = False

    for cid in args.show or []:
        print(f"\n=== {cid} ===")
        print(json.dumps(claims[cid], ensure_ascii=False, indent=2))
        if cid in results:
            tier, path = results[cid]
            print(f"Assurance: {tier}" + (f" through {' -> '.join(path)}" if path else ""))

    if args.open:
        print("\n=== OPEN BRIDGES ===")
        for cid, c in claims.items():
            if is_open(c):
                print(f"- {cid}: {c['conclusion']}")
                print(f"    deps={c['depends_on']} | {c['source']}")
        done = [f"{cid} (by {c['superseded_by']})" for cid, c in claims.items() if SECTIONS["superseded"][1](c)]
        if done:
            print("Superseded, so not listed: " + ", ".join(done))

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
