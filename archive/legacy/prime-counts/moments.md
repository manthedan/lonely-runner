# The exponential moments of the angle score

[Prime products](products.md) · [Frequency estimates](application.md)

## 1. A moment comparison

Use the notation and hypotheses of [Lemma 1](products.md#1-local-operators-and-a-bound).
Suppose in addition that $`f`$ uses at each $`p\in G`$ just the closed
span $`V_p`$ of the $`h_j`$, with the same arbitrary outside variables.
Use the commuting unitary dilations

```math
Z_p g(a_p)=p^{-1/2}g(p a_p)
```

on the full spaces. Take arbitrary complex phases $`\zeta_p`$ of
modulus one. For a subset of primes $`G`$ put $`H_G=\sum_{p\in G}1/p`$,
and put

```math
S=\sum_{p\in G}p^{-1/2}
(\zeta_p Z_p+\overline{\zeta_p} Z_p^*).
```

**Lemma 2.** For real $`|v|\le1`$,

```math
\langle e^{v S} f,f\rangle
  =\exp\left(v^2 H_G+2v\sum_{p\in G}\frac{\operatorname{Re}\zeta_p}p\right)
  \left(\|f\|_2^2+o(1)\right). \tag{11}
```

The error is uniform, including the choices of phases and $`v`$.

For the proof, put $`r_p=p^{-1/2}`$. Let $`A_p`$ be the compression
to $`V_p`$ of the local exponential at $`p`$ and set
$`a_p=\langle A_p h_0,h_0\rangle`$, using $`a_p`$ now for a scalar.
By direct scaling of the integral ball,
$`\langle Z_p^j h_0,h_0\rangle=r_p^{|j|}`$ for every integer $`j`$.
Expansion through the quadratic term gives

```math
\log a_p= (v^2+2v\operatorname{Re}\zeta_p)/p+O(p^{-3/2}).
\tag{12}
```

Indeed the linear term has mean $`2v r_p^2\operatorname{Re}\zeta_p`$,
the quadratic term has mean $`v^2r_p^2+O(r_p^4)`$ and the higher terms
have norm $`O(r_p^3)`$. It remains to bound the quadratic form of
$`\bigotimes A_p/a_p`$.

## 2. Factoring off the first row

In the decomposition into $`h_0`$ and the positive indices, write

```math
A_p/a_p =
  \begin{pmatrix}1&B_p\\ B_p^*&D_p\end{pmatrix}
  =
  \begin{pmatrix}1&0\\ B_p^*&1\end{pmatrix}
\begin{pmatrix}1&0\\0&D_p-B_p^*B_p\end{pmatrix}
\begin{pmatrix}1&B_p\\0&1\end{pmatrix}. \tag{13}
```

The second block on the middle diagonal is $`1+O(r_p)`$ in operator
norm since the exponent itself has norm at most $`2r_p`$.
Regard $`B_p`$ also as the operator sending positive indices to the
zero index by this row and killing $`h_0`$. We have

```math
B_p=v_p L_p+B_p',\qquad
|v_p|\le r_p+O(r_p^2),\quad \|B_p'\|\ll r_p^2.
\tag{14}
```

Indeed $`Z_p h_0`$ has positive component
$`\sqrt{1-1/p}\,h_1`$, and $`Z_p^* h_0`$ is supported on the integral
ball. Thus the linear term against the positive indices uses only
$`h_1`$ with magnitude at most $`r_p`$. The remaining error in norm is
$`O(r_p^2)`$, including normalization.


Take the tensor products in (13). The right triangular factors
together act by

```math
\prod_p(1+B_p')\prod_p(1+v_pL_p)
```

since $`B_p'L_p=0`$. By Lemma 1 the second product here sends $`f`$
to $`f+o(1)`$ in norm. This output uses only tensors with at most
$`\kappa L`$ positive indices. On that subspace
$`\prod_p(1+B_p')=\exp(\sum_p B_p')`$ is the identity up to $`o(1)`$
in norm. In fact, writing $`Q_p`$ for the local projection onto
positive indices, for every vector $`g`$ there,

```math
\left\|\sum_p B_p'g\right\|^2
  \le \sum_p\|B_p'\|^2\sum_p\|Q_p g\|^2
  \ll \frac{\kappa L}R\|g\|^2.
```

The subspace is preserved. Also the middle diagonal product is the
identity there up to $`O(\exp(O(L/\sqrt R))-1)`$ by orthogonal splitting
according to the set of positive indices. This proves the required
quadratic form estimate. Summing (12) proves (11).

## 3. Upper tails near the chosen frequency

Suppose $`H_G\sim L`$ and take phases
$`\zeta_p=e^{i(c-\tau)\log p}`$ for $`|c-\tau|\le1/(L^2\log x)`$.
For every fixed real $`b`$ we have

```math
\left\langle 1_{\{S\ge2H_G+b\sqrt{H_G}\}} f,f\right\rangle
  =\pi_b\|f\|^2+o(1),\qquad
\pi_b=\Pr(\mathcal N(0,2)\ge b)>0. \tag{15}
```

Indeed (11) with $`v=u/\sqrt{H_G}`$ gives the limiting exponential
moments of the spectral measure of $`(S-2H_G)/\sqrt{H_G}`$ at every
fixed real $`u`$, since the sum of real parts divided by $`p`$ is
$`H_G+O(L^{-3})`$. Along any subsequence where $`\|f\|^2`$ tends to
$`m`$, these moments tend to $`m e^{u^2}`$. They imply weak convergence
to $`m`$ times the indicated normal law. For example the bounds at
$`\pm 1`$ give tightness, and the bounds at $`\pm(2|u|+1)`$ pass each
moment to a weak limit, which is uniquely determined by the moments.
The limit has no atom at $`b`$. The subsequence argument gives the
stated uniformity. Polarization gives the corresponding inner product
for any two such vectors since their linear combinations obey the
same hypotheses with adjusted constants.
