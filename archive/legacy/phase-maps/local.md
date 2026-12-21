# Testing a finite place at pairs

[Results](README.md) · [Uniqueness](lines.md) · [Applications](proof.md)

## 1. Removing a divisibility weight

Use the [pair data and transformations](README.md#1-setting). We first give an identity for a bounded test $`f(z)`$. Suppose it is preserved for all primes except a fixed finite set $`E`$. We claim that for any $`p\notin E`$ and any bounded compactly supported $`g`$ on $`\mathbb R`$,

```math
\int g(s)\,p1_{\{a\in pK\}}f(z)\,d\nu
  =\int g(s) f(z)\,d\nu. \tag{3}
```

The test can depend on the displacement.

Indeed let $`F(s)`$ be the density in real displacement of the measure with weight $`f`$. This density is bounded by the [pair domination](../prime-layers/change.md#1-pair-measure). Without the $`p`$ multiplying the indicator, the left side of (3) equals

```math
\frac1p\int g(s) F(s/p)\,ds. \tag{4}
```

For each first residue the change maps the specified pairs bijectively to ordinary pairs. The resulting root interval has length $`1/p`$. Sum over the $`p`$ residues, use real stationarity and return to the original gap variable to get (4).

The argument of [the real gap lemma](../tight-erosion/pairs.md#2-finite-sets-of-places) shows that $`F`$ is constant on each real half-line up to null sets. Namely, with $`H_Y=\sum_{p\le Y}1/p`$, insert $`H_Y^{-1}\sum_{p\le Y,\ p\notin E}1_{\{a\in pK\}}`$ into the integral of $`g f`$. This converges to one in mean square on each fixed gap window by the product factorial bound and CRT. Thus

```math
\int g F=\lim_{Y\to\infty}\frac1{H_Y}
\sum_{p\le Y,\ p\notin E}\frac1p
\int g(s) F(s/p)\,ds.
```

For clarity, the function $`t\mapsto\int g(s) F(e^{-t}s)\,ds`$ is bounded and uniformly continuous, by continuity of dilation on $`L^1`$ applied to $`g`$ with its Jacobian. Partition the logarithms of primes into intervals of any fixed length $`\delta>0`$. The prime number theorem by partial summation gives reciprocal weight $`(1+o(1))\int dt/t`$ on successive intervals at infinity. Replacing the normalized prime average by $`H_Y^{-1}\int_1^{\log Y}(\cdots)\,dt/t`$ therefore has vanishing error, by then taking $`\delta`$ to zero. Translating $`t`$ by any fixed constant does not affect the limit, since after omitting a fixed initial segment the change of the weight has bounded total variation before normalization. This gives invariance under all positive real dilations and hence the claimed constancy. Formula (4) now gives (3).

## 2. Comparing a module with its enlargement

Restrict to the preserved event of Theorem 1 and keep the notation $`\nu`$. Write $`K_{i,q}(\omega)`$ for the [compact open module](../prime-turns/transport.md#1-intrinsic-lattices) of coset $`i`$ at finite prime $`q`$. Define

```math
K_{i,q}^+(\omega)=K_{i,q}(D_q\omega).
```

The component of the dilated process is denoted by $`D_q\omega`$. Let $`A_q(z)`$ be the event that both equalities hold in the rational identification, on extending $`M=M(z)`$ to $`\mathbb Q_q`$:

```math
M K_{1,q}=K_{2,q},\qquad
M K^+_{1,q}=K^+_{2,q}. \tag{5}
```

Use the union $`J_q`$ of the two [invariant lists](../prime-layers/choices.md#1-lists-fixed-throughout-the-process) at the place $`q`$, adjoining $`q`$ itself. Its size is bounded by $`r_1+r_2+1`$. Outside $`J_q`$ the event $`A_q`$ is preserved.

In fact in the projection at $`p\notin J_q`$ the label restriction does not change the marginal hidden law at $`q`$ before the division, up to translation. Thus the module is divided by $`p`$, a unit. The same applies to the enlargement since

```math
D_qD_{1/p}(X-j_0)=D_{1/p}(D_qX-qj_0),
```

and the identical lists apply there. Using a different integral representative of a residue only translates the resulting finite labels by an element of $`K`$, leaving the modules unchanged.

For fixed $`q`$ apply (3) to $`1_{A_q^c}1_{\{J_q=E\}}`$ for each possible value $`E`$ of the list. Summing those with $`p\notin E`$ gives on every window

```math
\int_{|s|\le R} p1_{\{a\in pK\}}1_{\{p\notin J_q\}}1_{A_q^c}\,d\nu
  = \int_{|s|\le R}1_{\{p\notin J_q\}}1_{A_q^c}\,d\nu.
\tag{6}
```

## 3. Sampling two primes

Choose $`n`$ from $`\lceil\log J\rceil,\ldots,J`$ with probabilities proportional to $`1/n`$, where $`J\to\infty`$. Choose distinct primes $`p,q`$ uniformly in the block $`[2^n,2^{n+1})`$. Choose $`b`$ uniformly modulo $`q`$, with the usual integral representative. We claim

```math
\mathbb E_q\int_{|s|\le R} 1_{A_q^c}\,d\nu
  \longrightarrow0. \tag{7}
```

First weight by $`p1_{\{a\in pK\}}`$ and use the [change of primes](../prime-layers/change.md#1-pair-measure)

```math
X'=D_{q/p}(X-j_0)+b
```

at the prescribed first residue. The event used to restrict $`\nu`$ and the map $`M`$ are preserved, by composing a projection and an inverse projection.

The averaged weighted source marginal tends in total variation to its usual restriction to the window. The target is bounded by the average with weight $`2q1_{\{a'\in qK\}}`$ on $`|s'|\le2R`$, so tests of vanishing mass there have vanishing weighted mass too. Indeed both averaged weights without the 2 converge to one in $`L^2(K)`$, and the fixed-branch target formula counts the root intervals as in the cited argument.

At fixed $`z`$ the first equality of (5) holds for every sufficiently large prime, since the two modules in rational bases are integral for all large places and $`M`$ is a rational isomorphism. Thus in the weighted experiment this equality holds at $`q`$ both in source and target except on vanishing mass. Here one bounds the failure by the event of any exception above $`2^{\lceil\log J\rceil}`$. On $`p\notin J_q`$ the target modules at $`q`$ are exactly $`K^+_{i,q}`$. Indeed the target is obtained from $`D_qX`$ by projection at $`p`$ with subtraction $`qj_0-pb`$. This proves (5) up to vanishing weighted mass when $`p\notin J_q`$. By (6) it holds there up to vanishing unweighted mass. In the unweighted experiment $`p\in J_q`$ costs a vanishing fraction by the list size and uniformity among the other primes in the block. This proves (7).
