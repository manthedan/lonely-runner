# Simultaneous lifts with a third mark

[Main results and proof index](README.md)

Assume that for all sufficiently large primes in the progression $`p\equiv1\bmod m`$ at least one anchor is active, as in [the shift reduction](shifts.md#1-active-positions). We finish the [cancellation (4)](centering.md#2-the-cancellation-to-prove).

## 1. Lifting only the anchors

Use a finite cutoff $`P`$ on these primes and make the common divisions for this cutoff before letting $`N`$ grow. Write

```math
H_P=\sum_{p\le P}1/p
```

over the indicated sufficiently large primes. Let $`I_N`$ denote the integral in (4). Restrict to distinct anchor centers, at cost $`o(1)`$ on the compact chart by [the pair calculation](../pair-incidence/positions.md#1-uniform-integrability). Write $`t'`$ for target time modulo $`m`$. For an anchor pair with original coordinates $`(j_i,n_i,k_i)`$ and speeds $`v_i`$ use

```math
\Delta=\frac{v_1 n_2-v_2 n_1}{\gcd(v_1,v_2)}.
```

At each $`p`$ omit pairs on which both speeds are multiples of $`p`$ after the common division. Otherwise there is exactly one $`s\in\{0,\ldots,p-1\}`$ for which

```math
n_i-s m v_i=0\bmod p\qquad(i=1,2) \tag{7}
```

if $`p\mid\Delta`$, and none if $`p\nmid\Delta`$.

Define $`I_{p,N}`$ by integrating in source time $`t`$ modulo $`m`$, evaluating the original integrand at the target $`t'=pt\bmod m`$ and imposing the unit condition and (7) for $`s`$ with $`pt=t'+sm`$. The corresponding anchor source columns have unchanged horizontal indices and layers, with vertical integers $`(n_i-s m v_i)/p`$. Their scaled errors are divided by $`p`$, and their centers are distinct. The source interval integration averages over the $`p`$ values of $`s`$ with mass $`1/p`$ each.

The [pair comparison](../pair-incidence/lifts.md#3-a-simultaneous-lift) gives

```math
\limsup_N\left|I_N-\frac1{H_P}\sum_{p\le P} p I_{p,N}\right|
  \ll H_P^{-1/2}+H_P^{-1}. \tag{8}
```

We include the details allowing the extra mark in this comparison. For the $`1/p`$ share of each target term the nonunit omission costs $`O(1/p^2)`$ in upper limit by activity. In the rest, the multiplier $`p`$ cancels the mass $`1/p`$ per lift, so we need to compare $`1_{p\mid\Delta}`$ with $`1/p`$. At each fixed label pair the sum of their differences over the eligible primes has mean square at most $`H_P`$ over a complete period in $`\Delta`$, by the Chinese remainder theorem. On the bounded target window $`0<|\Delta|\ll H/N`$, with $`H=\max(|v_1|,|v_2|)/\gcd(v_1,v_2)`$. Each such displacement has probability $`O(1/(NH))`$. Taking absolute values **after summing over primes**, Cauchy on full periods therefore costs $`O(\sqrt{H_P}/N^2)`$ per pair plus $`o_P(N^{-2})`$ when $`H/N\to\infty`$. Pairs with $`H/N`$ bounded are negligible in aggregate by [the height consequence of pair incidence](../pair-incidence/positions.md#1-uniform-integrability) and the distinct-center estimate. One can first restrict $`H/N`$ above any large fixed threshold and then let it grow at fixed $`P`$. Here horizontal label multiplicities are bounded by injectivity in each fixed layer. The third mark and chart test are bounded by one and are common to the target sum over primes. This proves (8).

## 2. The third column

Write $`J_p=\operatorname{diag}(I_d,p,I_r)`$ in each factor. A source lattice $`\mathcal L`$ and its target $`\mathcal L'`$ satisfy

```math
p\mathcal L'\subset J_p\mathcal L
\subset\mathcal L'.
```

Indeed on the original indices the change $`t\mapsto pt\bmod m`$ carries $`(j,n,k)`$ to $`(j,pn+smv,k)`$. For the third target column $`c`$ take the integral source column

```math
c_p=p J_p^{-1} c. \tag{9}
```

Its original coordinates are $`(p j_c,n_c-s m v_c,p k_c)`$. Thus the residual at $`c`$ is $`r_N^{[p]}`$ evaluated at $`c_p`$, with [the notation (3)](centering.md#1-the-residual-on-the-third-line).

All target observations, column choices and their indicated preimages at fixed $`p`$ are measurable in the source data at finer fixed levels. Indeed for ordinary variables use [the lattice prime step](../progressions/bases.md#3-qualitative-mixing-of-one-prime-step), and for coefficient variables use [the coefficient transport](../nil-marks/prime.md#2-changing-time-by-a-prime). In an ordinary chart (7) says precisely that the two chosen columns have integral preimages under $`J_p`$. The unit test uses only horizontal and layer residues. For fixed $`P`$, if dividing by other primes changes a row modulo $`p`$, pass to a further subsequence with all these residues fixed. The test and preimage rules are continuous in local charts, with discrete selections and congruences made on the corresponding finite covers.

Since $`c`$ is primitive, the content of $`c_p`$ in the source lattice divides $`p`$. Here content means the greatest common divisor of the integral coordinates. Omit the case of content $`p`$, so the remaining $`c_p`$ is primitive as well. The cost in $`p I_{p,N}`$ is $`O(1/p^2)`$ in upper limit, as follows.

In this case both anchors and $`J_p^{-1}c`$ are integral at source, independent within each factor. Their horizontal positions and layers are bounded and their vertical positions are $`O(1/p)`$. At fixed $`p`$ the source support is compact by [the compactness observation](centering.md#2-the-cancellation-to-prove), so its contribution is bounded in upper limit by the unweighted reference count of such triples. This is $`O(1/p^3)`$ by the position intensity in [the next chapter](moments.md#1-real-positions) unless all three columns use a single factor of horizontal dimension two with zero layers. In that case a nonzero determinant of three linear lattice columns has absolute value at least one, whereas these positions give $`O(1/p)`$. That case is therefore absent for sufficiently large primes. This proves the cost assertion after multiplying by $`p`$.

## 3. Comparing different primes

Use a dyadic block $`Q\le p<2Q`$, or any partial block, from the sum in (8). We keep the content deletion just made and denote the resulting integral by $`I_{p,N}^*`$. All source anchor pairs lie in a common window of bounded horizontal positions, prescribed layers and vertical errors $`O(1/Q)`$. Let $`\sigma_N`$ be source time measure times counting measure on distinct-center pairs $`B`$ there. By the distinct-center bound its total mass is $`O(Q^{-2})`$. For a given prime and source time, at most one pair $`B`$ can occur in the chart test.

The joint anchor weight $`W_N`$ depends only on the horizontal indices of $`B`$. It is common to all primes in the block. Cauchy–Schwarz bounds the squared absolute value of $`\sum_p p I_{p,N}^*`$ by a constant times

```math
Q^{-2}
\int\left|\sum_p p\,A_p(t,B)\,
r_N^{[p]}(j(c_p))\right|^2d\sigma_N. \tag{10}
```

Here $`A_p`$, of absolute value at most one, includes the transformed chart test and all selections, including the condition that the target anchors pull back to $`B`$.

In the integral in (10) the diagonal is $`O(Q)`$ by the mass bound. For distinct primes $`p,q`$ restrict first to $`c_p,c_q`$ independent. Each such cross integral tends to zero by [the pair input for dilated residuals](centering.md#1-the-residual-on-the-third-line). Indeed at fixed cutoff there are only finitely many primes, and the extra tests and all column indices are selected by the source observation. As in [the shift calculation](shifts.md#3-when-only-the-third-position-is-active), we may omit the distinct-center requirement in computing these limits, since the selected source anchors are independent on compact support. The use of the pair input requires no uniformity as the primes vary.

If $`c_p,c_q`$ are proportional, they are equal up to sign by primitivity. This is impossible when $`k_c\ne0`$, by the layer indices $`p k_c,q k_c`$. Otherwise consider the target at $`p`$. The original horizontal indices give

```math
p j_c=\pm q j_c'
  \quad\Longrightarrow\quad j_c=0\bmod q. \tag{11}
```

Here $`j_c'`$ denotes the target horizontal index at $`q`$. In the $`p`$-target at most one of the $`p`$ source times is admitted by (7), by the unit condition. Ignoring the other restrictions at $`q`$, the cross integral before multiplication by $`p q`$ is bounded in absolute value by $`1/p`$ times the $`p`$-target probability of the chart and (11).

That probability is $`O(q^{-d})`$ in upper limit, where $`d`$ is the horizontal dimension of the third factor, even if shared by the anchors. Indeed count all bounded-position candidates for $`c`$ whose horizontal indices are divisible by $`q`$, in the one prescribed layer. There are $`O(N/q^d)`$ such horizontal indices for fixed $`q`$ by the shrinking mesh and each costs $`O(1/N)`$ by the first moment. The possible zero index contributes no nonzero column in this bounded window. Thus this estimate needs no independence between the unit condition and the congruence.

With the multipliers $`p q`$ the proportional terms cost $`O(Q^{3-d})=O(Q)`$ in the integral. Therefore

```math
\limsup_N\left|\sum_{Q\le p<2Q}p I_{p,N}^*\right|
  \ll Q^{-1/2}.
```

The same bound holds on any partial block. These bounds are summable over dyadic $`Q`$, as are the content deletions from §2. The right side of (8) tends to zero and $`H_P\to\infty`$. This proves the desired cancellation (4).
