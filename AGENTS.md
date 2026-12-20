# Lonely Runner Conjecture — Agent Operating Rules

**Mandate:** Break the Lonely Runner Conjecture and its major walls via **new unifying definitions, qualitative regime collapses, and cross-paradigm dualities**. Zero decimal-grinding. Zero top-level folder sprawl.

## Start here (every session)
```bash
python3 native/lint_repo.py
python3 native/query_graph.py --open --barriers --killed
```

## Hard rules (mechanically enforced by `native/lint_repo.py`)
1. **No new top-level micro-lemma folders:** Put compact numbered proof DAGs in `native/blueprints/<id>.md`, typed cards in `native/claims.jsonl` & `native/objects.yaml`, and exact `Fraction`/`int` tests in `native/oracle.py`. Only create a directory under `breakthroughs/` when an `OPEN_BRIDGE` falls.
2. **Keep `README.md <= 160` lines:** Historical preprints live in `CATALOG.md` (all 731 legacy folders remain untouched at their existing paths).
3. **Barrier-First & Oracle-First (`native/PROTOCOL.md`):** Before pushing a constant inside an existing family, prove its exact ceiling/barrier first; before proving any conjecture, run it against `native/oracle.py`.
4. **No routine Lean formalization** unless a formal check directly unlocks breaking an open mathematical wall.
5. Run `python3 native/lint_repo.py` before every commit.
