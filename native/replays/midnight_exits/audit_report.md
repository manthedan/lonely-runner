# Independent review of the two low-order estimates

1. **Decision.** Accept both cards. Fable checked the earlier proof and Neon checked the revised Steps 1–23, including 14a, 15a and 17a. Astra independently checked the exits used in the role-sharing construction. Its additional wave 9 family is separate. The test counts strict witnesses for the same list throughout, at heights up to 3n.
2. **Scopes.** For the odd trials fix the omitted index before using disjointness. The assumptions on the interval and the size of the list remain in force. The second result uses only samples in range. Step 15a charges closed safe exits alone. An exit with another active blocker need not be safe. The clarification agrees with both the proof and the example in the review.
3. **Inputs.** The second proof uses the terminology in Step 2, the elementary mean bound of Step 4 and the counting argument of Step 7. These are shared internal lemmas. It never applies the first card's conclusion. This explains the two empty dependency lists.
4. **Limits.** The small common list demonstrates necessity of each of the seven samples in the specified intervals. The larger example alone gives no asymptotic estimate. A quadratic lower bound for the combined failures and the separate mixed height problem remain open.

## Review record

The [input and output hashes](eligibility.json) record the original files and the approved scope. The [diff](postfix.diff) is relative to the submitted proof and tests. [Earlier changes](previous.diff) precede this review. The evidence files preserve the independent reports as text. Paths in those transcripts refer to the original research folders. Machine paths and trailing whitespace are normalized. Original hashes are recorded separately. Earlier status labels describe the submission at the time of review. The live graph is authoritative.

- Wave 09, exits, claude-fable-5-2 · [audit_report.md](evidence/09-exits-audit_report.txt) · [inputs.sha256](evidence/09-exits-inputs.sha256.txt)
- Wave 10, low, gemini-4-neon-xhigh · [audit_report.md](evidence/10-low-audit_report.txt) · [inputs.sha256](evidence/10-low-inputs.sha256.txt) · [postfix.diff](evidence/10-low-postfix.diff.txt)
- Wave 10, seven, gpt-6.3-astra · [audit_report.md](evidence/10-seven-audit_report.txt) · [inputs.sha256](evidence/10-seven-inputs.sha256.txt) · [postfix.diff](evidence/10-seven-postfix.diff.txt)

All reviews here used AI systems. Human review and a determination of priority remain outstanding. The finite [replay](reproduce.sh) checks examples, with the asymptotic arguments in the [numbered proof](blueprint.md).
