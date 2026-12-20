# Numerator masks on parallel slices

[Statement](README.md) · [Spacing lemma](mesh.md) · [Completion](completion.md)

## 1. The density on a slice

For three rational vectors of rank two let $`r`$ be the primitive integer row of their dependence, fixed up to sign. Write $`R=|r|/N`$. Use intervals $`I_i\subset [-C,C]`$ for the scaled errors and $`\Phi=1_{I_1\times I_2\times I_3}`$. Allow empty intervals. Let $`f_r`$ be the density obtained by pushing the measure $`\Phi(y)\,dy`$ forward by $`y\mapsto r\cdot y/N`$. Thus

```math
f_r(t)=\int_{\mathbb R^3}\Phi(y)\delta(r\cdot y/N-t)\,dy,
  \qquad \int f_r=\prod_i |I_i|. \tag{2}
```

Here integration against the delta symbol means integration over the corresponding plane divided by $`R`$. We use closed intervals in upper bounds. This density is supported on $`|t|\le C' R`$ and has supremum and total variation $`O_C(1/R)`$. Indeed project first along a largest component of $`r`$ and convolve with the two remaining interval measures. The density is symmetric decreasing about its center by convolution, including the upper endpoint convention if only one component is nonzero. In particular for integers $`b\ge1`$,

```math
b\sum_{l\ne0} f_r(bl)\ll_C 1. \tag{3}
```

If the intervals are centered at zero this is at most $`\int f_r`$ by comparison on both half-lines, since the sample at zero is omitted.

Let $`F_i(n)`$ be bounded between zero and one and depend only on $`(n,v_i)`$. Take $`V`$ any common multiple of the speeds. On the finite group of triples of residues modulo $`V`$ set

```math
\omega_l=\mathbb E\left[\prod_i F_i(n_i)\ \middle|\
  r\cdot n=l\bmod V\right].
```

These conditional probabilities in the indicator case are well defined, as are the conditional means for general weights. Indeed $`r`$ is primitive. The definition is independent of the common multiple, by lifting each solution in equal numbers to any larger multiple of $`V`$.

For the divisibility masks $`F_i=1_{d_i\mid n_i}`$, $`d_i\mid v_i`$, this gives

```math
\omega_l=\frac{a}{d_1 d_2 d_3}1_{a\mid l},
  \qquad a=(r_1 d_1,r_2 d_2,r_3 d_3). \tag{4}
```

Indeed $`a`$ divides $`V`$ by primitivity of $`r`$. Conditional on divisibility the image is uniform on the multiples of $`a`$. Consequently (3) bounds $`\sum_{l\ne0}\omega_l f_r(l)`$ for such masks by $`O_C(1/(d_1 d_2 d_3))`$. This estimate will justify restoring the entire divisor expansion. For general masks the slice sum is bounded by a constant by (3) at $`b=1`$.

## 2. Spacing versus periods

Under the hypotheses of [Lemma 1](mesh.md#1-the-integer-row), outside a set of triples of mass $`o(1)`$,

```math
\sum_{l\ne0}\omega_l f_r(l)=
  \prod_i\left(|I_i|\,\mathbb E_{n\bmod v_i} F_i(n)\right)
  +o(1). \tag{5}
```

The error is uniform in the intervals in the prescribed range and in all the masks. To see this, take

```math
P=(r_1v_1,r_2v_2,r_3v_3).
```

By Möbius inversion every mask is a linear combination of the divisibility masks, so (4) shows $`\omega_l`$ depends only on $`(l,P)`$. Its mean over one period is $`\prod_i\mathbb E F_i`$ by averaging the original conditional expression. In using (4) here we need no bound on the cost of the inversion.

We have

```math
P\mid\prod_{i<j}(v_i,v_j)(r_i,r_j).
```

Indeed at each prime where $`p^h\mid P`$, let $`b_i=\min(h,\nu_p(v_i))`$, and order the indices with $`b_1\ge b_2\ge b_3`$. Then $`(v_1,v_2)`$ supplies $`b_2`$ powers and $`(r_2,r_3)`$ at least $`h-b_2`$. Thus $`P\le M^{180}`$ by [the gcd estimates](mesh.md#4-the-other-pairs), whereas $`R\ge M^\gamma`$.

Now expand the single function $`\omega_l`$ on the divisors of $`P`$. This costs at most $`\tau(P)^2`$ in absolute coefficient sum since its values are in $`[0,1]`$. On each progression $`b\mid l`$ the sum of $`f_r(l)`$ differs from $`b^{-1}\int f_r`$ by $`O_C(1/R)`$ by bounded variation, including deletion of zero. Thus the total error in (5) is $`O_C(\tau(P)^2/R)=o_M(1)`$. This tends to zero off arbitrarily small mass by Lemma 1.
