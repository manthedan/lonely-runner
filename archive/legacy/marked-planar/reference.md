# Estimates in the model with two independent phases

[Main results and proof index](README.md)

## 1. The model

In the [setting of the theorem](README.md#1-setting) take $`s`$ uniform modulo $`N!\mathbb Z^2`$. Use the error

```math
\xi=N(b^T s-m)
```

at a coefficient row $`b`$, including $`b=Cj`$ in each linear presentation. The unimodular frame in the original coordinates $`(j,-m)`$ is

```math
M(s)=\begin{pmatrix}P&0\\Ns^TC&N\end{pmatrix}.
```

At a fixed common principal level $`m_0`$ the observation law may equivalently be computed taking $`s`$ modulo $`m_0\mathbb Z^2`$ for all large $`N`$.

For each sparse label $`v`$ with row $`b_v=t_v b_v^0`$ for primitive $`b_v^0`$ and positive content $`t_v`$, use only the election against slower positive speeds on that same ray in the given list. Its mask $`R_v(m)`$ depends only on $`\gcd(t_v,m)`$ and is nonincreasing under divisibility of that gcd. Indeed a competitor of content $`t'`$ excludes exactly the numerators divisible by $`t_v/\gcd(t_v,t')`$. Numerical means $`\mu_i`$ from [§1](README.md#1-setting) are unchanged in the limit by [the independent-row coincidence estimate](../planar-moments/mixed.md#4-a-marked-triple-comparison).

Use a scale parameter $`q>0`$ to narrow both sparse intervals to $`E_i/q`$. Write $`Y_q`$ for the ordered winning pair count using these masks, without the diagonal. For primary incidences in the joint law use original horizontal mark $`r_N(j)`$, see [the theorem](README.md#2-result). Write the primary position as $`(x,z)=(P j,\xi)`$. The notation for pair and marker counts will mean sums in one sample followed by expectation.

**Inputs.** At every fixed $`q`$ the pair counts are uniformly integrable, the ordinary observations have their joint product Haar limit, and

```math
\mathbb E[Y_q\mid Z]=\mu_1\mu_2/q^2 \tag{1}
```

in this limiting law. The mixed formula with a single arbitrary **raw** structural count holds without conditioning. In particular, for $`0\le\phi\le1`$ continuous of compact position support and the marker weight $`r`$, we have

```math
\mathbb E\left[Y_q\sum_{\mathrm{prim}} r\,\phi(x,qz)\right]
  =\frac{\mu_1\mu_2}{q^3}
\mathbb E\sum_{\mathrm{prim}} r\,\phi(x,z). \tag{2}
```

Throughout we take simultaneous subsequences for all fixed scales, sublists and tests in use. The statements apply on every further subsequence for which the indicated limits exist.

To see this use the [large generator coupling](../planar-moments/mixed.md#2-large-generators) at the starred labels

```math
n^*=(\lfloor N^{10}\rfloor,\lfloor N^{10}\rfloor+1).
```

At any fixed level $`m_0`$ couple $`s=n^{*T}t+w(n_2^*,-n_1^*)^T/|n^*|^2`$ modulo $`m_0\mathbb Z^2`$ with $`t,w`$ uniform modulo $`m_0`$, using a bounded representative for $`w`$. On bounded rows scaled errors differ by $`O_{m_0}(N^{-8+o(1)})`$ after correcting integers by evaluations of vectors in $`m_0\mathbb Z^2`$. These corrections preserve the masks and principal levels. The lattice changes by a left shear tending to the identity, since $`C P^{-1}`$ has norm $`O(J)`$ by the [scaled-column estimate](../planar-moments/compact.md#1-the-horizontal-character). The same original horizontal indices occur in corresponding frames, with primitivity preserved. Thus the marked joint limits are unchanged, using compact exhaustion and the ordinary first intensities for position windows.

Replace the starred labels by their absolute values and reflect intervals when necessary. Sparsity, distinctness, noncomparability and the required pair heights hold as in [the high model](../planar-moments/mixed.md#4-a-marked-triple-comparison). The probability of any independent-row coincidence in the enlarged windows in this model is $`O(N^{-8+o(1)})`$, harmless even against the trivial bound $`O(N^2)`$ on pair counts. The narrow-window counts are dominated by slightly enlarged starred counts with this exception. This gives uniform integrability by [conditional pairs](../joint-moments/README.md#1-statement), and the ordinary single means control the error of moving interval boundaries in probability. The same coupling works at any fixed finite collection of levels, including any extra levels used later.

This proves (1) and gives the [raw mixed identity](../level-pairs/README.md#1-statements) for any selection of primary horizontal labels and fixed error interval. The possible negative signs at those labels can be separated, reversing signs on the whole column and window when necessary. All raw counts here and below omit the origin. For (2) also impose primitivity. For a fixed positive integer $`h`$ the test $`h\mid (j,m)`$ is a raw count on $`j/h`$ with the error interval divided by $`h`$ and the horizontal selection transported to that column. Use inclusion-exclusion on finite sets of prime divisors. In the joint limit the omitted part is bounded by the corresponding unmarked count with the partial and full primitive tests subtracted. This decreases to zero with finite mean by ordinary intensity, and the error against $`Y_q`$ tends to zero as well by (1). This reasoning is in the limit, where both tests are measurable in the lattice and levels. Uniform integrability of full counts suffices for comparison of the single means. The marked first intensity in (2) scales by $`1/q`$ in the height variable, directly from the raw comparison and primitive truncation, or by [ordinary marked incidence](../progressions/incidence.md#1-conditional-counts). Approximation by rectangles gives (2).

## 2. Stricter masks

For (1) alone one may require a stricter decreasing zero-one function of $`\gcd(t_v,m)`$ at any label, using its corresponding mean. The stricter masks may differ between the two positions.

Here is a verification. For one common choice this follows at the starred speeds by the [proof of the conditional pair theorem](../joint-moments/prime.md). Intersect the stricter masks with the actual starred elections. These are still decreasing functions of the gcd with the starred speed, since $`t_v`$ divides that speed. The intersection changes nothing in the limiting counts, by the preceding coincidence estimate. The first moment of [External](../progressions/external.md) uses only uniqueness of retained centers and retention of the preimages of a retained numerator, both valid. No affine extensions are needed for our linear observations. The pair averages on the whole space allow arbitrary gcd masks by [the marked-pair estimate](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers). The factorial tails and additional-window estimates still hold by domination by the actual winner counts. The shifts in §1 of the conditional argument can affect a decision only if one of the two numerator versions is divisible by the prime in question. In §3 there, removing the prime from all tests just means evaluating the mask with that prime part of the gcd set to one. The same divisibility bound applies, and all inverse branches of any retained numerator are still retained. The remaining steps use just those estimates with the pointwise narrowing of the intervals, as before. This proves (1) with one stricter mask.

To use two such masks, first restrict to disjoint sublists in the two positions. Use one mask on their union. In general independently color each label red or blue uniformly and retain the first position on red, the second on blue. Each distinct pair survives with probability $`1/4`$. The diagonal in the product of single means costs $`O(1/N)`$, and the ordinary identity is uniform in the choices of sublists by passage to a worst sequence. Averaging gives the result for separate masks.

## 3. Nonzero numerator levels

For three rows $`b_1,b_2,b_3=C_0 j`$ with $`C_0`$ the primary matrix, assume each pair independent. Let $`a`$ be the primitive integer relation on the three rows. With numerators $`n=(n_1,n_2,n_3)^T`$ write $`\ell=a^T n`$ for the **numerator level**, separate from the congruence level $`m_0`$. At a prescribed $`\ell`$, the area measure of errors is

```math
\frac{d\mathcal H^2(\xi)}{N^2 |a|},
  \qquad a^T\xi=-N\ell,
```

by [the torus section formula](../planar-moments/torus.md#1-the-two-laws), with $`|a|`$ the Euclidean length. In particular on $`|\xi_i|\le L/q`$ for fixed $`L`$, the raw probability with $`\ell\ne0`$ is

```math
O_L(1/(qN)^3). \tag{3}
```

Requiring also $`p\mid\ell`$ improves (3) by a factor $`1/p`$. These bounds follow by counting nonzero integers of magnitude at most $`\sqrt3 L |a|/(qN)`$. Requiring instead $`p\mid n_i`$ also gains $`1/p`$ when the time period includes $`p`$. Indeed conditioned on $`\ell`$ the residues are uniform in the indicated affine plane modulo $`p`$. Either the coordinate is uniform, or the congruence requires $`p\mid\ell`$.

With any compact cutoff on the primary linear lattice, in a bounded position and error region, we may compute the limiting joint expectation against $`Y_q`$ by using only triples with all row pairs independent and $`\ell\ne0`$. In fact only a bounded number of primary columns can then occur, and $`Y_q`$ is uniformly integrable. Truncate all raw active counts at any sufficiently large fixed bound at arbitrarily small cost by their first moments. Use the coupling with the starred model. Coincidences between a sparse and a structural center have vanishing probability there by [shared centers](../progressions/coincidence.md).
 The restriction on each pair removes only $`o(N^2)`$ pairs, since a line through a shifted member contains $`O(I)=o(N)`$ bounded rows. This costs $`o(1)`$ on truncation by the distinct-center bound. Finally the [central score deletion](../planar-moments/torus.md#4-using-the-upper-bound) applies in the starred model at fixed truncation, where the pointwise sum over completions of any pair is bounded. One can condition the score on the starred time to see this. Under the coupling numerator changes are evaluations of an integral two-vector, so $`\ell`$ is unchanged. These arguments allow bounded weights and sublists. They also allow the condition

```math
|\det(X_1,X_2)|\ge Q^{-8},\qquad
X_i=(x_i/I,y_i/J)^T,\qquad Q=\max(K,\log N)
```

up to fixed factors depending on row bounds, by the same preliminary cuts.

We therefore work on such nonzero levels on compact exhaustion. All limiting incidence integrals below can be computed by first taking the $`N`$ limit with a fixed lower bound on the primary shortest length $`\lambda`$, and then sending the bound to zero. In fact the unmarked dominating product in the limit is integrable by (1) and ordinary intensity. Compact thresholds can be taken with null boundaries. For a finite sum at fixed prime cutoff, estimates over unrestricted nonzero levels from (3) are still available before taking the $`N`$ limit. In particular a label restriction affecting at most $`\eta N^3`$ triples costs $`O_L(\eta/q^3)`$ in the limiting law, with no dependence on the compact thresholds.
