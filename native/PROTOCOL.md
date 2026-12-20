# LLM-Native Mathematical Research Protocol (v2.0 — Zero-Grind, 3x Speed)

**Mandate:** Break the Lonely Runner Conjecture and its major walls via **new unifying definitions, qualitative regime collapses, and cross-paradigm dualities**. Zero decimal-grinding. Zero prose bloat.

## Fetch in 1 command (Mac or Yukon)
```bash
python3 -m pip install PyYAML  # in a virtual environment, for DAG validation
BASE=https://raw.githubusercontent.com/manthedan/lonely-runner/main/native
for f in PROTOCOL.md objects.yaml claims.jsonl query_graph.py oracle.py lint_repo.py; do curl -fsSL "$BASE/$f" -o "$f"; done
python3 query_graph.py --validate --open
python3 oracle.py
```

## Nine Hard Operating Rules

1. **Barrier-First Gate (Anti-Grind):**
   Never push a constant inside an existing method (`0.5355 -> 0.5357`, `2 -> 2+c_0`) without first computing the method's sharp impossibility ceiling. If capped below the wall, **ban further tuning** and invent a new object.
2. **Qualitative-Jump Requirement:**
   Every run must target a **new mathematical object/definition** (`objects.yaml`), a **qualitative regime collapse** (closing an `OPEN_BRIDGE` across all parameters/conductors), or **crossing a phase boundary / proving a sharp barrier**.
3. **Oracle-First Falsification:**
   Before proving any conjecture or definition, run it against `oracle.py` (`CANONICAL_SETS` + `EX_F_KILL`, `EX_239_240`, `EX_G2_BARRIER`, `EX_COPRIME_1347`). Kill dead ideas in <2s.
4. **Reuse the Shared Toolbox (`import oracle`):**
   Never rewrite `exact_p_N`, `exact_L`, `exact_K`, `exact_k_eff`, `exact_B_T`, `find_small_odd_relations`, `greedy_periodic_coloring`, or `verify_lp_dual_exact` from scratch. Import them directly from `native/oracle.py`.
5. **Single Sharp Hypothesis per Run (15–20 min sprints):**
   Attack ONE focused hypothesis or alien lens per run — never bundle 2–3 unrelated open targets into a 90-minute monolith.
6. **Hard Blueprint Cap (`<= 150 lines`, zero prose papers):**
   Emit ONLY:
   - `blueprint.md` (<= 150 lines of numbered explicitly-quantified steps `Step k [uses ID1, ID2]: ...`, zero LaTeX essay padding!),
   - `delta_claims.jsonl` & `delta_objects.yaml` (typed DAG cards ready to merge into `main/native/`),
   - Exact `Fraction`/`int` verification script (`reproduce.sh`, 0 binary floats in proof assertions, 0 partial-bin approximations!).
7. **Falsify-First Fast Screening:**
   For speculative sweeps across many candidate invariants, run a cheap 3–5 min oracle screen first; escalate ONLY live survivors to `ultra`/`xhigh` provers.
8. **Warm Continuation + Live Main DAG Sync:**
   Escalate winning breakthrough threads in place (preserving warm context) while fresh cross-model threads audit only the compact `blueprint.md`. Merge audited deltas straight into `main/native/` and verify with `python3 native/lint_repo.py`.
9. **Explicit Stop-and-Pivot Trigger:**
   If your best achievable result is an incremental constant tweak inside a known framework, **STOP**, prove the sharp obstruction/ceiling (`BARRIER` / `FALSIFIED` card), and name the new object required to bypass it.

## Card conventions

Use the fields and kind/status pairs enforced by `query_graph.py`. Every object requires a source. Every claim requires both reference lists. An empty `killed_by` means no separate witness card is registered. Use `depends_on` for supporting claims and record motivation in the source or hypotheses.

The linter checks that breakthrough subdirectories use a theorem card ID. Reviewers verify which open bridge the theorem closes. For the extended regression tests install `markdown-it-py==3.0.0` alongside PyYAML and run `python3 -OB native/test_regressions.py`.
