# Complete rational fibers at outside centers

[THM_COMPLETE_FIBERS](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_COMPLETE_FIBER].** Suppose $`W=W_N`$ has at most $`N`$ distinct positive integer speeds and meets every translated progression of $`O(N)`$ terms in $`o(N)`$ speeds uniformly, as in [Affine Pairs (1)](THM_AFFINE_PAIRS.md). Take time uniform modulo $`N!`$. Use any countable family of ordinary centered lattice observations with principal levels and with pairwise escaping reduced step ratios, and call their limiting observation $`\mathcal L`$. A step $`g`$ gives $`(j/N,N(gjt+n))`$ for integer $`j,n`$.

Retain at $`a/v`$, $`v\in W`$, the least label there in $`W`$ or a prescribed containing list. For fixed $`M`$ mark any retained center by

```math
f_v(a)=F_{v,N}((a,v),a\bmod M),\qquad |F_{v,N}|\le1.
```

Count it with this weight if $`N(vt-a)\in I_v`$ for arbitrary deterministic intervals $`I_v\subset[-K,K]`$ with $`K`$ fixed. Allow sublists by zero weights. Write $`X_f`$ for the sum and $`\mu_f=\lim\mathbb E X_f`$ along a joint subsequence. In every such limit

```math
\mathbb E[X_f\mid\mathcal L]=\mu_f,\qquad
\mathbb E\left[\sum_{C\ne D} f(C)h(D)\mid\mathcal L\right]=\mu_f\mu_h. \tag{1}
```

Here $`C,D`$ run over retained centers, each role includes its interval, and the second observable is the limit of the different-center sum.

This includes **arbitrary** bounded scores of the whole fiber over any prescribed auxiliary list of positive integers, of any size, with multiplicity. At each $`w`$ read whether $`v\mid wa`$ and if so $`wa/v\bmod M`$, even when $`w/v`$ escapes every compact scale. Step 12 gives the reduction.

