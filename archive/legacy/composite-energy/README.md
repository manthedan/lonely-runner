# Reciprocal additive orders and multiplicative energy modulo an integer

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

For points of the circle with rational coordinates we give a sharp asymptotic upper bound on the sum of reciprocal denominators of differences. A consequence is a multiplicative energy estimate for intervals at arbitrary moduli. The interval can include nonunits, and the subpower loss depends only on the effective size of the weighted list.

## 1. Reciprocal orders

Write $`d(x)`$ for the additive order of $`x\in\mathbb Q/\mathbb Z`$, equivalently the positive denominator in lowest terms, with $`d(0)=1`$. For a nonnegative, nonzero function $`f`$ of finite support put

```math
R=\frac{\|f\|_1^2}{\|f\|_2^2}.
```

All norms use counting measure. For the indicator of a set, $`R`$ is its cardinality.

**Theorem 1.** Uniformly as $`R\to\infty`$,

```math
\boxed{\displaystyle
  \sum_{x,y\in\mathbb Q/\mathbb Z}\frac{f(x)f(y)}{d(x-y)}
  \le \|f\|_2^2
  \exp\left((\log 2+o(1))\frac{\log R}{\log\log R}\right).}
```

The leading constant $`\log 2`$ is optimal even for indicators of sets of any prescribed large size. The individual denominators are unrestricted.

For instance, among $`N`$ distinct rational points on the circle the average number of ordered pairs coinciding after multiplication by $`a`$, for $`1\le a\le H`$, is at most

```math
N\exp\left((\log2+o(1))\frac{\log N}{\log\log N}\right)
```

uniformly over positive integers $`H`$. Indeed a pair coincides for exactly $`\lfloor H/d(x-y)\rfloor`$ of the multipliers. Equality in the leading constant is possible by taking $`H`$ divisible by the orders of the points in the sharpness examples.

[Proof and matching examples](orders.md). We split the denominator into prime powers. At each prime the sizes of the entries bound how many levels of additive order can contribute to the sum. A separate estimate when one entry carries most of the mass makes the local bounds summable over large primes.

**Two different lists.** For nonempty finite sets $`A,C`$ of rational points put $`R_0=\min(|A|,|C|)`$. Uniformly as $`R_0\to\infty`$,

```math
\sum_{x\in A,\,y\in C}\frac1{d(x-y)}
  \le\sqrt{|A|\,|C|}\exp\left((\log2+o(1))
  \frac{\log R_0}{\log\log R_0}\right).
```

There is no restriction on the larger set. The [mixed estimate](mixed.md) proves the corresponding weak $`\ell^2`$ bound for convolution with $`1/d`$, with an effective size for the smaller list. It also gives the sharp logarithmic loss for general weights on the other list. This extension is independent of the interval estimate below.

## 2. Interval energy

Let $`n\ge2`$ be any integer, $`U_n=(\mathbb Z/n\mathbb Z)^\times`$ and $`f`$ a nonzero complex function on $`U_n`$. Retain the definition $`R=\|f\|_1^2/\|f\|_2^2`$. For an interval $`I`$ of $`H`$ consecutive residues with $`1\le H<n`$ define

```math
F_I(z)=\sum_{u\in U_n} f(u)\mathbf1_I(z/u),\qquad
V_I(f)=\sum_{z\bmod n}\left|F_I(z)-\frac Hn\sum_{u\in U_n} f(u)\right|^2.
```

All residues, including nonunits and zero, enter the variance.

Use the [exponent function for prime moduli](../mixed-energy/powers.md#1-exponents-and-statements). Put $`m=\log_n R`$, $`h=\log_n H`$ and

```math
D_j=\frac12\left(\frac mj-\frac{1-m}{j+1}\right)
  \quad(j\ge1).
```

For $`t>0`$ let $`k=\max(1,\lfloor1/(2t)\rfloor)`$ and set

```math
\begin{aligned}
  \Delta(m,t)&=\max\left(0,D_{k+1},\min\left(D_k,t-\frac{1-m}{k+1}\right)\right),\\
  \Delta(m,0)&=0,\qquad
    \Delta_*(m,h)=\Delta(m,\min(h,1-h)).
\end{aligned}
```

**Theorem 2.** For $`I=[1,H]`$ of any length, and for any translate when $`H\ge\sqrt n`$, we have for each $`\epsilon>0`$

```math
\boxed{\displaystyle
  V_I(f)\ll_\epsilon H n^{\Delta_*(m,h)} R^\epsilon\|f\|_2^2.}
```

For an arbitrary shorter translate add $`\|f\|_1^2`$ to the right side. This term is needed in general, as seen by taking $`I=\{0\}`$ with nonnegative weights. The constants are uniform in $`n,H,f`$.

In particular let $`\mathcal A\subseteq U_n`$ have size $`R\ge1`$. For any of the intervals in the boxed estimate,

```math
\begin{aligned}
  J(I,\mathcal A)
  &=\#\{(a,b,u,v)\in I^2\times\mathcal A^2: au\equiv bv\pmod n\},\\
  0&\le J(I,\mathcal A)-\frac{H^2 R^2}{n}
    \ll_\epsilon H R^{1+\epsilon} n^{\Delta_*(m,h)}.
\end{aligned}
```

Indeed the left difference equals $`V_I(\mathbf1_\mathcal A)`$. The [elementary bounds on the exponent](../mixed-energy/powers.md#properties-of-the-exponent) give $`0\le\Delta_*(m,h)\le(3m-1)_+/4`$, where $`s_+=\max(s,0)`$. In particular, for $`R\le n^{1/3}`$ the error is $`O_\epsilon(HR^{1+\epsilon})`$, even for moduli growing faster than every fixed power of $`R`$. In this range $`HR\le n`$ implies $`J([1,H],\mathcal A)\ll_\epsilon H R^{1+\epsilon}`$, with the $`HR`$ diagonal solutions giving a lower bound.

## 3. Proof map for Theorem 2

1. [Polynomially bounded moduli](intervals.md). For unit multipliers, the [factorization argument](../mixed-energy/powers.md) works on any unit group and with the effective size $`R`$ replacing a support bound. For all multipliers, split by the common gcd with $`n`$ and control the change in the exponent. Additive Fourier completion then gives the long-interval estimate. This proves Theorem 2 when $`n\le\max(2,R)^5`$.
2. [Larger moduli](large.md). Two anchors control the energy of short unit multipliers. The merger of residues after removing common factors costs a sum of reciprocal additive orders, which Theorem 1 bounds independently of the modulus. Finally a lattice count handles all interval lengths.

## 4. Finite checks

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_orders.py
python3 -IB check_mixed.py
python3 -IB check_composite.py
```

* [The local kernel script](check_orders.py) checks 380 prime-power levels, 220 coset forms, 12,879 product orders, 25,758 dilation averages and seven primorial rows.
* [The mixed kernel](check_mixed.py) checks 80 full bands with 368,670 terms giving 141,747 distinct outputs across bands, 1,517 local convolution values, 98 modified levels and 9,717 pairs of end-range bounds.
* [The composite modulus script](check_composite.py) checks 19,460 exponent reductions, 3,696 completion comparisons, 2,080 gcd decompositions, 140 residue mergers, 2,112 signed frequency ranges and 1,246,654 lattice squares. The lattice tests include 146 shortest vectors whose coordinates have a common factor.

These checks use integer or rational arithmetic. The asymptotic claims rest on the proofs.
