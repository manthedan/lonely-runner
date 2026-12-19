# All logarithmic moments

[Main results and proof index](README.md)

Use the direct hypothesis on $`Q`$ in [the finite-moment argument](width.md). Write

```math
T=\log R,\quad A=\log T,\quad B=\log A,\quad C=\log B.
```

For sufficiently large $`T`$ we obtain

```math
p(\{v\in V:D_v\le R\})
  \ll_\delta u(P)+\exp(-AB/(100C)). \tag{1}
```

The same argument as for the finite moment passes to a family of divisibility conditions. Every fixed positive moment of $`\log\min\{D_v:\|vt\|\le1/N\}`$ is therefore bounded if $`P=0`$, or after deleting a set of measure $`O_\delta(u(P))`$ in general. We take this logarithm to be infinite at a miss.

The improvement is to estimate the Fourier tail of a miss *relative to a previous miss probability*. To achieve this we first simplify the earlier miss by a random restriction and apply a second restriction on its accepting leaves. We then use a nonnegative low-degree test majorizing the effect of the current miss up to a small integrated error.

## 1. Binary coordinates

Let $`\mathcal S`$ be any subset of the primes of $`Q`$ below $`Y=\exp(AB)`$, and use $`M,k(v)`$ and $`x,j`$ from [the degree decomposition](width.md#2-separating-counts-by-degree). For each prime coordinate of $`j`$ draw two independent uniform values, with independent pairs over the primes. Let a uniform independent bit at each prime choose between its two values. Write $`z`$ for all of $`x`$ and the pairs, and $`b`$ for the bit vector. Time is still uniform. All Fourier degrees below concern these bits only. The norms include integration over $`z`$ as well unless specified.

Consider a merged count $`X`$ from any sublist with $`k(v)\ge L\ge T^{1/10}`$, using the widest intervals. Put $`D=\lfloor L/10000\rfloor`$. We claim

```math
\|\Pi_{\le2D}(X-\mathbb E X)\|_2
  \ll \exp(-L/400), \tag{2}
```

where $`\Pi`$ is the orthogonal Fourier projection in the bits.

First use the [random-subset identity](width.md#2-separating-counts-by-degree) at inclusion probability $`1/2`$, before the binary sampling. For each label the chance of having fewer than $`d=\lfloor L/8\rfloor`$ missing primes in the subset is at most $`2^d(3/4)^L\le e^{-L/5}`$. Its group of exceptional labels thus costs $`O(e^{-L/5})`$ in expected projected squared norm by the same second-moment bound as there. On the rest the probability of divisibility by any projected defect is at most

```math
\frac1{d!}\left(\sum_{p\in\mathcal S}1/p\right)^d
  \le (e(1+AB)/d)^d\le e^{-L}
```

for large $`T`$. The [support estimate](../center-frequency/support.md) with exponent $`2/5`$ now gives, in the original prime coordinates,

```math
\sum_K 2^{-|K|}\|(X-\mathbb E X)_K\|_2^2
  \ll e^{-L/5}.
```

Thus terms with $`|K|\le L/10`$ have total mass $`O(e^{-L/10})`$. For larger $`K`$, the binary sampling retains a binomial number of coordinates with mean $`|K|/2`$ by [the pairing identity](width.md#1-degree-of-an-avoidance-event). The probability of retaining at most $`2D`$ is at most $`e^{-|K|/16}\le e^{-L/160}`$ by the lower tail bound at half the mean. Since $`\|X\|_2=O(1)`$, this proves (2).

## 2. Two restrictions on a miss

Work in any one fixed sublist. Write $`F_\ell`$ for the indicator of missing the labels of this sublist with $`k(v)\le\ell`$, and $`P_\ell=\mathbb E F_\ell`$. Suppose

```math
\ell\ge T^{1/10},\qquad h=\lfloor\ell/A^4\rfloor,\qquad
L\ge\ell B^4.
```

With the same $`D`$ as in (2) we claim, for some absolute $`c>0`$,

```math
\|\Pi_{>D}F_\ell\|_2^2
  \ll e^{-cB^4}P_h+e^{-c A^2}. \tag{3}
```

At fixed $`z`$ each individual hit is a finite disjunction of terms, each term fixing a subset of the corresponding bits. Indeed expand over all integer numerators possible in the projected tests, and omit inconsistent terms and unconstrained bits. For one label at most one such term is true on any input, because the original numerator is unique. Thus the sum of the probabilities of all terms, integrated also over $`z`$, is at most two by the raw first moment.

Apply a random restriction to these bits leaving each free with probability $`q=1/(64h)`$, otherwise assigning a uniform bit. By [the switching calculation](width.md#1-degree-of-an-avoidance-event), the restricted $`F_h`$ has a decision tree of depth at most $`\lceil A^2\rceil`$ except with probability $`O(e^{-A^2})`$. There is also a bound on the width of all surviving terms for $`F_\ell`$ simultaneously. Indeed, for a term of width $`w\le\ell`$ let $`d`$ be its number of remaining free literals. Then

```math
\mathbb E[1_{\mathrm{survives}}2^d]
  =2^{-w}(1+3q)^w.
```

Here each fixed literal survives with probability $`1/2`$ and free literals always survive. Put $`W=\lceil\ell/h\rceil`$. Summing over terms and integrating over $`z`$, the probability of any surviving term of width greater than $`W`$ is at most

```math
2^{1-W}\exp(3q\ell)=O(e^{-W/2}).
```

Use both good properties. Set $`D_0=\lfloor qD/2\rfloor`$, so $`D_0\gg WB^4`$ and $`W\ge A^4`$. At each rejecting leaf of the decision tree for the restricted $`F_h`$ we know $`F_\ell=0`$. At each accepting leaf, the remaining function $`F_\ell`$ is an avoidance of terms of width at most $`W`$. The degree bound (2) of [the finite-moment argument](width.md#1-degree-of-an-avoidance-event) there gives a polynomial of degree at most $`D_0-\lceil A^2\rceil`$ with mean square error $`O(e^{-cB^4})`$ on that leaf. Multiply each approximation by its leaf indicator and add them. The result has degree at most $`D_0`$ on the free bits. Its mean square error is at most $`O(e^{-cB^4})`$ times the restricted probability of $`F_h`$, by disjointness.

On exceptional restrictions use the zero approximation. Thus the expected squared Fourier tail above $`D_0`$ of the restricted $`F_\ell`$ is bounded by the right side of (3), since the mean restricted probability of $`F_h`$ is $`P_h`$. Each original Fourier component of degree above $`D`$ has probability at least $`1/2`$ of retaining degree above $`D_0`$ under the binomial thinning at rate $`q`$, for large $`T`$. This proves (3).

## 3. A nonnegative comparison

Let $`I`$ denote the indicator of a hit from the sublist counted by any $`X`$ of §1, under the hypotheses on $`L,\ell`$ in §2. Then

```math
\mathbb E[F_\ell I]
  \le P_\ell\mathbb E X
  +O(e^{-c'B^4}P_h+e^{-c'A^2}) \tag{4}
```

for some absolute $`c'>0`$.

Write $`U=\Pi_{\le D}F_\ell`$. Then $`\mathbb E U^2\le P_\ell`$, and

```math
\mathbb E|F_\ell-U^2|\le 2\sqrt{P_\ell}\,\|F_\ell-U\|_2
  \ll e^{-c'B^4}P_h+e^{-c'A^2}
```

by (3) and $`P_\ell\le P_h`$. Thus use $`I\le X`$ against $`U^2`$, paying just this error against $`I`$.

At every fixed $`z`$, $`\|U\|_{L^2(b)}\le1`$ and

```math
\|U^2\|_{L^2(b)}\le3^D \|U\|_{L^2(b)}^2.
```

Indeed for any multilinear polynomial $`U`$ of degree at most $`D`$ in sign bits the latter inequality follows by induction on their number. Write $`U=U_0+\epsilon U_1`$ in the last sign, with $`\deg U_1\le D-1`$, treating constants directly. Its fourth moment is

```math
\mathbb E U_0^4+6\mathbb E U_0^2U_1^2+\mathbb E U_1^4
  \le 3^{2D}(a^2+2ab_1+b_1^2),
```

where $`a=\mathbb E U_0^2,b_1=\mathbb E U_1^2`$, by Cauchy and induction. Since $`a+b_1=\mathbb E U^2`$ this proves the estimate.

Now $`U^2`$ has degree at most $`2D`$ after reduction on the cube. Thus

```math
|\mathbb E[U^2(X-\mathbb E X)]|
  \ll 3^D e^{-L/400}\ll e^{-L/500}
```

by (2) and Cauchy, negligible in (4). This proves the comparison.

## 4. Iteration

Take all primes of $`Q`$ below $`Y=\exp(AB)`$ as $`\mathcal S`$ and let $`G=Q/M`$. Put $`J=\lceil A\rceil`$ and

```math
V^\circ=\{v\in V:G\mid v,\ D_v\mid\mathcal L(Y^4)^J\}.
```

By [the prime-power restriction](layers.md) and [the rough bound](projections.md) its miss probability satisfies

```math
P_\infty\ll_\delta u(P)+e^{-AB/5}.
```

Indeed $`(A_\delta/J)^J=e^{-(1+o(1))AB}`$. Use $`V^\circ`$ as the fixed sublist in §2.

Put $`\ell_0=\lceil T^{1/10}\rceil`$ and $`\ell_{j+1}=\lceil B^4\ell_j\rceil`$ for $`j\ge0`$. Denote $`P_{\ell_j}`$ by $`s_j`$ and use the upper bound $`s_j=1`$ for $`j<0`$. Let $`m_j`$ be twice the number of labels in $`V^\circ`$ with $`\ell_j<k(v)\le\ell_{j+1}`$ divided by $`N`$. We have $`\sum_jm_j\le1-\delta`$. Set $`a_0=2\lceil B\rceil`$. When applying (4) with $`\ell=\ell_j`$ or $`\ell=\ell_{j-1}`$ we have $`P_h\le s_{j-a_0}`$ for large $`T`$. Indeed $`\ell_{j-1}/\ell_{j-a_0}\ge B^{4(a_0-1)}>A^4`$ whenever $`j\ge a_0`$.

For $`j\ge1`$, a miss of the list through $`\ell_j`$ either persists on all of $`V^\circ`$ or has a hit in one of two classes. Apply (4) to the labels with $`k(v)>\ell_{j+1}`$ against $`F_{\ell_j}`$, and to the band of mass $`m_j`$ against $`F_{\ell_{j-1}}\ge F_{\ell_j}`$. Separate elections for these two counts are allowed. Then

```math
s_j\le P_\infty+(1-\delta)s_j+m_j s_{j-1}
  +O(e^{-c'B^4}s_{j-a_0}+e^{-c'A^2}).
```

Hence for some fixed $`K_\delta\ge 1`$,

```math
s_j\le K_\delta\left(u(P)+e^{-AB/5}
  +m_j s_{j-1}+e^{-c'B^4}s_{j-a_0}\right). \tag{5}
```

Take $`n`$ largest with $`\ell_n\le T^{9/10}`$, so $`n=(1/5+o(1))A/C`$. Expand (5) starting at $`n`$. Each partial path of $`a`$ unit steps and $`b`$ steps of size $`a_0`$ costs at most

```math
K_\delta^{a+b}a^{-a}e^{-c' bB^4},
```

where $`0^0=1`$. Indeed all $`m_j`$ in the product are distinct indexed terms of a sum bounded by one. There are at most $`2^{a+b}`$ step orders. Summing over $`a,b`$ gives a total bounded by a constant depending only on $`\delta`$ for large $`T`$. This bounds the contribution from the inhomogeneous term of (5) by $`O_\delta(u(P)+e^{-AB/5})`$.

For terminal paths $`a+a_0 b\ge n`$, so either $`a\ge n/2`$ or $`b\ge n/(2a_0)`$. In the first case the sum over such $`a`$ is bounded by $`O((4K_\delta/n)^{n/2})=\exp(-(.1+o(1))AB/C)`$, after including the factor $`2^a`$. In the second the sum over such $`b`$ is $`\exp(-\Omega(nB^3))`$. Since the starting values at nonpositive indices are at most one, this proves

```math
s_n\ll_\delta u(P)+\exp(-AB/(100C)).
```

All labels in $`V^\circ`$ with $`k(v)\le\ell_n`$ have $`\log D_v\le 4\ell_n J\log Y=o(T)`$. This proves (1).
