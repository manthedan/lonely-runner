# LLM-Native Mathematical Research Protocol (v3.0)

**Mandate:** Break the Lonely Runner Conjecture and its major walls via **new unifying definitions, qualitative regime collapses, and cross-paradigm dualities**. Zero decimal-grinding. Zero prose bloat.

## Fetch in 1 command (Mac or Yukon)
```bash
BASE=https://raw.githubusercontent.com/manthedan/lonely-runner/main/native
for f in PROTOCOL.md objects.yaml claims.jsonl query_graph.py oracle.py lint_repo.py generate_indexes.py check_verifier_ast.py; do curl -fsSL "$BASE/$f" -o "$f"; done
python3 query_graph.py --summary --topics
python3 oracle.py
```

> **Local delegate clones:** On machines with a warm mirror at `"$HOME/projects/lonely-runner"`, clone read-only audit/sprint sandboxes with
> `git clone --reference-if-able "$HOME/projects/lonely-runner" --dissociate git@github.com:manthedan/lonely-runner.git ./repo_ref`
> so object transfer finishes in seconds without touching the mirror.

## v3.0 publication gates

1. **Durability.** Commit `blueprint.md`, `verify.py` and `manifest.json` together under
   `native/replays/<wave>/` in the same PR as the cards. No card-only pushes.
   List supporting repository-relative files in `evidence_paths`. Lint checks each path.
2. **Transitive assurance.** Run `python3 -OB native/query_graph.py --validate --assurance`.
   Only a Lean-verified or audited result, or a `LITERATURE` input, with verified support
   throughout is unconditional.
   Report a conditional result with its shortest blocking path. An unverified card
   can itself be the blocker. A falsified dependency at any depth invalidates the
   result and blocks publication. Historical conditional results remain queryable.
   Lifecycle and novelty never upgrade audit status or remove proof dependencies.
3. **Verbatim cards.** Copy exact card IDs and lemma statements into briefs,
   including hypotheses. Never paraphrase a lemma. Take cards from
   `claims.jsonl`, never from the frozen copies in `replays/`. Use `parent_wall` for triage
   and `depends_on` only for proof dependencies. Set `parent_wall` on every new card to the
   open question it belongs to, because `query_graph.py --topic` relies on it. Omit it only
   for a broad question or a claim that fits none. When a theorem answers every part of an
   open question, add `"lifecycle": "superseded"` and `superseded_by` to the question's card.
   The card keeps status `OPEN` as history, but the open lists and counts leave it out.
   Validation refuses this while the theorem rests on unaudited work. If any part is left,
   keep the question open and say in its text which part. Cite literature and replays.
   List every proof dependency, including drafts and unaudited cards. Never leave one
   out to avoid a blocker.
4. **Audit first.** Allow at most two active unaudited results per wall. At the limit,
   stop adding results and obtain independent review. Review the queue within 24 hours
   of submission. At expiry pause new work on that wall until the overdue item is
   reviewed or withdrawn. Never self-audit or promote a card on timeout.
5. **Exact replay.** Keep `objects.yaml` as two-space JSON compatible with YAML 1.2.
   Graph validation needs only Python 3.9+ standard libraries. The legacy flow-YAML
   fallback and regression comparison use PyYAML. Run the following from the repository
   root, substituting the actual wave directory. Use explicit exceptions for failed
   checks because optimized Python drops assertions. Avoid binary floats and dynamic code.
   The AST check rejects `int / int`, `math` names that return floats (`sqrt`, `log`,
   `exp`, `sin`, `cos`, `pi` and others), `statistics`, `cmath`, `numpy` and `scipy`.
   From Wave 51 on, each `/` also needs a visible `Fraction` operand: write
   `Fraction(a, b)` or annotate the name. Lint runs it on every replay script, and the
   `LEGACY` table in the checker lists the exempt older files.

```bash
python3 -OB native/check_verifier_ast.py native/replays/<wave>/verify.py
python3 -OB native/replays/<wave>/verify.py
python3 -OB native/test_regressions.py --fast
python3 -OB native/generate_indexes.py --write
python3 -OB native/lint_repo.py
python3 -OB native/test_regressions.py
```

