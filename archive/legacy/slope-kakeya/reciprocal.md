# Removing the scalar from a small sumset

[Main results and proof index](README.md)

For sets in a rational vector space use $`c\cdot A=\{ca:a\in A\}`$ for dilation and $`kA=A+\cdots+A`$ for repeated sumsets with $`k`$ summands, $`0A=\{0\}`$. As in [the local construction](adjacent.md), $`\lesssim`$ suppresses $`X^{o(1)}`$ factors and $`\asymp`$ allows these in both directions.

## 1. The statement

Take fixed $`0<\delta<1/100`$ and put $`Y=X^\delta`$. Suppose $`|A|,|B|\asymp X^2`$ and $`|A-A|,|B-B|\lesssim X^2`$. Suppose also that for one nonzero integer $`D`$, and distinct integers $`n\in\mathcal S`$ different from $`0,D`$, we have

```math
\begin{gathered}
|\mathcal S|\gtrsim Y,\qquad |D|,\ |n|\lesssim Y^{40},\\
|A+\gamma_n\cdot B|\lesssim X^2Y^{21},
  \qquad \gamma_n=n/(D-n).
\end{gathered}
```

Then

```math
|A-B|\lesssim X^2Y^{C} \tag{1}
```

for an absolute constant $`C`$. In particular, by taking $`\delta`$ sufficiently slowly to zero in an application, the factor $`Y^C`$ costs only a subpower. The numerical powers $`40,21`$ can be replaced by any fixed constants with corresponding changes to $`C`$.

## 2. A reciprocal-sum bound

Fix $`k\ge2`$. Let $`f`$ be a nonconstant polynomial with integer coefficients of bounded degree and coefficient heights $`Y^{O(1)}`$, nonvanishing on $`\mathcal S`$. For fixed rational $`s`$ the number of tuples satisfying

```math
\sum_{i=1}^k 1/f(n_i)=s,\qquad n_i\in\mathcal S
```

is at most $`|\mathcal S|^{k/2}Y^{o(1)}`$. The notation $`Y^{o(1)}`$ here is equivalent to $`X^{o(1)}`$ at fixed $`\delta`$.

If a tuple exists, the reduced denominator $`P`$ of $`s`$ is at most $`Y^{O(1)}`$, taking $`P=1`$ for zero. With $`N_i=|f(n_i)|`$, clearing denominators gives

```math
N_i\mid P\prod_{j\ne i}N_j.
```

It follows that there exist $`d_i\mid P`$, $`d_i\mid N_i`$ and positive integers $`h_{ij}=h_{ji}`$ for $`i\ne j`$ such that

```math
(N_i/d_i)^2=\prod_{j\ne i} h_{ij}. \tag{2}
```

Indeed at each prime reduce the largest valuation down to the sum of the others if it exceeds that sum, putting the removed power in the corresponding $`d_i`$. Double the resulting valuations. They now have even sum and none exceeds half that sum. Arrange that many tokens of each type in consecutive blocks on a circle, and join opposite tokens. Every pair has distinct types. Assign one copy of this prime to the $`h_{ij}`$ of the corresponding pair of types.

There are $`Y^{o(1)}`$ choices of the $`d_i`$ by the divisor bound. For fixed choices, each vertex $`i`$ allows at most $`|\mathcal S|Y^{o(1)}`$ tuples of incident edge variables, again by the divisor bound in (2). The number of edge assignments is at most the product of the square roots of these bounds. Indeed write it as the sum over all edge variables of the product of the vertex indicators. Sum out one edge at a time using Cauchy–Schwarz on the two factors containing it, replacing each by its square norm in that variable. The final product consists of the full square norms. Finally each $`N_i`$ has at most $`2\deg f`$ preimages. This proves the bound.

We also use the same conclusion for $`\sum 1/(n_i+\alpha)`$, where $`\alpha`$ is algebraic of bounded degree and polynomial height in $`Y`$, avoiding all $`-n_i`$. Let $`F`$ be its primitive integral minimal polynomial, of degree $`l`$ and leading coefficient $`a_l`$. In the basis of powers of $`\alpha`$, the coefficient of $`\alpha^{l-1}`$ in $`1/(n+\alpha)`$ is $`-a_l/F(-n)`$. Indeed use

```math
\frac1{n+\alpha}
  =-\frac1{F(-n)}
  \left.\frac{F(t)-F(-n)}{t+n}\right|_{t=\alpha}.
```

The fixed sum therefore fixes the rational sum for $`f(n)=F(-n)`$.

## 3. Recovering a scalar from the ratios

Fix $`n_0\in\mathcal S`$, put $`t=\gamma_{n_0}`$ and $`r_n=\gamma_n/t`$. We show that $`t`$ is obtainable from the $`r_n`$ and $`1`$ by a bounded number of rational field operations, independently of $`\delta`$ and the size of $`\mathcal S`$.

