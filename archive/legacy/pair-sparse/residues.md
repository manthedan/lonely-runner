# Sparse moments with prescribed numerator residues

[Main results and proof index](README.md)

Assume the hypotheses on $`W`$ and $`Z`$ of [conditional pair moments](../marked-pairs/README.md#1-the-result) with the [five-prime exponent](../three-omissions/applications.md#1-at-the-endpoint). We allow a fixed multiple of $`N`$ labels by splitting into finitely many sublists of size at most $`N/2`$ and using their unions in pairs with the same containing election. Write $`R_v(n)`$ for the indicator that the numerator $`n`$ is retained for $`v`$, with the least speed winning at each center $`n/v`$. Either use the internal election or a fixed containing election. Use intervals $`I_v\subset[-K,K]`$ for the error $`N(vt-n)`$.

**Residue lemma.** Fix an integer $`a\ge1`$. In each count permit further restrictions $`n\bmod a\in B_v`$ depending arbitrarily on the label, using only labels $`v`$ divisible by $`a`$. Counts with no further restriction may use all labels. Write $`U_I`$ for such a count. Its mean is

```math
u_I=\frac1N\sum_v |I_v|\frac1v
\sum_{n\bmod v}R_v(n)1_{B_v}(n\bmod a).
```

In any joint limit with the means convergent,

```math
\mathbb E[U_I\mid Z]=\lim u_I,\qquad
\mathbb E[Y_{I,J}\mid Z]=\lim u_Iu_J,
```

where $`Y_{I,J}`$ counts ordered distinct winning hits in the two counts with the indicated restrictions. In particular disjoint restrictions on the same bounded-window count have conditional covariance zero. These assertions include all ordinary and coefficient levels.

## 1. Pair means

All uniform integrability bounds for pairs hold by domination by the original centered count of distinct winners. The unweighted pair mean, with each interval divided by any fixed positive scaling factor, still equals the product of the new single means up to $`o(1)`$. Indeed expand each winner mask as

```math
R_v(n)=\sum_{d\mid v}c_{v,d}1_{d\mid n}.
```

By divisor inversion $`|c_{v,d}|\le\tau(v)`$ since the mask depends only on $`\gcd(n,v)`$. The total absolute coefficient sum is $`N^{o(1)}`$ by polynomial height. Intersecting with the new restriction yields at most $`a`$ residue classes modulo $`\mathrm{lcm}(a,d)\mid v`$ for each term. For unrestricted labels retain the modulus $`d`$.

For one residue per label, at moduli $`d\mid v,e\mid w`$, use the two speeds $`v/d,w/e`$ with translated phase intervals of lengths $`O(1/(Nd)),O(1/(Ne))`$. The time lengths are unchanged. The two-speed trapezoid comparison gives the product of the individual means up to

```math
O_K\left(\frac{\gcd(v/d,w/e)}{N\max(v,w)}\right)
  =O_K\left(\frac1{N H(v,w)}\right),\qquad
H(v,w)=\frac{\max(v,w)}{\gcd(v,w)}.
```

Indeed the separation of centers runs over one translated mesh with spacing $`\gcd(v/d,w/e)/((v/d)(w/e))`$, each value repeated the gcd many times. The total variation of the overlap on a period is $`O_K(1/(N\max(v,w)))`$. Removing coincident centers costs the same. Constants allow the fixed scaling. The high-pair hypothesis makes these errors summable to $`o(1)`$ including the divisor losses. Exceptional pairs before any expansion cost $`O_K(N^{-2})`$ each by the distinct-center bound. This proves the mean assertion also on arbitrary sublists.

## 2. Conditioning

Here are the changes to [the ordinary conditional proof](../joint-moments/prime.md) and [the coefficient proof](../marked-pairs/pairs.md). At the start take the old level $`m`$ divisible by $`a`$. The auxiliary primes $`q`$ of these proofs are congruent to one modulo $`m`$, with the same divergent reciprocal sum. All numerator restrictions considered here are **fixed** during that prime argument.

* In the common-divisor class the shifts $`t\mapsto t+s m/q^{e_q+1}`$ move a tested integer numerator by a multiple of $`m`$, since $`q^{e_q+1}`$ divides both labels. Thus the new restrictions are invariant. The original winner exclusions involving $`q`$ are temporarily relaxed as before, leaving distinct centers. Their error estimate applies after any further deletions. The same projection induction removes a factor or an offset. It retains the old level and the numerator conditions. The finite deletion procedure uses only sublist restrictions, compatible with §1 above.
* In the simultaneous lift the source and target numerators satisfy $`n'=q n-s m v`$ up to choice of the sign of $`s`$. They agree modulo $`a`$. When $`q`$ divides both labels with gcd valuation at most the minimum observed valuation, the auxiliary target translations by $`s m/q^{\nu_q(\gcd(v,w))}`$ again preserve the restrictions. Thus the same lower lift count, error estimates for relaxing winner exclusions and absolute CRT discrepancy bound apply. Equality of total masses for the complementation step is exactly the scaled pair mean of §1 above on the remaining Boolean combinations of rectangles.
* In a dyadic block the source numerator for each contributing label is fixed at a fixed time, so its allowed primes still form an interval in the ordered list. The centered bound is unchanged by the same domination. For the prime means the upper bounds use the old unrestricted narrow count, including after clipping to at most two hits, and the old additional-window bound. They do not require a first moment with the new restrictions. The coefficient proof uses precisely these shifts, lifting, centered bounds and additional-window bound.

This proves the conditional pair identity, including jointly at all levels by exhaustion. It suffices for the claimed single identity as well. Let $`A_R`$ be the unrestricted winner count on the same list with errors in $`[-R,R]`$. Put $`s=\lim N^{-1}\sum_v v^{-1}\sum_{n\bmod v}R_v(n)`$ after extraction. If $`s=0`$ every fixed count has zero limiting mean. Otherwise $`A_R/(2R)`$ tends to $`s`$ in $`L^2`$ of the joint limit as integer $`R\to\infty`$, by its first and second factorial moments. Take $`R>K`$ and use the pair formula for $`U_I,A_R`$, so the diagonal term in their product is $`U_I`$. Divide by $`2R`$ and send $`R\to\infty`$. The diagonal vanishes in $`L^1`$ and $`U_I`$ is square-integrable, proving the conditional first identity.
