# From one speed range to arbitrary lists

[Main results and proof index](README.md)

## 1. One range

First assume (2), and let the speeds lie in $`[B,CB]`$ for $`B\ge1`$ and fixed $`C`$. For Theorem 1 it is enough to work along an arbitrary sequence and prove uniform integrability of $`X^2`$. Indeed a sequence violating the asserted uniformity would violate that integrability. One may freely pass to further subsequences of any sequence under consideration.

Use the scale $`B`$ in [the limiting process](process.md). For a fixed compact $`x`$ range containing $`[1,C]`$ in its interior, count all clusters meeting

```math
|s|\le K,\qquad a\in\widehat{\mathbb Z}
```

in that range. By (3), $`a\in\widehat{\mathbb Z}`$ means exactly $`vu\in\mathbb Z`$ at the indicating speed. Hence this finite count $`Z_N`$ dominates $`X`$, since a hit requires $`|s|\le K/x`$. Each cluster is counted once and $`2K/(NB)<1`$ for large $`N`$.

The distribution and expectation of $`Z_N`$ converge along the extracted subsequence by [the finite test bounds](process.md#2-finite-tests-and-convergence). Formula (D) cited there gives

```math
\mathbb E Z_N(Z_N-1)=(\mathbb E Z_N)^2+o(1).
```

By Theorem 2 this is exactly the second factorial moment of the limit up to $`o(1)`$. Thus convergence of second moments gives uniform integrability of $`Z_N^2`$, and therefore of $`X^2`$.

## 2. Two separated ranges

Keep (2). Split off two sublists with speeds $`v\le B`$ and $`w\ge R B`$, respectively, with $`R\to\infty`$. Use counts $`L,F`$ of the indicated original winning intervals, so the centers of the full list are still counted at most once. We show that $`LF`$ is uniformly integrable.

Put $`h=(NB\sqrt R)^{-1}`$. Uniformly for $`|r|\le h`$,

```math
\|L(\cdot+r)-L\|_2=o(1).
```

Indeed expand the squared norm using $`\int L^2`$ and $`\int L(t)L(t+r)`$. In either product the sum from distinct centers is $`(\int L)^2+o(1)`$ by [the marked pair calculation (6)](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers). Its normalized trapezoid of overlap is translated by at most a bounded amount in the scaled variable since the shift is smaller than $`1/(NB)`$. Its integral on both sides together is unchanged. The loss from one center paired with itself is at most $`h`$, and there are at most $`NB`$ such centers.

For $`F`$ we have

```math
\left\|\frac1{2h}\int_{-h}^h F(\cdot+r)\,dr-\int F\right\|_2
  =o(1)
```

by [the smoothing calculation of the scale theorem](../scale-mass/README.md#4-averaging-inside-a-set-with-few-boundary-points), since $`1/(NRB)=o(h)`$. Both original counts have bounded second moments.

For $`M>0`$ put $`G=(L-M)_+`$. It has the same translation bound by the Lipschitz inequality and bounded second moment by domination. Thus

```math
\int GF=(\int G)(\int F)+o(1)\ll_K 1/M+o(1)
```

by replacing $`F`$ by its average, translating $`G`$ for the error. For any events $`E`$ of probability tending to zero we conclude

```math
\int_E LF\le M\int_E F+\int GF=o_M(1)+O_K(1/M).
```

Let $`M\to\infty`$.

## 3. All ranges under (2)

Split the sorted list into at most $`m`$ consecutive blocks of size at most $`\lceil N/m\rceil`$ for a fixed integer $`m`$. Write $`X_i`$ for the counts from these blocks in the original election. For distinct blocks $`i<j`$ we have $`\int_E X_i X_j\to0`$ on any sequence of events of vanishing probability. To see this choose a speed $`B`$ between the two blocks, taking the last speed of the earlier block for instance. At each fixed $`R>1`$, restrict both to $`[B/R,RB]`$ and use §1, since the counts are dominated by the distinct-center count for the restriction alone. We may use $`\max(1,B/R)`$ as the lower speed bound. Thus along some $`R_N\to\infty`$ sufficiently slowly this part still has vanishing integral on $`E`$. The remaining products are bounded by two products as in §2, from speeds below $`B/R_N`$ against the later block and from the earlier block against speeds above $`R_N B`$.

For the diagonal blocks,

```math
\sum_i \int X_i(X_i-1)\ll_K 1/m+o_m(1).
```

Indeed for each block the marked pair formula gives $`(\int X_i)^2+o(1)`$, and $`\int X_i\le 2K\lceil N/m\rceil/N`$. Since $`\int_E X=o(1)`$ by bounded second moments, expanding $`X^2`$ and sending $`m\to\infty`$ yields $`\int_E X^2=o(1)`$ as required.

## 4. Removing the pair hypothesis

We detail this step since without (2) the formula for the number of pairs can fail. At each rational center $`z`$ let $`v_z`$ be the least eligible speed. Use the original election throughout. For $`A\subseteq V`$ write

```math
M_V(A)=\sum_{z:v_z\in A}2/(Nv_z).
```

The count $`X_A`$ of intervals won by these speeds at radius parameter $`K`$ satisfies

```math
\int X_A^2\ll_K M_V(A)
```

by [the weighted variance estimate](../fixed-height/scales.md), since its mean is $`K M_V(A)`$ and $`M_V(A)\le2`$.

On a grid $`g[1,CN]=\{gj:1\le j\le CN\}`$, with fixed $`C`$, the count is bounded by a constant depending only on $`K,C`$. Change time to $`gt`$ modulo one and use indices $`j`$ as speeds. Distinct centers near this time for denominators $`i,j\le CN`$ have distance at least $`1/(ij)`$. Two with $`i,j<N/(2K)`$ cannot occur since $`K(i+j)<N`$. All others are within $`2K^2/N^2`$ of the time and are spaced by at least $`1/(C^2N^2)`$. The change of time does not identify two different nearby original centers giving a hit, since different preimages are spaced by $`1/g`$ and each lies within $`K/(Ng)`$ of the original time.

On any sequence and for events $`E`$ of vanishing probability, pass to a subsequence on which $`\int_E X^2`$ tends to its upper limit. For each integer $`j`$ choose a union of at most $`j`$ grids of length $`jN`$ maximizing the number of members of $`V`$ it captures. Pass to a further subsequence so the proportions captured relative to $`N`$ converge for each $`j`$, to numbers $`a_j\uparrow a`$. For $`j_N\to\infty`$ sufficiently slow the selected union at $`j_N`$ captures $`(a+o(1))N`$ speeds. The remainder has $`o(N)`$ members on any grid of length $`O(N)`$, uniformly for each fixed implied constant. Indeed adjoining such a grid at $`j_N`$ would give an admissible choice at $`j_N+1`$, whose captured proportion also tends to $`a`$ if $`j_N`$ was chosen sufficiently slowly.

A fixed union at $`j`$ costs $`o_j(1)`$ on $`E`$ in the integral of the squared count. The additional speeds captured at $`j_N`$ outside it have proportion at most $`a-a_j+o(1)`$, by choosing $`j_N`$ slowly enough that the optimal proportion at $`2j_N`$ tends to $`a`$ and considering the union of the two choices. Thus their squared count costs $`O_K(a-a_j)+o(1)`$ even without the restriction to $`E`$.

On the remainder apply [the reduction to large pair heights](../scale-mass/README.md#2-reduction-to-large-reduced-ratios). Delete speeds of winning length $`o(1)`$ there to arrange (2). Their winning length in $`V`$ is no larger, so their original count has vanishing squared norm. The remaining count is dominated by the distinct-center count on this last list alone, and §3 gives a vanishing squared integral on $`E`$. The triangle inequality in $`L^2(E)`$ and then $`j\to\infty`$ complete the proof of (1).
