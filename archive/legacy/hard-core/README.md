# A spacing obstruction from upper pair correlations

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

The [variance argument for faster runners](../faster-gap/variance.md#4-half-integer-windows) excludes a stationary unit-intensity process on the real line with minimum spacing $`1/2`$ and pair intensity bounded by that of a Poisson process. We give a quantitative obstruction using the indices of consecutive points as well as their locations.

## 1. Statement

Let $`\mathcal X`$ be a simple stationary point process on the real line of intensity one. Suppose that for all nonnegative compactly supported Borel functions $`f`$,

```math
\mathbb E\sum_{x,y\in\mathcal X,\ x\ne y} f(x,y)
\ \le\ \iint f(x,y)\,dx\,dy. \tag{1}
```

**Theorem.** It is impossible that almost surely all distinct points have distance at least $`249/500`$.

Equivalently, with a hard core of length one and pair intensity bounded by the square of the intensity, the number density must be **strictly less than $`0.498`$**. Indeed multiplying all locations by the positive number density normalizes the intensity to one. This applies in particular to the realizability problem for a unit step pair correlation, where $`g_2(r)=0`$ below one and $`g_2(r)=1`$ above one, with no singular pair part.

[Wang, Stillinger and Torquato](https://arxiv.org/pdf/2211.13781#page=1) report numerical realizations in one dimension through packing fraction $`0.49`$. With unit diameter that fraction is the number density. Our upper bound leaves $`0.49`$ undecided. For general background see [Kuna, Lebowitz and Speer](https://arxiv.org/abs/math-ph/0612075). No extremizing process is asserted.

## 2. Displacements across half-integers

Suppose the spacing is at least $`a=1/2-\epsilon`$ with $`\epsilon=1/500`$. From (1) a window of length $`T`$ has variance at most $`T`$. It follows by taking $`T\to\infty`$ that the process is almost surely unbounded in both directions. For $`x\in\mathcal X`$ write $`s_i(x)`$ for the distance to its $`i`$-th successor, and put $`s_0(x)=0`$. Define for $`i\ge1`$

```math
\mu_i(E)=\mathbb E\sum_{x\in\mathcal X\cap[0,1)}
1_{\{s_i(x)\in E\}}.
```

These are probability measures. Stationarity makes the corresponding measure in the starting location and the distance equal to $`dx\,\mu_i(ds)`$, by uniqueness of translation invariant measure on the line. In particular

```math
\int s\,d\mu_i(s)=i.
```

Indeed a fixed location lies in exactly $`i`$ of the half-open intervals from a point to its $`i`$-th successor. Integrate their indicators at that location using the product measure.

By (1) the measure $`\sum_{i\ge1}\mu_i`$ has a density $`0\le g\le1`$, vanishing below $`a`$. For a window of length $`T`$ nonnegative variance yields

```math
2\int_0^T (T-s)(1-g(s))\,ds\le T,\qquad
\int_{1/2}^\infty (1-g(s))\,ds\le\epsilon.
\tag{2}
```

The second inequality follows by dividing by $`T`$, using monotone convergence, then accounting for the forbidden interval $`(0,a)`$.

At each boundary $`T_j=j+1/2`$ with $`j\ge0`$ the total distance by which displacements cross to the other side from their index satisfies

```math
\begin{aligned}
  D_j&=\sum_{1\le i\le j}\int (s-T_j)_+\,d\mu_i(s)
    +\sum_{i>j}\int(T_j-s)_+\,d\mu_i(s)\\
  &=\int_0^{T_j}(T_j-s)g(s)\,ds-\sum_{i=1}^j(T_j-i)\\
  &\le (T_j-a)^2/2-j^2/2
    = j\epsilon+\epsilon^2/2.
\end{aligned} \tag{3}
```

The subtraction uses the mean distance to each successor.

## 3. A positive quadratic form

Use the twelve coefficients

```math
(u_0,\ldots,u_{11})=(1,2,3,4,5,5,5,5,4,3,2,1)
```

extended by zero, and $`w_i=\sum_j u_j u_{j+i}`$ for $`i\ge0`$. For any $`\omega>0`$,

```math
0\le w_0+2\sum_{i\ge1} w_i
\int\cos(\omega(s-i))\,d\mu_i(s). \tag{4}
```

In fact average the square of the absolute value of

```math
\sum_{j=0}^{11}u_j\exp\big(i_{\mathrm{im}}\omega(s_j(x)-j)\big),
  \qquad i_{\mathrm{im}}^2=-1,
```

over starting points $`x\in[0,1)`$ and the process. For each fixed $`j`$ starting instead at the $`j`$-th successor preserves this averaging law. To see this, first sum a bounded test on $`[0,L)`$, divide by $`L`$ and take expectation.
By stationarity this equals the average on $`[0,1)`$. Shifting the point indices by $`j`$ adds or removes at most $`2j`$ terms. Let $`L\to\infty`$ and expand the square.

Put $`c=\cos(\omega/2)`$. For $`i\ge1`$ define

```math
f_i(s)=w_i(\cos(\omega(s-i))-c),\qquad f_0=0.
```

Set $`b_0=0`$, $`b_i=w_i`$ for $`i\ge1`$. At $`T_j`$ both adjacent functions $`f_j,f_{j+1}`$ vanish, so for any $`s`$

```math
|f_j(s)-f_{j+1}(s)|
  \le\omega(b_j+b_{j+1})\,|s-T_j|.
```

Replace $`f_i(s)`$ by $`f_{\lfloor s+1/2\rfloor}(s)`$ in its integral by telescoping across boundaries between $`i`$ and $`s`$. Equation (3) therefore gives

```math
\sum_{i\ge1}\int f_i(s)\,d\mu_i(s)
  \le \int_0^\infty f_{\lfloor s+1/2\rfloor}(s)g(s)\,ds
  +\omega\sum_{j\ge0}(b_j+b_{j+1})(j\epsilon+\epsilon^2/2).
```

The integral is at most its value for $`g=1`$ plus $`(1+c)\epsilon\max_{i\ge1}w_i`$ by (2), since $`f_0=0`$ and $`f_i\ge-(1+c)w_i`$. Writing $`S=\sum_{i\ge1} w_i`$, $`B=\sum_{i\ge1}(2i-1)w_i`$, and adding back the constant $`cS`$, inequality (4) now requires

```math
0\le w_0+2S\frac{\sin(\omega/2)}{\omega/2}
  +2(1+c)\epsilon\max_{i\ge1}w_i
  +2\omega\epsilon(B+\epsilon S). \tag{5}
```

## 4. Rational certificate

Here $`w_0=160`$, $`\max_{i\ge1} w_i=155`$, $`S=720`$ and $`B=4196`$. Use $`\omega=44/5`$. Then $`c<0`$ and $`\sin(22/5)/(22/5)<-27/125`$. Both follow by using the degree 20 Taylor polynomials at zero with error at most $`(22/5)^{21}/21!`$ before division. The right side of (5) is strictly below

```math
160-1440\frac{27}{125}+\frac{310}{500}
  +\frac{88}{2500}\left(4196+\frac{720}{500}\right)<0.
```

This contradiction proves the theorem.

The [checker](check.py) verifies these rational inequalities, the adjacent coefficient sums and the displacement identity on finite lists. Run it with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```
