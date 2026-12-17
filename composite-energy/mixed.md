# Reciprocal orders with two different lists

[Main results and proof index](README.md)

This extends [the reciprocal order estimate](orders.md) to two sets of arbitrary relative sizes. Only the size of the smaller set occurs in the exponential factor. All norms use counting measure.

**Theorem.** For a nonzero nonnegative function $`f`$ of finite support on $`\mathbb Q/\mathbb Z`$ write $`R=\|f\|_1^2/\|f\|_2^2`$. Let $`K(x)=1/d(x)`$ with $`d`$ denoting additive order and $`d(0)=1`$. Put $`(K*f)(y)=\sum_x f(x)K(y-x)`$. Then

```math
\boxed{\displaystyle
  \sup_{0<|S|<\infty}\frac{1}{\sqrt{|S|}}
  \sum_{y\in S}(K*f)(y)
  \le \|f\|_2\exp\left((\log2+o(1))\frac{\log R}{\log\log R}\right).}
  \tag{1}
```

Here $`R\to\infty`$, and for bounded $`R`$ the multiplier is bounded. This is the weak $`\ell^2`$ estimate in the equivalent norm given by sums over finite sets. The leading coefficient is sharp by the common-subgroup example for a single list.

For nonempty finite sets $`A,B`$ it follows that

```math
\sum_{x\in A,\,y\in B}K(x-y)
  \le \sqrt{|A||B|}\exp\left((\log2+o(1))
  \frac{\log R}{\log\log R}\right),
  \qquad R=\min(|A|,|B|)\to\infty.
```

Indeed use the indicator of the smaller set as $`f`$ and the larger set as $`S`$.

More generally, for $`g\ge0`$ nonzero of finite support, integration of (1) over its superlevel sets gives

```math
\sum_{x,y} f(x)g(y)K(x-y)\le
  \|f\|_2\exp\left((\log2+o(1))\frac{\log R}{\log\log R}\right)
\int_0^\infty \sqrt{|\{y:g(y)>t\}|}\,dt.
```

Writing $`S_*=\|g\|_1^2/\|g\|_2^2`$, the integral is $`O(\|g\|_2\sqrt{\log(2S_*)})`$ even when the support is much larger than $`S_*`$. Indeed sort its values $`g_i`$ in decreasing order and sum $`g_i(\sqrt i-\sqrt{i-1})`$. Use Cauchy up to $`S_*`$ and the bound $`\sum_i g_i/\sqrt{S_*}=\|g\|_2`$ thereafter. In fact this last logarithmic loss is necessary for general weights, even with $`R=1`$, as shown below.

## 1. A kernel on one band of orders

Write $`s=|S|`$. The contribution from orders $`d\le D=\sqrt{s/R}`$ is at most $`D\|f\|_1=\sqrt s\|f\|_2`$, since at each $`x`$ there are at most $`d`$ points of order $`d`$ relative to $`x`$. From orders $`d>RD`$ it is at most $`s\|f\|_1/(RD)=\sqrt s\|f\|_2`$. Hence we need only the kernel $`L`$ equal to $`K`$ on $`D<d\le RD`$ and zero elsewhere. Cauchy bounds the sum over $`S`$ by $`\sqrt s\|L*f\|_2`$.

For any $`z`$ of order $`n`$, we claim

```math
(L*L)(z)\le(1+\log R) W(n),\qquad
W(n)=\prod_{p^j\parallel n}\frac{2j+1}{p^j},\qquad W(1)=1. \tag{2}
```

Each $`y`$ in the convolution decomposes uniquely into its components at the primes dividing $`n`$ and a remaining component of order $`b`$ coprime to $`n`$. The latter component is identical up to sign in $`z-y`$. For fixed components at the primes dividing $`n`$, let $`a`$ be the product of their orders in $`y`$. Then $`D/a<b\le RD/a`$. The combined weight from the remaining component is at most

```math
\sum_{D/a<b\le RD/a} \frac{\varphi(b)}{b^2}
  \le 1+\log R.
```

Here we have dropped the condition on the order of $`z-y`$. This estimate remains true if $`D/a<1`$.

Sum over all prime-power components at primes dividing $`n`$ without any further restrictions. At $`p^j\parallel n`$, write $`w`$ for the component of $`z`$ there. On the subgroup of elements of $`p`$-power order the local sum is

```math
\sum_t \frac{1}{d(t)d(w-t)}
  =p^{-j}\left(2(1+(j-1)(1-1/p)) + 1-2/p+1/p\right)
  \le (2j+1)p^{-j}.
```

Indeed either one component has order below $`p^j`$ and the other has order $`p^j`$, both have order exactly $`p^j`$ with $`p^j-2p^{j-1}`$ possible choices, or both have equal larger orders, giving tail $`\sum_{i>j}\varphi(p^i)p^{-2i}=p^{-j-1}`$. Multiplying proves (2).

## 2. The squared norm

We claim

```math
\sum_{x,y}f(x)f(y)W(d(x-y))
  \le \|f\|_2^2\exp\left((\log 4+o(1))\frac{\log R}{\log\log R}\right).
\tag{3}
```

