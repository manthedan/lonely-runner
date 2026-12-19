# Sparse pairs conditional on marked grids

[Main result](README.md)

## 1. Statement

Suppose $`|W|\le N`$, $`\max W\le N^{4/3+o(1)}`$, with [energy (1) and pair bound (3)](README.md). Elect internally on $`W`$, taking the least label at each rational center. Use uniform time modulo $`N!`$ for all observations. For fixed $`K`$ take arbitrary label intervals $`I_v,J_v\subseteq[-K,K]`$ of scaled error $`N(vt-n)`$. Empty intervals are allowed. Let $`X_I,X_J`$ be their winning counts, $`\mu_I,\mu_J`$ the respective means and $`Y_{I,J}`$ the ordered count of winning pairs satisfying the two tests at distinct rational centers.

Take finitely many grids with positive steps $`g_i\le N^{1/3+o(1)}`$, having pairwise ratio heights tending to infinity. On each one allow any fixed finite number of phases $`\alpha`$ varying with $`N`$. Use the [marked grid convention](../grid-independence/rational.md#1-the-limits) in the variable $`g_i t+\alpha`$, with arbitrary horizontal marks and all fixed levels. Thus the columns are

```math
(j/N,N(j(g_i t+\alpha)+n)),\qquad j,n\in\mathbb Z,
```

and at any specified columns on a compact frame chart one can observe arbitrary bounded deterministic functions of their original indices $`j`$. Use products of these tests across the grids and phases. For any such bounded test $`F`$,

```math
\mathbb E[X_I F]=\mu_I\,\mathbb EF+o(1),\qquad
\mathbb E[Y_{I,J} F]=\mu_I\mu_J\,\mathbb EF+o(1).
\tag{1}
```

These counts are uniformly integrable in the limit. Consequently (1) gives conditional expectations on all these observations in any limiting law with converging means, including countably many tests by passage through finite products. It allows Boolean combinations of marked hit events in fixed windows with Haar-null boundaries, including fixed congruences on the vertical integers. No covering hypothesis is used.

## 2. Pair inputs and a shift estimate

Write $`A_q`$ for the centered winning count at radius $`1/(qN)`$ with $`q>0`$ fixed. Use the pair and narrow-window estimates in [the application of the relative bounds](../relative-grid/README.md#3-application-to-almost-covers), with the same transfer to [coefficient observations](../centered-rank-two/conditioning.md#2-changing-the-sparse-hypotheses). All fixed unshifted grid windows have height at most $`N^{4/3+o(1)}`$. In particular we have

* uniform integrability in the limit of $`(A_q)_2`$, dominating every pair count in (1) on choosing $`q=1/K`$;
* the pair formula (1) without a multiplier, including arbitrary sublists and interval scalings, and with unshifted nilmanifold marks of bounded complexity;
* $`\mathbb E(A_q)_2=O(q^{-2})`$ and $`\mathbb E(A_q)_3=O(q^{-3})`$ in limiting laws for $`q\ge1`$;
* for a witness in an unshifted grid with $`0<|j|\le RN`$ and $`|N(jg_i t+n)|\le R/q`$, the upper limit of the integral of $`(A_{q/K})_2`$ on that event is $`O_{K,R}(q^{-3})`$.

The last two statements take the limit in $`N`$ first. The cubic statement is only in law. These are exactly the pair inputs used below.

Within each step include phase zero and merge phases differing by a fixed rational plus $`O(N^{-2})`$, after the extraction in [the phase-class reduction](../grid-remainder/shifts.md#1-phase-classes). Each merged test is read on one representative using fixed rational columns and a bounded real shear. To justify this also on charts, the fixed rational shear on the original indices changes the integral frame through a finite cover. The small phase difference adds left multiplication by a real shear converging after extraction. On compact ranges rechart on that finite cover, discarding null boundaries and using bounded approximations. The marks are unchanged on the corresponding horizontal indices. Thus each distinct representative at one step is separated from the others by

```math
N^2\|l(\alpha-\alpha')\|\longrightarrow\infty
  \qquad(l\ge1\text{ fixed}).
```

Treat each representative with its step as one factor. The factors are asymptotically mutually independent without the sparse multiplier by [the marked separation theorem](../grid-independence/separate.md#1-phases-and-observations).

Induct on the number of factors for the pair identity, allowing all interval restrictions at each stage. For a product $`f_N(t)`$ of one bounded chart test per factor let $`f_N^\circ=f_N-\mathbb E f_N`$. Fix a principal level $`a`$ common to the tests. For primes $`p\equiv1\bmod a`$ write

```math
e_p=\min_i\nu_p(g_i),\qquad
J_p=\{(v,w):p^{e_p+1}\mid v,w\}.
```

For fixed $`D`$ and Boolean combinations $`\mathcal R`$ of at most $`D`$ rectangles of labels, we claim on a further subsequence

```math
\lim_{p\to\infty}\limsup_N\sup_{\mathcal R}
|\mathbb E[Y_{I,J}(J_p\cap\mathcal R)f_N^\circ]|=0.
\tag{2}
```

Here the parentheses on $`Y`$ restrict the counted label pairs.

Average the test over $`t\mapsto t+r a/p^{e_p+1}`$ for $`0\le r<p`$. This costs $`O_K(1/p)`$ up to the test bound by [the common divisor calculation](../marked-pairs/pairs.md#1-common-prime-divisors). In fact removing winner exclusions involving $`p`$ makes the pair test invariant on $`J_p`$, and the new pairs have a numerator divisible by $`p`$ costing $`O_K(1/(pN^2))`$ per label pair at distinct centers.

Pass to a subsequence for [rational mixing on each grid](../grid-independence/rational.md#1-the-limits), fixing also each residue $`g_i/p^{e_p}\bmod p`$ eventually at every fixed $`p`$. Call a factor active when its residue is nonzero. Inactive factors are unchanged. The shift average of the product of active factors is equal in unweighted $`L^2`$, up to an error tending to zero in the order of (2), to the product of their single means. Indeed expand the square. At fixed $`p`$, two shifted tests on one factor use the same marked grid through fixed rational shears. Hence the different factors separate, by the unweighted theorem. Diagonal terms in $`r`$ cost $`O(1/p)`$. In off-diagonal terms each active factor uses two rational shifts differing by a number of denominator $`p`$, since its uniform phase can be used as the base variable. Their correlations factor in the required order by rational mixing, uniformly in the residues.

After centering, this leaves a bounded constant times the centered product of the inactive factors. The unweighted error suffices by truncation and uniform integrability of $`Y`$. The remaining system has fewer factors. Induction at each fixed prime applies since the restricted pairs form a disjoint union of boundedly many rectangles, and the sublists can vary arbitrarily. This proves (2).

## 3. The prime identity

Use (2) in the [finite deletion and simultaneous lift](../joint-moments/prime.md#2-one-common-restriction-for-all-the-primes) with [arbitrary intervals](../joint-moments/prime.md#6-arbitrary-intervals-and-sublists). For each fixed $`\delta>0`$ delete at most $`1/\delta`$ rectangles as there, and let $`D_q`$ be the restricted count with both interval families divided by $`q`$. Up to constants depending on $`K`$ and the test bound,

```math
\limsup_{P\to\infty}\limsup_N
  \left|\mathbb E[Y_{I,J}f_N^\circ(t)]-
  \frac1{H_P}\sum_{p\le P}p\,\mathbb E[D_p(t) f_N^\circ(pt)]\right|
  \ll \delta.
\tag{3}
```

Here $`H_P=\sum_{p\le P}1/p`$ over the same primes, from a sufficiently large fixed lower cutoff. For clarity, the shift step in the lift leaves every observation unchanged since the grids all have $`p`$-adic valuation at least $`e_p`$. The phases are fixed under this change and horizontal marks survive the induced integral vertical shears. The discrepancy estimate on displacements requires only the pair bound (3) of the main proof. The constant comparison after deletion uses §2's pair formula on finite Boolean combinations of rectangles. Thus (3) applies whether or not the chosen phases are zero.

We record the estimate on a block $`Q\le p<2Q`$. If $`z_{p,N}(t)`$ are uniformly bounded terms, and the maximum absolute partial sum on this block has sixth norm $`O(\sqrt Q)`$ in upper limit, then

```math
\limsup_N\left|\sum_{p}p\,\mathbb E[D_p z_{p,N}]\right|
  \ll_K Q^{-1/6}
\tag{4}
```

with the test bounds implicit.
Indeed each possible pair in $`(A_{Q/K})_2`$ contributes for an interval of primes within the block. By summation by parts the sum inside the expectation is bounded by six times $`Q(A_{Q/K})_2`$ times the maximal partial sum. On a fixed count truncation, the factorial pair has $`6/5`$ norm $`O_K(Q^{-5/3})`$ in upper limit, uniformly in that truncation, by the second and third factorial moments in §2. Remove the tail at fixed $`Q`$ by uniform integrability. This gives (4) by Hölder, as in [the dyadic estimate](../joint-moments/prime.md#4-the-centered-prime-terms). The estimate holds also for partial blocks and is summable on dyadic $`Q`$.

## 4. Unshifted grids

First suppose each factor is at phase zero. Decompose the horizontal marks as in [the unshifted first moment](../grid-remainder/moment.md#4-arbitrary-marks), combining proportional columns on a chart. The bounded structured parts are approximable in unweighted $`L^2`$ by fixed-complexity nilmanifold marks. The remaining terms each include an isolated residual mark on a distinguished line in one factor. Its unweighted mean in such a product tends to zero. Both facts persist for the rational pullbacks in the cited argument. The all-structured term satisfies the pair formula by §2 and uniform integrability. For a residual term use (2)–(3) with its own bounded factors, extracting further as necessary. The centering constant tends to zero and can be omitted in the prime sum, using the pair bound $`O_K(p^{-2})`$ at each fixed prime.

At prime $`p`$ omit the term where the distinguished source grid has a nonzero column bounded in a fixed window after multiplication of the vertical coordinate by $`p`$. Use the fixed chart bound of [the transformed color estimate](../ray-colors/primes.md#1-new-columns-at-a-prime). The omission costs $`O(p^{-2})`$ in upper limit in the numerator of (3), including the factor $`p`$, by §2's witness bound.

For the surviving $`z_{p,N}`$ the maximal sixth norm used in (4) holds exactly as in [the unweighted graph calculation](../ray-colors/primes.md#2-controlling-the-sixth-moment), with the unweighted inputs of the cited grid first moment. Namely, each surviving pullback in the distinguished grid is a primitive column divided by $`p`$. The ordinary prime line is uniform conditionally on the old level and independent at different primes. In a sixth power expansion, a prime occurring just once with no shared line contributes zero in the limit by the isolated residual. Otherwise connect distinct primes sharing a line. If there are $`l`$ primes in $`c`$ components, each component uses at least two slots and $`c\le3`$. The probability bound is $`O(Q^{-(l-c)})`$ by revealing prime lines along a forest, since a specified line has probability $`1/(p+1)`$. Thus a sum on $`n`$ primes has sixth moment $`O(n^3)`$ in upper limit, giving the maximal estimate by dyadic subdivision. All limits at fixed blocks use only finitely many rational chart pullbacks. Equation (4) now proves cancellation in (3). Sending $`\delta`$ to zero completes the unshifted case at this induction stage.

## 5. Other phases

Write the original product as $`D_N(t)H_N(t)`$ from zero and nonzero representatives respectively, after including phase zero at each step with trivial tests when needed. The factors are unweighted asymptotically independent. The part $`D_N\mathbb E H_N`$ is settled by the unshifted result, so consider

```math
f_N(t)=D_N(t)(H_N(t)-\mathbb E H_N).
```

Its mean tends to zero. Formula (2) applies by linearity, and (3) follows with its centering again negligible.

Apply [the prime separation of phases](../grid-remainder/shifts.md#2-prime-dilations-of-the-nonzero-classes). For every fixed finite set of sufficiently large primes the $`H_N(pt)`$ become mutually independent in the limit, independently of all $`D_N(pt)`$. Indeed an observation at $`p g_i t+\alpha`$ is read on the grid at $`g_i t+\alpha/p`$ by the fixed change $`(j,n)\mapsto(pj,n)`$ and scaling the horizontal coordinate by $`1/p`$. The resulting sublattice and levels are recorded on a fixed finite cover, with the required marks evaluated by dividing the horizontal index by $`p`$ where integral. Different nonzero classes at one step remain separated after division by distinct primes, except for at most one ordered pair of distinct primes per pair of representatives, as in the cited proof. Distinct steps are still separated. Each $`H_N(pt)`$ has the original mean by invariance of uniform time.

Consequently $`z_{p,N}=f_N(pt)`$ have the required maximal sixth norm in upper limit, by the sixth moment and maximal inequality for bounded independent centered variables conditionally on the zero classes in every limiting law. Equation (4) again completes the argument. This proves the pair assertion of (1) by induction, with all extractions possible on every starting subsequence.

For the single assertion, if the limiting mean of $`A_1`$ is zero the claim follows directly. Otherwise replace $`J_v`$ by a common $`[-L,L]`$ with $`L\ge K`$. The pair count is $`X_I(X_J-1)`$ for large $`N`$, and $`\operatorname{Var} X_J=\mu_J+o(1)`$ by the unconditional pair identity. Divide the pair assertion by $`\mu_J=L\,\mathbb E A_1`$, apply Cauchy with the bounded second moment of $`X_I`$, and send $`L\to\infty`$. This proves (1).
