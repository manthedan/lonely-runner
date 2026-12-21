# Extending the differences

[Statements](README.md) · [Volume](volume.md)

## 1. The ratio law

Use the expected counting measure of ordered pairs of distinct points, keeping the sample as well. The rate of points is $`\lambda=\alpha(\text{all marks})`$. The position marginal of the pair measure is $`\lambda^2`$ times product Haar. Given the two positions the law of

```math
c_{ij}/(u_j-u_i) \tag{4}
```

is a constant probability $`\kappa`$. At finite places take the ratio in the unrestricted product of fields, allowing zeros in the numerator. All denominators are nonzero almost surely at all places by the pair intensity.

Indeed invariance under simultaneous translations leaves only the displacement, by Fubini. Apply [one-variable dilation ergodicity](../ratio-root/palm.md#2-a-one-variable-ergodicity-argument) to conditional probabilities for a countable determining family. This gives constancy on each real sign and swapping the points identifies the laws for the two signs. For $`U=F`$ the law is supported on $`F`$. A fixed multiplier with infinitely many negative valuations sends Haar almost every element of $`K`$ outside $`F`$, since there are almost surely infinitely many units at those primes. Apply the product law for (4) and the displacement on a box with finite difference in $`K`$.

Use a compatible complete translation-invariant metric $`d`$ on $`U`$ bounded by one. For compact neighborhoods shrinking to zero we have

```math
e(B)=\sup_{a\in B}\int d(az,0)\,d\kappa(z)\ \longrightarrow\ 0. \tag{5}
```

This follows by continuity of multiplication at each fixed $`z`$ and bounded convergence, taking the supremum inside the integral.

## 2. Selecting the map

Use compact neighborhoods $`B_n`$ shrinking to zero in $`U`$, and bounded sets $`W_n`$ in $`V`$ with

```math
m_n=\lambda |B_n|\,|W_n|\to\infty.
```

We can take centered intervals at the real place, factorial multiples of $`K`$ at finite places, and choose the complementary sets large enough. Assign independent continuous uniform priorities to all points given the data. For $`a\in U`$ take $`i_n(a)`$ of least priority in $`(a+B_n)\times W_n`$, with failure for an empty box. The count has mean and variance $`m_n`$ by the two intensity hypotheses.

Compare two choices, at $`a,b`$, using indices $`n,m`$ and independent priority fields. Write $`i,j`$ for their results. Charge failure a cost of one. Then

```math
\mathbb E d(c_{ij},0)
  \le 4/m_n+4/m_m+4 e(b-a+B_m-B_n), \tag{6}
```

using the same definition of $`e`$ for translated sets. The probability that either count is below half its mean is bounded by the first two terms. Otherwise the conditional probability of any ordered choice is at most $`4/(m_n m_m)`$. A repeated point costs zero. Sum over distinct points using (4) and their position law. The same proof works for any two sequences of boxes, with arbitrary locations in $`V`$. For shared priorities compare through a third independent choice at one of the two inputs, using (1) and the triangle inequality.

Put $`J_n(a)=c_{i_n(0),i_n(a)}`$, with zero on failure. For each $`a`$ these are Cauchy in probability by (1), (5) and (6), uniformly in $`a`$. The limit is stochastically continuous by the same comparison for nearby inputs. We have convergence in probability also in the space of maps modulo null sets with local convergence in measure. Indeed integrate the bounded Cauchy estimates on compact sets and use completeness. There is a jointly measurable version agreeing with the probabilistic limits at each fixed $`a`$, by choosing a subsequence with summable successive expected distances uniformly in $`a`$. Denote the map by $`J`$. The limit is unchanged almost surely on changing boxes or using independent priorities. Conditional on the original data two independent copies thus agree, so the random map is measurable in those data alone.

Translating by subtraction of $`(a,b)`$ uses boxes at the shifted inputs, and subtracts the value at $`a`$ by (1). Dilation by $`q`$ uses boxes with sizes changed by a fixed factor, and multiplies the difference by $`q`$. These changes are permitted in (6). This proves the chart symmetries, including the assertions about reanchoring, first at fixed arguments and then in the map space. The map has approximate value zero at zero almost surely. Indeed at Haar almost every input its actual value is its approximate value almost surely by differentiation, using martingale convergence on compact open sets for $`n!K`$. Subtracting such an input carries that approximate value to zero in a map with the original law.

## 3. The conditional intensities

The conditional statements in [Free Charts, Moments](../free-charts/moments.md) apply before any invertibility or volume estimates. Here are the details of the hypotheses.

* For a finite map the same proof as in §1 shows that the conditional law of $`J(a)/a`$ given the Haar input is constant and carried by $`F`$. Here use dilation ergodicity with a dummy real coordinate. In [Locality §2](../free-charts/locality.md#2-local-dependence) the continuous function of the shift in that proof therefore vanishes for every shift that vanishes at the observed prime. This uses only the forward ratio law, allowing zeros. Consequently each local map depends only on its own coordinate almost everywhere, with the local reanchoring and dilation rules.
* A bounded continuous test of finitely many real and local maps is invariant under translations away from the observed places. This follows also for each fixed such translation by composition at two generic anchors as in [Origins §1](../free-charts/origins.md#1-actions-on-charts). Under rational dilations tending to one at the real and observed finite places the test converges back to its value sample by sample, by local convergence in measure. These are exactly the two conditions in Moments §1.
* Thus the prime comparison there applies to the weighted original pair density. The subsequent averaging in unobserved finite coordinates uses only the original intensities. This proves the unchanged conditional first and ordered factorial pair intensities, including marks, for each finite test. Approximation gives the assertion for the countably many full maps, since their local coordinates determine them.

We can include any other data fixed by all affine operations in this conditioning. Indeed multiplying by a bounded nonnegative test of those data preserves the two conditions above. All conclusions on moments apply also when starting the reconstruction on a positive-rate sublist with product pairs and testing the moments on a larger process with product pairs in the same joint law. The symmetry and locality are already established from the sublist, and the moment calculation uses the process being tested.

## 4. Recovering the original array

To evaluate at the actual points fix a compact box $`D\subset G`$. Independently perturb each input $`u_i`$ there to $`a_i=u_i+b_i`$, for $`b_i`$ uniform in a small symmetric neighborhood $`B`$ of zero. Use the same neighborhoods for differentiation as in §2. Charge failure as in (6). We claim

```math
\limsup_n \mathbb E\sum_{i\in D}d(c_{i,i_n(a_i)},0)
  \le 2\lambda |D|\limsup_n e(B+B_n), \tag{7}
```

writing $`i\in D`$ for membership of the original point. Where the sampling box contains at least $`m_n/2`$ points, choice probabilities are at most $`2/m_n`$. Summing over the pairs in (4) for each fixed perturbation gives the right side. For the rest, keep $`B`$ fixed. Integrate the candidates $`a_i`$ over a fixed compact set with density at most $`1/|B|`$ at each root. The expected cost from small counts is bounded by this integral of

```math
|B|^{-1}\mathbb E[X(D)1_{\{\text{count at } a<m_n/2\}}]
  \le |B|^{-1}(\mathbb E X(D)^2)^{1/2}(4/m_n)^{1/2}.
```

This vanishes, proving (7). The same integration after truncating $`X(D)`$ gives $`J_n(a_i)\to J(a_i)`$ in probability simultaneously for all these points. As $`B\downarrow0`$ we then have $`J(a_i)\to J(u_i)`$ in probability by differentiation, since §3 gives the original first intensity conditional on $`J`$.

When the choices succeed, (1) gives

```math
J_n(a_j)-J_n(a_i)
  =c_{ij}+c_{j,i_n(a_j)}-c_{i,i_n(a_i)}.
```

The common choice at zero fails with probability tending to zero. Taking both limits proves (2) throughout $`D`$ almost surely by (5) and (7). Exhaust the space. Also any other representing map with the stated symmetries and normalization agrees with this one almost everywhere. By §3 conditional on both maps the pair intensity is unchanged, so the two maps have equal differences for Haar almost every pair of inputs. Their common normalization fixes the additive constant.
