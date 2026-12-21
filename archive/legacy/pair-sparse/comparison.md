# Lifting the two observed columns

[Main results and proof index](README.md)

We finish [the first moment theorem](README.md). Use the [shift reduction](shifts.md) with common principal level $`M`$. Thus for each sufficiently large fixed prime $`p\equiv1\bmod M`$ the minimum valuation $`e`$ on all observed rows equals the minimum on the required rows, eventually in $`N`$. Use the remaining primes of [the dilation estimate](dilations.md#1-removing-a-set-of-primes-of-finite-reciprocal-sum) for a fixed $`\delta>0`$, also avoiding all the nonzero Smith entries of the layer changes. Let $`H_P`$ be their reciprocal sum up to $`P`$.

For the two structural columns use [the pair notation](../pair-incidence/positions.md). Thus the structural labels are $`v_1,v_2`$ of either sign and their errors are $`N(v_i t+n_i)`$, with the **plus** sign. Sparse hits continue to use $`N(vt-n)`$ with the minus sign. Use only structural pairs at distinct centers. Let $`F`$ be a nonnegative bounded continuous test of the observations at level $`M`$ and the chosen pair, supported on compact ordinary charts in bounded position windows. Let $`0\le H_N(j_1,j_2)\le1`$ be the horizontal weight. Write $`\mathcal I(G)`$ for

```math
\mathbb E_t\sum_{\mathrm{pairs}} H_N F\,G
```

where $`G`$ may use both the time and the pair. In particular we want to prove $`\mathcal I(X-\mu_X)\to0`$. The compact support bounds the number of terms in this sum uniformly. All tests on fixed finer levels may use local charts with reference null boundaries.

## 1. A target discrepancy

Call a target pair good at $`p`$ if at least one $`v_i/p^e`$ is a unit modulo $`p`$. This is a condition on the original finite coordinates at level $`p`$ using the stabilized divided row residues. Pairs that are not good have unweighted position incidence $`O_F(1/p)`$ in the limit. Indeed if a primary horizontal row has a unit after division, the corresponding layer gives this bound by the mesh on fixed congruence classes. Otherwise a required offset has a unit, so not all labels can vanish after division by the Smith splitting. See [Pair incidence, Lifts §2](../pair-incidence/lifts.md#2-common-factors-of-the-speed-rows).

On a good pair set

```math
A_p=1_{\{p\mid\Delta\}},\qquad
\Delta=\frac{v_1n_2-v_2n_1}{\gcd(v_1,v_2)},
  \qquad B_p=1_{\{p\mid n_1,\ p\mid n_2\}}.
```

Set $`A_p=B_p=0`$ on the other pairs. On good pairs $`p\mid\Delta`$ is equivalent to $`(v_1/p^e)n_2=(v_2/p^e)n_1\bmod p`$. Thus both tests use fixed levels for fixed primes. Their unweighted incidences on bounded position windows are $`O_F(1/p)`$ and $`O_F(1/p^2)`$, respectively, by [the two-numerator calculation](../pair-incidence/positions.md#2-the-two-numerators).

We claim

```math
\limsup_N\left|\mathcal I(X-\mu_X)
  -\frac1{H_P}\sum_{p\le P}\mathcal I(A_p(X-\mu_X))\right|
  \ll_{K,F} H_P^{-1/2}+H_P^{-1}. \tag{6}
```

At fixed cutoff take the absolute value of the discrepancy sum at a pair and drop the horizontal mark, bounding $`|X-\mu_X|`$ by $`X+\mu_X`$. The remaining coefficient of the latter count is a bounded ordinary or coefficient observation at fixed levels. Indeed the two columns are specified on the charts being integrated, all prime tests are on fixed residues there, and the distinct-center convention passes to the limiting pair incidence. Uniform integrability of $`X`$ and the conditional first moment therefore replace $`X+\mu_X`$ by $`2\lim\mu_X`$ after taking the limit. This uses no independence involving $`H_N`$.

For the resulting unweighted bound use [the CRT discrepancy estimate](../pair-incidence/lifts.md#3-a-simultaneous-lift). On pairs good at $`p`$ the centered variable is $`1_{\{p\mid\Delta\}}-1/p`$. For each fixed label pair the omissions of primes depend only on the labels. Hence the squared centered sum has mean at most $`H_P`$ over a full period in $`\Delta`$. The overlap bound per $`\Delta`$ is $`O_F(1/(NH(v_1,v_2)))`$ and the range has length $`O_F(H(v_1,v_2)/N)`$. Almost all label pairs have $`H(v_1,v_2)/N`$ tending to infinity in measure, by [the position estimate (2)](../pair-incidence/positions.md#1-uniform-integrability). Thus the absolute centered sum costs $`O_F(\sqrt{H_P})`$ in upper limit before normalization. The omitted $`1/p`$ on bad pairs costs $`O_F(\sum p^{-2})`$. This proves (6).

## 2. A one-sided lift

For each prime split the sparse list into $`L_p=\{v:\nu_p(v)<e\}`$ and $`U_p=\{v:\nu_p(v)\ge e\}`$, using the original masks and writing $`m_p`$ for the finite mean of $`X_{U_p}`$. The notation $`B_p`$ here refers to the structural indicator in §1. We show

```math
\limsup_N\left(
  \mathcal I(A_p(X-\mu_X))
  -\mathcal I(p B_p(X_{U_p}-m_p))\right)
  \ll_{K,F}p^{-3/2}\qquad(e>0). \tag{7}
```

For $`e=0`$ replace $`p B_p`$ on the right inside $`\mathcal I`$ by $`A_p`$. Use this convention separately at each $`N`$ if $`e`$ varies.

The coefficient $`G=\sum H_N F A_p`$ on the target is invariant under $`t\mapsto t+M/p^e`$. All observed rows are divisible by $`p^e`$ and the changes of their vertical integers are integral shears trivial modulo $`M`$. The determinant is unchanged, the horizontal indices stay the same, and the actual physical coefficients are unchanged. The upper bound without $`H_N`$ is an observation test of limiting mean $`O_F(1/p)`$. Thus [the low-valuation bound (3)](shifts.md#1-labels-of-lower-valuation) shows that the centered contribution from $`L_p`$ is at most $`O_{K,F}(p^{-3/2})`$ in upper limit.

If $`e=0`$ this proves (7) with its stated convention. Otherwise shift the expression with multiplier $`p B_p`$ by $`t_s=t+s M/p^e`$, averaging over $`0\le s<p`$. The marked positions and tests $`H_N F`$ are invariant. At a good pair exactly one $`s`$ gives $`B_p(t_s)=1`$ when $`A_p=1`$, and none when $`A_p=0`$, by

```math
n_i(t_s)=n_i(t)-s M v_i/p^e.
```

Thus the constant $`m_p`$ transforms exactly. For a target sparse hit of label $`v\in U_p`$, the numerator becomes $`n+s M v/p^e`$. All divisibility tests prime to $`p`$ agree. A lost winning hit must therefore have

```math
n\equiv -s M v/p^e\bmod p.
```

At each specified $`s`$ these hits form a residue subcount whose conditional mean is $`O_K(1/p)`$ by [the residue lemma](residues.md), since $`p\mid v`$. The selector of $`s`$ on the structural pair uses only its finite coordinates modulo $`p`$ and the divided row residues. After dropping $`H_N`$ the structural weights selecting the different $`s`$ sum to an observation test of limiting mean $`O_F(1/p)`$. Hence the aggregate cost of lost sparse hits is $`O_{K,F}(p^{-2})`$ in upper limit. The possible gains need no bound for (7).

## 3. Back to the source

For a source pair at time $`t`$ carry the positions to the target at $`pt`$ by multiplying the two vertical errors by $`p`$, retaining their layers and horizontal indices. Write $`F_p`$ for the transformed test multiplied by the good-pair indicator, and use the original horizontal weight at the source. By [the simultaneous lifting calculation](../pair-incidence/lifts.md#3-a-simultaneous-lift),

```math
\mathcal I\big((p B_p)(X_{U_p}-m_p)\big)
  =p\,\mathbb E_t\sum_{\mathrm{pairs}} H_N F_p
(X_{U_p}(pt)-m_p) \tag{8}
```

with the same convention when $`e=0`$. Indeed above a target time $`t'`$ use the $`p`$ times $`(t'+s M)/p`$. The two target numerators lift when $`n_i-s M v_i=0\bmod p`$. If $`e>0`$ all $`p`$ lift when both numerators are zero modulo $`p`$ and none otherwise. For $`e=0`$ on a good pair the number lifting is $`A_p`$. The Jacobian cancels the source multiplier $`p`$. The two real centers remain distinct under this transformation. All target observations are exact at the indicated times. In particular **no numerator condition is imposed on a sparse hit**.

For fixed $`k`$ group the primes in each dyadic block $`Q\le p<2Q`$ in batches of size $`k`$, allowing one incomplete batch. At each source pair sum the right sides of (8) for the batch before taking absolute values and dropping the common horizontal weight. Each $`F_p`$ is determined by the source observations at fixed higher levels and the pair. In the reference limit, conditional on the full observations and a fixed choice of column indices, apply [the batch estimate (5)](dilations.md#2-batches-of-dilates) with coefficients $`pF_p/(2Q\|F\|_\infty)`$. The conditional absolute mean of the sum before this normalization is $`O_{K,F}(Q(\sqrt k+k^2\delta))`$. Both source positions must have bounded horizontal coordinates and vertical size $`O_F(1/Q)`$. Their reference incidence is $`O_F(Q^{-2})`$.

Here the fixed-batch passage causes no difficulty from a product of unbounded counts. For each fixed prime only boundedly many source pairs can give nonzero $`F_p`$, since the target test uses compact ordinary charts and the map from source to target columns is injective. At a fixed finite batch one can first restrict to compact source charts by tightness and uniform integrability of the finitely many sparse counts, then pass to the joint law. The conditional calculation there is a sum over a countable family of column choices measurable in the ordinary data. The bound after conditioning uses the full unweighted narrow position intensity. The finite-level transformations are those of [the lifted operation](../pair-incidence/lifts.md#4-centered-terms-on-prime-blocks), so the transformed tests are indeed functions of these observations.

Consequently each batch costs $`O_{K,F}((\sqrt k+k^2\delta)/Q)`$. The number of complete batches in this block is at most the number of primes used there divided by $`k`$. Since $`1/Q\le2/p`$ on the block, summing over blocks in (6) and dividing by $`H_P`$ bounds their cost by $`O_{K,F}(k^{-1/2}+k\delta)`$. The incomplete batches cost $`O_{K,F}((\sqrt k+k^2\delta)/H_P)`$ by the geometric sum. The errors of (7) are summable.

Let $`P\to\infty`$, then $`\delta\downarrow0`$, then $`k\to\infty`$. This proves $`\limsup_N\mathcal I(X-\mu_X)\le0`$. For horizontal weight one the limiting integral is zero directly by the conditional first moment and compact support. Apply the same upper bound to $`1-H_N`$ to conclude equality. This proves [the theorem](README.md), including the induction step from the shift argument.
