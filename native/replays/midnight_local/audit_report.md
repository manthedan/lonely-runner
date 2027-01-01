# Independent review of rejecting deletions in intervals

1. **Decision.** Accept Steps 1–16 for every fixed ε strictly between zero and one. The result is asymptotic and uniform in the dilation and positive integer extra speeds. It uses the closed component system, including repeated components and isolated times. It does not require the large-change argument.
2. **Analytic steps.** Wave 9 reviews identified the loss and uniformity estimates to spell out. The reviewed submission already included these estimates. The sparse and local claims had separate blind reconstructions. Fable checked all 16 submitted steps, including the inverse counts and the lift restrictions. Neon repeated that review with a separate arithmetic implementation. Both accepted. A narrow selection missed 110 differences in 2,670 trials. The wider construction and propagation in Steps 7–8 matter.
3. **Intervals and upper examples.** The editorial changes specify the margins in the estimates, the range for q and the parity convention. The argument counts exceptions over the entire upper half before restricting to an interval of length at least n times the square root of η. Sharpness uses a single changed speed for each sufficiently large n. A successful deletion gives a time for each replacement separately. The original speed reaching the target alone does not imply rejection.
4. **Dependencies.** All lemmas used by this card are in the numbered proof, including the rounding step. See the strict-triple audit for the separate composition check. The finite rows corroborate necessary calculations and examples. They do not certify the general asymptotics.

## Review record

The [input and output hashes](eligibility.json) record the original files and the approved scope. The [diff](postfix.diff) is relative to the submitted proof and tests. [Earlier changes](previous.diff) precede this review. The evidence files preserve the independent reports as text. Paths in those transcripts refer to the original research folders. Machine paths and trailing whitespace are normalized. Original hashes are recorded separately. Earlier status labels describe the submission at the time of review. The live graph is authoritative.

- Wave 09, sparseblind, gpt-6.3-astra · [audit_report.md](evidence/09-sparseblind-audit_report.txt) · [inputs.sha256](evidence/09-sparseblind-inputs.sha256.txt) · [blueprint.md](evidence/09-sparseblind-blueprint.txt)
- Wave 09, lifts, gemini-4-neon-xhigh · [audit_report.md](evidence/09-lifts-audit_report.txt) · [inputs.sha256](evidence/09-lifts-inputs.sha256.txt) · [postfix.diff](evidence/09-lifts-postfix.diff.txt)
- Wave 09, sparseref, claude-fable-5-2 · [audit_report.md](evidence/09-sparseref-audit_report.txt) · [inputs.sha256](evidence/09-sparseref-inputs.sha256.txt) · [postfix.diff](evidence/09-sparseref-postfix.diff.txt)
- Wave 09, profileblind, gpt-6.3-astra · [audit_report.md](evidence/09-profileblind-audit_report.txt) · [inputs.sha256](evidence/09-profileblind-inputs.sha256.txt) · [blueprint.md](evidence/09-profileblind-blueprint.txt) · [postfix.diff](evidence/09-profileblind-postfix.diff.txt)
- Wave 09, profileref, claude-fable-5-2 · [audit_report.md](evidence/09-profileref-audit_report.txt)
- Wave 10, local, claude-fable-5-2 · [audit_report.md](evidence/10-local-audit_report.txt) · [inputs.sha256](evidence/10-local-inputs.sha256.txt)
- Wave 10, rows, gemini-4-neon-xhigh · [audit_report.md](evidence/10-rows-audit_report.txt) · [inputs.sha256](evidence/10-rows-inputs.sha256.txt) · [postfix.diff](evidence/10-rows-postfix.diff.txt)

All reviews here used AI systems. Human review and a determination of priority remain outstanding. The finite [replay](reproduce.sh) checks examples, with the asymptotic arguments in the [numbered proof](blueprint.md).
