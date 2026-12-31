# Check before import: sprint10_windows

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## INPUT_KMY_VARIANCE
Passed after corrections (every step rebuilt).
The reference was confirmed against the Crossref record of the DOI (title, authors, Duke Math. J. 174, no. 10, 2011–2065, 2025) and the statement against Theorem 2 and the following remark on p. 3 of arXiv:2404.14628v2; the journal's own theorem numbering was not seen. Corrected: numerators run over all integers a coprime to q (the card's 1≤a≤q dropped the pair a=0, q=1), and the divergence hypothesis and the reduction for a fixed cutoff are now stated. The same text serves INPUT_KMY_VARIANCE of the sprint 9 package, which states the same theorem in a weaker form and without the divergence hypothesis; one card should be kept.
Card fields corrected: hypotheses, conclusion.

## THM_S10_TERMINAL_OVERLAP
Passed as written (every step rebuilt).
Every step of the median, enlargement, layer-cake and departure arguments was re-derived, including the exponent count at s=ε^{1/4}, and the use of THM_RETAINED_SIZE on the whole elected list (N≥4, retained mean ≤A, no size or height bound) and of the variance input with ψ(d)=Ld/(Nv)≤1/2 and a divergent tail. All constants depend only on A and b, so the contradiction along sequences gives the uniform bound stated. The card matches the proof; the consequence for deleted speeds follows by Markov with threshold 4τ.

## BARRIER_S10_TERMINAL_LADDER
Passed as written (every step rebuilt).
Recomputed independently in exact arithmetic: for N=12, 24, 48, 97 the covered fraction of every right half equals (q+r−N)/r with exactly one neighbouring interval, the number of bare right halves is the number of q<N coprime to N, and the strict safe length is 0. The limit law η·log(1/η)/(1−η) was re-derived from the coprime-pair triangle and agrees with direct sums at N=500 and 2000 to three decimals; the retained mean tends to 2/ζ(2). The wording claims only failure of a linear bound at b=1/2, which the example shows.

## THM_S10_GRID_WINDOWS
Passed as written (every step rebuilt).
The contradiction argument was followed in full with its order of limits (N→∞ first at fixed δ, then M, L, then δ↓0 along a subsequence): the local change bound and first-crossing step, the window construction inside the grid survivors, the slow-count event, the transfer to the window law through the variance input, and the congruence counts for zero and nonzero displacement were re-derived. THM_RETAINED_SIZE is applied only to the election within R_N and to sublists with frozen masks, with retained mean ≤2A₀. Two standard estimates were taken as known: Σ_{A≤X}T(A)^r≪_r X and n/φ(n)≪loglog(10n). The three consequences on the card were checked from (W).

## BARRIER_S10_WINDOWS_FULL_GRID
Passed as written (every step rebuilt).
Recomputed independently in exact arithmetic: Pr(F)=2161/5940 at N=12 and 410804707/1235591280 at N=24 (and about 0.3186 at N=48), the elected intervals of R have disjoint interiors and together with G cover the circle, so X=1 almost everywhere on F. The bound liminf Pr(F)≥1/18 and the o(1) cost of moving the top o(N) speeds were re-derived. The wording claims no more than failure at C=1 and for cutoffs tending to 1.

## THM_S10_GRID_WINDOWS_REAL
Passed as written (every step rebuilt).
The transfer was checked for a fixed N: rational-ratio classes, integral linear forms on a rationally independent vector, convergence to Haar measure, and the bound 2·gcd(v′,w′)/(N·max(v′,w′)) for shared centers across classes. Because the integer theorem holds for arbitrary sequences of grids and lists, an approximation with error below 1/N carries any failing real sequence to a failing integer sequence, so no uniformity beyond the integer statement is needed. The card claims time density only, as proved.
