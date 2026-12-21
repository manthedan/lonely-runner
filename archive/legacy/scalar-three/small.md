# Missing labels near zero

[Main results and proof index](README.md)

Use [the transversal inequality (1)](README.md#2-two-consequences-of-almost-coverage) with $`0\le F\le1`$ supported in $`[0,3]`$. We prove

```math
M=\int_0^h(1-F)\le \frac{11h}{5}T,\qquad
h=\frac1{17},\qquad T=\int_1^3 F. \tag{2}
```

## 1. A cutoff

For almost every $`0<x<h/3`$,

```math
F(x)+F(2x)+F(3x)\ge1.
```

Otherwise take $`1/4<z<(1-x)/3`$ in (1). Every term vanishes since $`z y+x<1`$ on the support. Integrating the assertion and using nonnegativity gives

```math
(1+1/2+1/3)\int_0^h F\ge h/3,
  \qquad M\le9h/11. \tag{3}
```

## 2. A logarithmic weight

Fix a point $`0<x<h`$ where (1) applies. On $`1/3<z<1-x`$ use the weight

```math
w(z)=\begin{cases}
  1/(2z),&z<1/2,\\
  1/z,&z\ge1/2.
\end{cases}
```

For $`0<y\le3`$ the sum of the costs is bounded by

```math
\sum_{d\ge1}\int_{1/3}^{1-x} w(z)1_{\{|zy-d|\le x\}}\,dz
\ \le\ L(x)\,1_{\{y>1\}},
  \qquad L(x)=\log\frac{1+x}{1-x}. \tag{4}
```

Indeed nothing contributes for $`y\le1`$, and $`d\ge3`$ never contributes. For $`1<y\le2`$ only $`d=1`$ can contribute and its full integral with $`1/z`$ is $`L(x)`$. For $`y\ge2+2x`$ the contribution of $`d=1`$ is at most $`L(x)/2`$ since $`zy\le1+x`$ then implies $`z\le1/2`$. The second contribution is at most $`L(x/2)\le L(x)/2`$ by convexity and $`L(0)=0`$.

It remains to check $`2<y<2+2x`$. The contribution at $`d=1`$ is at most

```math
L(x)/2+\tfrac12\log(1+x)
```

by allowing the extra half weight for $`1\le zy\le1+x`$. At $`d=2`$ we have $`zy\le y(1-x)<2`$ and hence cost at most $`\log(2/(2-x))`$. The sum is at most $`L(x)`$ since $`4(1-x)\le(2-x)^2`$. This proves (4).

## 3. Two cases

If $`M=0`$ we are done. Suppose first that $`F(x)+F(2x)\ge1`$ almost everywhere on $`(0,h/2)`$. As in §1, $`M\le2h/3`$. Choose a point $`x\in(0,h)`$ with $`F(x)<1`$ where (1) applies. Integrate (1) over $`1/2<z<1-x`$ with weight $`1/z`$. By (4),

```math
T\ge\frac{x}{L(x)}\log(2(1-x))>\frac{10}{33}.
```

This yields (2).

In the other case choose $`x\in(0,h/2)`$ with $`F(x)+F(2x)<1`$ where (1) applies. We may use both $`k=1`$ and $`k=2`$. Integrate over $`1/3<z<1-x`$ with the full weight $`w`$. By (4),

```math
T\ge\frac{x}{L(x)}\log(\sqrt6(1-x))>\frac{45}{121}.
```

Now (3) yields (2).

For the numerical bounds, $`x/L(x)\ge(1-x^2)/2`$ follows by integrating the derivative of $`L`$. Use $`\log u\ge 2(u-1)/(u+1)`$ for $`u\ge1`$, also by differentiation. For $`u`$ one may use $`32/17`$ and $`(12/5)(33/34)`$ respectively, since $`12/5<\sqrt6`$. The [checker](check_prices.py) verifies the resulting rational comparisons.
