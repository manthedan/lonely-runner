# Bounding products that lower the first shells

[Theorem](README.md) · [Exponential moments](moments.md)

## 1. Local operators and a bound

Fix $`0<\kappa<c_*`$ in (2) and choose $`0<t<1`$ with

```math
\gamma=1-t-\kappa\log(1+1/t)>0. \tag{4}
```

Let $`x\to\infty`$, $`L=\log\log x`$ and $`R=\exp(\exp(L^{1/3}))`$.
Use any set $`G`$ of primes in $`[R,x]`$. At each prime take
$`L^2(\mathbb Q_p)`$ for additive Haar measure normalized to mass
one on $`\mathbb Z_p`$. Put

```math
h_0=1_{\mathbb Z_p},\qquad
h_j=\frac{1_{\{\nu_p(a_p)=-j\}}}{\sqrt{p^j-p^{j-1}}}
  \quad(j\ge1).
```

Write $`L_p`$ for the operator sending $`h_1`$ to $`h_0`$ and killing
its orthogonal complement, tensored with the identity elsewhere.
Throughout use the product over $`G`$ with an arbitrary additional
measure space. At a point $`a`$ count

```math
b_y(a)=\#\{p\in G:p\le y,\ a_p\notin\mathbb Z_p\}.
```

**Lemma 1.** Suppose $`\|f\|_1,\|f\|_\infty\le C`$ with $`C`$ fixed,
and on its support we have

```math
b_y(a)\le\kappa\log\log y\qquad (R\le y\le x).
\tag{5}
```

For arbitrary scalars $`|v_p|\le p^{-1/2}(1+C/\sqrt p)`$,

```math
\left\|\prod_{p\in G}(1+v_p L_p) f-f\right\|_2=o(1). \tag{6}
```

The error is uniform in $`f,G`$ and the outside measure space. The
scalars may also depend measurably on the outside coordinates under
the same bounds.

## 2. Counting the competing products

For a nonempty subset $`D`$ of $`G`$ write $`d=\prod_{p\in D}p`$.
Consider the terms with $`|D|=k\ge1`$ in (6), and use

```math
A_D=\prod_{p\in D}p^{-1/2} L_p.
```

For nonzero terms $`k\le\kappa L`$ by (5), so the coefficient of
$`A_D`$ has modulus at most $`(1+C/\sqrt R)^{\kappa L}\le2`$. Set
$`F=|f|`$. Since $`A_D`$ preserves nonnegativity, the squared norm of
the sum of these terms is bounded by

```math
8\sum_{\substack{|D|=|D'|=k\\d\ge d'}}
\int F\, A_D^* A_{D'} F. \tag{7}
```

Here $`d'`$ is the product for $`D'`$. Ordering the two products uses
the symmetry of the real scalar product.

In $`L^\infty`$ the norm of $`p^{-1/2}L_p`$ is $`\sqrt{1-1/p}\le1`$,
by integration over the first shell. The adjoint has norm
$`1/\sqrt{p(p-1)}`$, with output supported on that shell. Therefore

```math
A_D^* A_{D'}F \le
  \frac{2C}d \prod_{p\in D}1_{\{\nu_p(a_p)=-1\}} \tag{8}
```

for large $`L`$, also when $`D,D'`$ intersect.

For each $`d`$ the number of possible $`d'\le d`$ is at most

```math
C_1\frac{k d}{\log d}
  \frac{(\log\log d+C_1)^{k-1}}{(k-1)!}. \tag{9}
```

Indeed the largest prime of $`d'`$ is at least $`R`$ and the remaining
product $`m`$ is at most $`d^{1-1/k}`$. By the elementary prime counting
upper bound there are $`O(kd/(m\log d))`$ possibilities for that
largest prime. Sum $`1/m`$ by expanding the $`(k-1)`$st power of
$`\sum_{p\le d}1/p\le\log\log d+C_1`$, with the empty product when
$`k=1`$.


## 3. The logarithmic count

Use (7)–(9) and fix a point of the support of $`F`$. Group the
products $`d`$ with $`m\le\log\log d<m+1`$, now using $`m`$ as an integer
bin. They have $`m\ge L^{1/3}-1`$. The number of possible $`D`$ of
size $`k`$ giving a nonzero integrand is at most

```math
\binom{\lfloor\kappa(m+1)\rfloor}{k},
```

by (5) applied through $`\min(x,\exp(\exp(m+1)))`$ and by (8).
The total coefficient at this point from the bin, outside the
factor $`F`$, is thus bounded by a constant times

```math
\begin{aligned}
  k e^{-m}
    \binom{\lfloor\kappa(m+1)\rfloor}{k}
    \frac{(m+1+C_1)^{k-1}}{(k-1)!}
  &\le k e^{-m}t
    (1+1/t)^{\kappa(m+1)}
    \exp(t(m+1+C_1))\\
  &\ll k\exp(-\gamma m).
\end{aligned} \tag{10}
```

For the inequality use the $`k`$th term of the binomial power and
the $`(k-1)`$st term of the exponential series. Integrate using the
$`L^1`$ bound and sum over $`m`$. This bounds (7) by
$`O(k\exp(-\gamma L^{1/3}))`$. Summing its square roots over the at
most $`\kappa L`$ values of $`k`$ proves (6).
