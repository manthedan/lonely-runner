# Moving between residue classes

[Results](README.md) · [Components](components.md) · [Two directions](joint.md)

For a random variable $`B`$ let $`P_p B`$ be its average over translations by $`p^{-1}K`$ in the finite coordinate. Take a random prime $`p\le P`$ with probability proportional to $`1/p`$, independent of all the data, and let $`P\to\infty`$. We include the random choice in all norms for the following limits.

## 1. The estimates

For a fixed real coset index and fixed $`I,\tau`$ in [the statement](README.md#1-setting-and-observations), abbreviate $`g=g_i`$, $`u=\mathbb E[g\mid\mathcal I_R]`$. Then

```math
\|P_p u-u\|_1\to0,\qquad
\|P_p g-u\|_1\to0. \tag{6}
```

Work in the enlarged cell $`p^{-1}K`$ and rescale by $`p`$ to an ordinary sample called the parent. For each $`p`$ this has the original law. Its $`p`$ ordinary projections, called the children, correspond exactly to the $`p`$ cells modulo $`K`$ inside the enlargement. Both statistics are invariant under $`K`$. Thus the two averages are the averages of the statistics of the children. In a norm involving the difference from the distinguished original child, first translate by a uniform member of $`p^{-1}K`$. This preserves the law and permutes the children transitively up to translations by $`K`$, so we can treat the distinguished child as uniform.

We can restrict to a fixed positive rate threshold and dimension, then exhaust. In a real component of the parent write

```math
H=\mathbb R^{r-1}\times\mathbb A_f^r,\qquad
T=(\mathbb R\times H)/\mathcal D,
```

in rational coordinates as in [Components §2](components.md#2-the-real-mass), choosing Lebesgue coordinates with the indicated Haar normalization. Let $`E=\{y:c_i f(y)\ge\tau\}`$ and $`F(y)`$ the label function. The set $`E`$ has volume at most $`c_i/\tau`$. Given the uniform translate $`t\in T`$, the indicator in child $`j`$ is

```math
g_j(t)=1_{\{(\mathcal D+t)\cap
(pI\times\{y\in E:F(y)=j\bmod p\})\ne\varnothing\}}. \tag{7}
```

This is exactly (5), using equality of the full lattices under rational scaling. The component probability in that child is $`u_j=\int_T g_j(t)\,dt`$, since the component maps to the child's component. We shall prove

```math
\mathbb E\frac1p\sum_j |u_j-\bar u|\to0,\qquad
\mathbb E\int_T|\bar g(t)-\bar u|\,dt\to0, \tag{8}
```

where bars denote the mean over children. Together these give (6).

## 2. A common approximation in all the children

In these parent coordinates, approximate $`E`$ in volume by a finite union $`E_0`$ of products of bounded boxes at infinity and compact open boxes at finitely many primes, times the full integral tail. Such choices are available from a countable family, can be taken measurably, and for error below one have volume at most $`c_i/\tau+1`$. For a prime beyond this finite set, use the [prime linearity theorem](../prime-channels/README.md#1-result) to replace the label on $`E_0`$ by

```math
\pi_p(L_p(y_p\bmod p)),
```

with a nonzero linear form over $`\mathbb F_p`$ and a permutation. Use default choices if necessary. In mean over the prime and parent, the error in **volume on $`E\cap E_0`$** tends to zero. Indeed the exceptional primes have finite reciprocal sum almost surely, and a typical hidden point has only finitely many additional exceptions. On $`E`$ volume is bounded by $`c_i/\tau`$ times typical point probability. Apply bounded convergence. The prime fails to be beyond the finite set of places of $`E_0`$ with probability tending to zero. The theorem applies in the parent distribution by the ordering discussion in [Components §1](components.md#1-ordering).

Write $`g_j^0`$ for (7) with these replacements. For each change of a region the probability of changing its meeting indicator is at most the volume of the symmetric difference, by integration over the uniform translate. If $`D_p`$ is the volume of misclassified points in $`E\cap E_0`$ then

```math
\frac1p\sum_j\int_T|g_j-g_j^0|
  \le |I|\,\big(|E\triangle E_0|+2D_p\big). \tag{9}
```

Indeed time has length $`p|I|`$ and a misclassification changes exactly two label memberships. Thus no factor growing with the prime remains.

Once $`p`$ is beyond the fixed places, translating the hidden $`p`$-coordinate by an integral vector permutes these new tests transitively. Hence $`\int_T g_j^0`$ is exactly the same for all children. This proves the first limit in (8) by (9) and arbitrarily accurate approximation.

## 3. Compactness on the fixed quotient

Fix the parent component and $`E_0`$. We show that as $`p\to\infty`$, for any choices of these forms and permutations,

```math
\|\bar g^0-\textstyle\int_T\bar g^0\|_{L^1(T)}\longrightarrow0. \tag{10}
```

For a fixed real translation $`s`$ the change in $`L^1`$ is at most $`2|s|\,|E_0|/p`$ by the same sum of symmetric differences as in (9), using only the endpoints of $`pI`$. For a small hidden translation $`h`$, restrict its finite part to an open subgroup preserving the finite boxes and integral on the tail. Then the finite change at $`p`$ merely permutes the children. The norm of the change in the average is bounded by

```math
|I|\, |E_0\triangle(E_0+h)|.
```

This tends to zero with $`h`$, uniformly in the large prime. These two bounds give uniform translation continuity in $`L^1(T)`$, since the quotient map is open. Hence the family is precompact. For instance smooth by a continuous probability kernel supported close to zero, incurring uniformly small $`L^1`$ error. With this kernel fixed, the smoothed functions are uniformly bounded and equicontinuous, so precompact by Arzelà–Ascoli.

Every subsequential limit is invariant under real translation. This action on $`T`$ is ergodic by [rational independence of the drift coordinates](../prime-hidden/coordinates.md#1-the-space-and-its-volume). Thus the limit is constant, proving (10). Average by bounded convergence over components and the random prime. By (9), sending the volume error to zero gives the second limit in (8).
