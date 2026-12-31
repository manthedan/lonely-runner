# Check before import: sprint9_prefix

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## THM_S9_PREFIX_RECOVERY
Passed as written (every step rebuilt).
Every step of the blueprint, the position file (sections 1 and 3 to 14) and the cost file (sections 1 to 7) was reconstructed by hand, including the interface between them: the charge of a label is defined the same way in both files, the cost bounds are applied only to at most 2n distinct tail labels, and the limits are taken in the order n, then the sieve level R, then K, then the height cutoff, then eta, with the central charges of the second pass removed at fixed K. The assumption lambda>1/2 enters in four places (a nonempty range of orders between 1-lambda and 1/2 for the mass count and for the rigidity step, the exclusion of non-integral labels, and the uniqueness of the nearest integer below the deficit), and the safe length is absolute Lebesgue length on the circle, not scaled by n. The uniform form follows from the sequential one by the stated contradiction and the two are equivalent. Exact lengths for six test families at n=20 to 60 with lambda=7/10 stay bounded away from zero, as the theorem requires; no correction was needed.

## THM_S9_PREFIX_SAFE
Passed as written (every step rebuilt).
The closing step that was substituted on import was checked against the real text of the two repository cards. THM_QUADRATIC_ISOLATION allows any step g, any heights, r up to alpha n missing indices of g[1,n-1] and |V| up to n plus a multiple of s, with n counting the stationary runner, so it applies to n-1 speeds with r below alpha n once r minus log* n is at least its constant A; THM_REPLACEMENT_RIGIDITY covers the remaining r below A plus log* n for large n, since it needs only n at least 10^8 and 101(1+log2 n)r at most n, and r=0 is the full progression. The recovery theorem is applied with epsilon equal to that alpha, and padding to exactly n-1 speeds keeps the prefix hypothesis. No correction was needed.

## OPEN_S9_SHORT_PREFIX
Passed as written (the deciding steps rebuilt, the others sampled).
The question is stated precisely (fixed lambda below 1/2, at most n+o(n) speeds, o(n) omissions in the prefix, vanishing safe length, conclusion all but o(n) of D[1,n-1] for an integer D). No repository card answers it: it is a special case of the unrestricted-height stability problem behind OPEN_CASE1_ALL_CN, which is settled only at bounded height up to 2+1/256, and the non-grid lists of THM_S7_ORDINARY_TWO_THREE are not almost-covers (exact safe length about 0.04 at n=20 to 60). The text cites THM_S9_HALF_RECOVERY from the package sprint9_half, which was checked by another reviewer; its statement there agrees with what this card says about lambda=1/2.
