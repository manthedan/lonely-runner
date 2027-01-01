# Scope of the odd inverse trials

**Second reading of the amendments, 1 January 2027.** Both independent AI referees accepted the three clauses in the [amended claim](evidence/c5-cards.diff.txt). They checked Steps 1–7 against the exact proposal. This review did not reassess the seven-sample argument. See the [first review](audit_report.md) for that argument and earlier objections.

1. The first clause uses the two sparse-failure assumptions alone. The two corollaries require a list size at most n + o(n) and fixed 2/3 ≤ s < 1. Only the second clause assumes a subquadratic total number of strict fractions. The third uses the combined count on the same list in two disjoint ranges of orders. Taking every label through 3n shows why the size condition matters.
2. In Step 6, a counted row supplies at least one selected label. At n = 36, t = 1 with the 35 multiples of 3 through 105, the row with r = 2 has only 6 present. The parity count needs just one. The [wording changes](c5.diff) make this explicit and remove an obsolete note in the table. Apply them after [the earlier diff](postfix.diff). The proof uses no extra assumption.
3. The two readings cover the strict endpoints, the mean product bound, the crossing of the two estimates and the omission coefficient. The uniform density question remains open.

## Review record

The input digests and report digests below refer to the original research folders. The exhibits are text copies with end-of-line whitespace normalized. Each finite check was rerun twice against its saved output. The earlier submission and its original audit are preserved. Human review remains pending.

- gpt-6.3-astra · [review](evidence/c5-odd-astra-audit_report.md.txt) · [inputs](evidence/c5-odd-astra-inputs.sha256.txt) · [control](evidence/c5-odd-astra-verify.py.txt) · [output](evidence/c5-odd-astra-results.txt.txt) · original report SHA-256 `a810675d9f115533068c377b14358c48d36d1c8e7dbb081251acd5640cf20696`

- claude-fable-5-2 · [review](evidence/c5-odd-fable-audit_report.md.txt) · [inputs](evidence/c5-odd-fable-inputs.sha256.txt) · [control](evidence/c5-odd-fable-check.py.txt) · [output](evidence/c5-odd-fable-results.txt.txt) · original report SHA-256 `ff4ccf6fed42ccb7931c57bfce361319e7023af3a75763fe93a1640ab7477e1f`