**Step 2 [uses 1, INPUT_DISTINCT_UI, INPUT_MARKED_PAIRS].** Apply the [Scale Mass deletion](../../archive/legacy/scale-mass/README.md#2-reduction-to-large-reduced-ratios) to $`W`$, keeping the old election and all mark functions. It costs $`o(1)`$ in hit probability, hence also in bounded-score first and second moments by uniform integrability of the square of the distinct count. We may assume

```math
\#\{(v,w)\in W^2:\max(v,w)/(v,w)\le LN\}=o_L(N^2)
```

at each fixed $`L`$. Write $`A_s`$ for the distinct count on this reduced list at radius $`K/(sN)`$, $`s>0`$, with internal election. For large $`N`$ at fixed $`s`$,

```math
\mathbb E A_s\le 2K/s,\qquad \mathbb E(A_s)_2\le 4K^2/s^2,
```

by the [distinct pair bound](../../archive/legacy/short-relations/moments.md#1-two-nearby-times), where $`(x)_2=x(x-1)`$. The unconditional pair identity follows from [Scale Mass (6)](../../archive/legacy/scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) as in [Prefix Step 6](LEM_ADELIC_PREFIX.md). Take time $`t/M`$ and speeds $`Mv`$, so the original gcd and the fixed residue are available. The two signed displacement trapezoids give the product. This applies at any fixed interval scaling and with arbitrary sublists.

**Step 3 [uses 2, INPUT_AFFINE_WITNESS].** Test a nonempty product $`B_N(t)`$ of centered bounded continuous tests on finitely many separate observations, at common level $`m`$ divisible by $`M`$, all norms at most one. Use prime blocks $`\mathcal P=[P,Q]\cap\{p\equiv1\bmod m\}`$ with $`P`$ and $`H=\sum_{p\in\mathcal P}1/p`$ tending to infinity. Take $`N\to\infty`$ first. By [Grid Witness §2](../../archive/legacy/grid-witness/conditional.md#2-prime-averages) and [Bases §3](../../archive/legacy/progressions/bases.md#3-qualitative-mixing-of-one-prime-step),

```math
B_N(pt)=Z_{p,N}(t)+T_{p,N}(t)
```

where the $`T_{p,N}`$ are prime means on the old observations with limiting Haar norms $`\|T_p\|_1=o_{p\to\infty}(1)`$. On the enlarged observation the limiting $`Z_p`$ are bounded, centered and independent conditionally on the old level. The unmarked conditional identities give, for fixed $`p`$,

```math
\limsup_N \mathbb E[(p A_p+p^2(A_p)_2)|T_{p,N}|]\ll_K\|T_p\|_1. \tag{2}
```

The unmarked [narrow tail](../../archive/legacy/cusp-pairs/lift.md#2-a-narrow-count-tail) also gives

```math
\lim_{D\to\infty}\limsup_{\mathcal P}\limsup_N
H^{-1}\sum_{p\in\mathcal P}p\mathbb E[(A_p)_2\,1_{A_p>D}]=0. \tag{3}
```

**Step 4 [uses 3].** Write $`e_p=\min_g\nu_p(g)`$ over the steps in $`B_N`$. Use the following deletion separately for singles and ordered pairs. Put $`b=\nu_p(v)`$ or $`b=\nu_p((v,w))`$ respectively and $`J_p=\{b>e_p\}`$. The contribution of $`J_p`$ against $`B_N`$ at the original radius is uniformly negligible as $`N`$ then $`p`$ tend to infinity, including on any further deterministic label restriction. Indeed the shifts $`t\mapsto t+mu/p^{e_p+1}`$, $`0\le u<p`$, preserve both the errors and these marks and elections unless $`p`$ divides a numerator before or after the shift. The residues modulo $`M`$ and all gcd parts away from $`p`$ are unchanged. Dividing the affected label and numerator by $`p`$ costs $`O_K(1/p)`$ in total by the first or distinct pair bound. The averaged observation tends to zero in mean square by [Joint Moments §1](../../archive/legacy/joint-moments/prime.md#1-pairs-with-greater-common-divisibility), so uniform integrability suffices.

For any $`\eta>0`$, pass to limits of the normalized cardinalities of all finite Boolean combinations of these sets. Delete $`J_p`$ for fixed large primes whenever the remaining normalized cardinality there exceeds $`\eta`$, as in [Cusp Pairs §3](../../archive/legacy/cusp-pairs/lift.md#3-a-common-restriction-for-one-product-of-tests). Normalize by $`N`$ or $`N^2`$ respectively. At most $`1/\eta`$ deletions cost at most $`\eta`$ together if the cutoff is large. Let $`\mathcal R`$ be the remaining restriction. For each fixed prime above the cutoff the remaining $`J_p`$ costs $`O_K(\eta)`$ even absolutely at the original radius or after narrowing by $`p`$ and restoring a factor $`p`$ or $`p^2`$ respectively.

**Step 5 [uses 4].** Work modulo $`m`$. Push a source hit with interval divided by $`p`$ to

```math
t'=pt-mu/p^b,\qquad a'=pa-mu\,v/p^b
```

using uniform $`0\le u<p^b`$. The target interval is the original one. If $`b\le e_p`$ then $`B_N(t')=B_N(pt)`$. For a target numerator $`a'`$ the inverse uses $`t=(t'+mu/p^b+mj)/p`$, summing $`0\le j<p`$. The congruence is $`a'+m(u+jp^b)v/p^b\equiv0\bmod p`$. Thus the inverse multiplicity averaged in $`u`$ is one for singles. For pairs it is $`1_{p\mid d}`$ at

```math
d=|w a'_v-v a'_w|/(v,w)>0.
```

Indeed for $`b=0`$ one row determines $`j`$ and for $`b>0`$ one row determines $`u\bmod p`$, leaving $`j`$ free. Returning from source integral to target integral multiplies by $`p`$.

Write $`c=\nu_p(v)`$. Apart from source hits with $`c>0`$, $`p\mid a`$, the target mark is

```math
f_{v,p}^{*}(a)=
\begin{cases}f_v(a),& c=b,\\ f_v(pa),& c>b,\end{cases} \tag{4}
```

except for a fraction at most $`1/p`$ of the shifts. For $`c=b>0`$ the target numerator is a unit except for one residue of $`u`$. For $`c>b`$ its gcd part at $`p`$ is $`p`$, except possibly when $`c=b+1`$ and $`u`$ lies in one residue, with no exception for $`b=0`$. The other data agree since $`p\equiv1\bmod m`$. The exceptional sources and shifts together cost $`O_K(p^{-2})`$ for singles or $`O_K(p^{-3})`$ for pairs before restoring the Jacobian, by Step 2 applied also after dividing a label by $`p`$.

**Step 6 [uses 5].** Let $`Y_1`$ be the single or ordered distinct pair sum on $`\mathcal R`$, and $`Y_p^*`$ the same with intervals divided by $`p`$ and marks (4), always with the original election at the source. Allow deterministic weights $`0\le c_p\le L`$ on labels or label pairs with $`H^{-1}\sum_p c_p/p=1`$ pointwise. Then with $`k=1,2`$ respectively,

```math
\mathbb E Y_1 B_N(t)=
  H^{-1}\sum_p p^{k-1}\mathbb E Y_p^*(c_p)B_N(pt)+O_K(L\eta)+o_L(1). \tag{5}
```

For pairs the insertion of $`H^{-1}\sum_p c_p1_{p\mid d}`$ costs $`o_L(1)`$ by [Cusp Pairs §2](../../archive/legacy/cusp-pairs/lift.md#2-a-narrow-count-tail). At reduced height divided by $`N`$ equal to $`R`$, each displacement costs $`O_K(1/(N^2 R))`$, with $`d\le2KR`$. Over that integer range the centered sum before division by $`H`$ has mean square $`O_K(L^2H)+o_{\mathcal P,L}(1)`$ by CRT as $`R\to\infty`$, uniformly in the bounded weights. Use Step 2 for bounded $`R`$. For singles insertion is exact using $`H^{-1}\sum_p c_p/p`$.

After insertion use Step 5. The terms with $`b>e_p`$ cost $`O_K(L\eta)`$ on the source side, even with raw hits. To justify the source election, first use unit weights and no marks or observation. Off the exceptions in Step 5 any earlier competing label retained as a competitor at the source also occurs at the target, since the gcd can only grow. Thus the target election is dominated by the source election there. Their integrated masses after the prime average agree up to $`o(1)`$ by the insertion just proved and Step 2 with $`\mathcal R`$ a fixed finite Boolean combination of rectangles. Here use **all** lifts including $`b>e_p`$, since no observation is present. Consequently the absolute discrepancy is $`o(1)`$, which remains negligible on multiplying by arbitrary bounded scores. This proves (5).

**Step 7 [uses 3,6].** In (5) the prime means cost $`o_L(1)`$ by (2). For singles take $`c_p=1`$. On a dyadic block $`q\le p<2q`$ let $`\zeta`$ be the largest absolute initial sum of $`Z_{p,N}`$. In upper limit $`\|\zeta\|_4\ll\sqrt q`$ by conditional independence on Haar levels, fourth moment expansion and the martingale maximal inequality. Formula (4) leaves the single mark unchanged and each candidate contributes on an interval of primes. Hence the centered sum in that block before division by $`H`$ is bounded by $`2 A_q\zeta`$ in absolute value. Its mean costs $`O(q^{-1/4})`$ since $`\|A_q\|_{4/3}\ll_K q^{-3/4}`$ from the integer second moment. Sum over dyadic $`q`$ and send $`\eta`$ to zero. This proves the single identity, including when a mark encodes membership in any fixed finite vector of residue and gcd tests.

**Step 8 [uses 2,3,7].** For pairs cap at $`A_p\le D`$, with negligible discarded tails by (3) as $`D\to\infty`$ at fixed $`L`$. In a dyadic block every contributing pair lies among the at most $`D`$ winners at the first prime satisfying the cap, all belonging to $`A_q`$. The interval and cap conditions per pair cut out one interval of primes. Here are two bounds for the centered terms before division by $`H`$. We may keep any prime-independent factor of absolute value at most one per pair.

* If the remaining coefficients $`c_p(v,w)`$ are bounded by $`L`$ and depend on deterministic labels through finite partitions, write $`\zeta_{v,w}`$ for the maximum of the absolute initial sums of $`c_p(v,w) Z_{p,N}`$. Then

```math
\limsup_N\mathbb E\!\!\!\sum_{(v,w)\text{ ordered in } A_q,\ v\ne w}\!\!\!\zeta_{v,w}^{4}
  \ll_{K} L^4 q^2 q^{-2}.
```

Indeed on each label rectangle the unmarked conditional pair formula of Step 3 permits integration of the maximum over Haar alone, with fourth moment $`O(L^4q^2)`$ by Step 7. The rectangle masses sum to $`O_K(q^{-2})`$.
* If the remaining coefficients depend on just one endpoint $`(v,a)`$ through finite vectors of allowable marks, the corresponding bound for $`\mathbb E\sum_{v\text{ in } A_q}\zeta_v^4`$ is $`O_K(L^4 q^2 q^{-1})`$ by Step 7 for each class of the vector. The election here is internal.

At fixed block we may quantize bounded mark vectors to finite precision and let the mesh go to zero after taking the limit, by Step 2. All conclusions follow on any subsequence by further extraction of the finite partition masses. Summation by parts for the multiplier $`p`$ costs $`O(q)`$ times the relevant maximum per pair. The number of contributing pairs has mean $`O_K(q^{-2})`$ and each first endpoint contributes at most $`D`$ times. Hence Hölder bounds the two costs by

```math
O_{K,L,D}\big(q (q^{-2})^{3/4} (1+q)^{1/4}\big)=O_{K,L,D}(q^{-1/4}).
```

**Step 9 [uses 8].** Any use of the comparisons $`\nu_p(v)\le\nu_p(w)`$ in deterministic coefficients at a fixed finite block can use finite partitions at arbitrarily small cost. For each prime, bin the label valuations by quantiles into $`O(1/\epsilon)`$ consecutive bins, isolating atoms of mass at least $`\epsilon`$. Every nonsingleton bin has mass at most $`2\epsilon`$ by greedy grouping. Only $`O(\epsilon N^2)`$ ordered pairs per prime can have ambiguous order. Use a common refinement and then let $`\epsilon\downarrow0`$ at the fixed block. The bound per label pair at each prime is $`O_K(1/(N^2p^2))`$ before multiplying by $`p`$, so even if **all** coefficients on ambiguous pairs are affected, the cost vanishes. This works also with additional finite partitions by marks at one endpoint when the corresponding conditional pair formula is available.

**Step 10 [uses 6–9].** First mark only the $`v`$ endpoint. For each pair let $`r`$ be the harmonic fraction of primes in $`\mathcal P`$ with $`\nu_p(v)\le\nu_p(w)`$. Fix $`0<\delta<1`$. In (5) take

```math
c_p=
\begin{cases}
  1_{\nu_p(v)\le\nu_p(w)}/r,& r\ge\delta,\\
  1,& r<\delta.
\end{cases}
```

Here $`L=1/\delta`$. On $`r\ge\delta`$ the mark is unchanged on all selected primes. Keep it as a prime-independent factor and apply Step 8 first bound with Step 9. On $`r<\delta`$ use $`f_v(pa)`$ on **every** prime. This differs from (4) only on a fraction below $`\delta`$ per pair, at total cost $`O_K(\delta)`$ by the per-pair bound in Step 9. Keep $`1_{r<\delta}`$ as a prime-independent factor and apply the second bound of Step 8. Summing over dyadic blocks, removing the cap by (3), then sending $`\eta`$ and finally $`\delta`$ to zero proves (1) with just the first endpoint marked.

**Step 11 [uses 6–10].** Now take $`c_p=1`$ in (5) and mark both endpoints. Split the sum into equal valuations and the two strict orders. At equality keep both marks as prime-independent factors. When $`\nu_p(v)>\nu_p(w)`$ keep the unchanged $`w`$ mark as a prime-independent factor, leaving the coefficient

```math
1_{\nu_p(v)>\nu_p(w)} f_v(pa).
```

Use the first bound in Step 8, partitioning both labels as in Step 9 and also partitioning by the finite mark vector at $`v`$ by Step 10. The symmetric order works by exchanging endpoints. This proves the pair identity. Approximation by products of tested functions, uniform integrability, and exhaustion of the finite observations give (1).

**Step 12 [uses 1,11].** The presence of an auxiliary label $`w`$ is decided by $`v/(v,w)\mid a`$. If present, $`wa/v\bmod M`$ is known from $`a\bmod M\prod_{p\mid M}p^j`$ unless $`p^j\mid a`$ for some $`p\mid M`$: cancel the gcd of $`v,w`$, divide out the denominator's $`p`$-part of order less than $`j`$, and invert its unit part. All labels use the same exceptional set, costing $`O_K(\sum_{p\mid M}p^{-j})`$ in hit probability and negligible first and pair mass by uniform integrability. Take $`j`$ to infinity last. In particular one can test all ancestors at the same center in arbitrary lower lists and at any fixed set of integer multiples of the time, by including the corresponding multiples of those labels. The interval may also depend on the fiber by meshing its endpoints and using mark partitions. The probability of any mesh error is $`O(\text{mesh})`$ by integrating at each numerator.

**Step 13 [uses 12].** A fixed cap on auxiliary co-returns would lose information. Let $`P`$ be the product of the first $`N`$ primes and choose $`N`$ distinct primes $`s_i`$ above $`P`$ growing with successive ratios greater than $`N^2`$. Take $`W=\{P s_i\}`$ and auxiliary speeds $`P(\prod_i s_i)/p`$ for all $`p\mid P`$. Even three listed anchors cannot lie in one fixed-length-$`O(N)`$ progression for large $`N`$, since the two successive gaps would have ratio greater than the length. At each anchor the auxiliary conditions are exactly $`p\mid a`$. Under uniform numerators their independent indicators have mean sum tending to infinity, by divergence of the sum of reciprocal primes, and variance at most that sum. Their number exceeds every fixed cap with probability tending to one. Competition from other anchors costs only $`1/s_i`$. The checker `verify_cluster_lift` tests the mixed valuations, shifts, inverse multiplicities and strict growth in (4).
