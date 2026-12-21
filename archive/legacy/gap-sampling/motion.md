# A strict gap from one displacement

[Statement and proof index](README.md)

## 1. The inequality

Use [the sampling setup](certificate.md#1-gaps-and-the-finite-matrix) with the distinct-center count, $`\lambda=1`$ and $`B\subseteq[1,M]`$. For a measurable $`F`$ of measure $`\gamma>0`$ let $`W`$ be $`2/(NM)`$ times the number of elected intervals from $`B`$ whose closed $`1/(NM)`$ neighborhoods lie in $`F`$. Write

```math
\epsilon=\frac4{N^2}\sum_{\substack{v,w\in B\\v\ne w}}
\min\left(3,\frac{N}{H(v,w)}\right),\qquad
H(v,w)=\frac{\max(v,w)}{\gcd(v,w)}.
```

Then for every dictionary in (1),

```math
S_D\le\frac{34-9\mu+b}{50}+\frac{33}{100}p
  -\frac{(W-\epsilon)_+^2}{3200\gamma}.
\tag{9}
```

The basic displacement argument uses one change of count, as in [the earlier comparison by displacements](../polynomial-height/displacement.md).

For a nonnegative integer $`x`$ set

```math
\phi(x)=\frac{(x-1)(x-4)^2}{x+1}
  =x^2-10x+34-\frac{50}{1+x}.
```

This is $`-16`$ at zero, vanishes at $`1,4`$, and is at least $`1/2`$ at every other integer $`x\ge1`$. Consequently

```math
S_D\le S_\infty\le
  \frac{34-9\mu+b}{50}+\frac{33}{100}p
  -\frac1{100}\Pr_F(X\notin\{1,4\}).
\tag{10}
```

## 2. A lower bound for the last probability

Take $`0<h\le1/4`$ and put $`\delta=h/(NM)`$. For $`t`$ uniform on the full circle let $`T`$ count elected intervals whose indicators differ between $`t`$ and $`t+\delta`$. Each interval counted in $`W`$ contributes two disjoint boundary arcs of length $`\delta`$ with both times in $`F`$. Thus

```math
\mathbb E[T\mathbf1_{\{t,t+\delta\in F\}}]\ge hW.
```

We have $`\mathbb E[T(T-1)]\le4h^2+\epsilon h`$. Two intervals from the same label cannot both contribute because different centers are at distance at least $`1/v>2/(Nv)+\delta`$. For an ordered pair of different labels $`v,w`$ put $`g=\gcd(v,w)`$ and $`l=vw/g`$. Fix one of the four choices of an endpoint at each. The intersections of the two boundary arcs cost at most

```math
g\sum_{k\in\mathbb Z}(\delta-|k/l+u|)_+
  \le g(l\delta^2+\delta)
```

for a shift $`u=\pm1/(Nv)\pm1/(Nw)`$. This counts all centers and translates for an upper bound. Integrate the counts in the level intervals of the triangle, each bounded by $`l`$ times the interval length plus one. For the two actual centers to contribute, some **nonzero** $`k`$ must have $`|k/l+u|\le\delta`$ since the centers are distinct. This requires

```math
g\le (v+w)/N+\delta vw\le3M/N.
```

Also $`g\le M/H(v,w)`$. The stated factorial bound follows after summation, since $`4\delta^2(\sum_{v\in B}v)^2\le4h^2`$.

We get

```math
\Pr(T=1,\ t,t+\delta\in F)
  \ge h(W-\epsilon)-4h^2.
```

At a single change the two counts cannot both belong to $`\{1,4\}`$. The left side is thus at most $`2\gamma\Pr_F(X\notin\{1,4\})`$. Taking $`h=(W-\epsilon)/8`$ when positive, allowed by $`W\le2`$, proves (9) via (10).

## 3. When the main term suffices

For example, let $`\gamma`$ stay bounded below and suppose $`B\subseteq[cM,M]`$ for some fixed $`c>0`$. Assume $`F`$ is missed by a list of maximum $`o(M)`$ with at most $`N`$ speeds, or simply that the $`3/(cNM)`$ neighborhood of its boundary has measure $`o(1)`$. The first condition implies the second by counting endpoints. Then

```math
W\ge c\gamma\mu-o(1).
```

Indeed every interval counted at a time in $`F`$ outside that neighborhood qualifies for $`W`$, and its length is at most $`2/(cNM)`$. The contribution to the integral from the neighborhood tends to zero by Cauchy–Schwarz since $`\mathbb E X^2\le6`$ on the full circle by the distinct-center bound.

If also $`\#\{(v,w)\in B^2:H(v,w)\le C N\}=o(N^2)`$ for every fixed $`C`$, then $`\epsilon\to0`$. In this setting it suffices to show

```math
S_D\ge (34-9\mu+b)/50-o(1)
```

for any choice of dictionaries to exclude $`p\to0`$. Indeed that assumption gives $`\mu\ge1-o(1)`$ and (9) yields a contradiction. At $`\mu=2+o(1)`$ and $`b=4+o(1)`$ the needed bound is $`2/5-o(1)`$.
