# Posterior probabilities and projections

[Overview](README.md)

## 1. Conditional independence

We use the [hidden coordinate setting](compact.md#1-the-hidden-coordinate-setting) with one further hypothesis on the labels. In the coordinates of the target density $`g`$ the label is $`(F-j)/d`$, almost everywhere for the conditional measure (1) of that chapter. The pair consisting of the target density and label has the original law. As in [the residue partition](../prime-hidden/partitions.md#1-a-partition-by-residues), the target can be sampled given the source data and the residue, with the affine comparison understood up to choice of coordinates. All arguments with intrinsic statistics only need equality in law of such statistics.

At a fixed source environment write $`X\sim f(x)\,dx`$ and $`Y_m=F(X)\bmod m`$. For disjoint prime supports the $`Y_m`$ are independent. For a set of places $`A`$, let $`X_A`$ be the corresponding coordinates, allowing also the real place. Under projection to a residue the observation of these coordinates changes by an invertible affine transformation on these same places.

**Lemma.** Almost surely, at every set of places $`A`$ the labels of any finite collection of pairwise coprime moduli are conditionally independent given $`X_A`$.

To see this, use coprime $`m,d`$ and compare conditional Shannon entropies within each environment. Under restriction to $`Y_d=j`$, the order-$`m`$ label becomes the permutation $`y\mapsto (y-j)d^{-1}\bmod m`$. Thus

```math
H(Y_m\mid X_A,Y_d)\ \le\ H(Y_m\mid X_A)
```

is an equality in expectation over environments. Both sides are bounded by $`\log m`$ and the left side is the average of the target entropies. Hence equality holds almost surely and gives conditional independence of $`Y_m,Y_d`$ given $`X_A`$. Take all integers and finite coordinate sets simultaneously and factor by induction. In each such environment the martingale convergence theorem for conditional probabilities extends the equalities to every infinite coordinate set by exhaustion.

Define the log posterior at an observed label by

```math
W_{m,A}=\log\big(m\,\Pr(Y_m\mid X_A)\big).
```

The probability here and below is evaluated at the actual value of $`Y_m`$. It is positive almost surely. For a finite list of coprime moduli $`m_i`$ let $`m_S=\prod_{i\in S}m_i`$ and use $`W_{S,A}`$ for $`W_{m_S,A}`$. Conditional independence gives

```math
W_{S,A}=\sum_{i\in S} W_{m_i,A}. \tag{3}
```

The identity is for each fixed observation and also holds for independently randomized observations by integrating. Conditional probabilities may be defined measurably in the set of places by taking limits over finite coordinate sets.

## 2. An invariant of each label

For a fixed $`m`$ take the law, within the environment, of

```math
(Y_m,(W_{m,A})_{A\ {\mathrm{finite}}}). \tag{4}
```

When conditioning on a label $`Y_d`$ with $`(m,d)=1`$, the law (4) stays **exactly** the same, before the permutation identifying labels in the target. Indeed §1 implies that the functions giving the log probabilities of the order-$`m`$ label in the conditional law are the original functions. The unconditional law (4) is the average of its conditional laws over residues. Up to permutation of the first coordinate, each conditional law is the statistic on the projected environment.

For clarity, embed these laws as bounded vectors in $`\ell^2`$ by a countable determining family of cylinder indicators with positive square summable weights. Include all tests of individual values of the first coordinate with equal weights for a given test on the other coordinates. The squared norm is strictly convex on measures and invariant under the permutations. Its expectation before and after projection is the same, so Jensen's inequality is an equality. This proves the assertion simultaneously for all $`m,d`$. In particular every property of the posterior law at a specified $`m`$-label, invariant under renaming labels, is preserved on conditioning by any other coprime label. The same holds for the law with independently randomized coordinate sets by finite exhaustion.

We also record a direct consequence for predicting events. Fix $`m,z`$ and a class of sets of hidden coordinates mapped bijectively onto itself under affine changes, for example all cosets of compact open subgroups on a specified finite set of finite places. Put

```math
R_z=m\inf_B\Pr(\{Y_m=z\}\triangle\{X\in B\}). \tag{5}
```

Use measurable classes with a countable determining family for the infimum. The residue average of the projected optima, in source naming, is at most $`R_z`$ by taking the same classifier in the source and then conditioning. Summation over $`z`$ and stationarity give equality. Jensen applied to the sum of squares over $`z`$ now gives equality for each individual residue. This works simultaneously for any countable list of such problems.

## 3. Reading a subgroup index from the posterior

Let $`M`$ denote a cutoff as in [the compactness lemma](compact.md#1-the-hidden-coordinate-setting). A tail coset $`C`$ is a product of local cosets. This follows from the relatively prime primary factors of any finite quotient through which it is defined. Write

```math
q(C)=\prod_{\ell>M}\ell^{e_\ell},\qquad
L_A(e)=\sum_{\ell\in A,\ \ell>M} e_\ell\log\ell,
```

using primes $`\ell`$ and a finitely supported nonnegative integer vector $`e`$.

Here is a deterministic observation. Suppose the source law is within $`\delta`$ in total variation of the product $`R`$ of its low marginal and uniform integral tail. Suppose also that given $`Y_m=z`$ it is within $`\delta`$ of the low marginal times uniform probability on $`C`$. Under the conditional law at $`z`$ the log of the density of $`X_A`$ relative to $`R_A`$ equals $`L_A(e)+o(1)`$ in probability as $`\delta\to0`$, assigning exceptions to any singular part. The bound is uniform in $`A`$, since marginalization contracts total variation. Indeed the ratio of the actual density to the comparison density is within $`1\pm t`$ outside a set of comparison mass at most $`2\delta/t`$ and actual mass at most $`2\delta/t+\delta`$, for $`0<t<1`$.

To read **posterior** values at a single specified label one must also check the density of the source marginal at the conditional sample. The small total variation error of that marginal alone would only give an averaged statement over labels. We give the required simultaneous version next.


## 4. Estimates simultaneous over independent labels

Take a sequence of finite lists of pairwise coprime moduli $`m_i>1`$, $`i\in I`$. Assume the least prime dividing their product tends to infinity. Take $`M\to\infty`$ sufficiently slowly for (2), with $`M`$ below the least such prime. Use $`A`$ sampled by independent fair coins on primes above $`M`$.

In a fresh environment the following two conclusions hold simultaneously over all realized labels $`Y_{m_i}`$, with probability tending to one.

1. The conditional law of $`X`$ given each such label value is weakly close to the source law, with maximum distance tending to zero in probability.
2. For each such label, in the conditional law given the label, the log of the source marginal density of $`X_A`$ relative to $`R_A`$ is close to zero in probability over the conditional sample and $`A`$. Again the error can be taken uniform over the realized labels. As before any singular part counts as an exception.

For the first assertion take a fixed bounded continuous test $`g`$. At fixed environment the centered conditional expectations given the individual labels are orthogonal. Their sum of squared norms is bounded by the variance of the conditional expectation of $`g`$ given *all* prime coordinates of $`F`$ above the least prime cutoff, including the cutoff itself. That variance tends to zero by the independent tail zero-one law. The union bound over $`i`$ now suffices, also after averaging over environments by bounded convergence. Use a countable family of tests metrizing weak convergence.

For the second assertion fix a positive log tolerance. Let $`b(X)`$ be the probability over $`A`$ that the log tolerance fails at $`X_A`$. Its expectation tends to zero by the total variation estimate for the source and the same density argument as in §3. Apply the same Bessel bound to $`b`$, now bounding the variance by $`\mathbb E b^2\le\mathbb E b`$. Hence the maximum of the conditional expectations of $`b`$ at the realized labels tends to zero in probability. This proves the second assertion for each fixed tolerance, and therefore for a tolerance tending to zero sufficiently slowly.

## 5. The one-label indices

For each $`i,z`$ seek a nonnegative integer vector $`e_i(z)`$ of finite support above $`M`$ such that

```math
\left|\log\frac{\prod_\ell\ell^{e_i(z)_\ell}}{m_i}\right|\le \gamma,
  \qquad
\Pr\big(\,|W_{m_i,A}-L_A(e_i(z))|>\gamma\mid Y_{m_i}=z\big)
  \le \gamma. \tag{6}
```

Use the independent fair $`A`$ of §4. When $`\gamma<1/5`$ and $`M`$ is large there is at most one such vector. Indeed if two differ at $`\ell`$, toggling that prime separates the two values of their difference by at least $`\log\ell`$, ruling out agreement within $`2\gamma`$ on more than half the subsets. Use a default zero vector on failure. The definition is intrinsic and by §2 transfers under all coprime projections, with the label renamed.

**Lemma.** One can take $`\gamma\to0`$ so that (6) holds simultaneously at **all** realized labels with probability tending to one.

Project to the observed residue for every subset $`S\subseteq I`$, and take a representative of the target data at each such residue. These representatives can be sampled given the original environment and the corresponding residue. Write $`f_S`$ for the resulting density, with $`f_\varnothing=f`$. Each deterministic subset gives the original marginal law. For $`i\notin S`$, the data at $`S\cup\{i\}`$ are obtained from those at $`S`$ by projection to the corresponding order-$`m_i`$ label up to affine change of coordinates. This follows simply by composing the two affine identifications with the original coordinates. The choices of representatives need not be deterministic.

Choose $`S`$ by fair independent coins and independently of all data. In the $`S`$ environment the remaining labels are sampled as fresh labels with their usual law, since they are independent of the residue on $`S`$ and undergo fixed permutations there. Thus §4 holds simultaneously over $`i\notin S`$ in this environment. If there is any failure of (6), choose the first one in a fixed order, before drawing $`S`$. With probability $`1/2`$ it lies outside $`S`$. For this $`i`$, the law of $`S\cup\{i\}`$, even given all the data, is bounded by twice the uniform law of subsets. Consequently $`f_S`$ and $`f_{S\cup\{i\}}`$ are both in a fixed compact family of densities except on an event of arbitrarily small probability. This uses the uniform subset marginal law for the random family of representatives.

The deterministic compactness argument of [§§3–4](compact.md#3-compactness-of-the-transformations) now applies between these two densities, using the first assertion of §4 here. The invariant $`B`$ agrees at the endpoints since it agrees simultaneously with the original value for all subsets. The resulting order-$`m_i`$ conditional law in the $`S`$ coordinates has the coset approximation (2). In using the compactness argument take $`M`$ to infinity sufficiently slowly. More explicitly, first fix the desired accuracy and a compact family, then a sufficiently large fixed $`M`$ for that family, then let the least prime grow, and diagonalize. The second assertion of §4 and §3 give (6) by subtracting the two log densities at the conditional sample. This contradicts the selected failure by the invariance in §2. The argument for every fixed tolerance, with the discarded probability arbitrarily small, gives the claimed slow choice. The same proof works on further slowing all cutoffs and enlarging tolerances as needed.
