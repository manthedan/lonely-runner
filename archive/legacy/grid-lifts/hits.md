# The marked hit estimate at the endpoint

Use exactly the setting of [Grid fibers §1](../grid-fibers/README.md#1-marked-hits) with

```math
H=N^{1/2+o(1)}
```

uniformly over the subpower number of disjoint products. We prove the same product upper bound in that setting.

## 1. Reductions before weighting

Use the inner-index lower cutoff and the dyadic splitting from [that proof](../grid-fibers/README.md#1-marked-hits). The ordered positions remain fixed throughout. Thus in each product the original labels are $`G a_i u_i`$ with $`u_i\in (N h_i/2,N h_i]`$ and $`h_i^{\pm1}\lesssim1`$. Here $`\lesssim`$ absorbs $`N^{o(1)}`$ and the data $`G,a_i,h_i`$ may depend on the product.

Use the common-factor preparation from [Grid fibers transfer §3](../grid-fibers/transfer.md#3-large-common-factors-and-pair-caps), removing the prescribed small powers from $`G`$ to obtain $`G_0`$. This discards a **single** event of probability $`o(1)`$ for the original lists, at negligible unweighted cost by the uniform integrability hypothesis. When $`G=1`$ throughout, take $`G_0=1`$ and discard no event. Write $`v_i`$ for the labels after dividing out $`G_0`$, of the form $`a'_i u_i`$ with $`a_i'=a_i G/G_0`$. The grid hypotheses still hold on these labels, which are polynomially bounded.

We can discard every triple in any product where $`(v_i,v_j)>L_0`$ at any pair, for a common $`L_0=N^{o(1)}`$ sufficiently large. This is the counting argument in the first paragraph of the cited §3 with the same fixed pair cap, since distinct-center hits at a fixed pair of original labels have probability $`O(N^{-2})`$. The common factor $`G_0`$ has no effect on that probability.

## 2. One opposite pair

Use the same window of primes

```math
N^\gamma\le\pi\le N^{\gamma'},\qquad
0<\gamma<\gamma'<10^{-7}
```

for **every** product, omitting primes dividing any of the steps $`a'_i`$ in the products. This deletes subpower many primes of total reciprocal mass $`o(1)`$ by the number of products and the polynomial bounds for the steps. Write $`L=\sum_\pi 1/\pi`$. By the prime harmonic sum $`L\to\log(\gamma'/\gamma)`$, which can be made arbitrarily large at fixed $`\gamma'`$.

At original speeds $`w_2,w_3`$ and numerators $`n_2,n_3`$ write

```math
D=\frac{|w_2 n_3-w_3 n_2|}{(w_2,w_3)},\quad
R=\frac{\max(w_2,w_3)}{N(w_2,w_3)},\qquad
\Omega(D)=\frac1L\sum_{\pi\mid D}1
```

on the remaining distinct-center triples. The last sum uses only window primes. For every such pair $`R\gtrsim N^{1/2}`$ by §1 and the fact that at least one of these two steps is large. We have $`1\le D\ll R`$ from the bounded error range. The integrated deficit $`(1-\Omega(D))_+`$ on each such pair is

```math
O(N^{-2}/\sqrt L)+o(N^{-2}) \tag{1}
```

with the constant independent of the window. Indeed the distinct-center calculation of [Cap §4](../prime-window/cap.md#4-the-loss-on-winners) bounds the probability at each determinant by $`O(1/(N^2 R))`$, using any fixed enclosing centered intervals.

For an integer uniform in this positive range the prime count has mean $`L+o(1)`$ and variance at most $`L+o(1)`$ by counting multiples of one prime and two distinct primes, since $`N^{2\gamma'}/R=o(1)`$. Cauchy gives (1).

The ordered positions 2 and 3 are unchanged across all products. The same $`D`$ and the same weight apply each time an original pair occurs. Hence (1) and the global pair cap bound the total positive deficit in replacing the score by $`\Omega(D)`$ times the score by

```math
O(1/\sqrt L)+o(1). \tag{2}
```

This use of the cap takes place before any per-product changes of time.

## 3. Projection and the determinant

In each product project onto $`G_0 t\bmod1`$. The normalized determinant $`D`$ is unchanged because the original numerator vector changes by an integral multiple of the divided label vector and the common factor cancels from its definition. Thus the local comparison and equality of mean marks in [Grid fibers transfer §3](../grid-fibers/transfer.md#3-large-common-factors-and-pair-caps) hold with the weight included, giving an upper bound by $`1+o(1)`$ times the sum with projected marks. There is no cap needed after this step.

Write $`g=(v_1,v_2,v_3)`$ and use $`\mathbf n`$ for the numerators after projection. Replace $`\Omega(D)`$ by $`\Omega(|A^0_1|)`$ with

```math
\mathbf A^0=(\mathbf v/g)\times\mathbf n.
```

This only enlarges the weight, since $`A^0_1`$ has magnitude $`D(v_2,v_3)/g`$. We may now retain only the restriction $`g\le L_0`$ and allow all triples with that restriction, using the nonnegative scores bounded by the product of the three marks.

## 4. Continuum main term

Follow [Grid fibers transfer §§1–2](../grid-fibers/transfer.md#1-expansion). The mark majorants, nonnegative interval majorants and every exact gcd expansion apply without change. For the mask divisors $`b_i`$, put $`v'_i=v_i/b_i`$, $`g'=(v'_1,v'_2,v'_3)`$, $`z_i=v'_i/g'`$ and $`n_i=b_i r_i`$. Then

```math
(\mathbf z\times\mathbf r)_1
  = \frac{g}{g' b_2 b_3} A^0_1.
```

The prefactor is a rational unit at every window prime, since $`g,g',b_i`$ are all of subpower size. Consequently the prime weight in the sum over the determinant coefficients $`\mathbf m=\mathbf z\times\mathbf r`$ is precisely $`\Omega(|m_1|)`$.

In place of the earlier tensor formula use [the one-prime tensor formula](tensor.md#1-formula), summing its conclusions over dyadic prime bands in the window. The new steps divide the respective $`a'_i`$, and the remaining hypotheses were verified in the cited expansion. The power saving is uniform among these subpower choices by subsequence contradiction. Summing the prime weights $`1/L`$ times the continuum factors $`1/\pi`$ gives exactly one. The continuum main term is thus unchanged. The uniform approximation errors for the geometric kernel are controlled by the same nonnegative tensor majorant as in that proof with the nonnegative prime weights included.

We conclude that the weighted projected upper bound on each product is at most the product of its three original single means up to an error arbitrarily small in subpowers, as in [Grid fibers transfer (1)](../grid-fibers/transfer.md). Sum these estimates over the products, taking their number into account in the choice of subpower parameters. The common $`1+o(1)`$ loss from §3 is harmless since the products of the single means have bounded sum by disjointness of the products. The remaining error is (2). Send the limiting reciprocal mass to infinity **after** the upper limit in $`N`$. This proves the marked hit estimate.
