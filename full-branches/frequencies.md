# Which frequencies can support many multiples?

[Main results and proof index](README.md)

[Results](README.md) · [Products](products.md)

## 1. A frequency band

Use the [hypotheses](README.md#1-a-graph-of-angles), including that $`P R/(LQ)`$ saves a power. We first allow arbitrary $`D`$.

Choose a smooth function on $`\mathbb R`$, nonnegative and compactly supported, at least one on $`[-1,1]`$. Take $`G`$ to be a sum of periodized copies around the $`z`$, with a common width $`P^{o(1)}/Q`$ large enough to cover the images of each row and all points at distance at most $`1/X`$ from it under the same labels. We have

```math
\int G,\ \int G^2\lesssim R/Q
```

by spacing. Sort the labels into dyadic intervals and retain one with $`\gtrsim L`$ labels at each of $`\gtrsim D`$ rows, by two pigeonholes. Use a fixed smooth nonnegative weight $`w`$ supported inside $`(0,\infty)`$, compactly supported and at least one on $`[1,2]`$, and let $`M\asymp_*P`$ be the lower end of this interval. Then on the indicated row neighborhoods

```math
\sum_{m\in\mathbb Z}w(m/M)G(mx)\gtrsim L.
```

The constant Fourier term costs $`\lesssim PR/Q`$, negligible by hypothesis.

We can truncate the frequencies of $`G`$ at $`|h|\le QP^{o(1)}`$ with uniform error $`O(P^{-10})`$ in the sum. Indeed for every fixed $`\eta>0`$ this holds with $`P^\eta`$ in place of the subpower factor by rapid decay, so take a sufficiently slowly decreasing $`\eta`$. Discard also coefficients smaller than $`P^{-20}/Q`$. Split the remaining positive and negative frequencies separately by dyadic $`|h|`$ and $`|\widehat G(h)|`$. One band $`\mathcal H`$ has

```math
\left|\sum_{h\in\mathcal H}\widehat G(h)
\sum_m w(m/M)e^{2\pi i m h x}\right|\gtrsim L
\tag{1}
```

on portions of length $`\gtrsim1/X`$ in the neighborhoods of $`\gtrsim D`$ rows. To see this, select one qualifying band at each point, pigeonhole by measure in each neighborhood, then pigeonhole over rows.

Write $`H=\#\mathcal H`$ and $`|h|\asymp V`$ on this band. By Parseval the squared integral of the absolute value in (1) is

```math
\lesssim P\sum_{h\in\mathcal H}|\widehat G(h)|^2,
```

since nonzero products $`mh`$ have subpower multiplicity by the divisor bound. On the other hand the squared integral is $`\gtrsim L^2D/X=P R/Q`$ by (1) and spacing. Consequently

```math
H\lesssim V\lesssim Q,\qquad
|\widehat G(h)|\asymp_* \sqrt{R/(QH)}. \tag{2}
```

## 2. Hits and denominators

We show that if $`H D/(QP^2)`$ saves a power then there is a cover. Replace negative $`h`$ by their absolute values when considering hits. By Poisson summation the inner sum in (1) is

```math
M\sum_{n\in\mathbb Z}\widehat w(M(n-hx))
```

in the usual convention with a negative Fourier sign. We can restrict to $`\|h x\|\le P^{o(1)}/P`$ at negligible error by the same rapid decay argument. Each remaining sum has size $`O(M)`$. Thus (1) forces $`\gtrsim g`$ hits at that common radius, where

```math
g=\frac LP\sqrt{QH/R}=\sqrt{QH/D}.
```

Their mean $`\mu`$ satisfies $`\mu\asymp_*H/P`$, so $`\mu/g`$ saves a power.

Outside a set of measure $`o(D/X)`$ either the required number of hits fails or one center supplies $`\gtrsim g`$ hits. Indeed, take a common lower threshold $`g_0\asymp_* g`$ from the preceding argument. If $`g_0\le2`$, any hit suffices for the conclusion. Otherwise with at least $`g_0`$ hits and no center carrying even half, the [raw estimate](../raw-center-tail/tail.md#1-statement) bounds the measure by

```math
\lesssim \mu^2/g^3
  \lesssim \frac D X \sqrt{\frac{HD}{QP^2}}.
```

Here the powers in the raw estimate can be taken arbitrarily small and all scales are polynomial. Its threshold hypothesis holds since $`g_0/\mu`$ grows by a power.

By spacing, the neighborhood portions of $`\gtrsim D`$ rows thus contain points within $`\lesssim 1/(PV)`$ of a center $`a/b`$ in lowest terms at which $`\gtrsim g`$ of the $`h`$ are multiples of $`b`$. There are $`\lesssim H/g`$ possible denominators by the divisor bound, each at most $`\lesssim V/g`$ by spacing of the multiples. These inequalities also hold for $`g<1`$. Use them all, with a common $`U\lesssim Q/V`$ large enough to cover the original rows, including the $`1/X`$ errors. The cost is

```math
\lesssim (H/g)(V/g)(Q/V)=D.
```

This proves the claim, hence the spectral restriction by (2). If $`D/P^2`$ saves a power, then $`H D/(QP^2)`$ always does. This proves Theorem 1.
