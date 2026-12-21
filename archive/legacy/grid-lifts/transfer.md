# From many lifts to a shorter sum

## 1. Statement

Use the hypotheses and notation of [Rational §1](rational.md#1-statement-and-scale), including $`(m u,d)=1`$. Write

```math
B(\theta)=\sum_{\pi} a_\pi G(\pi\theta),\qquad
\mathcal L_d A(x)=\frac1d\sum_{j=0}^{d-1}
|A((x+j)/d)|.
```

Recall that $`\pi\asymp P`$ are primes coprime to $`d`$ and $`M=H/P`$. The prime weights may be complex and need not be supported on all these primes.

**Theorem.** If

```math
\mathcal L_d B(x)\gtrsim1
  \quad\text{on a set of measure }\gtrsim H/N, \tag{1}
```

then

```math
\mathcal L_d G(y)\gtrsim1
  \quad\text{on a set of measure }\gtrsim M/N. \tag{2}
```

As usual the bounds may use different subpower losses.

This is an alternative for the shorter multiplier length $`M`$ at the **same** modulus $`d`$. It allows one prime per point to dominate the sum. The proof shows that every alternative using a positive power of distinct contributing primes at each point is negligible in (1).

Assume the conclusion fails, passing to a subsequence where (1) holds and for some fixed $`\zeta>0`$

```math
|\{y:\mathcal L_d G(y)\ge N^{-\zeta}\}|
  < N^{-\zeta} M/N. \tag{3}
```

Such a subsequence exists by diagonalization. Put $`\alpha=H/N`$. Only $`\lesssim\alpha N^{-\zeta/2}`$ of the integrated absolute sum over all prime terms is spent on the event in (3), even before restricting $`x`$. Indeed

$`\pi`$ acts by a permutation from the lifts at $`x`$ to those at $`\pi x`$, so the lift mean is exactly $`\mathcal L_d G(\pi x)`$. Apply Cauchy, (3) and $`\int|G|^2\lesssim M/N`$.

## 2. Cells and vectors

Write $`\mathbf A(x)`$ for the vector $`(A((x+j)/d))_j`$ with the normalized counting norm on $`\mathbb Z/d`$. For $`x\in[0,1)`$, $`y=\pi x-l\in[0,1)`$ the transformation of the vector of $`G`$ under dilation $`\pi`$ uses the permutation $`\sigma(j)=\pi j+l`$. Both $`\mathbf G`$ and $`\mathbf B`$ have only unit additive frequencies in $`j`$ by hypothesis. Parseval with the divisor bound gives

```math
\int\|\mathbf B\|^2\lesssim H/N,\qquad
\int\|\mathbf G\|^2\lesssim M/N.
```

The corresponding first derivatives in $`x`$ or $`y`$ have squared integrals bounded by these quantities times $`N^2`$ or $`(N/P)^2`$, respectively, up to subpowers. Indeed taking the derivative costs the maximal frequency divided by $`d`$.

Let $`E`$ be a set as in (1). On $`E`$ choose a measurable vector $`b(x)`$ of norm at most one, having only unit additive frequencies, so that

```math
\langle b(x),\mathbf B(x)\rangle
  =\mathcal L_d B(x).
```

Use the individual phases projected onto these frequencies. Set $`b(x)=0`$ elsewhere.

Use a regular partition of $`[0,1)`$ into cells of length comparable to $`1/N`$ at the left and $`P/N`$ at the right. In each take the norm of the corresponding vector at its midpoint plus the integral of the norm of its derivative on the cell. This controls the supremum of the norm on the cell. The sum of the squares of these quantities is $`\lesssim H`$ at the left and $`\lesssim H/P^2`$ at the right, by Cauchy and the preceding derivative bounds. In particular the set of left cells meeting $`E`$ has cardinality $`\lesssim H`$. Use their midpoints as $`X`$.

Apply (1) to the integral pairing and expand the prime sum. On the right group cells by dyadic bands of the upper bound just defined for $`\mathbf G`$. We can assume a fixed band of size $`\lambda`$ carries an integrated sum of absolute edge pairings at least $`\gtrsim\alpha`$, absorbing the prime weights by their subpower bound. We may do this also with $`\mathcal L_d G(\pi x)`$ in place of the pairing as majorant on any subset where needed. Indeed $`b(x)`$ was the orthogonal projection of a vector bounded pointwise by one and $`\mathbf G`$ has only unit frequencies. We only need logarithmically many bands. Below $`N^{-10}`$ use the trivial bound.

Let $`Y`$ consist of the midpoints of this right band. Write $`R=1/\lambda`$. Then

```math
\#Y\lesssim H R^2/P^2,\qquad
1\lesssim R\lesssim P.
```

For the last upper bound sum the cell amplitude over the $`\lesssim P`$ primes and integrate over $`E`$ of measure $`\lesssim\alpha`$. For the lower bound integrate the same amplitude over the preimages of the right band for each prime, using its cardinality.

## 3. Degrees

Put an edge $`x,\pi,y`$ between two cell midpoints if $`\pi`$ maps some point of the left cell into the right cell modulo one. This gives the geometric conditions of [Paths §1](paths.md#1-setup-and-conclusion). The integer $`l`$ of that chapter is constant in each incident term of the integral. For degrees $`D_x,D_y,D_{y,\pi}`$ we have

```math
\sum_x D_x^2\lesssim H R^2,\qquad
\sum_y D_y^2\lesssim H P^2,\qquad
\sum_{y,\pi} D_{y,\pi}^2\lesssim H P. \tag{4}
```

Here are details. For a union of polynomially many intervals with indicator $`f`$ and measure $`a`$, let

```math
V_\pi f(s)=f(\pi s),\qquad
W_\pi f(s)=\pi^{-1}\sum_{0\le i<\pi} f((s+i)/\pi).
```

When $`a`$ is at least reciprocal polynomial,

```math
\begin{aligned}
  \Big\|\sum_\pi V_\pi f\Big\|_2^2+
  \Big\|\sum_\pi W_\pi f\Big\|_2^2&\lesssim P a+P^2 a^2,\\
  \sum_\pi\|W_\pi f\|_2^2&\lesssim a+P a^2.
\end{aligned}
```

Indeed truncate the Fourier series at sufficiently large polynomial frequency, with an arbitrarily small power error in norm by bounded variation. Multiplication of nonzero frequencies by the primes has subpower multiplicity by the divisor bound. For the second operator each input frequency is used at most a subpower number of times, and the first-line bound follows by Cauchy across the primes. The constant term gives the extra terms involving $`a^2`$.

Over a left cell $`D_x`$ is bounded by a fixed multiple of $`\sum_\pi V_\pi f`$ using the indicator of a suitable fixed enlargement of all right cells, of measure $`\lesssim H R^2/(P N)`$. Indeed only boundedly many of them can meet the image for each prime. Similarly over a right cell $`D_{y,\pi}`$ is bounded by a constant times $`P W_\pi f`$ with the indicator of enlarged left cells, of measure $`\lesssim H/N`$. Each inverse branch can meet only boundedly many left cells. These inequalities and $`P^2 H/N\lesssim1`$ prove (4).

In particular the total number of edges is $`\lesssim H R`$. If $`R=N^{o(1)}`$ on a subsequence, (3) contradicts the selected lower bound on integrated pairings. Indeed outside its event we have integrated sum at most $`\lesssim H R N^{-\zeta}/N`$ by the edge count, and we already estimated the event itself. We can therefore assume $`R\ge N^{c_0}`$ with fixed $`c_0>0`$.

Restrict to edges with all three degree bounds in Paths §1, including degree $`\lesssim P/R`$ at $`y`$ for each fixed prime. This can be done with the integrated lower bound retained. Indeed take the three degree thresholds $`R,P^2/R,P/R`$ times a sufficiently large common subpower. By (4) the number of deleted edges is at most $`H R`$ times a subpower as small as desired. Each edge costs $`O(1/(RN))`$ by the cell amplitude.

## 4. Applying the paths argument

There are vectors $`b_x,c_y`$ as in Paths with

```math
\sum_{(x,\pi,y)}
|\langle b_x,c_y\circ\sigma_{(x,\pi,y)}\rangle|
\gtrsim H R. \tag{5}
```

Indeed sample $`b_x=b(s)`$ at a uniform point of each left cell. For a right cell let $`A_y`$ be the amplitude bound used for its dyadic selection. Sample a unit vector $`c_y`$ independently from the direction of $`\mathbf G`$ at the midpoint or from the direction of its first derivative at a point of the cell, with probabilities proportional to the norm at that midpoint and to the norm of the derivative times Lebesgue measure, respectively. By the fundamental theorem of calculus, for any point $`t`$ of the right cell and any test vector $`v`$,

```math
|\langle v,\mathbf G(t)\rangle|
  \le A_y\,\mathbb E|\langle v,c_y\rangle|.
```

Thus the expectation of the left side of (5) controls the total integrated absolute pairing times a constant multiple of $`N R`$. This proves (5) for one choice.

We need the conclusion of Paths in the original integral. In applying the preceding sampling, choose instead a realization retaining a subpower proportion of the total weight on edges meeting **left cells on which $`E`$ has relative measure $`\gtrsim1`$**. Such cells still carry the integrated lower bound after discarding the others with sufficiently small threshold. Indeed the left degree bound and the amplitude upper bound give a subpower bound on the total pointwise contributions. We can simply keep only those cells in the graph before sampling.

By [Paths](paths.md) we have $`R=P N^{o(1)}`$ and rational assignment lists satisfying Paths (2). In particular $`\gtrsim H`$ left cells have an assignment by (5) and the left degree bound. Keeping an assignment at each of these, (1) holds on a subset of $`E`$ of measure $`\gtrsim H/N`$ with assignments $`a/q`$ in lowest terms satisfying

```math
\sum_{q\ {\mathrm{distinct}}} q\max_{x:\, q\ {\mathrm{assigned}}}
\max(1,N|x-a/q|)\lesssim H.
\tag{6}
```

The assignment at a midpoint extends to all points of its cell at a constant-factor cost.

## 5. Rational arcs

On this subset we may remove the terms $`\pi\mid q`$ from $`B`$ and retain (1) on a set of the same order. Indeed for each point there are at most a bounded number of such primes. The total loss in the integral of the lift mean is a power smaller than $`H/N`$ by (3), counting all prime terms on that event and using $`N^{-\zeta}`$ otherwise.

For $`0\le j<d`$ assign the lift $`\theta=(x+j)/d`$ the fraction

```math
\frac{a+j q}{d q}=\frac{c}{(d/g) q},
  \qquad  g=(a+j q,d),\quad (c,(d/g) q)=1.
```

We may keep only $`g\lesssim1`$. For any divisor $`e\mid d`$ the congruence $`e\mid a+j q`$ has at most $`d/e`$ solutions modulo $`d`$ by coprimality. Thus we can discard a fraction of the lifts as small as desired in subpowers by using a sufficiently large subpower cutoff. The integrated discarded magnitude is negligible by Cauchy with $`\int|B|^2\lesssim H/N`$, and the same bound from (3) handles the removed primes. Fix one of the remaining $`g`$ by pigeonholing at subpower cost.

Use [Rational (2)](rational.md#1-statement-and-scale) with $`d/g`$ as the new modulus. Our labels, multipliers and primes remain coprime to it. With the offset $`t=NhH(\theta-c/((d/g)q))`$, (6) supplies (1) of that chapter after enlarging the offsets by a common subpower. The sum at the lift with $`\pi\mid q`$ removed is exactly $`B_q(c,t)`$. But the integrated lift mean retained was $`\gtrsim H/N`$, so after change of variables the total on these arcs is $`\gtrsim H^2`$. This contradicts the rational estimate and proves the theorem.
