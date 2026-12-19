# Passing to the conditional moments

[Main results and proof index](README.md)

We prove [Theorem 2](README.md#2-conditional-second-moments) first without offsets. Use [the joint Haar law](../progressions/bases.md#2-joint-haar-law) for the linear bases $`N^{-1}\mathbb Z`$ with functionals $`g_i N`$. The definition of comparability there reduces to bounded numerator and denominator of the ratio of grid steps, so its hypotheses hold. Work first at a fixed common principal level $`m`$ with finitely many factors.

## 1. First and unconditional moments

The [uniform integrability theorem for distinct centers](../cluster-pairs/README.md#1-the-theorems) applies at every fixed containing radius, including after arbitrary elections or deleting labels. It gives the uniform integrability in the statement.

The [external first moment](../progressions/external.md#1-reducing-to-a-conditional-prime-step) applies to these observations under the rank-one sparsity assumption. In fact the sole use of sparsity for linear factors is its small-window bound (3), for which [coincidences](pairs.md#1-two-pair-marginals) need only rank-one sparsity. One can use the same proof for varying error intervals. The prime identity (8) there uses only the scaling of each interval under multiplication of time and the property that a winning target center has winning preimages at the same label. The constant in the error is multiplied by $`O(K)`$ by bounding the lengths. On a prime block the interval condition at a particular label cuts out an interval of primes, so the centered remainder costs at most twice the maximum of the partial sums per hit of the enclosing centered window. The transformed-mean bounds use just that enclosing count. This proves the first line of (3) of Theorem 2.

By [the scale-mass deletion](../scale-mass/README.md#2-reduction-to-large-reduced-ratios), after deleting labels of negligible elected mass we may suppose

```math
\#\{(v,w)\in W^2:\max(v,w)/(v,w)\le J N\}=o_J(N^2)
  \quad(J>0\ \text{fixed}).
```

Indeed that proof requires only sparsity in unshifted grids, and an election in a containing list can only decrease the lost mass. Keep the original election. For every fixed radius the deletion changes the counts with probability tending to zero, hence costs $`o(1)`$ even for second moments by uniform integrability.

Write $`D_q^\circ`$ for ordered winning pairs at distinct centers in the two interval families scaled by $`1/q`$. Write $`C_q`$ for all elected hits with $`|qN(vt-n)|\le K`$. At any fixed real $`q>0`$, by [marked pair correlation](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers),

```math
\mathbb E D_q^\circ=q^{-2}\mu_I\mu_J+o(1).
```

This uses the two signed overlap kernels as in [varying intervals](../joint-moments/prime.md#6-arbitrary-intervals-and-sublists). The marked pair input now needs only the displayed deletion, and no upper bound on the heights of the speeds. The same formula applies on sublists with the corresponding two means, so $`\mathbb E D_q=q^{-2}\mathbb E D_1+o(1)`$ for any fixed finite Boolean combination of pair rectangles used to restrict the count. Also $`\mathbb E(C_q)_2\le4K^2/q^2`$.

## 2. Prime averages

It suffices to test nonempty products $`F`$ of centered continuous compact tests with their means subtracted on separate factors, of sup norm at most one. We record the application of [Averaging sparse pairs over primes](../cusp-pairs/lift.md) to this case. Although the subsequent tail criterion there assumes horizontal dimension at least two, the prime averages through the centered remainder step work for the present linear observations. Here are the inputs and details.

Use finite blocks of primes $`p\equiv1\bmod m`$, with both lower endpoint and $`H=\sum_p 1/p`$ tending to infinity, using [the prime choice in Sparse pairs](../sparse-pairs/escape.md#2-a-single-prescribed-incidence). Denote averaging with weights $`1/(pH)`$ by brackets and take $`N\to\infty`$ first.

* The [tail estimate for the narrow count](../cusp-pairs/lift.md#2-a-narrow-count-tail) gives

```math
\lim_{B\to\infty}\limsup
  \left\langle p^2 \mathbb E (C_p)_2 1_{\{C_p>B\}}\right\rangle=0. \tag{4}
```

It has no observation input. Its hypotheses are the deletion, statistics of pairs on sublists in §1 and uniform integrability at the original radius. The cap initially imposed on target hits in that proof is a **raw** cap, so source winners that map to a nonwinning label at the target are still counted.

* Use [the common restriction](../cusp-pairs/lift.md#3-a-common-restriction-for-one-product-of-tests) on label pairs for this product. Specifically, put $`e(p)=\min_i\nu_p(g_i)`$ over the factors present. Pairs with $`\nu_p((v,w))>e(p)`$ have vanishing cost against $`F`$ uniformly on arbitrary further restrictions as $`N`$ and then $`p`$ tend to infinity. This uses [the shift estimate](../joint-moments/prime.md#1-pairs-with-greater-common-divisibility), explicitly including horizontal dimension one. The analytic inputs to that estimate are the joint Haar law at each fixed enlarged level, prime-step mixing in dimension two, the distinct-center bound and uniform integrability. For any $`\delta>0`$ remove a finite union of such pair sets for fixed large primes, at upper limiting cost at most $`\delta`$, so each remaining such set has at most $`(\delta+o(1))N^2`$ pairs. As in the cited proof we may pass to a further subsequence from any subsequence for these choices. Denote the count on the common restriction by $`D_q`$. Then

```math
\mathbb E D_1 F(Z_N(t))
  =
  \left\langle p^2\mathbb E D_p F(Z_N(pt))\right\rangle+O_K(\delta)+o(1). \tag{5}
```

Indeed inverse lifts outside the excluded divisibility class at $`p`$ use shifts $`m u/p^b`$ at the target with $`b=\nu_p((v,w))\le e(p)`$. These preserve all the linear observations in the product with their levels. The pair displacement argument of the cited proof is unchanged for the varying intervals since the lift divides both errors by $`p`$ exactly and all absolute errors can use $`C_q`$.

* Replace $`F(Z_N(pt))`$ in (5) by $`T_p F(Z_N(t))`$, its average over the independent extra prime lines in the old lattices as in [the prime correspondence](../progressions/bases.md#3-qualitative-mixing-of-one-prime-step). The replacement costs $`o(1)`$ by [the centered remainder estimate](../cusp-pairs/lift.md#4-the-prime-means), using (4). In detail, cap $`C_p\le B`$. On a dyadic interval $`L\le p<2L`$ the sixth moment norm in upper limit of the maximum of the partial sums of the differences is $`O_F(\sqrt L)`$ by conditional independence on the enlarged levels. Each pair contributes on an interval of primes, intersected with a terminal interval from the cap, and all contributing pairs lie in the first centered set of size at most $`B`$ in that block. Thus summation by parts costs a constant times $`L`$ times the maximum just described times $`\min(B^2,(C_L)_2)`$. This last factor has $`6/5`$ norm $`O_{K,B}(L^{-5/3})`$ by §1. The resulting $`O_{K,B,F}(L^{-1/6})`$ sums over dyadic $`L`$ before division by $`H`$. No witness estimate or conditional tail hypothesis is involved in this replacement.

## 3. The bounded witness

In the prime mean $`T_p F`$ the new lattice is a uniform index-$`p`$ superlattice of $`\operatorname{diag}(1,p)L_i`$ in each factor, with induced level. For every $`\alpha>0`$ there is a fixed $`R`$ so that for all sufficiently large primes in the indicated progression, $`|T_p F|\le\alpha`$ whenever all these input lattices have shortest nonzero length above $`R`$. This follows from [the varying superlattice lemma](../sparse-pairs/escape.md#1-linear-lattices) by contradiction along sequences with $`p,R\to\infty`$, since at least one factor is centered. The cost of this region in (5) is $`O_K(\alpha)`$ by the pair bound of §1.

Otherwise, at the finite observation for large $`N`$ there is some grid $`g_i`$ with

```math
1\le j\le R N,\qquad \|g_i j t\|\le R/(pN).
```

Indeed a pure vertical vector would be too long, and we may change the sign of the point. On $`C_p\le B`$ a nonzero pair count requires two distinct sparse centers. Apply [Theorem 1](README.md#1-a-grid-witness) with constants enlarged to cover both radii and the horizontal window. For each factor the upper limit of the contribution at that prime, including the factor $`p^2`$, is at most

```math
B^2 p^2\limsup_N\Pr(A_p\ge2,\ S_p)=o_{p\to\infty}(1)
```

in the enlarged notation of that theorem. The cap has stayed at its original radius. This argument works at time modulo any integer number of periods. Sum over the finitely many factors, then use (4) on the discarded tails.

Thus (5) and the finite removals give $`\limsup_N|\mathbb E D_1^\circ F|\ll_K\alpha+\delta`$. Letting both parameters decrease to zero proves the centered assertion. Together with the unconditional pair estimate, uniform integrability and the joint Haar law this proves (3) for all bounded continuous tests, by approximation on compacta. In every joint weak limit the same identities pass by uniform integrability. Testing successively at all finite sets of factors and levels identifies the conditional expectations given the full observation. Since $`X_I^2=Y_{I,I}+X_I`$, the conditional variance statement follows.
