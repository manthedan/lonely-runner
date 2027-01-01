# Independent review of the lower tail on the unchanged race

1. **Decision.** Accept Steps 1–7 given the two named inputs. Fable checked the domains, endpoint inequalities, common divisibility, the single-omission case and the sharp family. Astra independently reconstructed the result from the statement and supplied lemmas, then compared the proof. Neither review supplies a numerical onset.
2. **Inputs.** Steps 1–2 apply the strict triple result at κ equal to 19/20. For smaller r, Step 3 invokes only the lift and inverse estimates from Steps 3–5 of the local argument, on the full closed safe set. Both underlying proofs have separate independent reports. The idea of using all omitted orders came from a different investigation. Its integer theorem is unnecessary.
3. **Repairs and limits.** The submitted proof already used 1/(2n) for speeds 2 through n. The earlier suggested 1/(n+1) fails. Step 5 now names the low-order witness explicitly. Step 6 also uses its first inequality when there is only one low omission. The bound counts maxima strictly below the threshold and includes equality in the safe set. The finite counterexample at n equal to 12 in [the test notes](sources.md) precludes reading the divisibility step as a small-size lemma.
4. **Meaning.** A different time may be used for each mover and no speed is removed. No assertion about solvability of the real or integer equations follows from the maxima alone.

## Review record

The [input and output hashes](eligibility.json) record the original files and the approved scope. The [diff](postfix.diff) is relative to the submitted proof and tests. The evidence files preserve the independent reports as text. Paths in those transcripts refer to the original research folders. Machine paths and trailing whitespace are normalized. Original hashes are recorded separately. Earlier status labels describe the submission at the time of review. The live graph is authoritative.

- Wave 10, tail, claude-fable-5-2 · [audit_report.md](evidence/10-tail-audit_report.txt) · [inputs.sha256](evidence/10-tail-inputs.sha256.txt) · [postfix.diff](evidence/10-tail-postfix.diff.txt)
- Wave 10, tailblind, gpt-6.3-astra · [audit_report.md](evidence/10-tailblind-audit_report.txt) · [inputs.sha256](evidence/10-tailblind-inputs.sha256.txt) · [blueprint.md](evidence/10-tailblind-blueprint.txt) · [postfix.diff](evidence/10-tailblind-postfix.diff.txt)

All reviews here used AI systems. Human review and a determination of priority remain outstanding. The finite [replay](reproduce.sh) checks examples, with the asymptotic arguments in the [numbered proof](blueprint.md).
