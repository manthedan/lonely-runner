# Conditional returns with an excluded centered progression

[Main results and proof index](README.md)

Here we identify the precise substitutions needed in the earlier conditional moment proofs. Throughout, $`W`$ is a sparse role with the progression exclusion in [Transfer §1](transfer.md). Thus $`|W|=O(N)`$, its distinct positive integer speeds are at most $`N^{4/3+o(1)}`$, its additive energy is $`o(N^3)`$, and for some fixed $`0<\kappa<.01`$ no centered symmetric integer progression of rank at most two and volume $`\le N^{1+\kappa}`$ contains $`N^{1-\kappa}`$ of its labels.

Use the [ordinary lattice observations with offsets](../joint-moments/triples.md#3-an-additional-lattice-window) of finitely many pairwise noncomparable presentations. Require all speeds in fixed bounded windows of every presentation to be $`\le N^{4/3+o(1)}`$ in absolute value. Allow the [coefficient observations](../marked-pairs/README.md#1-the-result) and all fixed levels, and write $`Z`$ for their joint observation in a limiting law. Use time modulo $`N!`$. The lattice convention for the error is $`N(vt+n)`$, so the numerator in a test with error $`N(vt-n)`$ is the negative of the lattice integer. All restrictions on this integer use the corresponding sign.

## 1. Inputs to the prime argument

Elect the sparse winners internally or in a containing list of $`O(N)`$ labels. Use $`A_q`$ for their count with $`|N(vt-n)|\le1/q`$ at any fixed real $`q>0`$. Work after extraction of all means under consideration. Put $`m=\lim\mathbb E A_1`$.
By the first case of Transfer on three copies of $`W`$, for each fixed integer $`k\ge1`$ we have

```math
\limsup_N\mathbb E[(A_q)_2\min((A_q-2)_+,k)]\le m^3/q^3. \tag{1}
```

Indeed, use the score $`\min(1,k/(A_q-2))`$ on each ordered triple of distinct winners when $`A_q\ge3`$. Its pointwise completion bounds are $`k`$. Throughout $`(a)_l=a(a-1)\cdots(a-l+1)`$. In particular $`(A_q)_2`$ is uniformly integrable in the limit, and every limiting count has third factorial moment at most $`m^3/q^3`$ by monotone convergence.

Let $`X_I`$ use arbitrary label intervals $`I_v\subset[-K,K]`$ of scaled error for fixed $`K`$. Permit also prescribed numerator classes modulo a fixed integer $`a`$ at any labels divisible by $`a`$. As in [the residue lemma](../pair-sparse/residues.md), write $`Y_{I,J}`$ for the ordered pairs of distinct winning hits satisfying the respective tests. Sublists always retain their original winner masks. Write $`m_I,m_J`$ for the limiting single means, using the exact fractions of permitted numerators. Then

```math
\lim\mathbb E Y_{I,J}=m_I m_J. \tag{2}
```

In fact for fixed $`v`$ the number of $`w\in W`$ with $`w/(v,w)\le N^{1+\kappa/2}`$ is $`O(N^{1-\kappa+o(1)})`$. List divisors of $`v`$ and use the rank-one exclusion at each. Repeat with roles reversed. Thus outside $`o(N^2)`$ exceptional pairs both reduced entries exceed $`N^{1+\kappa/2}`$. At the exceptions the distinct-center bound is $`O_K(1/N^2)`$ per pair before any expansions. At the rest apply [the trapezoid comparison with residues](../pair-sparse/residues.md#1-pair-means). Its per-pair error, including divisor costs, is $`N^{o(1)}/(N H(v,w))`$ for $`H(v,w)=\max(v,w)/(v,w)`$. This proves (2), including with both intervals divided by any fixed positive number. For $`I=J=[-1/q,1/q]`$ it gives $`\lim\mathbb E(A_q)_2=m^2/q^2`$.

For each fixed $`R\ge1`$ use $`\mathcal P_R`$ for the positive absolute labels on one full lattice window $`|Bj|,|k|\le R`$, excluding $`(j,k)=0`$. Use $`\mathcal B_{q,R}`$ for the event of a raw hit among these labels at radius $`R/(qN)`$. We claim

```math
\limsup_N\mathbb E[(A_q)_2\,1_{\mathcal B_{q,R}}]
  \ll_R q^{-3}\qquad(q\ge R). \tag{3}
```

Constants include the fixed presentation dimensions and size bounds.
The window comprises boundedly many fixed layers with $`O_R(N)`$ labels by the shrinking mesh. Use a reduced basis as in [Windows](windows.md), shrinking by the original shrinking-basis hypothesis. In particular $`\prod L_i\asymp N`$, where $`L_i`$ are reciprocals of the column lengths. Changes by integral bases preserve the actual labels. The fixed window and every fixed enlargement are covered by boundedly many progressions of volume $`O_R(N)`$. The [coincidence estimate](../progressions/coincidence.md) shows that a sparse winning hit shares a center with any such hit with probability $`o(1)`$ for fixed $`q`$. Its hypothesis of progression sparsity follows from additive energy by [the progression equivalence](../progressions/README.md#1-separating-the-speeds). Thus (1) removes the coincidence event with loss $`o(1)`$.

Pick just one witness on $`\mathcal B_{q,R}`$ and keep $`A_q\le k`$ for fixed $`k`$. Each ordered sparse pair with this witness has completion bounds at most $`k`$. Apply the second case of Transfer on each layer, fixing signs to avoid repetitions, to obtain $`O_R(q^{-3})`$ in upper limit. The bound is independent of $`k`$. Letting $`k\to\infty`$ gives (3).

These conclusions apply to every finite union of fixed positive integral dilates of $`W`$, with an election in any containing list. Indeed the energy estimate follows by the $`L^4`$ triangle inequality for the exponential sums, the height bound persists, and the progression exclusion persists with exponent $`\kappa/2`$. For the latter pull a progression back under the relevant dilation, using [division and integral restriction](windows.md#1-passing-a-gap-to-whole-slices) and allowing for the bounded number of lists. They also apply to any sublist and any of the fixed projections of the observed presentation to fewer offsets or factors in the prime arguments. Such projections use fixed integral combinations of the old offsets, so fixed windows there are still covered by fixed windows in the original data.

## 2. Changing the sparse hypotheses

We get in every joint limiting law

```math
\mathbb E[X_I\mid Z]=m_I,\qquad
\mathbb E[Y_{I,J}\mid Z]=m_I m_J. \tag{4}
```

Here the [ordinary prime proof](../joint-moments/prime.md), [coefficient proof](../marked-pairs/pairs.md) and [fixed-residue proof](../pair-sparse/residues.md#2-conditioning) apply with (1)–(3) in place of the hypotheses on sparse pairs. We list the inputs to make this change explicit.

* For the common-prime and shift terms the cost of relaxed winner masks uses only the distinct-center bound and the rule for retaining numerators. Equation (1) gives the uniform integrability needed after the projections. Equation (2) on all sublists supplies equality of the constant terms after finite Boolean restrictions of pair rectangles. In the simultaneous lift the CRT discrepancy needs $`H(v,w)/N\to\infty`$ in measure for counted label pairs, proved before (2). The moduli there are fixed before the limit in $`N`$.
* For the dyadic centered prime remainders the $`6/5`$ norm of $`(A_{Q/K})_2`$ truncated at any fixed count has upper limit $`O_K(Q^{-5/3})`$ uniformly in that count for $`Q\ge K`$. Indeed in a limiting law the $`6/5`$ moment is bounded by a constant times the second plus third factorial moments, which by (1) and (2) are $`O_K(Q^{-2})`$ in total. Equation (1) removes the truncation after each fixed block. The centered domination and the interval in the primes for each fixed pair are unchanged for prescribed numerator residues.
* For the ordinary prime means use the [sparse first-moment theorem](../progressions/external.md) with [the plane extension](../polynomial-marks/plane.md) on the clipped unrestricted window, as in §5 of the ordinary prime proof. This step requires only progression sparsity. The conditional single mean there is $`O_K(1/p)`$, splitting fixed-size lists as necessary. The cost of removing counts above two against the factorial pairs is $`O_K(p^{-3})`$ by (1) with $`k=1`$. The on-window error is $`O_{K,R}(p^{-3})`$ by (3). The off-window estimate uses the same Haar law alone. For the coefficient prime means the necessary narrow-window bound is also exactly (3).
* The proof with prescribed numerator residues keeps the old levels divisible by the prescribed modulus. The auxiliary primes are congruent to one at these levels. Finally the single identity follows from the pair identity by enlarging a second window, as at the end of the fixed-residue proof.

For intervals with no extra numerator restriction on $`X_I`$ we also have

```math
\mathbb E[X_I\mid Z,b_1,b_2,H]=m_I \tag{5}
```

under all the [allowed two-column observations](../pair-sparse/README.md#1-statement), including arbitrary joint horizontal marks. Indeed the [shift estimates](../pair-sparse/shifts.md) and [batch estimates](../pair-sparse/dilations.md) there use (4) for fixed dilates and finite unions as noted in §1. The [comparison](../pair-sparse/comparison.md) lifts only the observed columns, whose heights in that comparison use the position estimate for the presentations. Hence those arguments go through unchanged. These conclusions pass to increasing countable systems of observations by the same conditional-expectation characterization.

## 3. Two sparse hits and a structural selection

Use no extra numerator restrictions on $`Y=Y_{I,J}`$. Take a finite number of fixed layers in bounded horizontal windows, and a selection $`S`$ of their positive labels, assigning one representation to each label. Require $`S`$ to have the progression exclusion. Let $`C`$ count its raw hits in arbitrary label intervals contained in a fixed $`[-K,K]`$. Then, in every joint limit,

```math
\mathbb E[Y C]=m_I m_J\,\mathbb E C. \tag{6}
```

Arbitrary sublists are allowed, preserving the sparse election masks.

First take a common interval $`L`$ and one layer. Choose a larger bounding box in the horizontal variable $`Bj`$ with null boundary, and take the full set $`P`$ of positive labels in that layer and box. For $`U=P,S,P\setminus S`$ write $`C_U`$ for the raw count with errors in $`L`$. Extract a joint limit with these counts and with $`Z`$. The full count $`C_P`$ is measurable with respect to $`Z`$ in this limit. Indeed, pass to a subsequence so that the affine form $`v/Y_*`$ of [Transfer §1](transfer.md#preliminary-reductions) converges in the horizontal variables to a nonzero affine form. Its zero set is null, as are the boundaries of the position and error windows. The corresponding bounded-window lattice counts therefore pass to the limit by the ordinary position laws, omitting the origin if needed. Their first moments converge by [the single-column intensity](../pair-incidence/positions.md), since the full horizontal mesh shrinks and the finite means are $`|L|\,|P|/N`$. In particular all three raw counts are uniformly integrable in the limit by domination by $`C_P`$.

By (4) and monotone convergence

```math
\mathbb E[Y C_P]=m_I m_J\,\mathbb E C_P.
```

On either part $`U=S,P\setminus S`$, truncate $`A_{1/K}\le k`$ and $`C_P\le k`$, enlarging $`K`$ once to contain both sparse intervals as well. With these cutoffs the products $`Y C_U`$ are bounded and their expectations pass to the joint limit. A common center of a sparse winner and an observed label costs $`o(1)`$ by the coincidence estimate in §1. The remaining ordered triples satisfy the fixed pair caps with constant $`k`$, so [Transfer §1](transfer.md) gives, on removing the cutoffs by monotone convergence,

```math
\mathbb E[Y C_U]\le m_I m_J\,\mathbb E C_U.
```

This uses **both** the selection and complement cases, even if $`P`$ itself has no exclusion. As $`C_S+C_{P\setminus S}=C_P`$, equality follows for each part. This proves (6) with common interval. For arbitrary label intervals take inner and outer intervals on finer fixed meshes, extracting the joint limits also for these countably many tests. At each mesh the formula follows by summing over the corresponding sublists. The single means differ by $`O(\text{mesh})`$, as seen either directly at finite size or by the uniform integrability on a full bounding window. The limiting inequalities between the counts therefore give (6), including over finitely many layers.

The same formula holds for bounded deterministic horizontal weights, by linearity and uniform step approximation, and for a fixed test $`b\mid n`$ on the structural numerator with no restriction on the label. Indeed at $`t'=t/b`$ we use sparse speeds $`bw`$ with the containing election multiplied by $`b`$, keep structural labels unchanged and divide the structural interval by $`b`$. Time is uniform modulo one as $`N!/b`$ is eventually integral. This change leaves both sparse interval tests unchanged on corresponding hits, with the same masks and distinct-center convention. All joint count laws concerned in (6) thus transform exactly at finite size. The dilated list satisfies §1.

## 4. Selected line winners

Use a fixed finite collection of merged classes as in [the finite line construction](../line-probabilities/finite.md), requiring the progression exclusion on the selected structural list. In dimension one omit the zero layer. Use $`Z`$ enlarged by the coefficient observations there. Write $`B_i`$ for the indicators of occupancy of the lines and $`p_i=\mathbb E[B_i\mid Z]`$. The original proof applies with the following substitutions.

1. Equation (4) gives both conditional sparse moments at all levels before observing horizontal selection marks. Equation (5) allows arbitrary horizontal observations on any two eligible lines for the sparse first moment. The construction of $`Z`$ by increasing finite systems, and the independence of any three distinct line indicators conditionally on $`Z`$, involve only the structural presentations.
2. For any bounded continuous function $`f`$, the first weighted formula for structural lines is unchanged. The second weighted formula is

```math
\mathbb E\left[Y \sum_i B_i f(p_i)\right]
  =m_I m_J\,\mathbb E\sum_i B_i f(p_i). \tag{7}
```

Indeed use the [bounded approximations by raw tests](../line-probabilities/finite.md#2-applying-a-weight-to-a-winning-column) on the selected labels. Each fixed approximation is a finite sum with deterministic horizontal weights, fixed error intervals and divisibility tests on the numerator. Equation (6) applies. The approximations converge at each candidate, including the test of winning, with a common bound. Domination in the joint limit by a constant times $`Y`$ times the full raw counts is integrable by the full-box identity in §3. This proves (7). Borel weights follow by measure determination.

The same argument without $`f`$ allows arbitrary selected intervals on the structural winners, with the election made before restricting the winners. A smaller competitor with the same center is in the full bounding error window whenever the candidate is. Independent columns at a common center disappear in the limiting law by [the structural election argument](../pair-sparse/products.md#2-reading-products-on-columns). On a line it suffices to test positive rational multiples $`r<1`$ in the same merged class. Exclude any fixed finite list of such multiples first. For $`r=a/b`$ in lowest terms the competitor test uses the deterministic selection of the horizontal index and layer at $`r`$ times the original index and layer, together with $`b\mid n`$. Expanding the finite test uses only (6), with least common multiples for intersections. Exhaustion works by the same domination. This gives the identity for two sparse hits and one elected structural hit required also in the shifted counts.

For the other mixed identity, one sparse hit and two structural hits, use (5) directly in [the two-selection argument](../pair-sparse/products.md). In any fixed chart a product of selected terms uses at most two lines, including their winner decisions. The integrability argument there uses the ordinary position intensity and the conditional mean from (4), so it also applies here. Neither argument assumes convergence of untruncated finite third moments.
