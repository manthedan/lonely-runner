# Two estimates for prime scores

[Theorem and strategy](README.md) · [Frequency sum](rows.md) · [Matched input](input.md)

## 1. Blocks and coordinates

Write $`L=\log\log x`$, $`t_0=L^{1/3}`$, $`R=\exp(\exp(t_0))`$.
Subdivide $`[t_0,L]`$ into $`n=\lceil L(L-t_0)\rceil`$ equal
intervals $`(t_{j-1},t_j]`$, ignoring the first endpoint. Take
any set $`G`$ of primes in $`(R,x]`$ with

```math
H_n=\sum_{p\in G}\frac1p\ge L-M\sqrt L \tag{4}
```

for a fixed $`M`$. Denote by $`G_j`$ the primes of $`G`$ with
$`t_{j-1}<\log\log p\le t_j`$, and put

```math
H_j=\sum_{i\le j}\sum_{p\in G_i}\frac1p,\qquad H_0=0.
```

By the reciprocal prime estimate $`H_j\le t_j-t_0+O(1)`$
and $`H_j-H_i\le t_j-t_i+O(1)`$ for $`i\le j`$.
Also $`H_j-H_{j-1}\ll 1/L`$ since $`\sum_{a<\log p\le a+1}1/p \ll1/a`$ for $`a\ge1`$ by the elementary prime counting upper bound.

