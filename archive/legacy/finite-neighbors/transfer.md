# Two changes of scale at an endpoint

[Results](README.md) · [Counting lines](lines.md) · [Neighbors](neighbors.md)

## 1. The exact weights

Integrate on $`E`$ with $`dh/h`$ and write

```math
\langle f\rangle=\int_0^\infty\mathbb E_h^E f\,\frac{dh}{h}.
```

This measure is preserved under (1) and under all finite translations. Roots mean points $`x`$ of $`Z`$ with $`z_x\in K`$. In sums below use only such roots, and likewise take partners with labels in $`K`$. Write $`p\mid d`$ for $`d\in pK`$ if $`d\in K`$.

For $`T`$ large use primes $`p\in[T,\exp((\log T)^2)]`$, with $`A=\sum_p1/p\to\infty`$ by the prime number theorem. Use either choice of $`q`$ from (8), with probabilities $`a_{pq}`$. For each source root let $`j`$ be the ordinary representative in $`[0,p)`$ of $`z_x\bmod p`$. With $`j'`$ uniform among $`0,\ldots,q-1`$ make the change

```math
t=q/p,\qquad \omega'=D_t(\omega-(0,j))+(0,j'),\qquad h'=th. \tag{9}
```

The notation translates the sample, thus $`s_{x'}=t s_x`$ and $`z_{x'}=t(z_x-j)+j'`$. The target root lies in $`K`$. The frames change by (3) independently of $`j,j'`$.

For any nonnegative tests $`f_q`$ at a root,

```math
\frac1A\sum_{p,q}a_{pq}
  \left\langle\sum_x\mathbb E_{j'} f_q(\omega',h',x')\right\rangle
  =\left\langle\sum_x\sum_q b_q f_q(\omega,h,x)\right\rangle,
  \qquad b_q=\frac1A\sum_p \frac pq a_{pq}. \tag{10}
```

Indeed for fixed $`p,q,j,j'`$ the bijection sends the roots in $`j+pK`$ exactly to those in $`j'+qK`$. Sum over $`j`$ and average over $`j'`$. A partner in the target with label difference divisible by $`q`$ comes exactly from a source partner with label difference divisible by $`p`$.

In both experiments

```math
\sup_q b_q=O_\epsilon(1/A),\qquad
m_T=\sum_q b_q/q=\frac1A\sum_p\frac1p\sum_q a_{pq}(p/q)^2
\asymp_\gamma 1. \tag{11}
```

For the maximum, each possible $`p`$ lies in a fixed relative interval about $`q`$ and $`a_{pq}=O_\epsilon(\log p/p)`$, by the prime number theorem. For the first experiment $`m_T\ge1/4`$, uniformly in $`\epsilon`$.

## 2. Restricting the tests

Write $`J_H=[\gamma H/2,2H]`$. Consider ordered distinct pairs with times in $`[-4b,4b]`$, and write $`d=z_y-z_x`$. Both

```math
\left|\frac1A\sum_{p\mid d}1-1\right|,\qquad
  \left|\sum_{q\mid d}b_q-m_T\right| \tag{12}
```

have integral tending to zero against these pairs and $`h\in J_H`$ in the measure $`\langle\cdot\rangle`$.

Indeed we can bound the restricted integral by $`1/e`$ times the unrestricted one. Under the dominating product intensity the difference $`d`$ is Haar in $`K`$, so each centered sum has variance $`O_\epsilon(1/A)`$ by independent coordinates and (11).

Thus one may impose arbitrary further restrictions inside either absolute error. In particular, take the exceptional set of samples and widths where the [line estimates](lines.md#2-estimates-on-the-actual-frame-sample) fail for some $`p\ge T`$. The ordered count weighted by $`A^{-1}\sum_{p\mid d}1`$ on this set tends to zero. This follows from (12), then dominated convergence for the unweighted integrable pair count. It applies even when the exception and the choice of counted pairs depend on each other.

## 3. A bound at the target root

In the second experiment we need a different replacement. Fix one index $`i`$ and count short vectors, in the target variables of the right side of (10), by

```math
M_i=\#\{v\in\Lambda_i:0<|v|<\delta_i\},\qquad
M_i(q)=\#\{v\in L_{i,q}:0<|v|<\delta_i\}.
```

At fixed thresholds,

```math
\left\langle 1_{\{h\in J_H\}}
  \left|\sum_q b_q M_i(q)-m_T M_i\right|\right\rangle
  \longrightarrow0. \tag{13}
```

Given the lattice, each vector with nonzero reduction at $`q`$ lies in the hyperplane with probability

```math
\frac{q^{r_i-1}-1}{q^{r_i}-1}=\frac1q+O(q^{-r_i}).
```

For each fixed vector on these primes the centered indicators are independent, so their weighted sum has variance $`O_\gamma(1/A)`$. Summing the ensuing first absolute moment estimates, including the error in replacing probabilities by $`1/q`$, costs $`o_T(1)\mathbb E_h^E M_i`$.

Vectors with zero reduction are in $`q\Lambda_i`$. Their weighted contribution is $`O(\delta_i^{r_i}\sum_q b_q/q^{r_i})=o_T(1)`$ by (4) and (11). This proves (13). It remains true with the integrand multiplied by the number of roots in $`[-b,b]`$. Indeed the absolute error is measurable given $`(\mathcal I_F,h)`$, and the conditional mean of the number of roots there is at most $`2bC`$. This argument would require extra hypotheses for the number of pairs in place of the number of roots.
