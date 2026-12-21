# Comparing two kinds of neighbors

[Joint measure](measure.md) · [Intervals](intervals.md)

## 1. Statement

Use the measure and notation from [§§1–2](measure.md). Fix $`0<a<b<\infty`$. Count only $`Z`$ points with lengths between $`a`$ and $`b`$ and labels in $`K`$ for now. Write $`s_x,\ell_x,z_x`$ for time, length and finite label. Put

```math
\gamma=a/(16b),\qquad 0<\epsilon<\gamma,\qquad
J_H=[\gamma H/2,2H]\quad(H>0).
```

Let $`R_\epsilon`$ count roots $`x`$ with $`|s_x|\le b`$ and some distinct partner $`y`$ with

```math
\left|s_y-s_x-(\ell_x+\ell_y)/2\right|\le b\epsilon.
```

Let $`R_*`$ count roots with the same time bound having some distinct partner with $`|s_y-s_x|\le a/2`$. Write $`P_\epsilon`$ for the number of ordered pairs from the **whole** list in the same length range with $`|s_x|\le b`$, labels in $`K`$ and

```math
|s_y-s_x-(\ell_x+\ell_y)/2|\le2b\epsilon.
```

For a width interval $`Q`$ set

```math
\Phi_L(Q,R)=b_L^{-1}
  \left\langle1_{\{h\in Q\}}1_{B_L} R\right\rangle.
```

