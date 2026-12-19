# Products from distinct components

[Main results and proof index](README.md)

Use the [component estimates](components.md) and [projected functions (7)](projection.md#3-interval-representation). Write $`\bar f=\mathbb E f`$.

**Lemma.** Sum over distinct components $`C,D`$ or $`C,D,L`$, and over all choices from (7) at each of those components, including the indicated local indices. Then

```math
\begin{aligned}
  \sum |\mathbb E fg-\bar f\bar g|&=o(1),\\
  \sum |\mathbb E fgh-\bar f\bar g\bar h|&=o(1).
\end{aligned} \tag{9}
```

## 1. Pairs

For two nonzero integer rows $`u,v`$ and an interval test in each phase, of lengths at most $`\ell`$, the absolute covariance is $`O(\ell/H_{uv})`$. Independent rows give independent uniform phases by Haar measure. Otherwise write $`u=a w`$, $`v=b w`$ with coprime nonzero integers $`a,b`$. If $`|a|\ge |b|`$, condition on the first phase. The other is uniform on a translate of the $`|a|`$-point cyclic subgroup. Its probability differs from its length by $`O(1/|a|)`$. Integrate over the first interval. Reverse roles for $`|b|>|a|`$.

For the terms (8), the height of two rows is at least $`H_{w_C,w_D}/R^4`$, by clearing their two divisors. With $`\ell=2T/N`$ the sum over component pairs other than the exceptional matching is $`O(N^{24\rho-\theta+o(1)})`$ after expansion by (3). At the exceptional matching use $`\ell=2/N`$ up to an absolute factor, since the tests use at most two intervals of that length or Boolean combinations on a singleton. Thus the sum there is $`O(1/T)`$. This proves the pair estimate.

The sum of absolute means over all choices from (7) is bounded, by (5) and the preservation of expectations, or directly from $`\sum m_C\le4`$ and $`\mathbb E F_C^2\le\mathbb E S_C`$. It therefore suffices for the second estimate of (9) to bound the sum of the absolute centered products

```math
\mathbb E[(f-\bar f)(g-\bar g)(h-\bar h)]. \tag{10}
```

We will obtain a power saving here even after expanding all three functions into (8).

## 2. Smoothing and three nonzero frequencies

Take one interval from (8) at each of three distinct components. The next bounds are uniform over the choices, so that summation over components can use the worst choice per triple. Put $`r=N^{-1-\gamma/4}`$ and $`L_0=\lfloor N^{1+\gamma/2}\rfloor`$. Each interval indicator $`f`$ admits real trigonometric polynomials $`U,D`$ in its own phase with

```math
D\le f\le U,\qquad 0\le U\le2,\qquad 0\le U-D\le 3,\qquad
\overline{U-D}=O(r).
```

They have degree $`\le L_0`$, and each Fourier coefficient of $`U,D`$ or $`U-D`$ at $`j\ne0`$ is $`O(\min(T/N,1/|j|))`$. The means are $`O(T/N)`$ in absolute value.

To obtain them, normalize the $`b`$-th power of the Fejér kernel of order $`a=\lfloor L_0/b\rfloor`$ to integral one, taking $`b`$ a sufficiently large fixed integer depending on $`\gamma`$. Before taking powers the kernel is $`a^{-1}|\sum_{j=0}^{a-1}e^{2\pi i j t}|^2`$. Its height is $`\gg a`$ on $`\|t\|\le1/(10a)`$ and it is $`O(1/(a\|t\|^2))`$ away from zero. Thus the normalized power has mass $`\ll_b(ar)^{1-2b}\le N^{-100}`$ outside $`\|t\|\le r`$ for large $`N`$. Convolve with the interval enlarged or shrunk at each end by $`r`$, using the empty set if the shrunken length would be negative. Add $`N^{-100}`$ for the upper polynomial and subtract it for the lower one. The claims follow by integration and the interval Fourier bound.

Consider products of three of these polynomials, one at each chosen interval. A contributing frequency with all three entries nonzero satisfies

```math
\sum_{i=1}^3 j_i w_i/e_i=0
```

where the $`w_i`$ are the corresponding root rows. Multiply the coefficients by $`\prod_i e_i`$, a number $`\le R^6`$. This gives a nonzero integral multiple $`l k`$ of a normal of height $`h_0=\|k\|_\infty\le L_0 R^6\le M`$. The normal occurs in (A) because the roots come from distinct components. The vector $`j`$ is determined by $`k,l`$ for the chosen intervals, and $`\max_i |j_i|\ge |l|h_0/R^6`$. Summing over $`1\le |l|\le L_0 R^6`$ with the Fourier bound at this largest frequency and the length bounds at the other two costs at most

```math
O\left((T/N)^2 R^6\log N/h_0\right)
```

per normal. By [hypothesis (A)](components.md) the sum of absolute three-entry contributions over distinct components is $`\le N^{6\rho-\tau+o(1)}`$. The same bound holds for the centered polynomial products, since centering removes exactly the other terms.

## 3. Removing the smoothing

Replacing any of the three centered indicators by its centered upper polynomial incurs an error in absolute value at most $`U-D+\overline{U-D}`$ for that factor. All the other factors in absolute value are bounded by $`U+\bar U`$ for their respective intervals. Thus after telescoping, only nonnegative polynomial products remain to bound, each with one distinguished factor of mean $`O(r)`$ and two others of means $`O(T/N)`$. Section 2 still applies to the three-entry terms. The sum of constant terms costs $`\ll N^3 r(T/N)^2`$.

The terms with two nonzero entries are a covariance times the remaining mean. Apply §1 to the interval convolutions, which are averages over translates with lengths still $`O(T/N)`$, and use linearity for differences. Off the exceptional matching their total absolute cost is $`\ll N^{4\rho-\theta+o(1)}`$, including summation of the third means. For an exceptional pair involving the distinguished factor, bound the covariance by $`O(r)`$ using nonnegativity, that factor's mean and boundedness of the other factor. There are at most $`N`$ such pairs. If the exceptional pair omits the distinguished factor, bound the covariance by $`O(T/N)`$ and the third mean by $`O(r)`$. Both exceptional contributions are $`\ll N^{-\gamma/4+o(1)}`$ in total.

These estimates give an aggregate bound for (10) on interval terms of

```math
N^{6\rho-\tau+o(1)}+
  N^{4\rho-\theta+o(1)}+
  N^{-\gamma/4+o(1)}.
```

All bounds used only the root rows, the uniform restrictions on the divisors and lengths, and the sums in (A). Multiplying by $`N^{30\rho+o(1)}`$ to pay for all interval expansions still gives $`o(1)`$. This proves the lemma.
