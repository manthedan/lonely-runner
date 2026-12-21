# A consequence for large prime factors

[Main results and proof index](README.md)

Let $`V`$ consist of at most $`N`$ distinct positive integers and let $`P`$ be the probability of no hit $`\|vt\|\le1/N`$ at uniform time $`t`$. Use

```math
u(P)=1/\log(2+1/P),\qquad u(0)=0.
```

Fix $`0<\delta<1`$. Suppose $`G`$ is a positive integer with all prime factors at least $`Y\ge2`$, having at most $`(1-\delta)N/2`$ nonmultiples in $`V`$. Then for any $`0<\gamma<1/2`$,

```math
p(V\cap G\mathbb Z)\ll_{\delta,\gamma}u(P)+Y^{-\gamma},
```

where $`p`$ denotes the probability of missing a sublist at the same radius. We give the changes to [the rough-modulus argument](../defect-cutoff/projections.md), using its notation.

Take $`Y`$ sufficiently large, and write

```math
\sigma=Y^{-1/2},\qquad \lambda=Y^{-a},\qquad
\gamma<a<1/2.
```

Keep the classification and the clipped count $`Z_0`$ of §2 there. It is the projection of a weighted election whose projected weights at each center have total at most $`\lambda`$. Hence [our combined estimate](projection.md#2-the-combined-estimate) with all frequencies gives

```math
\operatorname{Var}(Z_0)\ll_\epsilon\lambda^{1-\epsilon}
  \ll_\gamma Y^{-\gamma}
```

by taking $`a=(\gamma+1/2)/2`$ and then $`\epsilon>0`$ sufficiently small. Its mean is at most one.

For $`1\le C\le Y^\gamma`$, restrict the event $`F`$ as in §3 there by both the conditional raw count bound $`C`$ and the additional test $`Z_0\le2`$. With $`s`$ the measure of this restriction, Markov and Chebyshev give

```math
p(V\cap G\mathbb Z)\le s+1/C+O_\gamma(Y^{-\gamma}).
```

The additional test leaves at most $`K=2/\lambda`$ heavy centers, independently of $`C`$. Thus $`K\sigma=o(1)`$ and the same coupling and normalization arguments apply. Equation (6) there now has error $`O_\gamma(\sqrt{s\,Y^{-\gamma}})`$.

In §4 there, retain the original exponent $`2/5`$ in (7). Since $`\sigma^2Y=1`$, the sum of its squared exponential factors is $`O(e^{-2\sqrt{Y}/5})`$. The total error from the remaining outsiders is therefore

```math
O(\sqrt s\,e^{2C-\sqrt{Y}/5})\ll_\gamma
\sqrt{s\,Y^{-\gamma}}.
```

Adding and absorbing as there gives

```math
s\ll_{\delta,\gamma}e^{4C}P+Y^{-\gamma}.
```

Use $`C=\min(Y^\gamma,\frac18\log(1/P))`$ with the second quantity infinite for $`P=0`$. The case $`C<1`$ needs only a larger constant. This proves the assertion.

The same proof permits an arbitrary event measurable in $`Gt`$ in place of the miss of the multiples, with $`P`$ then its intersection probability with no outsider hit. [The sharpness example](../defect-cutoff/sharp.md) shows the limitation of the term $`u(P)`$ in this generality.
