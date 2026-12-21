# Testing a positive majorant against the original test

[Main results and proof index](README.md)

We prove [Theorem 2](README.md#2-fourier-energy). We follow [the large coefficient argument of Rectangles](../rectangles/energy.md), keeping track of the sizes of both the test and the majorant at one frequency band. This will give a cover whose cost reflects the fourth moment of the test itself.

## 1. Two Fourier coefficients

Write $`\alpha=R/Y\asymp_*P^{-A}`$ where $`A=1-\beta+2t`$. Take any current subset $`\mathcal U`$ of the rows and a nonnegative test $`f\le1`$ as in Theorem 2 using only the edges from $`\mathcal U`$. In particular $`\int f,\int f^2\lesssim\alpha`$. Let $`F`$ be the sum of nonnegative smooth bumps on $`\mathbb T`$ centered at these rows, of width $`P^{o(1)}/X`$ and bounded height, obtained by rescaling a fixed compactly supported function at least one around zero. Take also a weight $`w_0(m)`$ given by a sum of dyadic dilates of a fixed nonnegative smooth function supported in $`(0,\infty)`$, supported on $`m\asymp_* P`$ and at least one on the label range. Use

```math
M(y)=P^{-1-t}\sum_{m\ge1} w_0(m)\sum_{j=0}^{m-1} F((y+j)/m).
```

For each $`y`$ in a qualifying bin and each incoming edge $`(x,p,b)`$, the nearest preimage of $`y`$ under $`p`$ to $`x`$ lies in the plateau of that row bump if we take sufficiently large common slack in the width. This gives $`f\lesssim M`$ pointwise.

Spacing gives $`\int F,\int F^2\lesssim K/X`$. As in [Rectangles (4)](../rectangles/energy.md#1-a-majorant-by-images),

```math
\widehat M(n)=P^{-1-t}\sum_{m\ge1} m w_0(m)\widehat F(m n),\qquad
\|\widehat M\|_\infty\lesssim P^t\alpha,\qquad
\sum_n|\widehat M(n)|^2\lesssim\alpha. \tag{7}
```

Indeed the integral gives the supremum estimate, enough also at zero for the last bound since $`P^{2t}\alpha\lesssim1`$. Elsewhere apply Cauchy–Schwarz in $`m`$ and the divisor bound at $`mn`$, giving $`\lesssim P^{1-2t}K/X\asymp_*\alpha`$. Smoothness allows truncation to $`|n|\lesssim Y`$ with negligible error, say below $`P^{-50}`$ in absolute sum. Here and below each fixed power enlargement suffices by integration by parts, so a slowly decreasing power works uniformly in $`\mathcal U`$.

Fix $`\epsilon>0`$. Suppose the energy exceeds $`\alpha^3 P^{-\eta+\epsilon}`$. Passing to limits of exponents write $`E(f)\asymp_*\alpha^3 P^{-w}`$ with $`0\le w\le\eta-\epsilon`$, using Parseval and $`\|\widehat f\|_\infty\lesssim\alpha`$. With $`\widetilde f(y)=f(-y)`$, positivity gives

```math
E(f)=\int f(f*f*\widetilde f)\lesssim\int M(f*f*\widetilde f)
  \le\sum_n |\widehat M(n)|\,|\widehat f(n)|^3. \tag{8}
```

The term at zero is $`\lesssim P^t\alpha^4`$, smaller by a power since $`A-t\ge\eta`$. Take a set $`\mathcal H`$ of $`H\asymp_*P^h`$ positive frequencies in a dyadic range $`[V,2V)`$ carrying $`\gtrsim E(f)`$ in (8), with

```math
|\widehat f(n)|\asymp_*\alpha P^{-a},\qquad
|\widehat M(n)|\asymp_*\alpha P^{-b}.
```

Such bands suffice by conjugate symmetry and dyadic grouping, discarding coefficients smaller than $`P^{-40}`$ since $`Y\lesssim P^4`$. We have $`a\ge0,\ b\ge-t`$. The retained contribution, the fourth moment of $`f`$, and (7) give

```math
A+3a+b-w\le h\le\min(A+4a-w,A+2b). \tag{9}
```

In particular $`b\le a`$ and $`3a-b\le w`$, hence $`a\le w/2`$. Using the fourth moment of $`f`$ on the same band is what gives the first of these two comparisons.

## 2. Cost per removed row

For each $`n\in\mathcal H`$, (7) implies $`\gtrsim K P^{-t-b}`$ rows in $`\mathcal U`$ satisfy

```math
\|n x\|\lesssim1/P. \tag{10}
```

Indeed the trigonometric polynomial $`P^{-1-t}\sum_m m w_0(m)e^{-2\pi i m n u}`$ integrated against $`F(u)`$ has size $`\lesssim P^{1-t}`$ and is negligible outside $`\|nu\|\lesssim1/P`$ by Poisson summation. Use the bound $`\lesssim1/X`$ on each bump integral and $`n\lesssim Y`$ to pass to its center.

By grouping according to the number of hits retain $`\asymp_*K P^{-c}`$ rows, $`c\ge0`$, each satisfying (10) for $`\gtrsim G=H P^{-t-b+c}`$ frequencies. The inequalities persist on intervals of radius $`1/X`$ around these rows, with a common subpower enlargement. By (9),

```math
h-t-b+c\ \ge\ A-t-w+3a+c>0,\qquad t+b\le t+w/2<1.
```

Thus $`G`$ exceeds both $`1`$ and $`H/P`$ by a power.

Apply [Raw Center Tail, Theorem 1](../raw-center-tail/tail.md#1-statement) to the distinct speeds in $`\mathcal H`$ at this common radius. Outside a set of measure $`\lesssim (H/P)^2/G^3`$, every point of these intervals has $`\gtrsim G`$ hits at a single rational center. Indeed use the count left after removing one largest center, with threshold half the available common lower bound and arbitrarily small exponent losses. Relative to $`K P^{-c}/X`$ the exceptional measure has exponent at most

```math
A+t-1-h+3b-2c
  \le t-1+w-3a+2b-2c<0
```

by (9) and $`t+\eta<1`$.

Consequently $`\asymp_*K P^{-c}`$ rows have such a point in their intervals by spacing. The reduced denominator $`d`$ of a center there divides $`\gtrsim G`$ members of $`\mathcal H`$, so $`d\lesssim V/G`$ and only $`\lesssim H/G`$ such denominators occur by the divisor bound. Use all of them with a common width parameter $`U\lesssim Y/V`$ at resolution $`X`$, enough since a hit gives distance $`\lesssim1/(PV)`$ from the center and $`V\lesssim Y`$. This covers those rows at total cost

```math
\lesssim H Y/G^2
\asymp_* K P^{A-h+2b-2c}
  \le K P^{w-3a+b-2c+o(1)}
  \lesssim K P^{\eta-\epsilon-2c}. \tag{11}
```

## 3. Uniform deletion

Start with all rows. Whenever an admissible test violates the bound with slack $`P^\epsilon`$, delete the rows covered in §2. By (11) the cost per removed row is $`\lesssim P^{\eta-\epsilon}`$, uniformly over all such steps. Uniformity follows also by taking a worst step along a subsequence, since all dyadic parameters are polynomially bounded and the exponent comparisons are strict where needed. The procedure terminates since each step removes at least one row. Its aggregate cost is $`\lesssim K P^{\eta-\epsilon}`$ by disjointness. By Theorem 1 the number removed is less than $`K`$ by a power for each fixed $`\epsilon`$. Taking $`\epsilon`$ to zero sufficiently slowly proves (2) while deleting $`o(K)`$ rows. Finally $`E(f)=\int|f*f|^2\le E(|f|)`$ handles complex tests.
