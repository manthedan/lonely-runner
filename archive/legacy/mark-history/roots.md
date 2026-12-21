# Observations with a residual point specified

[Main statements](README.md) · [Conditional product](carriers.md)

This appendix applies to observations made under the law biased by a residual point at a specified location. The real unit shift does not preserve the law at a fixed location. We instead use the simultaneous affine action on all locations.

## 1. A row of weights

Use the setting of [the carrier lemma](carriers.md#1-the-conditional-laws), with the additional hypothesis that the ordered distinct pair intensity of $`C_n`$ is absolutely continuous with respect to Haar measure squared for every $`n`$. Let $`Z`$ be a jointly stationary, dilation-equivariant nonnegative random measure on $`G`$ with

```math
\mathbb E[Z(dx)\mid B]\le c\,dx \tag{12}
```

for fixed $`c<\infty`$. On the measure obtained by integrating $`Z(dx)`$ against the original law, condition on $`B,x`$. This is a disintegration over a sigma-finite measure by (12). The extra marks on $`Z`$, if any, can be restricted to a fixed mark set before taking this measure. In the application one can take the [candidate carrier and Kronecker observation](rates.md#1-conditional-product-on-the-extension), by [the pair bound](../prime-pairwise/recurrent.md#2-the-extended-setting) and [the conditional intensity](../prime-locality/recurrent.md#2-the-extended-process-and-its-factor).

**Lemma 3.** Any measurable equivariant array of weights

```math
w_{ab}=w(B,x,a,b)\ge0,\qquad
\sum_{b\in C,\ b\ne a}w_{ab}\le1
```

on this measure vanishes off the diagonal almost everywhere. Equivariance means transporting the sample including $`x,a,b`$ by any fixed translation or positive rational dilation leaves the weight unchanged.

Restrict $`a`$ to a fixed level $`C_n`$ and sum these weights over $`a,b`$ distinct. In coordinates $`a,z=x-a,d=b-a`$ this yields a measure

```math
da\,\rho(dz,dd).
```

Indeed the $`a,z`$ marginal is bounded by $`c`$ times the intensity of $`C_n`$ times Haar squared by (12) and the row bound. Use simultaneous translation invariance and Haar uniqueness. Also $`\rho`$ is absolutely continuous with respect to Haar squared by (12) and the pair bound, first bounding the level of $`b`$ as well. It is invariant under simultaneous rational dilations, which preserve $`da`$.

Pass to $`r=d/z`$ in the full product of local fields since almost surely all coordinates of $`z`$ are nonzero. For any Borel restriction on $`r`$, the bounded marginal density in $`z`$ is invariant under all positive rational dilations. By [the invariant function lemma](../prime-entropy/white.md#1-invariant-functions) it is constant on either real half. Thus on each half the measure in $`z,r`$ is Haar in $`z`$ times a finite measure in $`r`$. This follows for instance by identifying the latter measure on a countable determining family using a unit-volume box of $`z`$'s.

Restrict to integral finite coordinates of $`z`$. If $`r`$ has infinitely many poles, i.e. places $`p`$ with $`r_p\notin\mathbb Z_p`$, then $`d=rz`$ almost surely has infinitely many poles by independence of Haar digits, impossible in $`G`$.
If $`r`$ has only finitely many poles, then $`z_p,d_p`$ both belong to $`p\mathbb Z_p`$ for infinitely many primes almost surely, by the divergence of $`\sum_p1/p`$ and independence. This is null under Haar squared by convergence of $`\sum_p1/p^2`$, exhausting by bounded real regions and bounded finite denominators. Hence $`\rho=0`$. Exhausting $`n`$ proves the lemma.

## 2. One-site prediction

In the conditional law given $`B,x`$, write

```math
P^x_a=\mathcal L(M_a\mid B,x,(M_b)_{b\ne a}).
```

For every positive sampling rate, $`P^x`$ is measurable given $`B,x`$ and the marks of an independent sample at that rate, even with any specified finite set of sites omitted. Each site is sampled independently and the identities of sampled sites are known. Given $`B,x,P^x`$ the marks are independent with laws $`P^x_a`$.

To prove this fix an indicator $`H_a`$ of the mark at $`a`$ and attach independent uniform priorities to all the sites. Given $`B,x`$ and the priorities, predict $`H_a`$ using all sites other than $`a`$ in order of increasing priority. At $`b\ne a`$ let $`\Delta_{ab}`$ be the difference of predictions from sites of priority at most that of $`b`$ and those of strictly smaller priority, always excluding $`a`$. These are pairwise orthogonal martingale differences by nesting of the conditioning fields. Thus the array

```math
w_{ab}=\mathbb E[|\Delta_{ab}|^2\mid B,x]
```

averaging also the priorities satisfies the row bound.
It is equivariant by uniqueness of conditional probabilities and the independent priorities. Lemma 3 makes all these differences vanish. We use no assertion that their sum exhausts the variance.

Indeed condition on the priority $`t`$ of $`b`$. For almost every $`0<t<1`$, inserting $`b`$ into the observed sample of the other sites at independent rate $`t`$ does not change the predictor. The rest of the priorities give no information beyond the sample indicators. By enumeration and Fubini one can use the same good rates for all pairs and a countable family of determining tests. At a good rate force any finite set of indicators to specified values, preserving almost sure identities by absolute continuity. Thus starting with a sample excluding the queried site and any finite set, one can insert arbitrary further finite sets successively without changing the predictor. Exhaust the sites other than $`a`$ and use martingale convergence to obtain $`P^x_a`$. For any desired positive rate, thin to a smaller good rate and integrate out the extra coins.

In particular every prediction is known from all marks except at any one specified site. The one-factor-at-a-time argument of [Lemma 1](carriers.md#3-the-past-of-every-word-process) now gives the conditional product assertion.

For the specific carrier in §1 with $`B`$ the Kronecker observation, (8) of [the intensity argument](rates.md#4-first-intensity-of-the-other-points) shows in addition that $`P^x=P`$ as functions of the data under the biased law. Indeed given $`B,P`$, specifying $`x`$ through $`Z(dx)`$ does not change the law of the marks by (8). And $`P`$ remains known given all but any one mark, since almost sure assertions about the original data persist under integration against $`Z(dx)`$. This still allows the distribution of $`P`$ given $`B`$ to change.

## 3. Conditional inner products

Take uniformly bounded real observations $`h_a`$ of the marks under the law given $`B,x`$, defined equivariantly. Let $`J`$ send each unit vector $`e_a`$ to $`h_a`$, from finite vectors in real $`\ell^2(C)`$ to the conditional $`L^2`$ space. Write

```math
D_0=\{g:(0,g)\in\overline{\operatorname{graph}J}\}.
```

Let $`\Pi_0`$ denote orthogonal projection on this closed subspace. Then the family $`(I-\Pi_0)h_a`$ is pairwise orthogonal. In particular if $`J`$ has a closed extension then distinct $`h_a`$ are orthogonal. The claim also applies to observations centered under this conditional law.

Indeed for $`\lambda>0`$ rational consider

```math
Q_\lambda(u)=\inf_{v\ {\mathrm{finite}}}
  \left(\|u-v\|_2^2+\lambda\|Jv\|^2\right).
```

As squared distance from $`(u,0)`$ to the closure of a linear subspace, this defines a positive form bounded above by $`\|u\|_2^2`$. The matrix entries are measurable using rational finite vectors and polarization. The representing contraction is equivariant and its squared entries obey the row bound. Thus $`Q_\lambda`$ is diagonal by Lemma 3.

For finite $`u`$,

```math
\lim_{\lambda\downarrow0} Q_\lambda(u)/\lambda
  =\|(I-\Pi_0)Ju\|^2.
```

For the upper bound use $`(u,Ju-\Pi_0 Ju)`$ in the graph closure. For the lower bound take approximate minimizers with error $`o(\lambda)`$. Then $`v\to u`$ and $`Jv`$ stays bounded. Pass along a lower-limit sequence to a weakly converging subsequence of the latter vectors. The graph closure is weakly closed, so the limit belongs to $`Ju+D_0`$. Weak lower semicontinuity of the norm proves the bound. The limit form is diagonal, proving the assertion.

Thus any nonzero off-diagonal inner products must come from the projections onto $`D_0`$, consisting of limits attainable with vanishing coefficient norm. Also at any site, for each fixed threshold, the set of other sites exceeding this threshold in absolute inner product is empty or infinite almost surely. Otherwise assign equal weights on each such finite nonempty row, contrary to Lemma 3. The argument does not eliminate the space $`D_0`$.