Take $`k=100`$. For all ordered pairs of $`k`$-tuples $`(n_i),(m_i)`$ with the same ordinary sum, form the rational functions

```math
\sum_{i=1}^k \frac{1}{1+T r_{n_i}}
  -\sum_{i=1}^k\frac{1}{1+T r_{m_i}}. \tag{3}
```

They vanish at $`T=t`$, since $`1/(1+\gamma_n)=1-n/D`$. At least one is not identically zero. Indeed there are at most $`Y^{40+o(1)}`$ possible sums and $`\gtrsim Y^k`$ tuples. Thus two tuples of equal sum have different multisets, and the distinct simple poles corresponding to their differing entries prevent the identity.

Clear the denominators in (3). The polynomials have bounded degree and coefficients of rational height $`Y^{O(1)}`$. Take their monic greatest common divisor, starting from a nonzero one. At each step one needs another polynomial only if it decreases the degree. Hence a bounded number of polynomials suffices, and the Euclidean algorithm computes the coefficients using a bounded number of field operations. Remove all roots $`0`$ and $`-1/r_n`$ from this divisor by division, including multiplicities. These divisions also need boundedly many operations. Selecting the inputs to the operations may depend on the family, with no need to bound the number of candidates inspected.

Suppose a root $`t'\ne t`$ remains. It has bounded algebraic degree and polynomial height in $`Y`$. Put $`\lambda=t'/t`$, so $`\lambda\notin\{0,1\}`$. Then

```math
\frac1{1+t'r_n}
  =\frac{D-n}{D+(\lambda-1)n}
```

is a nonconstant affine function of $`1/(n+\alpha)`$ for $`\alpha=D/(\lambda-1)`$, with no denominator zero on $`\mathcal S`$. This $`\alpha`$ also has bounded algebraic degree and polynomial height. For example substitute $`T=t(1+D/z)`$ in the polynomial and clear denominators. The resulting nonzero polynomial in $`z`$ has bounded degree and coefficients of size $`Y^{O(1)}`$. Its primitive irreducible factors have the same bounds by the leading coefficient divisibility and the elementary root bound.

Now (3) at $`t'`$ shows that the sum of $`1/(n_i+\alpha)`$ depends only on the ordinary sum of the $`n_i`$. Section 2 gives

```math
|\mathcal S|^k\le Y^{40+o(1)}|\mathcal S|^{k/2},
```

impossible since $`k/2>40`$. Thus $`t`$ is the unique remaining root. The coefficient of next-to-leading order in the monic divisor, divided by minus its degree, gives $`t`$ as claimed.

## 4. Passing to sumsets

We include the additive estimates. For finite nonempty sets

```math
|A-C|\le |A-B|\,|B-C|/|B| \tag{4}
```

by representing each difference once and inserting an arbitrary element of $`B`$ between its two endpoints. Also, if $`|A+S|\le L |A|`$ then

```math
|kS-lS|\le L^{k+l}|A|,\qquad k,l\ge0. \tag{5}
```

For this, take nonempty $`A'\subset A`$ minimizing $`L'=|A'+S|/|A'|`$. For any finite set $`C`$,

```math
|A'+S+C|\le L'|A'+C|.
```

Insert the translates by $`c\in C`$ in order. If $`E\subset A'`$ consists of those elements whose translates by the next $`c`$ are already covered in $`A'+C`$, then $`E+S+c`$ is already covered on the left. The increment there is at most $`|A'+S|-|E+S|\le L'(|A'|-|E|)`$. Summing proves the assertion. Iterate to estimate $`|A'+kS|`$ and use (4) with intermediate set $`-A'`$ for (5). Finally $`|A+S|\le L|A|`$ implies that $`S`$ is contained in at most $`L`$ translates of $`A-A`$, by taking a maximal family of disjoint translates of $`A`$ by elements of $`S`$.

Call a rational $`r`$ admissible here if $`|A-r\cdot A|\lesssim X^2Y^{O(1)}`$ with an absolute exponent. Clearly $`0,1`$ qualify. By (4) with intermediate set $`-\gamma_n\cdot B`$ each ratio $`r_n`$ qualifies, since $`\gamma_n=t r_n`$. Admissibility is preserved through a bounded number of field operations. Indeed inverses follow by scaling, and products by (4) using the intermediate dilate for the first factor. For sums or differences of two scalars, each dilate is covered by $`Y^{O(1)}X^{o(1)}`$ translates of $`A-A`$. Their sum or difference contains the corresponding dilate and has the same type of cover by $`2A-2A`$. Use (5) with $`S=-A`$ to bound every fixed iterated sum or difference of $`A`$ by $`\lesssim X^2`$.

By §3, $`-1/t`$ is admissible. Since $`|(-1/t)\cdot A-B|=|A+t\cdot B|`$, (4) gives

```math
|A-B|\le
  |A-(-1/t)\cdot A|\,
|(-1/t)\cdot A-B|/|A|
  \lesssim X^2 Y^{O(1)}.
```

This proves (1).
