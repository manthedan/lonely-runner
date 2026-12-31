# Sustained research sprints

Run each sprint from the native project checkout. Read [the protocol](../native/PROTOCOL.md)
and [the current state](../STATE.md) before choosing a question.

## Choose a target

```sh
python3 native/lint_repo.py
python3 native/query_graph.py --summary --topics
python3 native/query_graph.py --topic OPEN_CASE1_ALL_CN   # any question from the list
```

- Pick an open bridge and write down the exact hypotheses and quantifiers.
  Read everything filed under it, including its barriers and dead ends.
- Check the oracle for counterexamples. Find the ceiling of a proposed family
  before investing in a sharper constant.
- Record the base commit, claim IDs, allowed files and required evidence.
  A counterexample or a precise obstruction is a useful outcome.

## Fund questions, not walls

Set no per-wall quota of waves or results. Fund falsifiable questions, with at
most two or three active at once. Before launching a wave, record for each:

- **Target:** one sentence with its quantifiers.
- **Prior art:** a `lit_radar` search and a check of
  [`native/literature.yaml`](../native/literature.yaml). Note the date, the
  query and the closest known statement. No match is not a priority claim.
- **Adversarial family:** the speed sets or constructions most likely to
  refute the target. Test them first.
- **Kill condition:** what result would end the question. It stops
  automatically after two consecutive waves that yield only constant tuning or
  special cases. Restart it only as a new question with a new target.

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

## Keep an immutable audit trail

A wave patched after referee review must archive both the referee report and
the diff of the fixes. Without both, its cards cannot be promoted to `AUDITED`
or higher.

- Before the bundle is committed, add `audit_report.md` and `postfix.diff` to
  `native/replays/<wave>/` and list them in its `manifest.json`.
- After it is committed, never edit the bundle or its manifest. Put the two
  files in a new `native/replays/<wave>_audit/` with its own `manifest.json`
  (`wave_id` matching the folder name, plus the SHA-256 of every file).
- The report names the reviewer's model, the reviewed commit or file hashes,
  each objection and the verdict. The diff runs from the reviewed text to the
  patched text.
- Send every mathematical patch back to an independent referee before
  promotion. Archive that verdict too. Later rounds add new files and leave
  earlier reports unchanged.

## Check exact evidence

Use integers and rational arithmetic. Run verifiers with `python3 -OB`.
Fail explicitly on a bad certificate. No `assert`, binary floats or
floating-point `math` functions. Give every division a visible `Fraction`
operand and run `native/check_verifier_ast.py --strict` on new verifiers.
Keep objects in JSON-compatible YAML and verify the graph without PyYAML.

## Stress flagship theorems

Before publication, give each flagship theorem to at least one fresh session
that sees only the statement and its definitions, with no proof, blueprint or
verdict. Ask it to reconstruct a proof or break the statement, including
boundary and equality cases. Archive the outcome with the audit trail. A failed
reconstruction does not refute a theorem, but record it. A counterexample
reopens the claim.

## Record novelty honestly

Every newly promoted flagship card records a `novelty` value (`new`, `replay`,
`literature` or `unknown`) checked against `native/literature.yaml`. Use
`unknown` when a neighbouring literature has not been searched adequately, and
`new` only when the search found no prior statement. `new` is not a priority
claim. Add relevant papers to the ledger in the same change, and revisit
affected cards when an entry supersedes or overlaps them.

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

Before running the checks, add one entry for the wave at the top of
[HISTORY.md](../HISTORY.md) with its results, blockers and review status. Mark each question the
wave fully answers as superseded ([protocol](../native/PROTOCOL.md), rule 3). Update the counts in
[STATE.md](../STATE.md). Change the rest of it only if a headline result, a barrier or a
flagship question changed. Inspect the staged diff for private paths and
unrelated edits. After an authorized push, verify the remote SHA and record
the workflow links, unresolved questions and next independent review.
