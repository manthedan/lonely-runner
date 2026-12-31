# Lonely Runner Conjecture — Agent Operating Rules

**Mandate:** Prove the Lonely Runner Conjecture and resolve its major open obstructions via **new unifying definitions, qualitative regime collapses, and cross-paradigm dualities**. Zero incremental constant tuning. Zero top-level folder sprawl.

## Start here (every session)
```bash
python3 native/lint_repo.py
python3 native/query_graph.py --summary --topics
```

Then look up what the task needs, before you prove or test anything:
```bash
python3 native/query_graph.py --topic OPEN_CASE1_ALL_CN           # one question and everything filed under it
python3 native/query_graph.py --topic OPEN_CASE1_ALL_CN --killed  # only its dead ends (also --open, --barriers)
python3 native/query_graph.py --find "covering pair"              # every card that contains all these words
python3 native/query_graph.py --show THM_GAIN55                   # full cards by ID
```
Without `--topic` or `--find`, `--open --barriers --killed` prints about 180 KB, more than one tool result holds.

## Where things go
- **`native/claims.jsonl`** is the only current record of a claim. Set `parent_wall` on every new card to the open question it belongs to, because `--topic` relies on it. When a theorem answers a whole question, mark the question superseded (`native/PROTOCOL.md`, rule 3).
- **`STATE.md`** says what is true now. Change it when a headline result, a barrier or a flagship question changes, not for every wave.
- **`HISTORY.md`** is the log. Add one entry at the top for each wave or sprint.
- **`native/replays/<wave>/`** is frozen evidence. Its copies of claim cards keep their old wording and status, so never quote a claim from there.

## Hard rules (mechanically enforced by `native/lint_repo.py`)
1. **No new top-level micro-lemma folders:** Put compact numbered proof DAGs in `native/blueprints/<id>.md`, typed cards in `native/claims.jsonl` & `native/objects.yaml`, and exact `Fraction`/`int` tests in `native/replays/<wave>/verify.py`, reusing the tools in `native/oracle.py`. Only create a directory under `breakthroughs/` when an `OPEN_BRIDGE` falls.
2. **Keep `README.md <= 160` lines:** Historical preprints live in `CATALOG.md` (721 legacy directories are archived under `archive/legacy/`).
3. **Obstruction-First & Exact-Arithmetic-First (`native/PROTOCOL.md`):** Before pushing a constant inside an existing family, prove its exact ceiling/barrier first; before proving any conjecture, run it against `native/oracle.py`.
4. **No routine Lean formalization** unless a formal check directly unlocks resolving an open mathematical obstruction.
5. Run `python3 native/lint_repo.py` before every commit. Its link check needs `markdown-it-py==3.0.0`.
