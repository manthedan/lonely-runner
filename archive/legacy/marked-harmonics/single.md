# One central term

[Expansion](expansion.md) · [Grid comparison](grid.md)

We use the diagonal of [Expansion §1](expansion.md#1-the-residual-term), its scaled labels $`w_i`$, lengths $`L_i`$, multiplier scales $`M_i`$ and central terms (7)–(8). For a permutation $`i,j,k`$ put

```math
U=Z_i R_j R_k,\qquad
\Lambda=\max(|Z_i|,|R_j|,|R_k|).
```

Work with the separate weights in the tensor average. We seek a power saving in the absolute value of the normalized signed integral of $`U`$.

## 1. High levels

For each fixed $`\beta>0`$ the absolute integral of $`U`$ over $`\Lambda\ge N^\beta`$ is power saving relative to $`H/N`$. In detail we have

```math
\int |R_j|^3+\int |R_j|\,|Z_i|^2
  \lesssim H/N,
\tag{9}
```

and likewise with $`k`$ in place of $`j`$.
 Use [Product Residuals (5)](../product-residuals/reduction.md#2-central-envelopes-and-single-rows) for the cube and [the residue average with the origin deleted](../wiener-cubics/mixed.md#2-a-residue-sum-with-the-origin-removed) for the other term. The latter computation uses arbitrary ratios $`w_j/(L_i M_i)`$ and applies unchanged, since a zero difference $`w_j a/q-n=0`$ for a unit $`a`$ requires $`q\mid w_j`$. This difference is deleted within (7), and its omitted part outside (7) costs a power by the Poisson tail or the upper bound $`M_j \nu_{j,q}`$ when the denominator cutoff fails. The average (3) there over the numerators and real offset is thus $`\lesssim q`$ per denominator. The bound (8) and $`q\nu_{i,q}\le L_i/N`$ give (9).

If there were a contribution $`\gtrsim H/N`$, select dyadic levels $`B,A_j,A_k`$ of $`|Z_i|,|R_j|,|R_k|`$ on a set of measure $`m`$ with $`m B A_j A_k\gtrsim H/N`$ and maximum at least $`N^\beta/2`$. As in [Axial Counts §2](../axial-counts/products.md#2-matching-the-scales), (9) gives

```math
B\lesssim\min(A_j,A_k),\quad
A_j^2\lesssim B A_k,\quad A_k^2\lesssim B A_j.
```

Hence all levels are $`\asymp_* B`$. We have $`m\gtrsim H/(N B^3)`$. Poisson summation gives $`\gtrsim N B/H`$ hits of width $`\lesssim1/H`$ on each list, in role $`i`$ at a single center and in the other roles surviving the removal of a largest center. Indeed each term is $`\lesssim H/N`$, one can discard tails over subpower enlargements by the usual diagonal in the derivative order, and in a residual any center accounting for half the contributing hits would already have been removed in (7).
 Now apply [Unequal angular parameters (5)](angles.md#2-high-counts) with a common multiplier length $`H`$ divided by an appropriate subpower and $`B`$ reduced correspondingly. It gives the forbidden common progression. This proves the high-level estimate.

## 2. Ordinary central list

Suppose $`i`$ is ordinary. We claim that the full absolute integral is power saving relative to $`H/N`$. Otherwise, by §1 and dyadic selection all three factors have size $`\asymp_*1`$ on a set of measure $`\gtrsim H/N`$, using also the individual square bounds. This is impossible as in [Cut Harmonics, Residual §3](../cut-harmonics/residual.md#3-a-bounded-central-term-and-a-residual). We include the details.

The $`Z_i`$ term supplies assigned denominators $`q`$ with

```math
M_i\nu_{i,q}\gtrsim1,\quad q\lesssim(L_i/N)H,\qquad
|\theta|\lesssim1/(L_i H)
```

by (8). There are $`\lesssim H`$ such denominators by the divisor bound. They give cost $`\lesssim H/N`$ and each contributes at most $`\lesssim1/N`$ measure. In particular the radial upper bound also implies $`q\asymp_* (L_i/N)H`$ after restricting to an appropriate dyadic band. By [Rational Products, Ordinary §1](../rational-products/ordinary.md#1-a-common-geometry) applied to role $`j`$, there is a fixed $`g\asymp_* L_i/N`$ dividing $`q`$ over a subset of measure $`\gtrsim H/N`$. To check this use, assign actual offsets in a common dyadic range as in its (7), at a cost of only logarithmic factors. The scale $`P`$ there is $`H`$, the transformed lists are our present lists, and the multiplier $`l`$ there is one. The cited step needs only a single large residual and the stated assignment cost.
Thus for $`\gtrsim H`$ distinct $`q`$ divisible by $`g`$ there are $`\gtrsim N/H`$ labels of the central list divisible by $`q`$. Each label is used only subpower many times. This violates ordinariness.

## 3. Selecting a grid band

There remains $`Z_3 R_1 R_2`$ in case G. Write $`h=L_3/N=h_3`$. Suppose the **signed** integral has magnitude $`\gtrsim H/N`$. Select dyadic ranges of $`q`$ and $`M_3\nu_{3,q}`$ on which this lower bound holds for the integral, still with every reduced numerator and the entire real interval of (7) for each denominator. Nonzero masses have a polynomial lower bound. We have

```math
M_3\nu_{3,q}\asymp_*1,\qquad
q\asymp_* h H.
\tag{10}
```

Indeed if the mass parameter is smaller by a power than one, apply (8) and Cauchy to the other factors. In general we may limit attention to offsets $`|\theta|\lesssim1/(L_3 M_3)`$ by (8), since larger offsets outside a suitable subpower enlargement cost a negligible total integral. The denominator count is $`\lesssim H/(M_3\nu_{3,q})`$, with common dyadic values in this expression, and $`q\lesssim h H/(M_3\nu_{3,q})`$. Thus a larger mass parameter or a smaller denominator by a fixed power from (10) gives arcs of measure power saving relative to $`H/N`$. This is impossible by §1 applied with $`\beta`$ small compared to the saving, bounding all three factors by $`N^\beta`$ outside the high part. This proves (10).

Let $`g`$ be the grid step in hypothesis G, so the third labels lie in $`g[1,N^{1+o(1)}]`$. Write

```math
g_q=(q,g).
```

We have

```math
g_q\asymp_*g\asymp_* h.
\tag{11}
```

Indeed each $`q`$ has $`\gtrsim N/H`$ multiples in the third list, hence $`q/g_q\lesssim H`$ from the length of the grid. This gives $`g_q\gtrsim h`$. The inequalities $`g_q\le g\lesssim h`$ follow since the third list has size $`\gtrsim N`$, using the square bound with that size or the following direct count.
 At least $`\gtrsim H`$ denominators contribute by the measure test above, and a label is used by only subpower many denominators.

Use a smooth bump in $`w=L_3 M_3\theta`$ equal to one up to the subpower enlargement already chosen and supported up to twice that size. We may choose it with fixed derivatives bounded. Including this bump in $`Z_3`$ makes negligible error. For each $`q`$ the resulting function $`Z_q(w)`$ is independent of the reduced numerator and has all fixed derivatives $`\lesssim1`$ from (10), or directly by differentiating the smooth row. We have reduced to a family of arcs $`\mathcal A`$ of total measure $`\lesssim H/N`$, of radii $`\lesssim1/(L_3 M_3)`$ independent of the numerator, on which

```math
\left|\sum_{q}\sum_{a\in\mathcal U_q}\int
Z_q(w)R_1\!\left(\frac aq+\frac w{L_3 M_3}\right)
R_2\!\left(\frac aq+\frac w{L_3 M_3}\right)
  \frac{dw}{L_3 M_3}\right|
\gtrsim H/N.
\tag{12}
```

Here $`\mathcal U_q`$ denotes the units. The [grid argument](grid.md) rules out this lower bound.
