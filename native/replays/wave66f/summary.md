# Wave 66F — Unshifted smooth packets

No counterexample was found. Both new results are audited.

**THM_W66F_SINGLE_CORE** proves ordinary unshifted LRC for k>=15, height <=20k, and edits of g[1,N] with N>=k and g in {2,4,6,12} confined to one core. A core consists of all numbers with the same remainder after stripping factors 2,3,5,7. Deletions and insertions may be chosen arbitrarily inside it. Replacing 36 by 72 in 2[1,19] attains 1/20. For multiple cores the maximum total saving is zero under the independent full-row test in Step 15.

The proof tests a hole q against all unit numerators. A zero residue can pay for only one hole. For the other residues, averaging and explicit finite exclusions force an uncovered time. The finite proof treats every permitted single-core set, including edits where the seed is longer than the final set. It checks 228 small (k,g) cases by hitting-set exclusion, then 61 initial intervals for 73<=k+1<=32767, with subdivision. The tail uses a smooth-number count.

**BARRIER_W66F_UNIT_HALF_ROW** bounds the fraction of a deleted row M covered by any other unshifted speed on its outer half by 4M/(n phi(M)) at radius 1/n. The coefficient 4 is sharp at unbounded n. After removing a common factor and leaving a smooth row this forces at least 2n/35 columns. A phase shift can cancel a fixed residue on an entire unit class, which explains the difference from the shifted local construction.

**Exact optimization.** For each k from 15 through 200 the replay tries smooth deletions and nonmultiple insertions at four widths with N=k or k+1, mixed replacements, two progressions, and sets ranked by common divisors. After excluding [1,k] and duplicates, all 34,848 candidates have individually checked rational witnesses at 1/k. The set 2[1,199] with 3969 added attains that threshold. This certifies both sweep minima, kL=1 and (k+1)L=201/200, without computing every losing set's exact maximum. The separate 19-speed equality control reaches (k+1)L=1.

**OPEN_W66F_CROSS_CORE** asks about ordinary clearance when several cores can cover one another's gaps. The full-row condition is sufficient and can be stronger than actual coverage. The unrestricted conjecture remains open.

Run `python3 -OB verify.py` in this directory. The replay uses only the standard library in isolation and additionally cross-checks the small equality control with the repository oracle when present. Run `sha256sum -c manifest.sha256` here to check the five payload files.