Here are the details of the changes to [the proof for reciprocal orders](orders.md). The kernel factors over prime powers. At $`p=2`$ reduce the level-one value from $`3/2`$ to one and the level-two value from $`5/4`$ to one. This loses at most a single factor $`3/2`$ globally. On every prime the resulting values $`w_j`$ are now nonincreasing in $`j`$, including $`w_0=1`$. Hence the kernels on finite groups are positive semidefinite by the same coset decomposition, with coefficients $`w_j-w_{j+1}`$ and terminal coefficient $`w_s`$. The bilinear and tensor bounds are unchanged.

Use $`q=2/(1+\eta)`$ for $`0<\eta\le1/3`$ and let $`C_{p,s}`$ denote the largest local quadratic form on nonnegative $`a`$ of unit $`q`$-norm for the modified kernel on $`\mathbb Z/p^s\mathbb Z`$. Write $`\ell_x=-\log_p(a(x)^q)`$ at positive entries. Use the same large-entry threshold $`\ell_x<(1-\delta)j`$ as in (5) of that proof. Each positive level $`j`$ costs at most $`2j+1`$ times its former bound. An entry with $`J=\lfloor\ell_x/(1-\delta)\rfloor`$ consequently contributes the factor

```math
p^{-\eta\ell_x}\sum_{j=0}^J(2j+1)
  =p^{-\eta\ell_x}(J+1)^2.
```

The large-endpoint error is at most $`2\sum_{j\ge1}(2j+1)p^{-\delta j/2}\ll_\delta p^{-\delta/2}`$. This gives $`C_{p,s}\ll_\delta\eta^{-2}`$ uniformly. For example $`(J+1)p^{-\eta(1-\delta)J/2}`$ is bounded by the corresponding geometric sum.

Fix $`\tau>0`$ and take $`\eta`$ sufficiently small depending on $`\tau`$. For $`p>Y=\exp((\log4+\tau)/\eta)`$ choose $`\delta>0`$ with $`(1-\delta)(\log4+\tau)\ge\log4+\tau/2`$. Then $`(J+1)^2\le4^J`$ gives exactly the earlier bound $`e^{-\tau J/2}`$ for $`J\ge1`$. For $`J=0`$ the factor is unchanged and the error is uniformly $`o_\tau(\eta)`$. This gives $`C_{p,s}\le1+o_\tau(\eta)`$, with the sharper bound one unless a single atom carries more than $`3/4`$ of the $`q`$-mass.

For an atom carrying $`1-t>3/4`$ of the $`q`$-mass the diagonal and the mass avoiding it still cost at most $`1-c\eta t`$. The cross term costs $`O(t^{1/q}p^{-1/q})`$ since for $`q'=2/(1-\eta)\in[2,3]`$,

```math
\sum_{j\ge1} (2j+1)^{q'}p^{j(1-q')}\ll p^{1-q'}.
```

The same optimization gives $`C_{p,s}\le1+O_\tau(\eta^{-2}p^{-1-2\eta})`$. Take $`\eta=(\log4+2\tau)/\log\log R`$. The logarithm of the product of local constants is $`O_\tau(Y\log(1/\eta)+\eta^{-3})=o_\tau(\log R/\log\log R)`$. Interpolation supplies $`\|f\|_2^2 R^\eta`$ as before, proving (3) on letting $`\tau`$ decrease to zero. For bounded $`R`$ one may use $`W(n)\le3/2`$ directly.

Since $`L`$ is symmetric, $`\|L*f\|_2^2=\sum_{x,y} f(x)f(y)(L*L)(x-y)`$. Combining (2) and (3) gives

```math
\|L*f\|_2^2\le (1+\log R)\|f\|_2^2
\exp\left((\log4+o(1))\frac{\log R}{\log\log R}\right).
```

Taking square roots and restoring the two end ranges proves (1).

## 3. Sharpness of the logarithmic loss for general weights

Take $`f`$ concentrated at zero with unit mass and $`g(y)=1/d(y)`$ on points of order at most $`T`$, zero elsewhere. Then the mixed sum equals $`\|g\|_2^2`$. Moreover $`\|g\|_2^2=\sum_{n\le T}\varphi(n)/n^2\asymp\log T`$. Indeed Möbius inversion gives

```math
\sum_{n\le T}\frac{\varphi(n)}{n^2}
  =\sum_{d\le T}\frac{\mu(d)}{d^2}
\sum_{j\le T/d}\frac1j
  = \log T\sum_{d\ge1}\frac{\mu(d)}{d^2}+O(1).
```

The coefficient is positive by $`\sum_{d\ge2}1/d^2<1`$. Likewise $`\|g\|_1=\sum_{n\le T}\varphi(n)/n=T\sum_{d\ge1}\mu(d)/d^2+O(\log T)\asymp T`$, so $`\log S_*\sim 2\log T`$. The normalized mixed sum grows like $`\sqrt{\log S_*}`$, as claimed.