Fast mode skips the extended oracle replay and the timed process cleanup test. Commit the refreshed frontier with
card changes. Lint runs the generator in `--check` mode.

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
   - Exact `Fraction`/`int` verifier `verify.py` and `manifest.json` (0 binary floats in proof assertions, 0 partial-bin approximations!).
7. **Falsify-First Fast Screening:**
   For speculative sweeps across many candidate invariants, run a cheap 3–5 min oracle screen first; escalate ONLY live survivors to `ultra`/`xhigh` provers.
8. **Warm Continuation + Live Main DAG Sync:**
   Escalate winning breakthrough threads in place (preserving warm context) while fresh cross-model threads audit the blueprint, verifier and dependency cards. Merge audited deltas straight into `main/native/` and verify with `python3 native/lint_repo.py`.
9. **Explicit Stop-and-Pivot Trigger:**
   If your best achievable result is an incremental constant tweak inside a known framework, **STOP**, prove the sharp obstruction/ceiling (`BARRIER` / `FALSIFIED` card), and name the new object required to bypass it.

## Verification & Synthesis Rules (`ds-frontier` Borrow)

1. **Manuscript ↔ DAG lockstep (`native/check_state_sync.py`):**
   Run `python3 -OB native/check_state_sync.py --check` (wired into `native/lint_repo.py`) after any edit to `claims.jsonl`, `STATE.md`, `HISTORY.md`, `README.md`, or `native/Lean-claims.md`. Enforces exact counts, transitive conditional fractions, claim ID existence, the flagship list in STATE §10, no wave log in `STATE.md`, Lean-card completeness, package paths in STATE §8 and the Lean map, and anti-overclaim qualifiers in `README.md`.
2. **Master reproducibility runner (`native/reproduce_all.py`):**
   Run `python3 -OB native/reproduce_all.py --fast` before merging (verifies SHA256s across every `native/replays/*/manifest.json` plus DAG, state-sync, lint, oracle, and smoke regressions under `-OB`). Use `--wave <wave_id>` for isolated temp-dir replay of a single wave or `--from-scratch --jobs 2` to run waves containing `reproduce.sh` in parallel. Run only trusted scripts. Each gets a private copy of the current native files (excluding replays), not a sandbox. Historical delta checks such as `wave33a_fable/verify.py` require the pre-merge claims and objects. On merged data a collision is an expected failure. Replay against the original base to test disjointness, since deleting matching IDs would mask real conflicts.
3. **Dedicated simplification waves & multi-paradigm collision prompts:**
   Schedule periodic simplification waves whose sole goal is shorter blueprints, fewer dependencies, and cleaner objects (zero new theorems). When a wall resists two sprints, launch multi-paradigm collision prompts pairing genuinely distinct lenses (e.g. profinite harmonic analysis vs. geometry of numbers vs. extremal combinatorics) against the exact same `OPEN_BRIDGE` card.

## Card conventions

Use the fields and kind/status pairs enforced by `query_graph.py`. Every object requires a source. Every claim requires both reference lists. An empty `killed_by` means no separate witness card is registered. Use `depends_on` for supporting claims and record motivation in the source or hypotheses.

Validation reads each `source`. After `uses`, `using`, `reuses`, `assuming`, `depends on`, `rests on`, `relies on` or `via`, every claim ID up to the next semicolon, sentence end or closing parenthesis must be in `depends_on`. Words such as `interfaces with`, `refines`, `extends`, `supersedes`, `replaces`, `contrasts with`, `compared`, `audited` before an ID, and `see` end that list, and so does a negated form such as `no longer uses`. Separate a new topic with a semicolon.

Use status `LITERATURE` only for a published, peer-reviewed theorem from outside the project. The card needs `novelty: literature`, a `citation` with journal, year and pages or a DOI, an empty `depends_on`, and no internal file or wave in its source. Validation checks this form. A reviewer confirms that the publication exists and states the card's conclusion. A preprint stays `PROVED_UNAUDITED`, and a draft in this repository is never `LITERATURE`.

The linter checks that breakthrough subdirectories use a theorem card ID. Reviewers verify which open bridge the theorem closes. For the extended regression tests install `markdown-it-py==3.0.0` alongside PyYAML and run `python3 -OB native/test_regressions.py`.
