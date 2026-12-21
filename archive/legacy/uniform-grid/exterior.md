# Removing the sparsity hypothesis from the exterior estimates

[Main results and proof index](README.md)

Use the finite data and notation of [the proposition](README.md#2-a-finite-version-of-the-triple-estimates). We also use [Exterior](../near-linear-grid/exterior.md), [Aggregation](../near-linear-grid/aggregation.md), and [Planes](../rational-planes/README.md). In this chapter the symbol $`o_N(1)`$ allows constants depending on the fixed row.

## 1. The rows of a possible failure

Suppose one inequality of the proposition fails for some fixed $`C,\varepsilon`$. We may take the same inequality on a subsequence of $`J\to\infty`$, and for each such J a $`0<\kappa_J<.01`$ and a sequence with $`N\to\infty`$, speeds and scaled coefficients bounded by $`N^{4/3+o_N(1)}`$, and failure by $`\varepsilon`$. This sequence with J fixed is called one row. We allow passage to subsequences within each row.

For (1) or (2) represent the left side as an integral of scores by giving each ordered triple of different winners score $`\min(1,k/(X_q-2))`$ at $`X_q\ge3`$, with $`q=1`$ for (2). For (3) use the given scores. They all have a fixed common bound on the pair cap and the error intervals. We can take a common fixed finite interval mesh in all the roles before any product restrictions, increasing the proposed products of single means by as little as desired uniformly. For (1)–(2) we keep the stated common radii, extracting a limit of q where necessary.

In one row put

```math
Q_*=\exp(\sqrt{\log N}).
```

Define the short central contribution by retaining only scores at triples of different centers such that

```math
H(v_i,v_j)=\frac{\max(v_i,v_j)}{(v_i,v_j)}\ge NQ_*\quad(i\ne j)
```

and for some primitive integer vector a with $`a_1a_2a_3\ne0`$ and $`\|a\|_\infty\le\log N`$,

```math
a\cdot v=a\cdot n=0,
```

where n are the original hit numerators. Extend by periodicity. There is at most one such relation up to sign at each triple, since two independent ones would have a cross product of height $`O((\log N)^2)`$ representing the label ratios.

**Claim.** On every diagonal selection of one instance from each row with $`N\to\infty`$, the short central contribution tends to zero.

Indeed the energy of W is $`o(N^3)`$ along any diagonal, so every fixed equation contributes negligibly by the two Cauchy inequalities of [Transfer §5](../centered-rank-two/transfer.md#5-short-coefficients) and the distinct-center bound. The other heights may be taken tending to infinity by a slow diagonal cutoff. Apply [small central relations](../rescaled-triples/README.md#1-statement) with the scale adjustment of [exact vector recovery §3](../dense-boxes/vector-recovery.md#3-bounded-equations-in-hit-scores). Explicitly reduce to $`N_* = \lfloor N/(1+C)\rfloor`$ and boundedly many pieces of size at most $`N_*`$ with hit radii at most $`1/N_*`$. The required weight cap $`O(1/h)`$ at relation height h after multiplying by $`N_*^2`$ follows from [primitive congruences](../xi/test.md#2-a-fixed-slope-and-the-vector-bound). The argument for three retained hits in that scale adjustment requires only the central equation, pair caps, this weight cap, pair heights $`\ge N_*\exp(\sqrt{\log N_*})`$ and

```math
\log h\le(\sqrt{\log N_*})^{1/2000},
```

which holds at $`h\le\log N`$ eventually. It has no election restriction. This proves the claim.

## 2. Exterior estimates within a row

Remove the short central contribution before any splitting. For each fixed row J use the estimates of Exterior with grid exponent $`\kappa_J`$, or any fixed smaller exponent in that row. We need no sparsity hypothesis now. The changes are as follows.

In Exterior §2 all three pair heights under the pair omissions are at least $`N^{1+\kappa_J/30}`$ for the indicated grid exponent, hence eventually exceed $`NQ_*`$. Thus every scored primitive central relation under $`\mathcal U=0`$ has height $`h>\log N`$. For ordinary positions the bounded-equation part of that proof is unnecessary, and the rest uses no sparsity. For an observed position the [one-progression argument §2](../slope-path/README.md#2-reduction-to-one-band) likewise needs sparsity only to take the minimum h tending to infinity. These estimates justify the same arbitrarily small cutoff error for fixed J. No other step of Exterior uses sparsity. In particular the score is restricted before applying the nonnegative uncapped comparison, in which the short central restriction can be dropped along with the score.

For a full observed role the windows now have $`L_i\ge J`$ and the stated relation exclusion through J, with no assumption about larger fixed enlargements within this row. One may use, for instance, the enlargement $`|j_i|\le 3L_i`$ for all smooth cutoffs, and require J sufficiently large in terms of C. Full positive labels are distinct there and absolute values have multiplicity at most two. Separate signs as in Exterior. To use a smooth cutoff one deletes $`|v(j)|\le\sigma Y_*`$ with $`Y_* = \max(|v_0|,\max_i |b_i|L_i)`$ and a fixed $`\sigma>0`$, and enlarges the original box by at most $`\sigma`$ in scaled coordinates. The error is $`O_C(\sigma+1/J)`$ in score and in means. Indeed this is the bound for the normalized count in a boundary layer and in the slab about zero, by a fiber in a direction with $`|b_i|L_i\gg_C Y_*`$ when the slab is nonempty. Also $`Y_*\gg_C N`$ by distinctness. Thus for any prescribed positive error, the cutoff can be used for all sufficiently large J. Constants for derivatives at fixed $`\sigma`$ are harmless in each row.

Classify side lengths as long or short by their limiting logarithmic exponents in each row separately. There are at most $`N^{o_N(1)}`$ slices at the fixed short indices. The smooth Fourier estimate of [Windows §2](../centered-rank-two/windows.md#2-smooth-estimates-on-the-other-slices) still holds. The condition on larger windows in its proof is used for distinctness of the frequencies indexed by $`0\le n_i\le c T_i/M_i`$, with $`c`$ sufficiently small and $`M_i\ge1`$. These indices have scaled length bounded solely in terms of C by the basis lengths $`1/T_i`$, so injectivity on the J-window suffices. The smooth weight itself uses only the indicated enlargement. The filling step of Aggregation §4 needs distinctness only there as well. Consequently the whole Exterior argument, with all its quantifiers on the parameters inside a fixed row, works on the remaining scores. In case 1 for a full observed role we allow the same prescribed positive error for the cutoff, choosing J large enough first.

## 3. Using this estimate

For clarity the conclusion used below is the following. Fix a positive accuracy. Choose J sufficiently large in terms of C and this accuracy, then keep that row fixed. Apply [Exterior §1](../near-linear-grid/exterior.md#1-the-exterior-estimate) with its original cases 1–3 and the same grid and assigned-box hypotheses, except for the changes below.

* Every product score must already have its short central contribution removed. No sparsity is required.
* The finite observation conditions of the proposition suffice. A prescribed positive error is allowed in each case, including case 1.
* All smaller fixed exponents, including the size tolerances for assignments and observed grids, can depend on the row. One can take $`N`$ arbitrarily large afterwards within this row.

The costs from summing the errors over fixed numbers of products will be taken into account in [the aggregation](aggregate.md). The proof does not require uniformity of any Fourier saving as $`\kappa_J`$ decreases.
