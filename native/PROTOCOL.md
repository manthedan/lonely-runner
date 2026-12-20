# LLM-Native Mathematical Research Protocol (v1.0)

**Mandate:** Break the Lonely Runner Conjecture and its major walls via **new unifying definitions, qualitative regime collapses, and cross-paradigm dualities**. Zero decimal-grinding. Zero prose bloat.

## Fetch in 1 command (Mac or Yukon)
```bash
BASE=https://raw.githubusercontent.com/manthedan/lonely-runner/research-index/native
for f in PROTOCOL.md objects.yaml claims.jsonl query_graph.py oracle.py; do curl -fsSL "$BASE/$f" -o "$f"; done
python3 query_graph.py --validate --open
python3 oracle.py
```

## Five Hard Operating Rules

1. **Barrier-First Gate (Anti-Grind):**
   Never push a constant inside an existing method (`0.5355 -> 0.5357`, `2 -> 2+c_0`) without first computing the method's sharp impossibility ceiling. If the ceiling lies strictly below the wall (e.g. `g_2 <= 1` capped at `c = 1`, `gain71` Pareto-walled at `0.5360/n`), **ban further tuning** and invent a new object.
2. **Qualitative-Jump Requirement:**
   Every run must target at least one of:
   - a **new mathematical definition / invariant / duality** (`objects.yaml`),
   - a **qualitative regime collapse** (closing an `OPEN_BRIDGE` edge in `claims.jsonl` across all parameters/conductors), or
   - **crossing a phase boundary** (e.g. exact `1/(n+1)` on an infinite family, or proving a sharp impossibility barrier).
3. **Oracle-First Falsification:**
   Before writing a single line of proof for a conjectured lemma or definition, test it against `oracle.py` (`CANONICAL_SETS` + continuous/profinite killer objects `EX_F_KILL`, `EX_239_240`, `EX_G2_BARRIER`). A 2-second oracle kill saves a 20-minute dead proof.
4. **Compressed Proof DAGs (No Prose Preprints):**
   Output ONLY:
   - New/updated `objects.yaml` blocks (exact symbolic definitions & invariants),
   - New/updated `claims.jsonl` cards (`id`, `kind`, `hypotheses`, `conclusion`, `status`, `depends_on`, `killed_by`, `source`),
   - Numbered logical proof blueprints (`Step k [uses ID1, ID2]: exact quantified statement`),
   - Exact `Fraction`/`int` verification tests (ZERO binary floats in proof assertions; ZERO proportional partial-bin substitutions!).
   Expand to human prose or Lean ONLY after a major wall actually falls.
5. **Explicit Stop-and-Pivot Trigger:**
   If your best achievable result is an incremental constant tightening inside a known framework with no new structural object, **STOP**, prove the sharpest obstruction/ceiling of that framework, emit a `FALSIFIED` or `BARRIER` card in `claims.jsonl`, and propose the exact new object required to bypass it.
