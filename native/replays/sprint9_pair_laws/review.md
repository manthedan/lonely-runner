# Check before import: sprint9_pair_laws

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## INPUT_SIEGEL_WALFISZ
Passed after corrections (every step rebuilt).
The cited source was read: arXiv:math/0302311v3 (7 Sep 2004), page 7, Proposition 4.2 (Siegel–Walfisz) states exactly this estimate for q≤(log N)^B, (a,q)=1 and 1≤N₁≤N₂≤N, and the journal reference (Ann. of Math. 161 (2005), 1609–1636) and the Walfisz reference (Math. Z. 40 (1936), 592–607) agree with the publishers' metadata. In versions 1 and 2 of the preprint the same statement is Proposition 9, so the version number in the citation matters. One sentence of the conclusion was reworded to match the source, which says that the constant C_B, not the O-constant, is ineffective. Walfisz's 1936 paper itself and the printed journal numbering were not read; Green refers to Davenport's Multiplicative Number Theory for the proof.
Card fields corrected: conclusion.

## THM_S9_ONE_HIT
Passed after corrections (every step rebuilt).
The proof was rebuilt from the long proof file: the valuation-slice inequality for the gcd graph, the count of disjoint low-height triples, the three-hit set of total length ≫1, and the shift argument for the fastest ⌊αn⌋ labels. Both parts of the card follow. The blueprint's one-line summary of the shift count gave a bound (2ε²+4αε) that does not contradict the shifted mass αε at α=ε=1/16; the long proof gives 2αε²+4α²ε, which does, and the blueprint line was corrected to it.
Proof corrected in blueprint.md: one_hit.md §10 proves αε−o(1)≤2αε²+4α²ε+o(1), i.e. 1≤2ε+4α+o(1), false at α=ε=1/16. The bound as written gives 1/256≤6/256, which is no contradiction.

## THM_S9_PRIME_KERNEL
Passed as written (every step rebuilt).
The proof was rebuilt: total weight Z+o(1); in the non-resonant case the pair integral tends to 2Z by exponential sums over primes (minor arcs by a Vaughan-type identity proved in the package, moduli up to (log n)^40 by Siegel–Walfisz, so the card's exponent is enough); in the resonant case the integral is at most 2Z+o(Z) by a separate weight argument for small and large denominators. The two cases are exhaustive, Z is fixed before n, and part (ii) follows from the prime number theorem. The only outside input is INPUT_SIEGEL_WALFISZ, as listed.

## THM_S9_PAIR_LAWS
Passed after corrections (every step rebuilt).
The use of THM_POLYNOMIAL_HEIGHT_MAJORITY in place of the sprint's own majority statement was checked in full: with N=n it applies to the n−1 speeds (n counts the stationary runner), its strict length differs from the closed safe set by a finite set, and the later steps use only |U|>51n/100 and max U/gcd U≤n^C, both of which it gives; the result is non-effective exactly as that card is. The four-way equivalence was checked in both directions with its quantifiers: (b)⇒(c)⇒(d)⇒(a) hold for every n≥3, and (a)⇒(b) was followed step by step (the 2/5 bound, the marking argument, the stationary-contact and pair-counting steps). The package verifier was rerun and reproduces its stored output; its closing line named the wrong blueprint step for the 211-runner example and was corrected. The copied file chain.md still says that the polynomial-height theorem is not used and that the constant .51 is not available; that describes the sprint's earlier route, and the blueprint, which takes precedence, does use it.
Proof corrected in verify.py: The 211-runner example is blueprint Step 13; Step 11 is the one-hit theorem.
Proof corrected in results.txt: Stored output must stay identical to the corrected verify.py output.

## FALSE_S9_SAME_LAW_ALL_HEIGHTS
Passed as written (every step rebuilt).
The 211-runner counterexample was recomputed with independently written exact rational code: 210 distinct labels, all closed-safe at t₀=1/2743, t₀ isolated in the safe set, the 32 positions supported on the reduced safe set, acceptance 209/211, and for the five-row law a maximum charge of 14851/40755≤7/18 over every label up to n²=44521 against a charge of 400562197/758723295>1/2 at the label 3146221. The bound 211/528 for the sixteen-row law over all labels was checked by reading its argument and rerunning the package verifier, not by an independent full recomputation.
