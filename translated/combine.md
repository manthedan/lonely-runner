# Global correlation estimates

[Main results and proof index](README.md)

Use the setting of [the progression estimate](grid.md), allowing any set $`V`$ of at most $`N`$ distinct positive integer speeds. There is no progression hypothesis here. Write $`P_{d,c}`$ for the average over shifts $`t\mapsto t+m\vartheta`$ with $`0\le m<H`$, $`m\equiv c\bmod d`$, and put

```math
C_V(t)=\sum_{v\in V}I_v(t),\qquad
B_{vw}=\int P_{d,c}I_v(t)\,P_{d,c}I_w(t)\,dt.
```

Thus $`B_{vw}=\mathbb E_j\int I_v(t)I_w(t+j\vartheta)\,dt`$ for $`j=m'-m`$ with independent $`m,m'`$ as in that estimate.

In addition to the mask hypotheses there, assume that at each rational center modulo one the sum of the masks of all its labels is at most one. For instance, take the original winning masks from $`V`$ or any larger list. Indeed, at numerator $`u\bmod v`$ a smaller speed $`v'`$ shares the center precisely when $`v/\gcd(v,v')`$ divides $`u`$. Keeping the least speed thus supplies the required monotonicity.

## 1. Heights bounded below by a fixed multiple of $`N`$

For every fixed $`\eta>0`$, we have

```math
\sum_{v,w:\ h(v,w)\ge\eta N}(B_{vw}-\mu_v\mu_w)_+=o(1),\qquad
h(v,w)=\max(v,w)/(v,w).\tag{1}
```

There is no upper bound on the speeds. We use just $`H,Y\to\infty`$, the far condition [Grid (1)](grid.md) and fixed $`d`$.

At $`h>TN`$ for $`T`$ sufficiently large and fixed the result with arbitrarily small limit superior follows from [the displaced pair estimate](../index-colors/shifts.md), valid for every displacement, by averaging and convexity. Suppose now that (1) fails. Fix a suitable $`T`$ and pass to a subsequence. In the remaining range $`\eta N\le h\le TN`$ there are $`\gg N^2`$ edges with

```math
B_{vw}-\mu_v\mu_w\gg N^{-2},\tag{2}
```

