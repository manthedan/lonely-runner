# Modular inverses averaged over index lattices

[Main results and proof index](README.md)

## 1. A rectangular sum

Fix $`d\ge2`$, a constant $`C>1`$ and side lengths $`L_i\to\infty`$ with $`\prod_i L_i\asymp N`$. Put $`L_*=\min_i L_i`$ and $`e=2^{-d}`$. Allow integer $`d`$ by $`d`$ matrices $`A`$ with

```math
|A_{ij}|\le C L_i,\qquad q=|\det A|\asymp N,
```

with fixed comparison constants. We use just those with cyclic quotient $`\mathbb Z^d/A\mathbb Z^d`$. For each choose a surjection

```math
\lambda:\mathbb Z^d\longrightarrow\mathbb Z/q,\qquad
\ker\lambda=A\mathbb Z^d
```

and write $`\alpha_i=\lambda(e_i)`$ on the unit vectors. Let $`z\in\mathbb Z^d`$ be any primitive vector, allowed to depend on $`N`$.

Write $`x_{\widehat i}`$ for all entries of a column $`x`$ except the $`i`$th. For each $`A`$ choose arbitrary one-bounded functions $`f_i(x_{\widehat i})`$ and intervals $`I_i\subset [-CL_i,CL_i]`$. Write $`\bar u`$ for inverse modulo $`q`$ and $`e_q(v)=\exp(2\pi i v/q)`$. For $`h\ne0`$ and any unit $`a`$ modulo $`q`$, set

```math
S_A(h)=
  \sum_{\substack{x_i\in I_i\cap\mathbb Z\\(\lambda(x),q)=1}}
\prod_{i=1}^d f_i(x_{\widehat i})\
e_q\big(h a\lambda(z)\overline{\lambda(x)}\big).
```

All choices except $`z`$ can vary arbitrarily with $`A,h`$. Our estimate for $`T\ge1`$ is

```math
\frac1{N^{d+1}}\sum_A\sum_{h\ne0}
(1+|h|/T)^{-2}|S_A(h)|
  \ll_\epsilon T\left(L_*^{-e}+N^{-e/2+\epsilon}\right)
  \qquad(\epsilon>0). \tag{1}
```

All constants can depend on $`d`$ and the fixed box and determinant bounds.

## 2. Completion after differencing

Fix $`A,h`$ and abbreviate $`b=h a\lambda(z)`$. Write $`K(u)=e_q(b\bar u)`$ on the units and zero otherwise. Apply Cauchy–Schwarz successively, at step $`i`$ averaging in $`x_i`$ and removing the bounded factor independent of $`x_i`$. This gives

```math
\left(\frac{|S_A(h)|}{N}\right)^{2^d}
  \ll \frac1{N^2}
\sum_{|v_i|\le2CL_i}
  \left|\sum_{x_i\in I_i\cap(I_i-v_i)\cap\mathbb Z}
F_v(\lambda(x))\right|,
  \qquad
F_v(u)=\prod_{\sigma\in\{0,1\}^d}
\mathcal C^{|\sigma|}
K\!\left(u+\sum_i \sigma_i\alpha_i v_i\right), \tag{2}
```

where $`\mathcal C`$ means complex conjugation. Indeed pad the $`I_i`$ to boxes of lengths comparable to $`L_i`$ by zero extension of the kernel in $`x`$ and use normalized averages. Each step introduces two copies of $`x_i`$, with difference $`v_i`$. The contribution of any $`v`$ with a zero entry to the right side in aggregate is $`O(L_*^{-1})`$.

At any fixed $`v`$ the inner absolute sum is bounded by

```math
O\big((\log(2N))^d\big)
\max_{c\bmod q}
  \left|\sum_{u\bmod q} F_v(u)e_q(cu)\right|. \tag{3}
```

In fact the $`q`$ frequency points $`(k\alpha_i/q)_i\bmod1`$ are distinct by surjectivity. Their differences cannot have representatives $`y`$ with all $`|y_i|<c_0/L_i`$ for sufficiently small $`c_0>0`$, except for the zero difference. Otherwise $`A^T y`$ has integral entries of absolute value less than one and hence $`y=0`$. Thus

```math
\sum_{k\bmod q}\prod_i\min\{L_i,\|k\alpha_i/q\|^{-1}\}
  \ll N(\log(2N))^d,
```

by covering the torus by boxes of widths $`c_0/L_i`$ and summing harmonic series, with $`1/0=+\infty`$. Fourier expansion modulo $`q`$ and the geometric series bound prove (3).

## 3. The completed sums

Write $`Q(q)=\prod_{p^a\parallel q,\ a\ge2}p^a`$. We claim that the maximum in (3) is

```math
\ll_\epsilon q^{1/2+\epsilon}
Q(q)^{1/2}
\gcd\left(q,b\prod_i\alpha_i v_i\right)^{1/2}. \tag{4}
```

