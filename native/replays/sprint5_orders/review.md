# Check before import: sprint5_orders

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## THM_S5_SHIFT_GENERATION
Passed after corrections (the deciding steps rebuilt, the others sampled).
Part (b) was proved again in full (a maximizer of the least distance has two active speeds of opposite slope, so denominator at most 2H−1; singletons separately). Parts (a) and (b) were confirmed by enumerating every row for n=2,…,14: each contains a row of T, each contains an ordinary row of order at most 2H−1 for n≥3, and n=2 fails. For (c) the count for multiplicity at least 5, the two-source bound for multiplicity 2 and the walk to an endpoint were checked, and the cited Steps 9–10 of the Wave 66B proof were read at heights 3n and 5n. THM_WITNESS_DENSITY_EQ is used only in a part of the long proof that is not carded and was removed from the dependencies.
Dependencies removed: THM_WITNESS_DENSITY_EQ.
Proof corrected in blueprint.md: The step argues only from Steps 9 and 10 of the Wave 66B proof; THM_WITNESS_DENSITY_EQ serves the indexed equivalence of orders.md §1, which is left out.

## BARRIER_S5_DISTINCT_ROWS
Passed as written (every step rebuilt).
The collinearity argument was reconstructed (two independent lifted hits of least determinant can be halved or averaged, giving an integer hit of smaller determinant), so every all-even row is an initial run of multiples of one integer. Exhaustive enumeration of all rows for n=8, 11, 12, 16, 20, 23 found no exception. The rows {d,2d,3d} at orders in (15n/4,31n/8) were derived by hand and confirmed for every admissible pair at n=400 and 1000, and the lower bound for the measure follows from the spacing of fractions of order below 4n.

## THM_S5_ORDINARY_CUTOFF_EXACT
Passed as written (every step rebuilt).
Proved for every m by integer case analysis: orders up to n, orders in (n,2n], orders in (2n,2H−2] (a miss forces the order 2H−1), the two shifted families, and the row at 10/Q with residues −3, 4, 1, −2 on e, d, s, w and all others at least 5. Separate exact code confirmed zero misses at every reduced fraction of order at most 2H−2 for m=0,…,6, 9, 13 and at the shifted times with j=1,2,3,4 for m=0,…,4, and that the row at 10/Q is exactly the four removed speeds. This agrees with THM_S8_ORDERS_SHARP at C=9/4, which gives every order through Bn for B<9/2 asymptotically.
