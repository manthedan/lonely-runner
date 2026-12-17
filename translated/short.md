# A bound at short heights without logarithmic losses

[Main results and proof index](README.md)

Fix $`C`$. Let $`V\subset[1,N^C]`$ consist of at most $`N`$ distinct integers. Use [the overlap and alignment conventions](../common-periods/gcd.md#1-estimates-for-the-far-count), arbitrary angle $`\vartheta`$, and any nonzero integer $`j`$ of magnitude at most $`N^{o(1)}`$ uniformly. Write

```math
h(v,w)=\frac{\max(v,w)}{(v,w)},\qquad \ell=\operatorname{lcm}(v,w).
```

The displacement $`k`$ of a contributing pair of lifted centers satisfies

```math
|k-\ell j\vartheta|\le2h(v,w)/N.
```

The overlap is aligned if for some rational $`r_*`$ we have $`\ell j r_*=k`$ and

```math
\max\{\operatorname{den}(v r_*),\operatorname{den}(w r_*)\}\le N^{1/20},
  \qquad
\max(v,w)|\vartheta-r_*|\le N^{-1+1/20}.
```

**Claim.** The contribution from unaligned pairs with $`h\le N/T`$ at this shift is $`O(T^{-1/1000})+O(N^{-10^{-6}/4})`$ uniformly for sufficiently large $`T\le N^{1/16000}`$. This holds even before merging centers. All implicit constants in the graph estimates are absolute. Uniformity in the angle is important.

For $`h<N^{1-1/16000}`$ use [the original short pair argument](../common-periods/returns.md#2-small-pair-height), which uses only the polynomial height bound, $`1\le |j|\le N^{o(1)}`$ and the displayed alignment convention. It gives $`O(N^{-10^{-6}/4})`$. Consider

```math
N/(2K)< h\le N/K,\qquad T\le K\le N^{1/16000}.
```

Make an ordered edge if an unaligned overlap occurs. We show there are fewer than $`N^2/K^{1+\kappa}`$ edges with $`\kappa=1/1000`$. The overlap per edge is then $`O(K/N^2)`$ by (G5)–(G6) of the cited overlap argument. Summing the geometric series $`K=T2^i`$ proves the claim.

## 1. Choosing two speed intervals

Take

```math
\nu=2.001,\qquad \xi=1-1/8000.
```

Split speeds into dyadic intervals $`[2^i,2^{i+1})`$, with $`n_i`$ speeds and $`x_i=n_i/N`$. For the two intervals $`i,l`$, let $`\rho`$ denote the density of our edge graph relative to these parts. Put

```math
B=2(N/K)^2\,2^{-|i-l|},\qquad Z_0=\rho^\nu n_i n_l.
```

On each edge $`vw/(v,w)^2\le B`$ by the upper bound on $`h`$ and the ratio of the speeds.

We use a version of [the gcd graph extraction](../common-periods/gcd.md#2-extracting-a-rectangle-of-reduced-fractions) within these speed intervals. Here are the precise inputs, stopping before any dyadic subdivision of fractions. For each nonempty graph the maximizing subgraph there has density $`\rho'`$, retained sizes $`n'_1,n'_2`$, and scales $`z_1,z_2\in\mathbb N`$. With $`Z=\operatorname{lcm}(z_1,z_2)`$ and $`F=(Z/z_1)(Z/z_2)`$ it satisfies

```math
(\rho')^\nu n'_1 n'_2 F^\xi\gg Z_0.
```

At least $`\rho'n'_1n'_2/2`$ edges have lowest-term representations

```math
v=z_1 r/s,\quad w=z_2 u/t,\quad s\mid z_1,\quad t\mid z_2,\qquad
\ell=Zru,\quad Frsut=vw/(v,w)^2\le B .\tag{1}
```

Indeed use (G10) with the actual initial density and sizes. The prime concentration calculation to produce good edges depends only on $`\nu,\xi`$ and the maximizing property. The same conclusions apply when both sides are copies of one list.

As in [the dyadic gcd bound](../scale-mass/README.md#1-a-weighted-gcd-graph-estimate-with-structure), the number of possible endpoints in the first part with $`rs\le R`$ is at most $`\sqrt2R`$. In fact $`r\le\sqrt{2R\,2^i/z_1}`$ and $`s\le\sqrt{R z_1/2^i}`$. The corresponding assertion holds in the second part. Discard endpoints with $`rs<c\rho'n'_1`$ or $`ut<c\rho'n'_2`$ for a sufficiently small absolute $`c>0`$. At least $`\rho'n'_1n'_2/4`$ good edges remain. By (1),

```math
F(\rho')^2 n'_1n'_2\ll B,\qquad
Z_0/B\ll(\rho')^{\nu-2} F^{\xi-1}\ll1.\tag{2}
```

The number of edges in the original part pair divided by $`N^2`$ equals

```math
(Z_0/B)^{1/\nu}
(2 K^{-2}2^{-|i-l|})^{1/\nu}
(x_i x_l)^{1-1/\nu}.
```

At every fixed difference of indices, the sum of the final factors is at most one by Cauchy and $`1-1/\nu>1/2`$. Thus pairs of parts with $`2^{|i-l|}>K`$ contribute $`O(K^{-3/\nu})`$ in total by (2). Those with $`Z_0/B<K^{-1/200}`$ contribute $`O(K^{-(2+1/200)/\nu})`$. Both exponents strictly exceed $`1+\kappa`$. Under the contrary edge count assumption and for sufficiently large $`K`$ we therefore have a part pair satisfying

```math
B\ge2N^2 K^{-3},\qquad Z_0/B\ge K^{-1/200}.\tag{3}
```

## 2. A single full box

By (2)–(3), $`F^{1/8000}\ll K^{1/200}`$, so $`F\le K^{48}`$ after increasing the absolute threshold on $`T`$. The good edges retained at the end of §1 number

```math
E'\gg\rho'n'_1n'_2\gg Z_0 F^{-\xi}\ge 2N^2 K^{-3-1/200-48}.
```

In particular $`E'\ge N^2 K^{-52}`$. They satisfy

```math
rs\le R_1=\frac{B}{c F\rho'n'_2},\qquad
ut\le R_2=\frac{B}{c F\rho'n'_1}
```

by the lower bounds on the opposite products. Thus we can use the whole box

```math
1\le r\le B_1=\sqrt{2R_1\,2^i/z_1},\qquad
1\le s\le S_1=\sqrt{R_1 z_1/2^i}
```

and the analogous bounds $`B_2,S_2`$ for $`u,t`$. Its density satisfies

```math
\frac{E'}{B_1 S_1 B_2 S_2}
  =\frac{E'}{2 R_1 R_2}
  \gg\frac{(\rho')^3(n'_1n'_2)^2 F^2}{B^2}
  \gg (Z_0/B)^2(\rho')^{3-2\nu}F^{2-2\xi}
  \gg K^{-1/100}.
```

We may take $`\delta=K^{-1/50}`$ as a lower bound. Thus no logarithmic loss in $`N`$ appears in the density.

The number of distinct first endpoints is at least $`\delta B_1 S_1`$ and also at least $`N K^{-52}`$. It is at most $`B_1\tau(z_1)`$ where $`\tau`$ counts divisors. By (1), $`s\le B`$ and hence $`z_1\le N^{C+3}`$. Use $`\tau(z_1)=N^{o(1)}`$, and repeat for the second side, to give

```math
S_1,S_2\le K^{1/50} N^{o(1)},\qquad
B_1,B_2\ge K^{-52} N^{1-o(1)}\ge N^{0.99}.
```

Some edge has endpoints of degree at least $`\delta B_2 S_2/4`$ and $`\delta B_1 S_1/4`$ respectively, since smaller degrees on either side account for at most $`E'/4`$ edges per side.

## 3. Alignment

Fix this first endpoint $`v=z_1 r/s`$. Its partners supply at least $`\delta B_2/4`$ different integers $`1\le u\le B_2`$ with

```math
\|u\alpha\|\le 2/K,\qquad \alpha=Z r j\vartheta,
```

because of (1) and the displacement bound. Take a reduced Dirichlet approximation $`p/q`$ to $`\alpha`$ with $`q\le Q=\lceil B_2\sqrt K\rceil`$ and $`|\alpha-p/q|\le1/(qQ)`$. In blocks of length at most $`q`$ the phases are within $`1/q`$ of a translate of distinct points on the $`1/q`$ grid by anchoring the error at the start of each block. Thus their number is bounded by

```math
O((B_2/q+1)(1+q/K))=O(B_2/q+1+B_2/\sqrt K).
```

Hence $`q\le K^{1/20}`$ for sufficiently large $`T`$. Put $`r_v^*=p/(q Z r j)`$. This gives

```math
\operatorname{den}(vr_v^*)\le q|j| F S_1\le K^{49} N^{o(1)}\le N^{1/20},
  \qquad |v(\vartheta-r_v^*)|\le 1/B_2\le N^{-1+1/20}.
```

For this edge $`\ell j r_v^*=up/q`$ and

```math
|k-\ell j r_v^*|\le 2/K+1/(q\sqrt K)<1/q.
```

Consequently $`k=\ell j r_v^*`$ exactly. Repeating from the second endpoint gives $`k=\ell j r_w^*`$ since only one integer $`k`$ can contribute. Thus $`r_v^*=r_w^*`$ witnesses alignment, which contradicts the definition of our edges. This proves the claim.
