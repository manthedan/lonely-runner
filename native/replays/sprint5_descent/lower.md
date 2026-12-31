# A zero lower limit at twice the scale suffices

Sprint 5 proof, copied unchanged, using [the contact proof](contact.md). Density is normalized within a parity. The proof uses no shifted tests.

**1. Criterion.** Let n→∞, V⊆[1,⌊5n/2⌋], |V|≤n+o(n), with o(n²) misses at the following reduced fractions.

* All orders n<q<2n.
* Even orders 5n/6<q<n, and orders q≡2 mod 4 in 2n/3<q<3n/4.

A miss has all distances >1/n, equivalently ≥1/n in these ranges. Take any subsequence with weak limits f_e,f_o as in contact Step 1. If

    liminf_{h↓0} (1/h) ∫_{2−h}² f_o(t) dt = 0,                        (Z)

then on this subsequence V has symmetric difference o(n) from a single grid [1,n] or 2[1,n]. Conversely both grids satisfy (Z). For the first grid this follows by support, and for the second by parity. Thus on any such weakly converging subsequence, (Z) is equivalent to two-grid stability. If (Z) holds for every subsequential weak limit, the nearest-grid distance is o(n) along the full sequence.

**2. A sequence of scales.** Contact Step 3 uses only (Z). In Step 4 take intervals of length 2δ along a sequence realizing (Z). For fixed τ,J and every sufficiently late δ in this sequence the same estimate applies to gaps strictly between δ/3 and δ. For two distinct common Lebesgue points at distance d>0 in the interior of J, choose such a δ with δ<d/2. Subdivide into ⌈2d/δ⌉ equal parts, then perturb the interior division points slightly to common Lebesgue points, keeping all gaps in (δ/3,δ). For each successive pair, small intervals about its two endpoints give the forbidden pair of densities as in Step 5. Thus the same two cutoffs exist with sum 2. At this point we only know 1/2≤c_e≤3/2. In particular this argument also weakens the first hypothesis in contact Step 1 to (Z) while keeping its second hypothesis.

**3. Even orders.** At an order y<n all hits are multiples of y, independently of the reduced numerator. In any indicated order interval with a fixed parity or residue, o(n²) misses allow only o(n) orders with no selected multiple. Indeed each such y costs φ(y)≥yλ(y)/2 misses and the small marks have arbitrarily small density by contact Step 2.

If 1/2<c_e<1 then 1<c_o<3/2. Use the seed in contact Step 6 inside (max(c_o,5/4),3/2), which is empty in both parities. Thus all but o(n) labels are absent in (2−b,2+b) in scaled coordinates for some b>0. Now take even y just below n with y/n>max(c_e,5/6,1−b/2). Only y or 2y can hit. Both are absent up to o(n) exceptions, contradicting the preceding count.

If c_e=1/2 then even labels in (1/2,3/2) are absent up to o(n). Every even y′ in (5n/6,n) must therefore have 2y′ selected, with o(n) exceptions. These doubles fill exactly the residue 0 modulo 4 in (5n/3,2n), up to those exceptions. For y≡2 mod 4 in (2n/3,3n/4), both y and 2y are absent up to o(n) exceptions. The fourth multiple is out of range. Thus 3y is selected up to o(n) exceptions. Take such y in a fixed compact interval of positive relative length strictly inside this range, and the odd k of contact Step 3. The reflected label 2k−3y lies in (5n/3,2n), and is divisible by 4 since 2k≡3y≡2 mod 4. Hence it too is selected off o(n) exceptions, by injectivity. But 3y=k+h and 2k−3y=k−h with h=3y−k in (0,k/2). For all but o(n) such y, h is a unit modulo k and the list at k has exactly one selection. This is impossible.

We are left with c_e≥1, so contact Steps 6–7 apply. The proof works unchanged for every smaller height by using the same ambient cap and treating all labels above the actual height as absent.

**4. Limits of the criterion.** The upper order band alone does not imply Step 1. For n divisible by 4, take [1,n/2] together with the odd labels in (n/2,3n/2]. This has size n, satisfies (Z), and is linearly far from both grids. For every n<q<2n consider the smaller signed representative h of an inverse, 1≤h≤q/2<n. If h≤n/2 or h is odd, it is selected. Otherwise q is odd by coprimality and q−h is odd below 3n/2, hence selected. Every test in this band is hit. The lower tests in Step 1 exclude this example. Conversely the translate (n,2n] hits every unshifted order through 2n by a multiple and is far from both grids. Its left odd selection rate at 2 is one. Neither test coverage alone nor a projected counterexample settles the vanishing-measure question.
