# An adaptive moment condition

[Main results and proof index](README.md)

The [repair theorem](README.md#1-statement) also holds under the following weaker condition on every limiting density $`F`$. Put

```math
\mu_j=\int_{2^j}^{2^{j+1}} x F(x)\,dx,\qquad
\sum_{j\ge0}\sqrt{\mu_j}<\infty. \tag{8}
```

The logarithmic moment of the theorem implies (8) by Cauchy with the weights $`(1+j)^{1+\gamma}`$. Condition (8) still gives the finite first moment used for the far part of the perturbation.

The distinction concerns the permissible limiting profiles. For example, one may give the shell $`j=2^k`$ first moment $`k^{-4}`$ for $`k\ge2`$, leaving all other shells empty. Constant densities on the indicated shells suffice and are at most one. This profile satisfies (8) and no positive logarithmic power can be inserted in its first moment. One may also add an arbitrary bounded part on $`[0,1]`$ respecting the density and total mass bounds. This example concerns the integral tests alone.

## 1. The weight and the primitive columns

Use the same contradiction subsequence as in the [organization of the proof](README.md#2-organization), with limiting profile satisfying (8). Fix $`0<\alpha<\beta<1`$. Replace the original $`w`$ everywhere in the argument by the continuous weight

```math
b(s)=\sum_{j\ge0}2^{-\alpha|s-j|}(\sqrt{\mu_j}+2^{-j}),\qquad
w(x)=\frac{1+x}{b(\log_2(1+x))}.
```

We have $`\sum_{j\ge0} b(j)<\infty`$, and $`b(s)/b(s')\le2^{\alpha|s-s'|}`$. In particular $`w`$ is comparable at bounded ratios of $`1+x`$, and

```math
1+x\ll w(x)\ll(1+x)^{1+\alpha},\qquad
\int_1^\infty w(x) F(x)\,dx\ll
\sum_{j\ge0}\frac{\mu_j}{b(j)}<\infty.
```

Work in the compact family of [input bases](input.md#1-controlling-individual-labels). Keep (1) of that chapter and define a continuous multiplier

```math
r(x,y)=\min(1+x,1/|y|)^\beta\qquad (x\ge0),
```

taking the minimum to equal $`1+x`$ when $`y=0`$. For $`M=2^j`$, $`j\ge0`$, among active **primitive** columns with $`M\le1+x_c<2M`$, at most $`O_\delta(1+h M)`$ satisfy $`|y_c|\le h`$, $`0<h\le1`$. Indeed $`x_c\gg_\delta M`$ by (1), so $`y_c/x_c`$ lies in an interval of length $`O_\delta(h/M)`$. Two distinct columns in this count have absolute determinant at least one by primitivity and positive horizontal coordinate. Hence the slopes are separated by at least $`1/(4M^2)`$.

Thus the sum of $`r`$ on the shell is

```math
\ll_\delta\sum_{i=0}^{j+1}2^{\beta i}(1+2^{-i}M)\ll M.
```

For the last band one includes all $`|y_c|\le1/(2M)`$. Consequently there is a finite constant $`A`$ with

```math
\sum_{c\ {\mathrm{active,\ primitive}}}\frac{r(x_c,y_c)}{w(x_c)}
  \le A
```

uniformly in these bases.

## 2. A weighted input law

Replace the incidences in [input (2)](input.md#1-controlling-individual-labels) by the following. The label $`v`$ has zero incidence at a missed time unless its strict hit corresponds to a primitive column $`c`$. In that case its incidence is $`r(x_c,y_c)`$ rounded down to a power of two. These rounded vectors still take only finitely many values at fixed $`N`$. Choose a basis for each time as in the input construction. For $`K>2A/\epsilon`$ the same separation gives a probability on missed times with expected rounded incidence at $`v`$ at most $`K w(v/N)/N`$ for every $`v\le NT_N`$. Indeed if the separating prices $`a_v`$ existed, again take all labels with $`w(v/N)a_v\ge1/A`$. At a time left uncovered their contribution to the weighted sum is zero and the other labels contribute at most one by §1. This contradicts separation with the same cost bound. Thus the analogue of (2) for **unrounded** incidences holds with constant $`2K`$.

[Input (3)–(4)](input.md#2-the-marking-input) are unchanged. In [input (5)–(6)](input.md#3-a-singular-input-law) insert $`r(x_c,y_c)`$ inside the sum on the left, and replace $`K`$ by $`2K`$ on the right. This follows from the same open-window argument, since the unrounded weight is continuous and bounded on bounded windows. In (6) the true absence of every indicated multiple still holds. Since $`r\ge1`$ on the active strip, (7) follows as before, including the infinite set of multipliers at $`y_c=0`$.

The [perturbation estimate (1)](perturb.md) now gives

```math
\mathbb E\sum_{c\ {\mathrm{active,\ primitive}}}
r(x_c,y_c)\delta_{(x'_c,J'_c,Z'_c)}
  \le C w(x)\,d\sigma. \tag{9}
```

The multiplier in (9) is always read at the original point. It is retained when the profinite and polynomial kernels act, since their common majorants at given $`x_c`$ apply to each summand conditional on the input. The averaging in the real coordinate is identical by bounded-ratio comparability of $`w`$. The original-coordinate version of (9) holds by the weighted (5) itself.

## 3. Summing only active multiples

In [comparison (1)](comparison.md#1-summability-of-the-contributions-of-multiples) restrict the inner sum to $`a\in D_c`$, so $`|a y_c|<1`$. These are exactly the multipliers used in [the product](comparison.md#2-the-product). As $`x'_c\le x_c`$,

```math
r(x_c,y_c)\ge\min(a,1+x'_c)^\beta.
```

Hence (9) and the same substitution $`t=a x'`$, $`I=aJ'`$ give the upper bound (2) of the comparison chapter with its divisor sum replaced by

```math
\sum_{\substack{a\mid I\\ a\le2t/\delta}}
  \frac{w(t/a)}{\min(a,1+t/a)^\beta}.
```

This is $`O(w(t))`$ for every $`I`$ and $`t\ge1`$, even with the divisibility condition discarded. Indeed for $`a\le\sqrt t`$ we have $`w(t/a)\ll w(t)a^{-1+\alpha}`$ by §1, and the minimum equals $`a`$. The resulting series converges since $`\beta>\alpha`$. For $`a>\sqrt t`$ group by $`M\le1+t/a<2M`$ with dyadic $`M\ge1`$. Then $`\min(a,1+t/a)\ge M/2`$ and there are $`O_\delta(t/M)`$ choices of $`a`$ since $`t/a\ge\delta/2`$. The cost is at most

```math
C_\delta t M^{\alpha-\beta}
```

on each such band. Summing gives $`O(t)`$.

Integrating gives a bound by a constant times $`\int_{T/2}^\infty w(t) F(t)\,dt`$, tending to zero by §1, also for the original coordinates. This proves the required restricted tail estimate. The bounded-window comparison follows from (9) by dropping $`r\ge1`$. The [product argument](comparison.md#2-the-product) is therefore unchanged and proves the assertion under (8).
