# Shortening when the remaining mean is small

[Statement and proof index](README.md)

Keep [the count laws](counts.md#3-the-limiting-law) and [the mean inequalities](change.md#1-averaging-outside-the-structural-classes). Write $`\ell=1-g`$ and $`p=t+g`$.

## 1. Bounding the indicator

We first show $`g<3/5`$. Suppose $`0<\ell\le2/5`$. Use the [integer inequalities (10)–(12)](../mixed-subcover/edges.md#1-an-upper-bound-on-the-one-dimensional-hit-probability) for

```math
(X)_3+2(X)_2 T.
```

Use (10) there at $`e=1`$. At $`e=0`$, the exceptional state $`X=T=0`$ has conditional probability at most $`r^2/2`$, since $`Y\ge2`$ there. Thus in (11) and (12) there, for expectations one replaces $`a-1+t`$ by $`D=a-1+t+r^2/2`$, using our mean notation. Indeed at this exceptional state the right side of (11) is the square of its free parameter, and that of (12) is 16.

Write

```math
C=g(-2a+2a^2+2at-t^2)-2a^2t-(1+\ell-r-t)^3.
```

We must have $`D>0`$, since the free quadratic bound otherwise diverges for a large positive parameter, using $`a\ge1-r/2\ge1-\ell>0`$ by (5). Optimize at $`(a^2+3at/2)/D`$. By (3), (4) and $`w\le1+\ell-r-t`$, both

```math
\begin{aligned}
  &(a^2+3at/2)^2+\frac{D}{\ell}\big(C-\ell(2a^2+9at/4+at^2/4)\big),\\
  &C+\ell(6a^2-16D+10at-at^2/3)
\end{aligned}
```

must be nonpositive. The [exact check](checks.md#1-the-two-short-checks) excludes this range.

## 2. Paying for omitted labels

For $`u`$ among $`3/8,1/4,1/8,3/20`$ with $`r\le u`$, put

```math
s=\max\{0,w+2\sigma-(2-g-u)\}.
```

Thus $`s+r\le u`$, by the budget if $`s>0`$. Take $`\tau=0`$ if $`s=0`$, and otherwise take a displacement with

```math
\sum_{v\in A\cup P}\min(v\tau,2/N)=s.
```

It exists for large $`N`$ by continuity on $`[0,2/N]`$, since $`w+2\sigma>s`$. We have tightness by [the prefix test](counts.md#4-displacements), because when $`s>0`$ the total raw fast mass is at most

```math
s+2-w-2\sigma+o(1)=g+u+o(1)<1
```

with a fixed margin. Use the same choices for equal $`s`$, ordered by $`u`$.

At the two endpoints count the **common** elected intervals from $`A,P`$ by $`x,z`$ respectively. Write $`h=\mathbb E x`$, $`b=\mathbb E z`$, $`v=b+g`$, $`K=2-u`$. Retain $`e`$ at the first endpoint. The mean and cubic formulas are those of [the common interval criterion](../raw-common/README.md#3-common-intervals), with $`u`$ as shortening and $`v`$ as combined structural mean. Indeed

```math
h\ge a-s\ge1-u,\qquad h+v\le K,\qquad
\mathbb E(x)_3\le(K-v)^3,\quad
\mathbb E (x)_2 z=h^2 b.
```

For the upper bounds, the raw common mean of $`A,P`$ is $`w+2\sigma-s\le K-g`$, and the part in $`P`$ has raw mean at least $`b`$. Use (4) for the centered widths $`(1-N\tau v'/2)_+`$ at speeds $`v'`$. The midpoint identities and line law hold by [the displacement argument](counts.md#4-displacements). Both $`h`$ and $`v`$ are nonincreasing in $`u`$ with decrease bounded by the increase in $`u`$, since this is true for the total raw loss $`s`$.

The miss estimates needed are

```math
\begin{aligned}
  \Pr(e=x=z=0)&\le(1+g)u^2/2,\\
  \Pr(e=z=0)&\ge\max\{\ell(1-b),5/8-b/2-g(1-b+b^2/2)\}.
\end{aligned} \tag{7}
```

The second follows from [structural turnover](../raw-common/laws.md#3-structural-turnover-with-a-linear-pair-cutoff). For the first, use the [mesh with a remaining list](../sole-winners/mesh.md#2-with-the-indicator) with the initial lists now $`A,P`$ combined and the remaining list $`B`$. Specifically, outside $`G`$ an initial absence in $`A,P`$ requires two $`B`$ hits, of cost at most $`\ell r^2/2`$ unconditionally. Otherwise the last departure of an initial interval must be met by an arrival in $`A,P`$ or a hit in $`B`$ at the next tested time outside $`G`$. The paired charge from the former has limiting upper bound $`(1+g)s^2/2`$ by that mesh, including the final group extending past the displacement. The latter costs at most $`\ell s r`$ by telescoping. Both products in the mesh are valid by the conditional pair rules in [the displacement setup](counts.md#4-displacements), using the separate elections. These bounds sum to at most $`(1+g)u^2/2`$. At $`s=0`$ the initial estimate suffices.

## 3. Remaining ranges

Apply [the scalar inequality (7) and comparisons](../raw-common/README.md#3-common-intervals) there, whose inputs we have just verified.

* If $`r\le3/8`$ then $`p>7/20`$. Indeed $`v>7/20`$ at $`u=3/8`$.
* If $`r\le1/4`$ then $`p>11/20`$. The preceding conclusion gives $`v>7/20`$ at $`u=1/4`$, so $`v>11/20`$ there as well.
* If $`r\le1/8`$ use the same choice between $`u=1/8,3/20`$ as in that argument. This is impossible by [the profile inequalities](../raw-common/checks.md#2-two-uses-of-the-same-local-inequality).
* If $`1/8\le r\le3/20`$ use $`u=3/20`$. By (5) we have $`a+r\ge1`$ and $`a\ge1-r^2`$. Thus $`h\ge1-r^2-u+r\ge47/50`$. We have $`v>11/20`$ by monotonicity, so $`h\le13/10`$. The same profile inequalities exclude this range. The portion below $`41/40`$ uses the [two additional checks](checks.md#1-the-two-short-checks).

Thus $`r>3/20`$. The first two conclusions give additional restrictions on $`p`$ to be used in the [comparison](comparison.md).
