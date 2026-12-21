# A short rigidity argument for the intensity of cluster pairs

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

For clusters of simultaneous returns, an upper bound by the product intensity forces equality. We give a short proof requiring just stationary first and second measures and invariance under dilations by a set of primes of divergent reciprocal sum. There is no need for finite-coordinate translations, tags on the labels or control of the second moment of root multiplicities.

## 1. Statement

Use the [cluster notation](../cluster-pairs/process.md#1-roots-and-clusters). Thus

```math
\widehat{\mathbb Z}=\prod_p\mathbb Z_p,\qquad
\mathbb A_f=\bigcup_{d\ge1}d^{-1}\widehat{\mathbb Z}
```

with additive Haar measure $`da`$ giving $`\widehat{\mathbb Z}`$ volume one. At each point of a simple process on the real time axis the mark $`C`$ is a nonempty countable multiset of roots $`(\ell,a)`$ in a standard Borel label space times $`\mathbb A_f`$. Use the counting sigma field. Work locally on finite windows as below, so only finitely many clusters meeting each such window occur in a bounded time interval almost surely.

Write $`\eta=ds\,\tau(dC)`$ for the intensity of clusters, and $`\rho_2`$ for the expected counting measure of ordered pairs of **different** clusters. Suppose the intensity of all roots, including multiplicities, is at most

```math
ds\,\sigma(d\ell)\,da
```

for a sigma-finite measure $`\sigma`$. Use an increasing exhaustion by measurable label sets of finite $`\sigma`$-measure. Suppose $`\eta,\rho_2`$ are invariant under simultaneous real translation of the times and under the dilations

```math
(s,C)\longmapsto (ps,pC)\qquad(p\in\mathcal P)
```

where $`pC`$ multiplies the finite coordinates of every root by $`p`$, and $`\mathcal P`$ is a set of primes with $`\sum_{p\in\mathcal P}1/p=\infty`$.

**Theorem.** If $`\rho_2\le\eta\otimes\eta`$, then $`\rho_2=\eta\otimes\eta`$.

For the limiting process of speeds with large reduced ratios this gives a separate proof of [the cluster pair identity](../cluster-pairs/README.md#1-the-theorems). All hypotheses used here are already in [the construction and finite tests](../cluster-pairs/process.md#2-finite-tests-and-convergence). The corresponding identity for pairs of roots at different times follows by summing within each cluster.

## 2. A finite bound from variance

Set $`\Delta=\eta\otimes\eta-\rho_2\ge0`$. Write $`s`$ for the first time and $`y`$ for the second minus the first. Then

```math
\Delta=ds\,K(dy,dC,dC'),\qquad
0\le K\le dy\,\tau(dC)\tau(dC').
```

Indeed by translation invariance each restriction of the other variables to a finite-measure set gives a constant multiple of Lebesgue measure in $`s`$. Take $`K`$ by restricting $`s`$ to $`[0,1)`$ and exhaust. For $`p\in\mathcal P`$ we have

```math
\tau(pA)=\tau(A)/p,\qquad K(pE)=K(E)/p, \tag{1}
```

where $`pE`$ multiplies $`y`$ and both marks simultaneously. In both formulas the factor comes from scaling $`s`$.

For any set $`U`$ of marks with $`u=\tau(U)<\infty`$ let $`X_T`$ count clusters with these marks in $`[0,T]`$. Then

```math
0\le\operatorname{Var} X_T
  =Tu-\int_{\mathbb R\times U\times U}(T-|y|)_+\,dK.
```

Dividing by $`T`$ and increasing $`T`$ gives

```math
K(\mathbb R\times U\times U)\le u. \tag{2}
```

## 3. Select one root

Take $`U`$ to consist of the marks meeting the root window

```math
V=B\times d^{-1}\widehat{\mathbb Z},\qquad
M=d\,\sigma(B)<\infty,
```

where $`d`$ is a positive integer. Then $`u\le M`$ and the number of roots in $`V`$ is finite for almost every mark by the first moment bound. Select **one fixed root** in $`V`$ measurably at each such mark, for example the least in a Borel ordering. Denote its finite coordinate by $`a(C)`$. Under $`\tau|_U`$ the image measure of $`d a(C)`$ is bounded by $`M`$ times Haar probability on $`\widehat{\mathbb Z}`$.

For each $`p\in\mathcal P`$ put

```math
A_p=\{C\in U:d a(C)\in p\widehat{\mathbb Z}\}.
```

Thus $`A_p\subseteq pU\subseteq U`$. For distinct primes the same selected root witnesses both conditions, so

```math
A_p\cap A_q\subseteq pqU. \tag{3}
```

For a finite set $`S\subset\mathcal P`$ and $`H=\sum_{p\in S}1/p`$, we have

```math
\sum_{p\in S}\tau(pU\setminus A_p)
  =\int_U\left(H-\sum_{p\in S}\mathbf1_{A_p}\right)d\tau
  \le \sqrt{u M H}. \tag{4}
```

The equality uses (1). For the inequality use Cauchy–Schwarz and the variance at most $`H`$ of the sum of independent divisibility indicators under Haar probability.

## 4. Adding the dilates

Let $`I`$ be a bounded Borel set of lags. Put $`b=K(I\times U\times U)`$ and $`E_p=pI\times A_p\times A_p`$. By (1) and the product upper bound for $`K`$,

```math
K(E_p)\ge b/p-2|I|u\,\tau(pU\setminus A_p).
```

Indeed the lag window has length $`p|I|`$ in measure and the untrimmed mark window has mass $`u/p`$. For $`p<q`$ the overlap is bounded using (3) by

```math
K(E_p\cap E_q)\le p|I|\,\tau(pqU)^2
  =\frac{|I|u^2}{p q^2}.
```

By the first two inclusion-exclusion terms, (2) and (4),

```math
b H\le u+2|I|u\sqrt{u M H}
  +|I|u^2\sum_{\substack{p,q\in S\\p<q}}\frac1{p q^2}.
```

The final sum is bounded uniformly, even summing over all integers $`2\le p<q`$ by comparison with $`\sum_q(1+\log q)/q^2`$. Increase $`S`$ to make $`H`$ diverge. Then $`b=0`$. Increasing $`I`$ to the line and exhausting the root windows by increasing $`B`$ and $`d`$ in divisibility shows $`K=0`$, as every cluster contains a root. This proves the theorem.

## 5. Finite checks

Run the [exact arithmetic checks](check.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

They test the selected-root inclusions and the integrated estimates (3) and (4) on finite residue models, as well as the disjoint-time variance formula on finite configurations. The limiting argument is given above.