Consider a prime $`p\parallel q`$ with $`p>d`$ and $`b\prod_i\alpha_i v_i\ne0\bmod p`$. The Chinese remainder theorem gives a local phase with rational function, up to a nonzero scalar,

```math
cX + b\sum_{\sigma\in\{0,1\}^d}
  \frac{(-1)^{|\sigma|}}{X+\sum_i\sigma_i t_i},
  \qquad t_i=\alpha_i v_i\bmod p.
```

Even when shifts coincide, a simple finite pole remains. Indeed the signed multiplicities of the shifts are the coefficients of

```math
\prod_i(1-Y^{t_i})
\pmod {Y^p-1}
```

over $`\mathbb F_p`$, taking representatives $`1\le t_i<p`$. This product has order exactly $`d`$ at one, so it does not vanish modulo $`(Y-1)^p=Y^p-1`$. Hence some combined residue is nonzero.

A simple pole precludes the form $`g^p-g+c'`$ over $`\mathbb F_p(X)`$, since the pole orders of $`g^p-g`$ are multiples of $`p`$. The [one-variable Weil bound, Polymath, Lemma 4.2](https://msp.org/ant/2014/8-9/ant-v8-n9-p03-p.pdf#page=32) bounds the resulting complete sum by $`O_d(\sqrt p)`$. At most $`2^d`$ additional points have to be omitted for the unit conditions where the displayed rational function has canceled a pole. This holds for every additive twist. For prime powers in $`Q(q)`$, primes dividing $`b\prod_i\alpha_i v_i`$ and primes at most $`d`$ use the trivial bound. Multiplying, with the bounded factor per prime absorbed in $`q^\epsilon`$, proves (4).

For nonzero shift entries use

```math
\sum_{1\le |v_i|\le2CL_i}\gcd(q,v_i)^{1/2}
  \ll L_i\sum_{g\mid q}g^{-1/2}\ll_\epsilon L_i N^\epsilon.
```

Then (2)–(4) show

```math
|S_A(h)|/N
  \ll_\epsilon L_*^{-e}
  +N^{-e/2+\epsilon}
  \left(Q(q)\gcd(q,h)G_z(A)
\prod_{i=1}^d G_{e_i}(A)\right)^{e/2}, \tag{5}
```

where $`G_w(A)=\gcd(q,\lambda(w))`$. In deriving (5), use $`\gcd(q,uv)\le\gcd(q,u)\gcd(q,v)`$ even for zero residues.

## 4. Averaging the arithmetic losses

We have

```math
\sum_A G_w(A)^{1/2}\ll N^d,\qquad
\sum_A Q(q)^{1/2}\ll_\epsilon N^{d+\epsilon} \tag{6}
```

uniformly in each prescribed primitive $`w`$.

Here are the lattice counts. A lattice of index $`g`$ in $`\mathbb Z^d`$ containing the $`d`$ independent columns of an allowed $`A`$ has $`O(N/g)`$ points in the column box. Indeed after rescaling the box to a unit box its covering radius is bounded by using the parallelepiped of those columns. Tiling by nearest-point cells of volume comparable to $`g/N`$ gives the bound. The number of index-$`g`$ kernels of surjections onto $`\mathbb Z/g`$ is at most $`g^d/\varphi(g)`$, since there are at most $`g^d`$ homomorphisms and multiplication by units acts freely on the surjections with unchanged kernel. If the kernel must contain $`w`$, the bound is $`g^{d-1}/\varphi(g)`$ since $`w`$ extends to an integral basis.

Now $`g\mid G_w(A)`$ puts every column in such a kernel containing $`w`$ by reduction of $`\lambda`$ modulo $`g`$. Thus at most

```math
\frac{g^{d-1}}{\varphi(g)}
O\left(\frac Ng\right)^d
  \ll_\epsilon N^d g^{-2+\epsilon}
```

matrices contribute. Summing with weight $`\sqrt g`$ proves the first part of (6). At a fixed $`q\asymp N`$ the general kernel bound gives $`O_\epsilon(N^{d-1+\epsilon})`$ choices of $`A`$. Also

```math
\sum_{q\le C' N} Q(q)^{1/2}
  \le C'N\sum_{\substack{s\le C'N\\ s\ {\mathrm{squarefull}}}} s^{-1/2}
  \ll N\log(2N)
```

since each such $`s`$ is $`a^2 b^3`$ for some positive $`a,b`$. This proves (6).

For each $`q`$ we have

```math
\sum_{h\ne0}(1+|h|/T)^{-2}\gcd(q,h)^{e/2}
  \ll T\sum_{g\mid q} g^{-1+e/2}
  \ll_\epsilon T N^\epsilon
```

by summing nonzero multiples of each divisor. The $`L_*^{-e}`$ term in (5) uses only the sum of the unmodified weights, $`O(T)`$. Finally $`(d+2)e\le1`$, so Hölder and (6) control the other $`d+2`$ factors in (5) after summation over $`A`$, with total $`O_\epsilon(N^{d+\epsilon})`$. This proves (1), decreasing the intermediate $`\epsilon`$ as needed.
