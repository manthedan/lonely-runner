# Scope of the fixed cutoff and the valuation argument

**Second reading of the amendments, 1 January 2027.** Both independent AI referees accepted the [amended statements](evidence/c5-cards.diff.txt). They examined the election correction and order of limits in the [projection proof](projection.md), taking the established bounded-list estimate and the recorded variance input as premises. See the [first review](audit_report.md) for the earlier objections and the source check.

1. Fix the integer cutoff K ≥ 3. Choose the labels before sampling time. Conditioning on already drawn columns is allowed. The old reading allowing time-dependent subsets would fail, as would a numerator count that included labels indivisible by the prime. In P3 only divisible labels pay. The gate is absent from that identity.
2. The low-singleton argument precedes the general upper bound. P8 factors first moments in a limiting law and bounds the gated contribution there. P9 uses a larger fixed cutoff on the same limiting law. It keeps the original cutoff fixed in the claim.
3. The election and gate use all of V, even if W is smaller. The strict comparison requires the prime-power size hypothesis and the original majority calibration with N/2 < |W| ≤ N. For the standalone score take V = W. The corrected finite diagnostic checks both orientations of the coefficient pair.
4. The [wording change](c5.diff) removes an internal drafting reference after the self-contained proof of Step 8. Apply it after [the earlier diff](postfix.diff). The projection text reviewed by both referees is unchanged. The general fixed-cutoff question remains open.

## Review record

The input digests and report digests below refer to the original research folders. The exhibits are text copies with end-of-line whitespace normalized. Each finite check was rerun twice against its saved output. The earlier submission and its original audit are preserved. Human review remains pending.

- gpt-6.3-astra · [review](evidence/c5-panel-astra-audit_report.md.txt) · [inputs](evidence/c5-panel-astra-inputs.sha256.txt) · [control](evidence/c5-panel-astra-control.py.txt) · [output](evidence/c5-panel-astra-results.txt.txt) · original report SHA-256 `c30c19549a5c8b5bd9ea114372bfb55457dd061c3f4875235849e2eca018b0b8`

- claude-fable-5-2 · [review](evidence/c5-panel-fable-audit_report.md.txt) · [inputs](evidence/c5-panel-fable-inputs.sha256.txt) · [control](evidence/c5-panel-fable-verify.py.txt) · [output](evidence/c5-panel-fable-results.txt.txt) · original report SHA-256 `3d84d53eabb701a59453dd9d6d7cf332751d36dc41d8343e8e8a11fcef7d7f12`