since each pair costs $`O_\eta(N^{-2})`$ by [the raw overlap bound (G6)](../common-periods/gcd.md#the-overlap-at-a-fixed-shift). Treat the edges as a bipartite graph on two copies of the list.

Use the dyadic speed ranges and maximizing subgraph of [Short §1](short.md#1-choosing-two-speed-intervals) with the product bound

```math
B=2T^2N^2\,2^{-|i-l|}
```

on the ranges $`[2^i,2^{i+1})`$ and $`[2^l,2^{l+1})`$. Its graph estimates hold here without a speed bound. They use only the finite prime support and the maximizing property. With the notation there, the edge count on this pair of ranges divided by $`N^2`$ is at most

```math
O_T(2^{-|i-l|/\nu})(x_i x_l)^{1-1/\nu}.
```

Since $`1-1/\nu>1/2`$ and $`\sum_i x_i\le1`$, the sum over pairs with $`\min(x_i,x_l)<\delta`$ is $`O_T(\delta^{1/2-1/\nu})`$ by Cauchy at each fixed difference. Take $`\delta`$ sufficiently small. Only boundedly many range pairs remain, so on one of them the edge count is $`\gg N^2`$.

Consequently $`Z_0\gg N^2`$ on this range pair, and Short (2) gives $`F\ll1`$ and $`\rho'\gg1`$. The initial maximizing lower bound then gives $`n'_1,n'_2\gg N`$. The retained good edges number $`\gg N^2`$. On each of them

```math
v=z_1 r/s,\quad w=z_2 u/t,\qquad
s\mid z_1,\quad t\mid z_2,\quad rs\asymp N,\quad ut\asymp N,
```

using the lower bounds after discarding low products and $`Frsut\le B`$. By the speed intervals,

```math
s\asymp D_1=(Nz_1/2^i)^{1/2},\quad
t\asymp D_2=(Nz_2/2^l)^{1/2}.
```

If $`D_1`$ is unbounded, pass to a subsequence with $`D_1\to\infty`$ and take the set of left endpoints of these edges. Their total masked mass tends to zero. Here is the [Scale mass §2](../scale-mass/README.md#2-reduction-to-large-reduced-ratios) argument in the present notation. For fixed $`r\ll N/D_1`$ all centers have form $`m/(z_1r)`$ with $`m`$ divisible by some allowed $`s\asymp D_1`$ dividing $`z_1`$. The density of such $`m`$ in a full period is at most the natural density of integers having a divisor in this fixed-factor dyadic range, which tends to zero by the elementary divisor argument there. The total weight per center is at most one and each interval length is $`O(D_1/(Nz_1r))`$. Summing first over centers and then over $`r`$ proves the claim.

The count on these endpoints has $`L^2`$ norm $`o(1)`$ by [the weighted variance estimate](../fixed-height/scales.md) with maximal center weight one. Its hypotheses hold since the weights and radii at each reduced denominator are the same for every reduced numerator and the radii are at most half the spacing. The count on the whole list has bounded $`L^2`$ norm by the same estimate. Since $`P_{d,c}`$ contracts $`L^2`$, Cauchy bounds the sum of $`B_{vw}`$ over the retained edges by $`o(1)`$, contradicting (2). The other side obeys the same argument.

Thus both $`D_1,D_2`$ remain bounded. Pigeonholing $`s,t`$ leaves $`\gg N^2`$ edges. Let $`g=\gcd(z_1/s,z_2/t)`$. Since

```math
\frac{z_1}{(z_1,z_2)},\ \frac{z_2}{(z_1,z_2)}\le F,
```

both $`(z_1/s)/g`$ and $`(z_2/t)/g`$ are bounded by $`F\max(s,t)`$, by reducing the ratio. As $`r,u\ll N`$, both endpoint sets lie in $`g[CN]`$ for a fixed $`C`$. Apply [Grid (2)](grid.md) to their union with the original masks. This contradicts (2), proving (1).

## 2. Omitting aligned overlaps

Now assume also $`V\subset[1,N^{C_0}]`$ with $`C_0`$ fixed and $`H=N^{o(1)}`$. For $`j\ne0`$ omit [the aligned center pairs](short.md) in the integrals defining $`B_{vw}`$, leaving the $`j=0`$ term unchanged, and call the resulting quantity $`B^\circ_{vw}`$. Then

```math
\sum_{v,w}(B^\circ_{vw}-\mu_v\mu_w)_+=o(1).\tag{3}
```

In fact, for $`h\ge N/T`$ use (1) with $`\eta=1/T`$. For $`h<N/T`$ the nonzero shifts cost $`O(T^{-1/1000})+o(1)`$ even with all masks set to one by [the short-height estimate](short.md). The $`j=0`$ term over all pairs costs $`O_d(1/H)`$ by the bounded second moment of the masked count. Send $`N`$ to infinity and then $`T`$ to infinity.

In particular the variance satisfies

```math
\operatorname{Var}(P_{d,c}C_V)
  \le \sum_{v,w}(B_{vw}-B^\circ_{vw})+o(1).
```

For every fixed $`\eta>0`$ the sum on the right can be restricted to $`h<\eta N`$ by using (1) directly on the complementary pairs.

For winning masks within $`V`$ itself the count $`C_V`$ dominates the indicator of any hit. If the stated alignment contribution tends to zero for every fixed modulus and residue, the majorization estimate [Transfer (6)](../common-periods/transfer.md#3-what-is-required-of-the-far-rows) follows for a sufficiently slowly growing parameter $`A`$. Indeed, by a diagonal choice take $`A\to\infty`$ so that for any prescribed fixed $`F\ge1000`$ we have $`H\ge A^{2F}`$ and the variance is at most $`A^{-2F}`$ for all $`d\le A^{F/1000}`$ and all residues. Chebyshev's inequality at threshold $`A^{-F/100}`$ and a union bound over these classes give the desired result with mean $`\sum_v\mu_v\le 2|V|/N`$, since the class sizes are $`H/d+O(1)`$. This is a conditional implication about the far rows only.
