# A short record for many dilations

[Main results and proof index](README.md)

We prove [Theorem 1](README.md#1-observations), first with retained counts only. All probabilities concerning one time use the uniform real variable modulo $`N!`$, taking real lifts when recording numerators. Fixed integer divisibility tests are independent of the lift for all sufficiently large $`N`$.

## 1. Coprime numerators

We use the following estimate about an outside list, with the retention functions of (1). For fixed squarefree $`q`$ and $`K>0`$, put

```math
Y_q(t)=\sum_{v\in W}\sum_{\substack{n\in\mathbb Z\\(n,q)=1}}
r_v(n)1_{\{|N(vt-n)|\le K\}}.
```

For a bounded ordinary test $`A`$ with null discontinuity set at any fixed levels,

```math
\mathbb E[Y_q A]=\mathbb E Y_q\,\mathbb E A+o_N(1),
  \qquad \mathbb E Y_q\le 2K\prod_{p\mid q}(1-1/p). \tag{3}
```

The mean bound follows by ignoring the masks and counting numerators modulo $`vN!`$.

For the first assertion expand coprimality by inclusion-exclusion over $`s\mid q`$. For $`s\mid n`$ put $`n=sm`$ and replace $`t`$ by $`st'`$ with $`t'`$ uniform. The count becomes one at radius $`K/(sN)`$ in phase, with mask $`r_v(sm)`$ on $`m`$. It is still monotone under multiplication and periodic modulo $`v`$. It selects at most one label at each center, since it is dominated by $`r_v(m)`$.

Apply [the ordinary first moment](../progressions/external.md#1-reducing-to-a-conditional-prime-step), with [the affine extension in dimension one](../polynomial-marks/plane.md) and [the local window observation](../colored-factors/moments.md#1-coincidences-in-fixed-windows). These arguments allow any fixed radius multiplier. They use only the preimage property of the mask, which holds by monotonicity, and at most one retained interval per center. The ordinary test at $`st'`$ is readable from a finer ordinary level at $`t'`$ by [the dilation formula](../colored-factors/merge.md#3-reading-the-target-bits). On compact charts this uses a finite subdivision and the boundaries remain null since multiplication by $`s`$ preserves the uniform time law. Exhausting the charts is justified by the bounded second moment for retained counts. This proves the required factorization for each term and hence (3).

## 2. Changes of retention

Take $`m`$ uniform modulo $`vN!`$ for each $`v`$. For fixed primes $`p`$ and $`N\ge p`$ put

```math
d_{p,N}=\frac1{Np}\sum_{v\in W}
\mathbb E_m\big(r_v(m)-r_v(pm)\big)\ \ge0.
```

After subsequences let $`d_p`$ denote the limits for every prime. We claim

```math
\sum_p p\,d_p^2\le1. \tag{4}
```

Indeed $`pm`$ modulo $`vN!`$ is uniform among residues divisible by $`p`$, so the summand including $`1/p`$ is $`\mathbb E_m[r_v(m)(1/p-1_{p\mid m})]`$. The functions in parentheses for distinct $`p\le N`$ are orthogonal by the Chinese remainder theorem and have squared norms at most $`1/p`$. Apply Bessel's inequality for each $`v`$ and average with zeros added up to $`N`$ terms. Pass to the limit on each finite set of primes.

## 3. The family of dilations

We follow [the proof for colored factors](../colored-factors/merge.md). Let $`V`$ be a single-residual test there, bounded by one, with a target on one rational line. We must prove

```math
\mathbb E[V F]=0 \tag{5}
```

in the limit for any function $`F`$ of a fixed finite collection of retained outside counts, bounded by one. We may extend the joint extraction to include all auxiliary data used below. At the target the two signs in the linear layer are still treated as one vector of bits.

Fix a positive integer $`L`$, and in [the multiplier construction](../colored-factors/merge.md#2-a-family-of-multipliers) add $`L`$ unused blocks, besides those for the other positions. More explicitly, use disjoint blocks of dyadic intervals $`[2^j,2^{j+1})`$ above $`R`$, each interval having $`n_j\ge 2^{j/2}`$ primes, and each block having total reciprocal sum between two and three. Let $`P`$ be the product of all these primes, and let $`\mathcal Q`$ consist of products using $`k_j=\lfloor n_j/2\rfloor`$ primes in each interval. Then uniformly for $`q\in\mathcal Q`$

```math
L/3\le\sum_{p\mid q}1/p\ll L+1,\qquad
\log P=o_R(|\mathcal Q|).
```

Constants may depend on the fixed tests. Use the same cuts $`E_q`$ on primitive columns as in the cited construction, including the target unit tests on **all** primes of $`P`$. Thus the ordinary probability on each real patch is $`c_q\ge c(L)>0`$. We use first the limit in $`N`$ with $`P`$ fixed, then $`R\to\infty`$ with $`L`$ fixed.

For the fixed product $`VF`$ we have

```math
\mathbb E[V F1_{E_q}]=c_q\mathbb E[V F]+o_R(1) \tag{6}
```

uniformly in $`q`$. Exactly as there, project $`VF`$ onto the full ordinary observations and approximate by finitely many levels in $`L^1`$. The new primes are independent of these levels on the patches. We include the ordinary patch restrictions when taking $`E_q`$, so that its total probability is at most $`c_q`$ in the limit. Use patches with null boundaries.

## 4. The extra record

Read the tests at time $`qt`$. Consider one retained outside count. We want to describe all its values at the dilations in $`\mathcal Q`$ together. For each interval $`j`$ and each possible $`b=q/p`$ with $`p\mid q`$ in this interval, form a record at time $`bt`$. For fixed $`j`$ there are at most $`|\mathcal Q|`$ possible values of $`b`$, since changing $`k_j`$ to $`k_j-1`$ multiplies the number of choices by $`k_j/(n_j-k_j+1)`$.

List the pairs $`(v,m)`$ at this time satisfying

```math
r_v(m)=1,\qquad |x|\le K/2^j,\qquad x=N(vbt-m).
```

For each such pair record just the interval in the ordered primes $`p`$ of this bucket not dividing $`b`$ for which

```math
px\in I_v,\qquad \text{there is no }p'<p
\text{ with }p'\mid b,\ p'\mid m. \tag{7}
```

The second test imposes an initial segment, so this takes at most two endpoints or the empty symbol. In particular neither $`v`$ nor $`m`$ is named in the record.

The expected list length is at most $`2K/2^j`$ by integrating over $`bt`$, which is uniform modulo $`N!`$. Thus its entropy including all entries is $`O_K((1+j)2^{-j})`$. Indeed a nonnegative integer of mean at most $`a`$ has entropy at most $`(1+a)\log(1+a)-a\log a`$ by comparison with the geometric law of mean $`a`$. Conditional on the length the entries cost $`O(1+j)`$ each. Summing over $`b,j`$ and the finitely many counts, the additional record $`D`$ satisfies

```math
H(D)\ll_F |\mathcal Q|(\log R)/R. \tag{8}
```

Each list is tight for fixed $`P`$. We may include the records in joint limits, with the same length and entropy bounds by the mean estimate and Fatou's lemma. All decoding maps on these countable discrete lists pass to the limit.

At $`q`$ decode a count by adding one for each occurrence of $`p`$ in a recorded interval for $`b=q/p`$, over all $`p\mid q`$. Such an occurrence gives a hit with numerator $`n=pm`$ at $`qt`$. The second test in (7) assigns this numerator to the **least** prime factor of $`q`$ dividing $`n`$, so no hit is counted twice. Every retained hit with $`(n,q)>1`$ is present because $`r_v(pm)\le r_v(m)`$, and its preimage is within the required window. For a spurious hit one has $`r_v(m)-r_v(pm)=1`$. For each $`p\mid q`$ the expected number of these is bounded by $`2K d_{p,N}`$ by integrating over $`bt`$ with the narrowed bound $`|x|\le K/p`$.

By (4), after taking limits in $`N`$ the expected number of spurious hits is at most

```math
2K\bigg(\sum_{p\mid q}1/p\bigg)^{1/2}
\bigg(\sum_{p\ge R}p d_p^2\bigg)^{1/2}
  =o_R(1)
```

uniformly in $`q`$ for fixed $`L`$. Hits lost because $`(n,q)=1`$ have expected count on the cut at most $`2K c_q e^{-L/3}`$ in the limit by (3), since $`qt`$ has the original uniform law. The factor $`c_q`$ here is important. We do not require the same factor on the spurious error.

## 5. Conditioning on the record

In the average over $`q`$ of the left side of (6), after dilating use the decoded $`F`$ in place of the true one. The cost is at most

```math
C_F e^{-L/3}\overline c+o_R(1),\qquad
\overline c=\frac1{|\mathcal Q|}\sum_q c_q,
```

with $`C_F`$ independent of $`L`$. Apply [the location and repetition construction](../colored-factors/merge.md#4-a-short-record-of-the-remaining-positions) with accuracy $`\epsilon>0`$ to all the remaining positions and weights. Multiply its approximated multipliers by the decoded $`F`$. Its original error bound is unchanged since $`|F|\le1`$. The additional blocks affect neither the distinctness of the target lines nor the exchanges used for repetitions in the other blocks.

Given the data $`\mathcal Z_*`$ of the single target restriction, the target vectors of bits are independent before any records are read. This concerns their marginal law only. For the joint record of the previous construction and $`D`$, the conditional entropy given $`\mathcal Z_*`$ is $`o_R(|\mathcal Q|)`$ by (8) and the earlier bound, for fixed $`L,\epsilon`$. Apply the [conditional information inequality](../colored-factors/merge.md#5-conclusion) to this whole record. The average of the approximated tests tends to zero. Therefore

```math
\overline c\,|\mathbb E[VF]|
  \le\epsilon+C_F e^{-L/3}\overline c+o_R(1).
```

Use $`\overline c\ge c(L)>0`$, send $`R\to\infty`$ and $`\epsilon\downarrow0`$, then send $`L\to\infty`$. This proves (5). The same successive replacement of residuals as in the cited argument now proves (2) for the retained tests. All approximations cost at most their original $`L^1`$ errors in the presence of $`F`$.

## 6. Raw counts by thinning

Retain also any fixed finite family of the preceding tests. For the raw lists start with intervals $`[0,K]`$ or $`[-K,0]`$, with a common $`K`$ within each list. Independently for each list $`i`$ and each of its labels, keep the label with probability $`1-z_i`$ for $`0<z_i<1`$. Conditional on time, the probability of simultaneous avoidance in all thinned lists is

```math
\prod_i z_i^{X_{i,N}},
```

since each label hits at most once for large $`N`$. The thinning uses separate random choices even for a speed common to two lists.

For each deterministic choice of thinned lists, avoidance can be tested on their internal winners. Indeed replacing $`v`$ by the least speed $`u`$ giving that center multiplies the signed phase error by $`u/v\in(0,1]`$. The thinned lists satisfy the same local sparsity. Thus (5) with these additional avoidance factors holds uniformly over the choices in the limit. Otherwise choose an offending deterministic choice at each $`N`$ on a subsequence and extract again. The original joint limit and single-restriction marginal are unchanged. Here use the original finite-$`N`$ chart tests and horizontal approximations tending to $`V`$, permitted by [the actual-law approximation](../colored-factors/one.md#1-splitting-a-horizontal-test).

Average over the choices and pass to the limit, using tightness of each count. We obtain (5) with the additional factor $`\prod_i z_i^{X_i}`$ for all $`0<z_i<1`$. Uniqueness of the coefficients of this absolutely convergent power series gives (5) with any bounded function of the joint counts. For finitely many choices of endpoint per list we can split by label and take differences of one-sided counts, since endpoints hit a set of measure zero. For arbitrary $`I_v\subseteq[-K,K]`$ round both endpoints to a fixed fine mesh. The probability of changing the count is at most twice the mesh size by summing individual probabilities. Let this size tend to zero. This proves (2) in full.
