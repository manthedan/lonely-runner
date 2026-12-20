# A quantitative bound for the lattice of a projection

[Results](README.md) · [Mean counts](counts.md)

## 1. One high agreement

For each prime $`p`$ consider first the ordinary component law with an independent Haar finite label $`j`$. In the notation of [the application](README.md#3-short-vectors-at-a-pair), $`X_{\{p\}}`$ has ordinary component law. Except for primes in the invariant list of users of infinity we have

```math
K_\infty(X)=pK_\infty(X_{\{p\}}).
```

Indeed the projection to $`j\bmod p`$ does not affect the real hidden marginal before division, up to translation.

If $`p\Gamma(X_{\{p\}})`$ has a nonzero vector of source norm at most $`p^\kappa`$, its preimage in the coordinates of $`X_{\{p\}}`$ has

```math
|Lv|\le p^{\kappa-1},\qquad
\|\bar v\|_2\le p^\kappa.
```

The second bound uses exactly the covariance rescaling of the hidden coordinates. Thus the probability of this short vector off the exceptional list is at most

```math
\Pr(\Delta<\delta)+O_r(p^{r\kappa-1}/\delta)
```

for any fixed $`\delta>0`$ by the second line of (1). This tends to zero uniformly in $`p\ge H^2`$ by first taking $`T`$ large and then $`\delta`$ small.

Consequently the primes from $`H^2`$ to $`T`$ violating the desired lower bound or in the exceptional list have reciprocal sum $`o_{\Pr}(H)`$. This list is determined by $`\omega,j`$. By [the rare-prime test](../phase-spans/rarity.md#2-removing-a-small-reciprocal-sum) only $`o_{\Pr}(H)`$ actual agreements belong to it on the singular branch. The same test works with extra phases in the data by [the conditional agreement test](../phase-joint/tests.md#2-the-agreement-test), using joint first-point absolute continuity. Meanwhile the primes of agreement with $`\log p\ge\exp((1-\epsilon)H)`$ number $`(\epsilon+o_{\Pr}(1))H`$, by product factorial pairs, Mertens' estimate, variance under Haar displacement and domination by the full pair measure. Thus with probability tending to one at least one such prime passes.

The [simultaneous subproduct comparisons](../phase-prefixes/quotient.md#2-simultaneous-digits) give

```math
d_F\Gamma(X_F)\subseteq p\Gamma(X_{\{p\}})
  \qquad (p\in F\subseteq A)
```

with probability tending to one. Indeed project first at $`p`$ and then at the other factors, using the inclusions in the common array starting from the bottom component there. The integral translations of labels preserve the modules. This proves Theorem 2.

## 2. Many simultaneous congruences

Here is a useful general estimate. For a full lattice $`\mathcal M\subset\mathbb R^r`$, put $`R=\lambda_1(\mathcal M)`$. Take any subgroup $`G\subset\mathcal M^*`$ of finite index $`m`$. Then, if $`m\le R`$, for any translate $`x+G`$,

```math
\#((x+G)\cap[-1,1]^r)
  \ll_r \operatorname{covol}(\mathcal M)/m. \tag{5}
```

More precisely, for fixed smooth compactly supported $`f`$ the corresponding sum satisfies for every $`B>0`$

```math
\sum_{v\in x+G} f(v)=
  \frac{\operatorname{covol}(\mathcal M)}m
  \left(\int f+O_{B,r,f}((m/R)^B)\right). \tag{6}
```

Indeed $`G^*\subseteq\mathcal M/m`$, so its nonzero vectors have length at least $`R/m`$. In the Poisson formula for $`G`$, bound the nonconstant terms using rapid decay of $`\widehat f`$ and the count $`O_r(2^{jr})`$ of vectors in a ball of radius $`2^jR/m`$, by spacing. A smooth majorant of the box gives (5).

For example let $`0<\epsilon<1/2`$ and $`C>0`$ be fixed. Take $`\mathcal M=d_A\Gamma(X_A)`$ in source coordinates. By [the simultaneous quotient](../phase-prefixes/quotient.md#2-simultaneous-digits) and the Chinese remainder theorem its covolume is $`\Delta\prod_{p\in A}l_p`$ with probability tending to one. Here $`l_p/p=1+o(1)`$ uniformly by the [one-label index comparison](../phase-digits/place.md#1-a-simultaneous-index-statement) on that same array, so

```math
\operatorname{covol}(\mathcal M)=d_A\exp(o_{\Pr}(H)).
```

The random factor $`\Delta`$ is fixed in law at the source and positive finite. Uniformly for $`m`$ a product of at most $`C H`$ primes with $`\log p\le \exp((1-2\epsilon)H)`$, we have $`m/R`$ smaller than every fixed power of $`1/T_0`$ with probability tending to one, where $`T_0=\exp(\exp((1-2\epsilon)H))`$. Indeed $`\log m\le C H\exp((1-2\epsilon)H)`$ and (2) gives $`\log R\ge\kappa\exp((1-\epsilon)H)`$ there. In particular (5) permits an upper bound $`(d_A/m)\exp(o_{\Pr}(H))`$ for every such congruence, simultaneously.
