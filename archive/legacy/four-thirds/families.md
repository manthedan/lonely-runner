# Weighting the rational assignments

[Main results and proof index](README.md)

We extend the [two applications of the path count](../below-four/paths.md), using its notation and equation numbers. The key point is to charge each proposed rational approximation in proportion to the number of paths assigning it. This avoids any cost for choosing among many approximations to the same angle.

## 1. Extraction

Let $`0<c<1`$, $`\xi>0`$, $`N\ge P^{4-c+\xi}`$ and $`0<\epsilon<\min(.0001,\xi/100)`$. With these parameters the entire **extraction** in [Two passes, §1](../below-four/paths.md#1-statement) holds. In particular from a failure of power saving we get the original angular level $`H^{-p+o(1)}`$, a dyadic multiplier gcd $`G`$, and a family of rational windows in a dyadic offset band $`U_*`$ satisfying

```math
\sum_q q U_*\lesssim h H^{1+p}/Q
  \qquad\text{or}\qquad
\sum_q q U_*/G^2\lesssim h H/Q. \tag{A}
```

The conclusion that this is impossible for smooth multipliers requires a separate analytic argument.

Use §§2–3 of Two passes. All the length and rank estimates there still apply. In particular the exponent gap for $`X^2/Z`$ and the gap for the rank-three bound are both at least $`1-c>0`$. We will supply the [ambiguity lemma](../below-four/ambiguity.md) with the new exponent margin

```math
\eta_0=1-c.
```

The rest of §§4–5 of Two passes will then apply without any change.

Suppose we are on ambiguous cells, so each selected cell has at least two different reduced fractions satisfying (1) of Two passes at some points of the cell. Keep the notation $`d_*,v`$ for the limiting exponents of $`D_*`$ and $`YM`$. The [spacing calculation](../below-four/ambiguity.md#1-spacing) shows that these exponents are finite, and every assignment used by a retained path pair satisfies

```math
H^{v-d_*-o(1)}\le qU\lesssim H^d,\qquad
v\ge6-c-\rho-z,\qquad v-d_*\ge3-c+2z. \tag{B}
```

We have used $`\log_H P\ge1`$ and $`\epsilon<\xi/100`$. Here

```math
\begin{gathered}
d=b+2jw-S,\qquad
d\le E_j+b+jw-y-z-\rho,\qquad E_j=(3-j)(p-b)+b,\\
b\le p,\quad p\le1-z,\quad w\le 1-z-b,\quad
d\le 2+p-y-z-\rho,\quad k\ge3p-y-z-\rho,
\end{gathered}
```

where $`K=H^{k+o(1)}`$ counts angle cells up to subpower factors. In particular

```math
g_0=d+d_*-v\ge0,\qquad g_0\le d-3+c-2z. \tag{C}
```

We will retain at least $`K W H^{-o(1)}`$ weight of ordered pairs in the notation of Two passes. At both ends their assignments will use bands from a family $`\mathcal F`$ satisfying

```math
\sum_{(q,U_0)\in\mathcal F}qU_0
  \lesssim H^{(k+v-\eta_0)/2}. \tag{D}
```

The band $`(q,U_0)`$ records $`U_0\le U<2U_0`$ and the reduced denominator. By the same spacing calculation, any two families satisfying (D) have at most $`H^{k-\eta_0+o(1)}`$ cells meeting distinct rational points from their union, with the two indicated offset bounds.

## 2. The determinant box

Use (10)–(11) of [the previous ambiguity proof](../below-four/ambiguity.md#2-choices-at-one-end-for-a-fixed-opposite-copy). At a fixed copy the determinant and associated integer lie in the box

```math
0<|\Delta|\lesssim H^{d-b},\qquad
|\Delta s_i-n_i|\lesssim H^{d-v}.
```

The number of determinants is $`\lesssim H^{g_0}`$. Indeed in rank two the area estimate gives exponent $`2d-v-b\le g_0`$ since $`d\le d_*`$. In rank one, dividing by the multiplicity $`m`$ of a primitive pair gives $`qU\lesssim H^d/m`$ by the argument there, so $`m\lesssim H^{g_0}`$ by (B). Thus for a fixed copy the number of possible bands at the opposite end is

```math
\lesssim H^{b+g_0} \tag{E}
```

by $`q_{\mathrm{opp}}\mid b_{\mathrm{opp}}\Delta`$, divisor counting and the logarithmic number of offset ranges. Each ordered pair with a given band $`(q,U_0)`$ at one end has weight

```math
\lesssim WH^d/(KqU_0). \tag{F}
```

If $`2d-v-b<0`$, proceed as in the rank-one rerun of [the previous proof](../below-four/ambiguity.md#3-weighted-families). The box has rank at most one at every copy, so each copy has a unique assigned rational. Use the additional starting coprimality condition, retaining any previously prescribed condition. All assignments are unchanged, as the enlarged box still has rank at most one. Thus at a fixed terminal copy there are at most $`H^{b+o(1)}`$ possible starting bands. Taking a witness start per band and using (F) and the weight lower bound at that start gives

```math
\sum_{(q,U_0)\in\mathcal F}qU_0
  \lesssim H^{d+b}.
```

Every terminal band occurs at some start as well. This gives (D) since

```math
k+v-2(d+b)\ge 2+p+y-c-2b\ge1-c.
```

In the remaining case $`2d-v-b\ge0`$ we necessarily have $`j=2`$. Indeed if $`j=3`$ then $`E_j+b+jw=2b+3w\le 2+w\le 5/2`$ by $`w\le p/2`$. Hence $`2d-v-b\le c-1`$. For $`j\ge4`$ we have $`E_j+b+jw\le 2b+1-z`$, giving $`2d-v-b\le 3b-4+c\le c-1`$. When $`j=2`$,

```math
d\le p+2-b-y-3z-\rho,\qquad g_0\le p-1+c-b
```

by $`w\le1-z-b`$ and (C). In particular

```math
k+v-2(d+b+g_0)\ge 4-p-3c\ge 3(1-c). \tag{G}
```

## 3. Weights of individual assignments

For each cell $`i`$ and each rational point $`r`$ assigned there let $`m_i(r)`$ be the sum of incident weights using that rational at $`i`$, divided by $`W`$. Include all copies at the cell and count both end positions. Put $`m_i(r)=0`$ when absent. For one band $`F=(q,U_0)`$ set

```math
M_F=\max_{i,r\text{ in band } F}m_i(r).
```

Here the offset refers to the representative of cell $`i`$. We use just the bands actually occurring among the retained pairs. We claim

```math
\sum_F qU_0 M_F\lesssim H^{d+b+g_0}. \tag{H}
```

Indeed choose one maximizing cell and rational for each band. Each incident pair counted there contributes at most a subpower multiple of $`H^d/K`$ to the left side by (F). For each fixed opposite copy there are at most $`H^{b+g_0+o(1)}`$ possible bands by (E), and for any one band at most subpower many other copies at its single maximizing cell. Sum over the $`K H^{o(1)}`$ opposite copies and the two orientations to obtain (H).

Now count collisions with their weights. Two bands $`(q,U_0),(q',U'_0)`$ give $`O(qq'U_0U'_0/(YM))`$ ordered incidences of a cell with two **distinct** rational points in their windows. This counts all pairs of fractions with multiplicity, as in the proof by nonzero differences and the length of the shorter window in [the spacing calculation](../below-four/ambiguity.md#1-spacing). Therefore

```math
\sum_i\sum_{r\ne r'}m_i(r)m_i(r')
  \ll\frac1{YM}\left(\sum_F qU_0 M_F\right)^2
  \lesssim H^{k-3(1-c)} \tag{I}
```

by (G)–(H).

To pass to actual assignments write $`m_i=\sum_r m_i(r)`$. Discard cells of mass less than a sufficiently small subpower threshold $`\tau=H^{-o(1)}`$, so the sum of discarded masses is less than a quarter of the retained pair weight divided by $`W`$. This is possible by the total weight lower bound. At all other cells keep just the most heavily weighted rational. The lost mass there is at most

```math
m_i-\max_r m_i(r)\le
  \tau^{-1}\sum_{r\ne r'}m_i(r)m_i(r').
```

Where even the maximum is below $`\tau/2`$, discard the entire cell, at most doubling this cost. By (I) the total additional loss is negligible. Delete pairs affected at either end. The remaining pairs have the required weight, and all their bands satisfy $`M_F\ge\tau/2`$. Hence (H) and (G) give (D). This proves the lemma and the extraction (A).
