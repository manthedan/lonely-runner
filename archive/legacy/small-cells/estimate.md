# The harmonic estimate

[Theorem](README.md) · [Ratios](ratios.md) · [Contacts](contacts.md)

We prove (1) for $`\xi`$ sufficiently small in terms of the fixed $`a`$ in [the ratio estimate](ratios.md#1-incidences-between-cells) and $`\epsilon`$. Write $`\mu=h/N`$ and

```math
S(v)=\sum_m \psi(m/h) F_-(mv).
```

When $`h\le H^{5a}`$, [the absolute bound (3)](ratios.md#2-two-absolute-estimates) gives the result, decreasing its exponent to absorb subpower factors. Suppose below that $`h>H^{5a}`$.

## 1. A square estimate with removed cells

Take uniform measure on $`\mathbb T^2`$. On any subset of $`l\asymp M`$, $`1\ll M\ll h`$, with coefficients $`|c_l|\lesssim1`$, we have

```math
\int\left|\sum_l c_l F_-(lv)\right|^2
  \lesssim H^{4\xi}\frac{\#\{l\}}N. \tag{7}
```

For $`F`$ use Parseval and the fact that $`lj`$ has content $`l`$. For $`F_+`$ bound by the sum of the indicators of its $`O(H^{2\xi})`$ cells times an absolute constant. A specified pair of cells for indices $`l,l'`$ costs $`O((l,l')^2/(NM^2))`$, as in [the proof of (5)](ratios.md#2-two-absolute-estimates), also when the reduced ratio is bounded. For fixed $`l`$, summing $`(l,l')^2/M^2`$ over $`l'\asymp M`$ costs a subpower by listing divisors of $`l`$. This proves (7).

Use $`d_*(m)`$ from [the large divisor argument](../power-strips/bands.md#1-discarded-harmonics), the product of the distinct primes of $`m`$ above its specified logarithmic cutoff. Keep the dyadic bands $`D\le d_*(m)<2D`$ with $`2D\ge hH^{-a}`$. By the multiplicative estimate there and (7), the discarded sum $`S_0`$ satisfies

```math
\int |S_0|^2\lesssim\mu H^{4\xi-\sigma a} \tag{8}
```

for a fixed $`\sigma>0`$ determined before $`\xi`$. Indeed the average of $`(m/d_*(m))^\sigma`$ is subpower. For each retained band write its sum as $`\sum_d T_d(dv)`$ where

```math
T_d(u)=\sum_{l:\ d_*(l)\mid d}\psi(dl/h) F_-(lu),
  \qquad d_*(d)=d,\quad D\le d<2D,\quad d\le 2h.
```

By (7) we have

```math
\int\sup_d |T_d|^2\lesssim H^{4\xi}\mu/D. \tag{9}
```

Indeed split by $`d_*(l)`$, use Cauchy on divisors of $`d`$ at subpower cost and sum the resulting squares over all values of $`d_*(l)`$. Take the supremum over $`d/D`$ treated as a continuous parameter in the smooth factor. The interval Sobolev inequality and (7) on each group and its derivative give (9) since every possible $`l\asymp h/D`$ then occurs just once.

## 2. Conditional probabilities

Remove the event that for some positive $`g\le2h`$ with $`h/g\le H^{4a}`$ we have

```math
\sum_{m\asymp h,\ g\mid m}|F_-(mv)|>H^{-c_0}.
```

Use [the absolute estimate (3)](ratios.md#2-two-absolute-estimates) at $`gv`$ and sum $`1/g`$. Taking $`c_0`$ smaller if necessary, the cost is $`O(\mu H^{-c_0})`$. At scales $`h/g<1`$ use the supremum bound. On the complement let $`E`$ be the event $`|S|>\lambda=H^{-\tau}`$, with $`0<\tau<c_0/2`$ to be chosen. Let

```math
P_d(u)=\Pr_{w\bmod d}\{(u+w)/d\in E\},
```

using a uniform residue pair. At this argument split the **full** sum for $`S`$ by $`g=(m,d)`$, $`r=d/g`$, $`l=m/g`$. The component for this $`g`$ is

```math
\sum_{(l,r)=1}\psi(l/M) F_-(l(u+w)/r),\qquad M=h/g.
```

When $`r\le H^{2a}`$, we have $`M=hr/d\le 2H^{3a}`$. At a lift in $`E`$ all these components together cost $`\lesssim H^{-c_0}`$ by the excluded event and the divisor bound. Some larger $`r`$ must therefore have component of modulus $`\gtrsim\lambda`$.

Take a dyadic range $`R\le r<2R`$, $`R\ge H^{2a}/2`$. Fix $`g\asymp D/R`$ and enlarge the sum in $`r`$ by positivity, retaining $`r\le2M`$. For $`F`$ use the [full-conductor estimate (5)](../power-strips/lifts.md#1-the-estimate) with $`M_0=M`$. Relabel the two coordinates to put the longer side first. Its hypotheses hold since $`d_*(d)=d`$, using the same cutoff as in the band argument, and no Fourier supremum hypothesis is imposed there. Writing $`E_{r,g}`$ for the average over lifts of the squared modulus of this component with $`F`$, capped at one, we get

```math
\left\|\sum_r E_{r,g}\right\|_2^2
  \lesssim (MR/N) R^{-\kappa/4}
```

for some fixed $`\kappa>0`$. The conditional probability of a large component with $`F`$ is bounded by $`\lesssim\lambda^{-2} E_{r,g}`$. For $`F_+`$ count any contact with its cells. We have $`R/2\le M\ll R H^a`$. Thus (6) in [the lifted contact estimate](contacts.md#1-the-high-values) applies, bounding the squared norm of the sum of the corresponding probabilities by $`O((MR/N)H^{4\xi-c_*})`$ by the triangle inequality. Reduction of $`w`$ modulo $`r`$ preserves uniformity for both estimates.

Since $`M=h/g`$, the sum of $`\sqrt{MR/N}`$ over $`g\asymp D/R`$ is $`O(\sqrt{\mu D})`$. Thus by the triangle inequality, summing also over the logarithmically many $`R`$,

```math
\left\|\sum_d P_d\right\|_2
  \lesssim \lambda^{-2}H^{2\xi-c_1}\sqrt{\mu D}, \tag{10}
```

where $`c_1>0`$ depends only on $`a,\epsilon`$. For instance take $`c_1=\min(a\kappa/8,c_*/2)`$.

## 3. Completing the estimates

Condition on $`u=dv`$ in each term of a band. Its integral in absolute value on $`E`$ is at most $`\int \sup_d |T_d|\sum_d P_d`$. Put $`X=\Pr(E)`$. Cauchy–Schwarz with (8)–(10) gives

```math
\lambda X\lesssim
\mu\lambda^{-2}H^{4\xi-c_1}
  +\sqrt{\mu X}\,H^{2\xi-\sigma a/2}.
```

Choose $`\xi<\min(a/4,c_1/16,\sigma a/16)`$ and $`\tau<\min(c_0/2,c_1/16,\sigma a/16)`$. This proves (1) for Haar measure, with some exponent $`c_2>0`$.

For the winding take $`\rho=H^{-c_2/2}`$, decreasing $`c_2`$ to less than $`a`$ first. Add uniform noise in one coordinate of radius $`\rho/(H L_i)`$ as in [the primitive transfer](../power-strips/transfer.md#1-winding-with-primitive-support). The shifted argument has density $`O(1/\rho)`$. For the full transform $`F`$ the squared mean change in its harmonic sum is $`\lesssim\mu\rho^2`$, by that same calculation. Indeed the multiplicity under $`f\mapsto s\cdot f`$ for $`|f_i|\ll h L_i`$ is $`O(1+h/H)`$, and the individual phase changes are $`\lesssim\rho`$.

For $`F_+`$ the scaled movement of every argument is $`\lesssim\rho`$. By the mean value theorem the absolute change is bounded by a subpower times $`\rho\sum_{m\asymp h} G(mst)`$ with the enlarged cell heights for its derivatives in [Ratios §3](ratios.md#3-choice-of-the-heights). Take $`b=c_2/10`$ in (4) there. Outside a set of measure $`O(\mu H^{-b})`$ this costs $`\lesssim\rho H^b`$. The result follows from the Haar estimate, the density bound and Chebyshev for the full transform, for example with $`c=b/2`$.