Use the [local spaces](../prime-counts/products.md#1-local-operators-and-a-bound)
$`L^2(\mathbb Q_p)`$, with additive Haar measure of mass one on
$`\mathbb Z_p`$. Take their tensor product with arbitrary outside
$`L^2`$ coordinates. At $`p`$ write $`h_0=1_{\mathbb Z_p}`$ and
$`h_k=1_{\{\nu_p=-k\}}/\sqrt{p^k-p^{k-1}}`$ for $`k\ge1`$.
Let $`V_p`$ be their closed span. Use $`Q_p`$ for the projection on
the positive indices in this span and $`L_p`$ for the operator
sending $`h_1`$ to $`h_0`$ and killing its orthogonal complement.
Write $`r_p=p^{-1/2}`$ and

```math
Z_p f(a_p)=r_p f(p a_p).
```

Use real frequencies $`\tau,c_j`$ and put

```math
\begin{split}
S_j&=\sum_{p\in G_j}r_p(\zeta_p Z_p+\bar\zeta_p Z_p^*),
  \qquad \zeta_p=e^{i(c_j-\tau)\log p},\\
S_{\le j}&=\sum_{i\le j} S_i,\qquad
C_j=\sum_{p\in G_j}p^{-1}\operatorname{Re}\zeta_p,\qquad
C_{\le j}=\sum_{i\le j} C_i.
\end{split} \tag{5}
```

These operators are commuting and self-adjoint on the full space.
The inputs will use the spaces $`V_p`$ at every prime in $`G`$.

## 2. Triangular factors

Here are the needed facts from
[the local factorization](../prime-counts/moments.md#2-factoring-off-the-first-row).
Take a subset $`D\subset G`$ and real $`|v_p|\le1`$ on it.
Write $`A_p`$ for the compression of
$`\exp(v_p r_p(\zeta_p Z_p+\bar\zeta_p Z_p^*))`$ to $`V_p`$ and
$`a_p^0`$ for its first diagonal entry. Then

```math
\begin{split}
\log a_p^0&=(v_p^2+2v_p\operatorname{Re}\zeta_p)/p+O(r_p^3),\\
A_p/a_p^0&=(I+B_p)^*\mathcal D_p(I+B_p),\\
B_p&=w_p L_p+B'_p,\qquad
w_p=v_p r_p\bar\zeta_p,\qquad
B'_p=B'_pQ_p,\quad \|B'_p\|\ll r_p^2.
\end{split} \tag{6}
```

Here $`B_p`$ sends the positive indices to $`h_0`$ and kills $`h_0`$.
Indeed the $`h_1,h_0`$ matrix element of $`Z_p`$ is
$`\sqrt{1-1/p}`$, giving the displayed linear term in the opposite
row through $`Z_p^*`$. The middle factor fixes $`h_0`$ and is
$`I+O(r_p)`$ on positive indices.

On the subspace with at most $`m\le L`$ positive indices among $`D`$
the middle product is $`I+O(L/\sqrt R)`$ by decomposing by the set
of positive indices. The right triangular product preserves this
subspace and equals

```math
\exp\!\left(\sum_{p\in D}B_p\right)
```

because $`B_p^2=0`$ and the summands commute. On that subspace

```math
\left\|\sum_{p\in D}w_p L_p\right\|
  \le\sqrt{m\sum_{p\in D}v_p^2/p},\qquad
  \left\|\sum_{p\in D}B'_p\right\|\ll\sqrt{L/R}. \tag{7}
```

Use Cauchy–Schwarz and $`\sum_{p\in D}\|Q_p f\|^2\le m\|f\|^2`$.
All these estimates are independent of the outside coordinates.

In particular if $`f`$ has at most $`m`$ positive indices among primes
in the first $`j`$ blocks and uses $`V_p`$ there, then for $`0\le v\le1`$

```math
\left\langle e^{v S_{\le j}}f,f\right\rangle
  \le
  \exp\left(v^2 H_j+2v C_{\le j}+2v\sqrt{m H_j}
  +O(L/\sqrt R)\right)\|f\|^2. \tag{8}
```

Here $`m`$ may be real, meaning at most its floor. No bounds on
$`L^1`$ or $`L^\infty`$ are used in (8).

## 3. Small parameters on the original inputs

Take $`f`$ using $`V_p`$ with uniformly bounded $`L^1,L^\infty`$ norms.
Assume at every point on its support

```math
\#\{p\in G:p\le y,\ a_p\notin\mathbb Z_p\}
  \le\log\log y\qquad(R\le y\le x). \tag{9}
```

For all real $`|\lambda_j|\le1/8`$, uniformly in all the phases,

```math
\begin{split}
  \left\langle \exp\!\left(\sum_{j=1}^n\lambda_j S_j\right)f,f\right\rangle
&=
  \exp\!\left(\sum_{j=1}^n\big(\lambda_j^2(H_j-H_{j-1})+
  2\lambda_j C_j\big)\right)\\
&\qquad{}\cdot(\|f\|^2+o(1)).
\end{split} \tag{10}
```

Indeed apply (6) with $`v_p=\lambda_j`$ on $`G_j`$. To replace
$`\prod(I+w_p L_p)f`$ by $`f+o(1)`$ in norm, repeat
[the ordered product estimate](../prime-counts/products.md#2-counting-the-competing-products)
with coefficient bound $`1/8`$ relative to $`r_p`$. We detail the
change since the profile coefficient in (9) has increased to one.
For the squared norm of the part with $`k\ge1`$ lowerings, the terms
from two products $`d\ge d'`$ cost $`\ll(1/8)^{2k}/d`$ at an input
point and require all $`k`$ primes of $`d`$ nonintegral there, with
measure weighted by $`|f|`$. For $`m\le\log\log d<m+1`$ there are at
most $`\binom{m+1}k`$ such $`d`$ and the cited count of $`d'`$ gives
a bound

```math
\ll k e^{-m} (1/8)^{2k}\binom{m+1}k
  \frac{(m+1+O(1))^{k-1}}{(k-1)!}
  \ll k e^{-m/3}.
```

For the last inequality use the $`k`$th term of $`(1+2/64)^{m+1}`$
and the $`(k-1)`$st term of $`\exp((m+1+O(1))/2)`$.
Sum over $`m\ge t_0-1`$, integrate using the $`L^1`$ bound and sum
square roots over $`k\le L`$. This proves the replacement. The
remaining right factors with $`B'_p`$ are handled by (7) since
$`B'_p L_p=0`$. Apply the middle product estimate and sum the first
line of (6). This proves (10).
