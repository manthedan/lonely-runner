# Check before import: sprint10_packing

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## THM_S10_PACKING
Passed as written (every step rebuilt).
Every step rebuilt: the second-moment bound 6, the density bound for the limit, the pair inequality and its passage to essential suprema, the decoupling of dependent pairs by martingale convergence, 2∫h≤1, the merged-union bound with its two truncations, the two generating functions, and the chain I≤T≤J. Each exchange of limit with sum or supremum was checked (truncation in k and in the primes, j→∞ after N). The half-grid value, the value 2/3 at N=8 and EX_S10_PARITY at N=16, 24, 32 were recomputed exactly. The tightness input THM_S10_RATIONAL_FAMILY was checked only in part.

## THM_S10_PACKING_EQUALITY
Passed after corrections (every step rebuilt).
Rebuilt the loss inequality with all four charging cases and its constant, the zero–one argument for constant height, the tiling and single-coset step, and the repaired integrality step. The repaired step is correct: if a prime power of the denominator of D did not divide d_N, the cylinder y_p<−ν_p(d_N) would carry no list mass and is closed under division by integers, yet contains a positive-mass part of DẐ. Tried on the half-grid recorded with steps 1, 2, 3 and 4 and on dilates by 2 and 6; the reversed implication of the frozen text does not recur. The final count of missing members was rechecked. Added the direct dependency on THM_S10_RATIONAL_FAMILY, used again for the subsequence argument.
Dependencies added: THM_S10_RATIONAL_FAMILY.
