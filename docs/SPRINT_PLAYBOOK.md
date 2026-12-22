# Sustained research sprints

Run each sprint from the native project checkout. Read [the protocol](../native/PROTOCOL.md)
and [the current state](../STATE.md) before choosing a question.

## Choose a target

```sh
python3 native/lint_repo.py
python3 native/query_graph.py --open --barriers --killed
python3 native/query_graph.py --validate --assurance
```

- Pick an open bridge and write down the exact hypotheses and quantifiers.
- Check the oracle for counterexamples. Find the ceiling of a proposed family
  before investing in a sharper constant.
- Record the base commit, claim IDs, allowed files and required evidence.
  A counterexample or a precise obstruction is a useful outcome.

## Run independent waves

The orchestrator starts parallel tasks with native `isolation: "worktree"`.
Use one worktree per task. Never create sprint clones manually in a shell.
Keep the shared graph and dashboards under one integrator's control.

1. Pair OpenAI Codex and Anthropic Claude across providers. Each provider
   referees the other provider's research in a fresh session.
2. Keep Claude research and refereeing strictly offline. Supply a repository
   snapshot with the proofs and evidence the referee needs.
3. Use journal-referee language. Ask for a check of each lemma, its boundary
   cases, citations and proof dependencies. Request a page or step for each
   objection and a precise statement of any weaker conclusion that survives.
4. Assign online literature searches, prior-art checks and large integrations
   to Codex. Distinguish a search result from a verified theorem statement.
5. Return a numbered blueprint, claim and object deltas, an exact verifier,
   a replay script and a SHA-256 manifest. Leave the original bundle intact.

## Referee before merging

- Every `PROVED_UNAUDITED` wave needs an independent cross-provider report
  before landing. Rerun the evidence and check the mathematical argument.
- Apply the referee's corrections by ID after the original deltas. Send new
  arguments introduced during review for a separate check.
- Record rejected statements and witnesses. Close an open question only
  when a proof covers all its hypotheses, including equality cases.
- Never set a target for the number of unconditional results. List every
  input under `depends_on`, including drafts and imported theorems.
- Compare proof text with each edge. The prose check in `native/query_graph.py`
  catches named omissions. A referee must still find unstated assumptions.
- Reserve `LITERATURE` for peer-reviewed published theorems. Verify the exact
  statement, authors, title, journal, year and pages or DOI. Preprints and
  internal drafts retain their actual assurance status.

## Check exact evidence

Use integers and rational arithmetic. Run verifiers with `python3 -OB`.
Fail explicitly on a bad certificate. No `assert`, binary floats or
floating-point `math` functions. Give every division a visible `Fraction`
operand and run `native/check_verifier_ast.py --strict` on new verifiers.
Keep objects in JSON-compatible YAML and verify the graph without PyYAML.

## Calibrate every 10–15 waves

Commission an independent offline State of the Repo audit. Have the reviewer
test open infimum and extremal conjectures directly with exact arithmetic.
Trace a sample of major claims to their inputs and check each dependency.
Give a second referee a blind sample of `AUDITED` proofs with verdicts removed.
Mix in copies with known errors in a separate worktree. Keep the answer key
out of the review packet and the altered copies out of the repository.
Report missed errors, false alarms and recall by error type. Reopen affected
claims and rerun assurance before using their conclusions.

## Prepare papers and registry submissions

Compare every TeX and Markdown formula in order, including endpoint signs.
Build with zero TeX warnings and no overfull or underfull boxes. Check the PDF,
run default and available full replays, then regenerate and verify digests.
Disclose AI assistance, the scope of independent checks and pending human review.

Keep Palomar credentials in the approved secret store. Exclude them from
prompts, command lines, logs, manifests and commits. Record only public IDs
and submission status. Get explicit user confirmation for the exact artifact
before calling `/api/submit` or issuing `POST /register`.

## Integrate and hand off

```sh
python3 native/generate_indexes.py --write
python3 native/reproduce_all.py --manifests-only
python3 native/reproduce_all.py --fast
python3 native/test_regressions.py
python3 -B -m unittest discover -s tests
python3 scripts/lint_math.py --check --mathjax
python3 native/check_state_sync.py
python3 native/lint_repo.py
```

Update README and STATE with the same counts, blockers and review status
before running the checks. Inspect the staged diff for private paths and
unrelated edits. After an authorized push, verify the remote SHA and record
the workflow links, unresolved questions and next independent review.
