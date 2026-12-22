# Lonely Runner Conjecture — Agent Operating Rules

**Mandate:** Prove the Lonely Runner Conjecture and resolve its major open obstructions via **new unifying definitions, qualitative regime collapses, and cross-paradigm dualities**. Zero incremental constant tuning. Zero top-level folder sprawl.

## Start here (every session)
```bash
python3 native/lint_repo.py
python3 native/query_graph.py --open --barriers --killed
```

## Hard rules (mechanically enforced by `native/lint_repo.py`)
1. **No new top-level micro-lemma folders:** Put compact numbered proof DAGs in `native/blueprints/<id>.md`, typed cards in `native/claims.jsonl` & `native/objects.yaml`, and exact `Fraction`/`int` tests in `native/oracle.py`. Only create a directory under `breakthroughs/` when an `OPEN_BRIDGE` falls.
2. **Keep `README.md <= 160` lines:** Historical preprints live in `CATALOG.md` (721 legacy directories are archived under `archive/legacy/`).
3. **Obstruction-First & Exact-Arithmetic-First (`native/PROTOCOL.md`):** Before pushing a constant inside an existing family, prove its exact ceiling/barrier first; before proving any conjecture, run it against `native/oracle.py`.
4. **No routine Lean formalization** unless a formal check directly unlocks resolving an open mathematical obstruction.
5. Run `python3 native/lint_repo.py` before every commit.
