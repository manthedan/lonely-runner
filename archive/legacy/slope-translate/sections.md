# Integrals for the additive basis

[Main results and proof index](README.md)

Use [the derivative cost](orders.md#3-a-bound-on-the-derivative-cost) and the [width-$`D`$ basis](determinant.md#1-translation-invariant-polynomials).

## 1. Limits of the counts

For the central coefficient $`n=[z^{kD/2}]\,(1+\cdots+z^D)^k`$,

```math
\frac n{D^{k-1}}\to b_k=
  \frac1{(k-1)!}\sum_{j=0}^{\lfloor k/2\rfloor}
(-1)^j\binom kj(k/2-j)^{k-1}.
```

This follows by expanding $`(1-z^{D+1})^k/(1-z)^k`$. As the lower coefficients in (2) of that chapter sum to $`((D+1)^k-n)/2`$ by symmetry,

```math
W=\lim\frac{w}{Dn}=\frac{k-1/b_k}2.
```

The exponents in the additive basis divided by $`D`$ are exactly the mesh $`1/D`$ in

```math
0\le x_i\le1,\qquad x_k=0,\qquad
x_i+2\sum_{j>i}x_j\le k-i\quad(1\le i<k).
```

Thus this polytope has volume $`b_k`$ in its first $`k-1`$ coordinates. The continuous minimum $`c`$ of [the derivative cost (1)](orders.md#3-a-bound-on-the-derivative-cost) has limiting mean $`M`$ on the mesh equal to its integral divided by $`b_k`$. Compute the integral as the volume adjoining $`0\le z\le l`$, with one inequality per choice in the minimum,

```math
z\le l-i+\sum_{a\le i} x_a-\sum_{b\in I}x_b.
```

Selections containing $`k`$ can be omitted, since $`x_k=0`$ and a replacement in $`\{i+2,\ldots,k-1\}`$ is possible and only tightens the constraint.

## 2. Exact values

[The section checker](check_sections.py) uses the [rational vertex and cone algorithm](../ordered-slots/volume.md#3-exact-volume-algorithm) in [check_volume.py](../ordered-slots/check_volume.py). The input boxes are $`[0,1]^{k-1}\times[0,l]`$ and the cuts are precisely the two sets of inequalities above. There is an interior point, for instance by setting all the first $`k-1`$ coordinates equal to $`1/4`$ and $`z=1/8`$.

The resulting triples $`(k,b_k,M)`$ are

```math
\begin{aligned}
  &\left(6,\frac{11}{20},\frac{4716827}{7776000}\right),\\
  &\left(8,\frac{151}{315},\frac{1164419670589757243}{1299085782220800000}\right),\\
  &\left(9,\frac{259723}{573440},
    \frac{1267386487316344560054661}{1543845112284829315500000}\right).
\end{aligned}
```

These give $`M<W`$ and the strict comparisons in [the threshold table](orders.md#4-the-thresholds) by substitution.
