# A score on pairs of projection outcomes

[Theorems](README.md) · [Counting application](application.md)

## 1. Two kinds of primes

Take the [prime product setting](../prime-counts/products.md#1-local-operators-and-a-bound)
with
$`L=\log\log x,\ R=\exp(\exp(L^{1/3}))`$.
Use disjoint sets $`G,B`$ of primes in $`[R,x]`$, with respective
reciprocal sums $`H_g,H_b`$. At each use the orthonormal indicators
$`h_0,h_j`$ of the integral ball and the shells of valuation $`-j`$
for $`j>0`$. These refer to the local variable $`a_p`$.
Let $`f`$ use only these factors, with arbitrary outside coordinates.
Suppose its $`L^1,L^\infty`$ norms are bounded by a fixed constant.
On its support assume

```math
\begin{split}
\#\{p\in G\cup B:p\le y,\ a_p\notin\mathbb Z_p\}
&\le\kappa\log\log y\qquad(R\le y\le x),\\
\#\{p\in B:a_p\notin\mathbb Z_p\}&\le b
\end{split} \tag{4}
```

with $`0<\kappa<c_*`$ and $`b\ge0`$.

Fix real $`\tau,c`$. At $`p\in G`$ use exactly the score summand of
[the angle estimate](../prime-counts/moments.md#1-a-moment-comparison),

```math
r_p\left(e^{i(c-\tau)\log p} Z_p+e^{-i(c-\tau)\log p} Z_p^*\right),
  \qquad r_p=p^{-1/2},\quad Z_p h(a_p)=r_p h(p a_p). \tag{5}
```

At $`p\in B`$ include the unit vertical factor $`1_{\mathbb Z_p}(\ell_p)`$
and take any coefficient in $`p\mathbb Z_p`$. Use
[the isometry (9)](../prime-exceptions/blocks.md#3-a-two-dimensional-space-at-each-active-bad-prime)
with its notation $`V_{p,\tau}`$, in coordinates $`N,A,D`$ there.
The $`A,D`$ pair is called active. On this pair take the self-adjoint
matrix

```math
W_p(c)=
  \begin{pmatrix}
1 & \frac56 e^{ic\log p}\\
  \frac56 e^{-ic\log p} & 1
\end{pmatrix}. \tag{6}
```

It has eigenvalue $`11/6`$ in direction
$`(e^{ic\log p},1)/\sqrt2`$ and $`1/6`$ on the orthogonal direction.
The score summand at $`p\in B`$ is $`\log W_p(c)`$ on the active pair
and zero on $`N`$. Write $`S(c)`$ for the sum over both kinds of
primes. Write $`V_\tau`$ for the tensor of these isometries on $`B`$,
acting as the identity on $`G`$.


For real $`v`$ put

```math
m(v)=\frac{(11/6)^v+(1/6)^v}{2},\qquad
d(v)=\frac{(11/6)^v-(1/6)^v}{2},
  \qquad C_I(s)=\sum_{p\in I}\frac{\cos(s\log p)}p.
```

Use $`v=1`$ or $`-v_0\le v\le0`$ with $`v_0>0`$ a sufficiently small
absolute constant. Then $`m(v)\ge1`$. This is equality at 0 and 1,
and $`m'(0)=\frac12\log(11/36)<0`$.

**Lemma.** Uniformly on these parameters,

```math
\begin{split}
\langle e^{v S(c)} V_\tau f,V_\tau f\rangle
  \ll \exp\big(&v^2 H_g+2v C_G(\tau-c)\\
&+2(m(v)-1)H_b+2d(v)C_B(\tau-c)
  +b\log m(v)\big).
\end{split} \tag{7}
```

The implicit constant may depend on $`\kappa`$ and the original
norm bounds.

## 2. The compression in one active pair

At $`p\in B`$ abbreviate $`m=m(v),\,d=d(v)`$. On the input span
$`h_0,h_1,\ldots`$ let $`A_p`$ be the compression of the local
exponential via $`V_{p,\tau}`$. It is the identity plus the compression
of the active matrix $`W_p(c)^v-I`$, whose diagonal is $`m-1`$ and
whose off-diagonal entries have modulus $`|d|`$.

We give the local bounds in operator norm including the infinitely
many positive indices. Put
$`g_j=\sqrt p\,1_{p\mathbb Z_p}(\ell_p) h_j(a_p)`$ and
$`\zeta=e^{i\tau\log p}`$. The active part on $`h_0`$ is
$`r_p(\zeta g_0,g_0)+O(r_p^2)`$. On the span of the positive indices
the active map is

```math
h_j\longmapsto(\zeta g_{j-1},0)\qquad(j\ge1)
```

up to operator norm $`O(r_p^2)`$. Indeed by
[the exact projections (9)–(11)](../marked-annuli/annuli.md#3-exact-prime-projections)
only $`h_1`$ has any error there, a coefficient change
$`\sqrt{1-1/p}-1`$ and the $`D`$ image of $`h_0`$ multiplied by
$`-1/\sqrt{p-1}`$. These statements hold at every valuation of the
coefficient, including the zero coefficient.


Let $`D_p`$ multiply the positive indices by $`\sqrt m`$ and fix
$`h_0`$, and set $`A_p'=D_p^{-1}A_pD_p^{-1}`$. Its first diagonal
entry $`a_p^0`$ satisfies

```math
\log a_p^0=
  \frac{2}{p}(m-1+d\cos((\tau-c)\log p))+O(p^{-3/2}). \tag{8}
```

Its compression to positive indices is $`I+O(r_p^2)`$. The first
row against positive indices is a multiple of the coordinate for
$`h_1`$, up to error $`O(r_p^2)`$ in norm. That multiple is bounded by

```math
r_p (m-1+|d|)/\sqrt m.
```

This follows by taking inner products of the leading active maps,
since $`g_0`$ is orthogonal to every $`g_j`$ with $`j>0`$. The bound
is at most $`r_p`$ for the allowed $`v`$, since the ratio is $`5/6`$ at
$`v=1`$ and tends to zero at $`v=0`$.

## 3. The product

For $`p\in G`$ use $`D_p=I`$ and take for $`A'_p`$ the compression of
the exponential of $`v`$ times (5). By
[the first-row calculation](../prime-counts/moments.md#2-factoring-off-the-first-row)
the corresponding row again has coefficient bounded by $`r_p`$
and error in norm $`O(r_p^2)`$, and its compression to positive
indices is $`I+O(r_p)`$. Its first diagonal entry satisfies

```math
\log a_p^0=
  \frac{v^2+2v\cos((\tau-c)\log p)}{p}+O(p^{-3/2}). \tag{9}
```

Apply the same triangular factorization there to
$`\bigotimes_{p\in G\cup B}(A'_p/a_p^0)`$, testing on

```math
f'=m(v)^{-b/2}\big(\bigotimes_p D_p\big)f.
```

In fact the operator on the right in this expression, including
its scalar, multiplies the function by at most one on its support
by (4). It does not change that support. Hence the $`L^1,L^\infty`$
bounds and the hypothesis of
[the prime product estimate](../prime-counts/products.md#1-local-operators-and-a-bound)
are preserved.


Specifically the normalized first row on positive indices is a
multiple of the lowering $`|h_0\rangle\langle h_1|`$ with coefficient
bounded by $`r_p+O(r_p^2)`$, plus an error of norm $`O(r_p^2)`$.
The product of the associated right triangular factors acts on
$`f'`$ as the identity up to $`o(1)`$ in norm. This follows as in the
cited calculation by the prime product estimate on the lowerings
and Cauchy–Schwarz on the errors, since only $`\kappa L`$ positive
indices occur in any tensor. The middle diagonal product is bounded
by $`\exp(O(L/\sqrt R))`$ on the same subspace. Thus the quadratic
form on $`f'`$ is bounded. Restore the scalar $`m(v)^b`$ and sum
(8)–(9) to obtain (7).
