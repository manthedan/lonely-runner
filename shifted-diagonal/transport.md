# Horizontal transport

[Main results and proof index](README.md)

[Statement](README.md#1-the-shifted-test)

## 1. Reading a horizontal index

Keep the subsequence and joint limit in (3) of the statement, taking further subsequences whenever needed. We use the [line functions](../scalar-frames/staircase.md#1-line-functions) through the representation (2) there. This part of the construction precedes any use of divisibility counts. We give the details of the interface, including its interpretation on the original horizontal indices.

Use the lattice of $`(j/N,N(j\theta+n))`$ for integral $`j,n`$ and uniform $`\theta`$ modulo $`N!`$, retaining all principal levels. The limit has ordinary Haar law. In a chart for the real frame let $`c`$ denote an integral column of the chart basis, $`x_c`$ its physical horizontal position and $`J_c`$ its original horizontal index at all profinite levels. At each $`x_c>0`$ record the bit of membership of that index in $`A_N`$ in the marked limit.

For every finite $`D\subset\mathbb N`$ include the horizontal test on $`k>0`$

```math
B_{D,N}(k)=\prod_{a\in D}(1-1_{A_N}(ak)).
```

Use the countable family of structured approximations in the [single-factor splitting](../colored-factors/one.md#1-splitting-a-horizontal-test) on all fixed integer boxes. At each successive joint [nilmanifold reduction](../nil-marks/reduction.md#3-reduction-along-the-lower-central-series) retain the preceding independent scalar list as in the line functions construction. Thus the old expression is unchanged, the new directions project to zero in the old targets and the old scalar directions project onto their predecessors. Use cofinally fine compatible lattice levels.

Denote the inverse limits of the [coefficient quotients](../nil-marks/coefficients.md#1-the-coefficient-group-and-its-lattice) in two and one formal variables by $`\mathcal U,\mathcal V`$ respectively, with one-variable Haar law $`\nu`$. At each finite stage the directions $`Y_i`$ and degrees $`b_i`$ in the reduction generate groups of polynomial maps under pointwise multiplication. The generators in logarithm coordinates are the directions $`Y_i`$ times all monomials of degree $`b_i`$. We use right lattice identifications. Restricting to $`X=w c`$ gives compatible maps $`R_c:\mathcal U\to\mathcal V`$. For primitive $`c`$ they have an integral section by substitution of a linear form taking value one at $`c`$. For $`r\in\mathbb N`$ one has $`R_{rc}=T_rR_c`$ where $`T_r`$ substitutes $`rw`$ for $`w`$ and preserves $`\nu`$.

The [coefficient law](../nil-marks/coefficients.md#3-the-limiting-measure) gives a compatible Haar point $`z\in\mathcal U`$ conditional on the ordinary data, so $`R_c z`$ has law $`\nu`$ for each nonzero $`c`$. The [conditional bit law](../colored-factors/one.md#5-conditional-bits) gives measurable functions $`H_D`$ such that

```math
\Pr(\text{all bits at }ac,\ a\in D,\text{ vanish}
\mid\text{ordinary data},z)
  =H_D(x_c,J_c,R_c z),\qquad x_c>0. \tag{1}
```

The lists of bits on distinct rational lines are conditionally independent given these data. Here the same functions work for all $`c`$, since the approximations evaluate at the three displayed arguments, including the real and periodic terms in the [observation formula](../nil-marks/coefficients.md#2-the-observation). The horizontal marginal at the first column in real charts covering the positive axis is equivalent to $`dx\,dJ\,d\nu`$.
 Indeed the profinite marginal is one entry of a Haar primitive pair, with density $`\zeta(2)\prod_{p\mid J}(1-1/p)>0`$ almost everywhere. Every other fixed nonzero column has an absolutely continuous marginal. Thus the approximations give common versions, with the consistency of void probabilities and

```math
H_D(rx,rJ,T_r v)=H_{rD}(x,J,v)
```

almost everywhere for $`dx\,dJ\,d\nu(v)`$. All the choices here are countable.

For original indices $`k`$ form $`V_N(k)\in\mathcal V`$, at each finite stage the class of

```math
w\longmapsto
\exp\left(\sum_i\theta_{i,N}(kw)^{b_i}Y_i\right),
```

where $`\theta_{i,N}k^{b_i}`$ are the independent scalar monomials of that stage. The compatibility follows from retention of the previous scalars. It suffices to record successively more fixed stages. The two horizontal measures

```math
\frac1N\sum_{k>0} W_N(k)\,\delta_{(k/N,k,V_N(k))},
  \qquad W_N=1\ \text{or}\ B_{D,N},
```

converge on compact boxes in the positive axis respectively to

```math
dx\,dJ\,d\nu(v),\qquad
H_D(x,J,v)\,dx\,dJ\,d\nu(v). \tag{2}
```

In fact sum a continuous finite-stage test over lattice positions, multiplying by a compactly supported continuous function of the vertical coordinate of integral one. For each $`k>0`$ the sum over the vertical indices has expectation $`1/N`$, and the coefficient restriction in chart coordinates is exactly $`V_N(k)`$. The sums pass to the lattice limit by [one-line marginal truncation](../diagonal-frames/diagonal.md#one-line-marginals). Explicitly if the shortest vector is shorter than $`\epsilon`$, every point of a fixed compact window with horizontal lower bound $`a>0`$ lies on its line for small $`\epsilon`$ by the integral determinant. Such points are positive multiples of size $`r\ge a/\epsilon`$ of a lattice vector up to sign. For fixed $`r`$ the expected count is $`O(1/r^2)`$, by shrinking the window by $`r`$ and using $`O(N/r)`$ positive indices with mean $`O(1/(Nr))`$ each. This gives uniform integrability. In the limit apply (1) and integrate $`R_c z`$ at each position against $`\nu`$. The sum of the resulting horizontal marginals in $`(x,J)`$ uses $`dx\,dJ`$ by the same calculation with no marks and ordinary Riemann sums, first for continuous tests and then by equality of measures. This gives (2), and in particular

```math
\int H_{\{1\}}(x,J,v)\,d\nu(v)=1-f(x,J). \tag{3}
```

## 2. The shifted array

Along with the array in [the statement](README.md#1-the-shifted-test), take a joint limit of the two-variable coefficient points $`z_N(j)\in\mathcal U`$ given at every finite stage by

```math
(X_1,X_2)\longmapsto
\exp\left(\sum_i\theta_{i,N}(jX_1+u_N X_2)^{b_i}Y_i\right).
```

Use $`z`$ also for this **transported** variable. Its joint law with $`s,\alpha`$ may be singular. For every $`c=(m,n)`$ with $`m>0`$ we have

```math
\begin{aligned}
  \mathcal L(R_c z\mid s,\alpha)&=\nu,\\
  \mathbb E\left[\prod_{a\in D}(1-b_{am,an})
    \,\middle|\,s,\alpha,R_c z\right]
  &= H_D(ms,m\alpha+n\upsilon,R_c z).
\end{aligned} \tag{4}
```

Indeed $`R_c z_N(j)=V_N(mj+nu_N)`$ exactly. In (2) set $`k=mj+nu_N`$. The allowed indices form one class modulo $`m`$, eventually the fixed class $`n\upsilon\bmod m`$. Their scaled endpoints differ by $`o(1)`$ from $`0,m`$. On compact subintervals of $`0<s<1`$ this gives $`x=ms`$ and $`J=m\alpha+n\upsilon`$ in the limit. The latter determines $`\alpha`$ continuously on the indicated coset, and $`dx\,dJ`$ restricted to the coset takes the form $`ds\,d\alpha`$ since the factor $`m`$ from $`dx`$ cancels the coset mass $`1/m`$. Thus both conclusions follow from (2).

In particular $`\mathbb E[b_{m,n}\mid s,\alpha]=f(ms,m\alpha+n\upsilon)`$ by (3). Formula (4) conditions only on the indicated restriction of $`z`$. We use no independence assumption for the actual shifted bits.
