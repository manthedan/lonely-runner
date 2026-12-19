# The continuous part of the scaling law

[Results](README.md) · [Prime exchange](exchange.md)

Continue with the measure $`\nu`$ supported on infinitely many agreeing primes in [the exchange argument](exchange.md#1-scaling-a-difference-measure). We classify this measure, with arbitrary extra marks $`b\in B`$.

## 1. The derivatives of real dilations

Write $`D_t=D_{t,1}`$. For each rational $`0<t<1`$ write $`k_t`$ for the Radon–Nikodym derivative of $`(D_t)_*\nu`$ with respect to $`\nu`$. It exists and is bounded by $`1/t`$ by [the domination (3)](exchange.md#1-scaling-a-difference-measure). Since $`D_t`$ commutes with every $`L_n`$ and preserves the condition $`a\in nK`$, the measure $`k_t\nu`$ also satisfies (1). Therefore

```math
k_t\circ L_n=k_t
  \quad \nu\text{-almost everywhere}.
```

Indeed the two sides give the density comparison on $`a\in nK`$ pulled back by $`L_n`$. By the same reasoning with (4), $`k_t`$ is invariant almost everywhere under every fixed unit multiplier.

For every event $`A`$ invariant under the $`L_n`$ up to null sets, (3) on its restriction gives

```math
(D_t)_*(1_A\nu)\le t^{-1}1_A\nu.
```

Applying this also to its complement gives $`1_A\circ D_t=1_A`$ almost everywhere and

```math
(D_t)_*(1_A\nu)=1_A k_t\nu. \tag{5}
```

In particular $`k_t>0`$ almost everywhere. Otherwise use $`A=\{k_t=0\}`$ in (5), since the image of a nonzero measure is nonzero. Applying (5) to level sets of any $`k_s`$ and then composing dilations gives

```math
k_{st}=k_s k_t
  \qquad(s,t\in\mathbb Q\cap(0,1)).
```

Take all these identities on one conull set.

For each point there, $`t k_t`$ is a positive multiplicative function on these rationals bounded by one. It is nondecreasing by taking ratios. Hence

```math
k_t=t^{-\beta},\qquad \beta\le1 \tag{6}
```

for a measurable real parameter $`\beta`$ invariant under every $`L_n`$, every fixed unit multiplier and each indicated $`D_t`$. For example compare powers of $`t`$ with consecutive powers of $`1/2`$ and take logarithms. In fact $`\beta>0`$ almost everywhere. The event $`\{\beta\le0\}`$ is invariant under all $`L_n`$, and on that event (5) shows

```math
\nu\{h\le2R,\ \beta\le0\}\le\nu\{h\le R,\ \beta\le0\}.
```

Iteration toward zero and finiteness at every $`R`$ give the assertion.

## 2. The distribution at fixed exponent

Use $`\Theta`$ for the finite measure on $`(0,1]\times B`$ given by $`(\beta,b)`$ on $`h\le1`$. From (5) and (6), for every nonnegative measurable function $`g`$,

```math
\int_{h\le R} g(\beta,b)\,d\nu
  =\int R^\beta g(\beta,b)\,d\Theta(\beta,b). \tag{7}
```

First take rational $`R>1`$ by dilating by $`1/R`$. For rational $`R<1`$ apply (5) with $`t=R`$, evaluated on $`h\le R`$ with weight $`R^\beta g`$. All real $`R>0`$ follow by monotonicity and approximation.

Since $`L_n`$ fixes the parameters, (1) gives the same equality with $`a\in nK`$ imposed on the left and $`R^\beta`$ replaced by $`(R/n)^\beta`$ on the right. The events $`a\in nK`$ determine the valuation law by inclusion and exclusion. Thus the joint measure is

```math
\Theta(d\beta,db)\,\beta h^{\beta-1}\,dh\,
\rho_\beta(da), \tag{8}
```

where the probability $`\rho_\beta`$ has independent prime valuations with

```math
\Pr\{\nu_p(a)\ge j\}=p^{-j\beta}\qquad (j\ge0)
```

and independent Haar unit parts. The latter assertion uses (4) on the whole measure including the invariant parameter $`\beta`$. In particular $`\rho_1`$ is Haar probability on $`K`$.

## 3. Recovering the exponent from a single difference

For every $`0<\beta\le1`$, $`\rho_\beta`$-almost surely the number $`A(P)`$ of agreeing primes through $`P`$ satisfies

```math
A(P)\sim\sum_{p\le P}p^{-\beta},\qquad
\beta=1-\lim_{P\to\infty}
  \frac{\log(1+A(P))}{\log P}. \tag{9}
```

Indeed the sum on the right of the first comparison diverges and bounds the variance, giving almost sure convergence of the ratio by Chebyshev and Borel–Cantelli at successive first crossings of integer squares by the sum. Interpolate by monotonicity. The second assertion follows from the prime number theorem by partial summation. This proves uniqueness of (8), including when the parameter distribution is continuous. The finite-agreement term [(2)](exchange.md#1-scaling-a-difference-measure) is already unique by restriction to units.

Conversely each term of (8) satisfies (1), since restriction to $`nK`$ costs $`n^{-\beta}`$ in the finite coordinate and division by $`n`$ there leaves the same probability distribution. Real dilation supplies exactly this factor in the density. This converse concerns measures. Realizing such measures by point processes imposes further constraints.