For the two retained tuples from [Joint measure](measure.md#2-two-retained-tuples) we claim

```math
\Phi_I([H,2H],R_\epsilon)
  \ll \left\langle1_{\{H/2\le h\le2H\}}P_\epsilon\right\rangle
  + |I|\Phi_J(J_H,R_*) + o_{\delta\to0}(1). \tag{5}
```

Here $`|I|`$ is the number of original retained indices. The implied constant depends only on $`\gamma`$. The vanishing error may depend on all the data, with $`H,\epsilon`$ fixed. In particular the main terms are uniform in all ranks and in the sizes of the two tuples.

We follow [the comparison for finite frames](../finite-neighbors/neighbors.md#1-root-counts), giving the details that allow partial directions at real indices and a joint restriction.

## 2. The changes at an ordered pair

Use [Real Flags (2)–(3)](../real-flags/README.md#2-replacing-one-prime) with $`T\to\infty`$ first, choosing a uniform prime $`q\ne p`$ in either

```math
[p,(1+\epsilon)p]\quad\text{or}\quad[\gamma p,2\gamma p].
```

Both primes are eventually outside $`S`$. Write $`A_T`$ for the sum of $`1/p`$ over the source primes. Use lifts $`j`$ of the root residue supported at $`p`$ alone, and uniform target residues $`j'`$ lifted at $`q`$ alone. In the notation there, on changing scale by $`t=q/p`$ we have the identity

```math
\frac1{A_T}\sum_{p,q}a_{pq}\left\langle
\sum_x\mathbb E_{j'} f_q(X',h',x')\right\rangle
  =\left\langle\sum_x\sum_q \beta_q f_q(X,h,x)\right\rangle,\qquad
\beta_q=\frac1{A_T}\sum_p\frac pq a_{pq}. \tag{6}
```

Use any nonnegative target-root test on the ordered sample and width alone, summing over all counted points before any time or partner restrictions. Indeed $`e`$ is unchanged by these branches, as are the selections when transported with the points. On each branch the roots with residue $`j`$ correspond to those with residue $`j'`$. This proves (6) by [the exact transfer](../finite-neighbors/transfer.md#1-the-exact-weights). In particular

```math
m_T=\sum_q \beta_q/q\asymp_\gamma 1,\qquad
  \sup_q \beta_q=O_{\epsilon,\gamma}(1/A_T).
```

In the first experiment use the root test on the left of (5) before division by $`b_I`$, choosing the earliest qualifying partner of each counted root, and require $`q\mid z_y-z_x`$ in target variables. By [the pair normalizations (12)](../finite-neighbors/transfer.md#2-restricting-the-tests) the right side of (6) is $`m_T`$ times $`b_I`$ times the left side of (5), up to $`o_T(1)`$. Indeed those absolute errors can be integrated under product pair domination and the density bound on $`e`$.

Each pullback root therefore counted satisfies $`|s_x|\le b`$, $`H/2\le h\le2H`$ and has some partner with

```math
p\mid z_y-z_x,\quad 0<s_y-s_x\le2b,\qquad
  \left|s_y-s_x-(\ell_x+\ell_y)/2\right|\le2b\epsilon. \tag{7}
```

Call the number of such source roots $`R(p)`$. For the roots in $`R(p)`$, in either experiment we may use the exact lattice rule

```math
\Lambda_i'=t^{1/r_i}\{w/q:w\in L_{i,p},\
w\bmod q\Lambda_i\in\mathcal L_{i,q}\}, \tag{8}
```

where $`L_{i,p}`$ is the preimage of the source hyperplane. Moreover an old vector $`v\in L_{i,p}`$ gives a vector $`t^{1/r_i}v`$ reducing into the target hyperplane at $`q`$. This holds for finite indices by the [splitting](../finite-neighbors/frames.md#1-the-frame-data). For real indices it holds outside errors costing $`o_T(1)`$ with the weights on the left of (6) by [Real Flags, Theorem 2](../real-flags/README.md#2-replacing-one-prime). To see the applicability, count **all** the ordered pairs in (7), integrate over the bounded log-width range and bound $`e`$ by its supremum. This controls either experiment even though the root test came from just the first.

## 3. Using the frame law

At the source only, fill undefined directions by fixed defaults in local frame coordinates before reading the representative. Work on the auxiliary extension. These defaults are for bounding the right side of (8) even on failures. In the target tests in (6) we will always use intrinsic data.

Call an index old if $`L_{i,p}`$ has a nonzero vector of length below $`\delta`$. Apply [Sharp Lines, Theorem 2](../sharp-lines/README.md) to (8) with the filled data. Indeed given the base and ordinary lattices, all direction pairs are independent over places and indices by Mixed Frames. The estimates use only a uniform hyperplane at $`p`$ and uniform lines at different primes $`q`$. Dependence within one index at the same prime is harmless.

For each sufficiently small fixed $`\delta`$, almost surely for all sufficiently large $`p`$, there is at most one old index. The following fractions are empirical on the given sample.

* If no $`i\in I`$ is old, the fraction of first choices giving $`B'_I`$ by (8) is at most $`C_* b_I`$ with an absolute constant. This includes the case of an old index in $`J\setminus I`$.
* If $`i\in I`$ is old, the fraction of first choices giving $`B'_I`$ is at most $`2b_I/b_i`$. The fraction of second choices giving $`B'_J`$ is at least $`b_J/(2b_i)`$.

The exceptional samples for $`p\ge T`$ cost $`o_T(1)`$ with the source-root weights. Indeed use (7) again and replace $`A_T^{-1}\sum_{p\mid z_y-z_x}1`$ over the prime range by one against all ordered pairs in the window using the absolute error estimate in (12) of the transfer reference. On the resulting measure apply dominated convergence to the integrable count. This allows arbitrary dependence of the auxiliary coordinates on the pair data.

## 4. Paying only for the original indices

Without an old index in $`I`$ the first test on the left of (6) costs at most

```math
C_* b_I\left\langle1_{\{H/2\le h\le2H\}}
P_\epsilon\right\rangle+o_T(1).
```

In fact we can replace $`R(p)`$ by the ordered pair count with condition (7), then use the same absolute error estimate. Crucially, we keep this integral on its own piece. An estimate using the supremum of the density for the main term could lose an arbitrarily large factor.

If $`i\in I`$ is old, every root counted in $`R(p)`$ becomes a root counted by $`R_*`$ in the second experiment. Indeed $`h'\in J_H`$, its partner stays in $`K`$ and the gap contracts to at most $`4\gamma b<a/2`$. The old vector remains short. In intrinsic target data put

```math
C_i(q)=1_{\{\lambda_1(L_{i,q})<\delta\}},
```

using **zero** when the hyperplane is undefined. By (8), $`C'_i(q)=1`$ for the successful second choices outside the charged errors. Thus per source and $`p`$ the first cost at this index is bounded by $`2R(p)b_I/b_i`$ and the second, counting roots in $`R_*`$ on $`\{h'\in J_H\}\cap B'_J`$ weighted by $`C'_i(q)`$, is at least $`R(p)b_J/(2b_i)`$. Here we allow an error of at most one per failed root and choice in either test. The integrated errors cost $`o_T(1)`$ at fixed thresholds.

Consequently the first cost divided by $`b_I`$ is at most four times the second divided by $`b_J`$, up to the same kind of vanishing error. Extend the second nonnegative test to all sources and use (6). It remains to bound

```math
b_J^{-1}\left\langle 1_{\{h\in J_H\}}1_{B_J} R_*
\sum_q \beta_q C_i(q)\right\rangle.
```

The weights $`\beta_q`$ here come from (6) for the second choice of primes, distinct from the short-vector probabilities $`b_i`$. Inside this integral we may replace the sum by $`m_T`$ for an upper bound with an error tending to zero, first taking the upper limit as $`T\to\infty`$ and then $`\delta\downarrow0`$. In fact the positive part of the difference on $`B_J`$ has mean $`o(b_J)`$ in this order, by the reverse estimate in Sharp Lines. Filling defaults on the extension can only increase this positive part. The **original** positive part without defaults is intrinsic and measurable in the observations of [Joint measure §1](measure.md#1-a-restricted-measure). Its product with the count of roots in $`[-b,b]`$ therefore has the same bound by the conditional first intensity. This justifies the upper replacement in the presence of $`R_*`$.

Sum over $`i\in I`$. The values of $`m_T`$ in the two experiments have bounded ratio depending only on $`\gamma`$ by (6) and the prime ranges. The upper limit in $`T`$ now gives (5). The entire argument allows empty $`I`$ with just the first bound, even for empty $`J`$.
