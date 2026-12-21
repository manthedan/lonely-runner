# The exponential as a positive numerator weight

[Main results and proof index](README.md)

Use [the representation](representation.md), the [score $`A`$](noise.md), and fixed $`\lambda>0`$. We prove

```math
\langle C_0 e^{\lambda A}D_c g,D_b f\rangle
  \longrightarrow\langle C_0 D_c g,D_b f\rangle
  \qquad(c,b>0). \tag{12}
```

It is enough to use any fixed positive rational $`c,b`$. We prove this for the physical vectors with their rescaled intervals and factors, writing $`g,f`$ for them for convenience. All bounds in this chapter may depend on the two fixed scales.

## 1. Expansion

For $`d=\prod_{p\in S}p^{j_p}`$ let

```math
\alpha_d=e^{-\lambda\sqrt H}
\prod_{p\in S}\frac{(\lambda/\sqrt H)^{j_p}}{j_p!}.
```

We have the expansions

```math
e^{\lambda A}g=\sum_d \alpha_d d^{-1/2}T_{1/d}g,\qquad
\sum_d \alpha_d/d=1. \tag{13}
```

At each fixed block the first expansion converges in operator norm before applying to $`g`$, since this is the power series of a finite sum of commuting bounded operators.

In the radial coordinates, $`d^{-1/2}T_{1/d}g`$ uses $`a/d`$ in place of $`a`$, leaving the real variables alone. Replace it by the vector of the original test restricted at each label to $`wa\in d\widehat{\mathbb Z}`$. We justify two facts about the replacement.

* It retains a subset of the actual hits in the enlarged test, preserving their centers in the source time.
* The single mean of the enlarged test before the vertical factor is $`1/d`$ times the original mean.

Indeed the enlarged count evaluates the original sparse list at $`(\theta-\tau)/d`$ with intervals divided by $`d`$. Use an integer representative for $`\tau`$ to the required precision. In terms of a hit of the original test at $`w`$ the new numerator is $`(n-w\tau)/d`$ when this is integral. Its mask at $`w`$ is at least the mask at $`n`$, by monotonicity under multiplication by $`d`$ and the original period $`w`$. Conversely each hit of the enlarged count has this form before testing the old mask. The new error interval is exactly the one giving the original error test in the source time. This proves inclusion. The assertion on the single mean follows by uniform time and the changed intervals. The conditional unmarked identities for these comparisons hold on the incidence by [the affine theorem](../slope-colors/affine.md#1-statement). For each fixed $`d`$, partition the marker data into the finitely many choices of the required residues of $`\tau`$.

## 2. Weak limit with the old mask

Over a single hit of $`g`$ the sum of the replacement terms with coefficients $`\alpha_d`$ puts the weight

```math
\Phi_H(n)=\sum_d\alpha_d 1_{\{d\mid n\}}
```

on the numerator in recentered coordinates. In particular $`n`$ here represents $`wa`$ in the radial formula. Under uniform integral Haar numerator this function has mean one and uniformly bounded second moment. For the second assertion write $`a_0=\lambda/\sqrt H`$. The unnormalized factor at $`p`$ equals one at a unit, and $`1+a_0+O_\lambda(a_0^2)`$ uniformly otherwise, for $`H\ge1`$. Its squared expectation is $`1+2a_0/p+O_\lambda(a_0^2/p)`$. Multiplying and including $`e^{-2\lambda\sqrt H}`$ gives the bound. Since the block leaves every fixed finite set, $`\Phi_H`$ tends weakly to one in $`L^2`$ of Haar measure by independence on finite coordinates.

In the limiting Gram space the replacement vectors therefore converge weakly to $`g`$. In detail, on one physical count, restricting its numerator by any fixed divisibility tests gives the usual $`L^2`$ inner product of the restrictions with the weighted numerator measure of that count. There is at most one label at a center, so the measure is obtained by summing uniform numerator measures with the mask and the interval length, with label mass $`1/N`$. The vertical factor contributes its squared norm. Hence this measure in the limit is bounded by a constant times integral Haar, by testing cylinders. The map from numerator tests to vectors extends by continuity from finite divisibility cylinders in their $`L^2`$ space. Equivalently all the weights here are measurable on the countable product of valuation coordinates. Weak convergence transfers under this bounded linear map. The same weak convergence of $`\Phi_H`$ shows that the total replacement single mean tends to the original mean by testing against the bounded density of the corresponding measure without the vertical factor. This reasoning allows any masks in the original count of $`g`$, without an approximation by masks of bounded period independent of the labels.

## 3. Cost of the enlargement

By (13) the total enlarged single mean is exactly the original mean. The total lost single mean therefore tends to zero, with all losses nonnegative. Against the physical $`f`$ in (12), the absolute pairing of each lost term is bounded by a fixed constant times its lost single mean, before the coefficient $`\alpha_d`$.

To verify this bound in the form defining $`C_0`$, expand the centered product and subtract its common centers as in [the physical product bound](../marked-annuli/incidence.md#4-a-size-bound-in-the-original-variables). The difference of the two distinct-center counts is nonnegative by inclusion. Its conditional mean before observing the mark is the difference of the two single means times the single mean for $`f`$, by the affine theorem used in §1. The single-count differences are also nonnegative. Ignoring the bounded factor $`r-\bar r`$ in absolute value therefore gives the asserted estimate, also after integration against the two fixed vertical factors. Apply it to finite partial sums, then use (13) and the convergence of the numerator-weight series in $`L^2`$ at each fixed block by domination. Thus the total error tends to zero. Together with §2 this proves (12).
