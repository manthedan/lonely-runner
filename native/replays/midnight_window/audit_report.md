# Independent review of strict triple coverage

1. **Decision.** Accept the numbered argument, Steps 1–10. The approximation works for fixed positive κ below one, with β strictly between zero and 1/10. The uniform positive triple lower bound requires κ strictly greater than 12/13. Apply the deletion corollary to exactly n−1 movers. All constants and thresholds remain ineffective.
2. **Challenges.** The wave 9 interval changes were already present for the two final passes by Fable and Neon. Both checked the elimination and multiplicities in Step 3, the choice of fixed parameters, the loss at paired insertions, and the transition from the strict sum to closed rows. The uniformity extends to unrestricted dilation and inserted heights. The wave 9 blind reconstruction also found the bound. The small-change example defeats an extension of strict coverage. It does not show that a deletion passes.
3. **Composition.** Neon checked the five-step [consequence](../../blueprints/midnight_near.md) and Astra reconstructed it from the two statements before inspecting their derivation. This checks the deduction conditional on both proofs. The final version makes the endpoints, integer rounding and the order of the quantifiers explicit. The interval spans successive retained entries. Omitted entries can fill a long interval of raw indices. The order bound applies to the retained list. The last example uses the local theorem.
4. **Dependencies.** The proof supplies the estimates and row implication internally. Related graph entries motivate the argument. No theorem from a previous wave is needed. See [changes to the consequence](composition.diff) separately from the proof.

## Review record

The [input and output hashes](eligibility.json) record the original files and the approved scope. The [diff](postfix.diff) is relative to the submitted proof and tests. [Earlier changes](previous.diff) precede this review. The evidence files preserve the independent reports as text. Paths in those transcripts refer to the original research folders. Machine paths and trailing whitespace are normalized. Original hashes are recorded separately. Earlier status labels describe the submission at the time of review. The live graph is authoritative.

- Wave 09, windowblind, gpt-6.3-astra · [audit_report.md](evidence/09-windowblind-audit_report.txt) · [blueprint.md](evidence/09-windowblind-blueprint.txt)
- Wave 09, combined, gemini-4-neon-xhigh · [audit_report.md](evidence/09-combined-audit_report.txt) · [inputs.sha256](evidence/09-combined-inputs.sha256.txt) · [postfix.diff](evidence/09-combined-postfix.diff.txt)
- Wave 10, window, claude-fable-5-2 · [audit_report.md](evidence/10-window-audit_report.txt) · [inputs.sha256](evidence/10-window-inputs.sha256.txt)
- Wave 10, cross, gemini-4-neon-xhigh · [audit_report.md](evidence/10-cross-audit_report.txt) · [inputs.sha256](evidence/10-cross-inputs.sha256.txt) · [postfix.diff](evidence/10-cross-postfix.diff.txt)
- Wave 10, blindpair, gpt-6.3-astra · [audit_report.md](evidence/10-blindpair-audit_report.txt) · [inputs.sha256](evidence/10-blindpair-inputs.sha256.txt) · [blind.md](evidence/10-blindpair-blind.txt)

All reviews here used AI systems. Human review and a determination of priority remain outstanding. The finite [replay](reproduce.sh) checks examples, with the asymptotic arguments in the [numbered proof](blueprint.md).
