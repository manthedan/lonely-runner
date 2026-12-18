# Testing strips against a fixed number of directions

[Main results and proof index](README.md)

## 1. The estimate

Fix $`k\ge1`$, $`D\ge1`$ and $`0<\kappa\le1`$. Take nonzero integral covectors $`u_1,\ldots,u_k`$, pairwise nonparallel, and a list of at most $`N`$ nonzero integral covectors $`w_v`$, none parallel to any $`u_j`$. Each vector on the list is repeated at most $`N^{1-\kappa}`$ times. All coordinates are at most $`N^D`$ in absolute value. The list can have many entries on a common line.

Write $`a_v`$ for the gcd of the two coordinates of $`w_v`$, taken positive. Let $`I_v`$ be a half-open interval in $`\mathbb R`$ of length $`\ell_v\in[N^{-D},1]`$, and let $`\omega_v`$ be a function on the positive divisors of $`a_v`$ bounded by one in modulus. Put

```math
\begin{aligned}
  Y_v(x)&=\ell_v^{-1}\sum_{n\in\mathbb Z}
    \omega_v(\gcd(a_v,n))\mathbf1_{I_v}(w_v x-n),\\
  \mu_v&=a_v^{-1}\sum_{n\bmod a_v}\omega_v(\gcd(a_v,n)).
\end{aligned}
```

The function $`Y_v`$ is well defined on $`\mathbb T^2`$, since changing a lift shifts $`w_v x`$ by a multiple of $`a_v`$. Its integral against normalized Haar measure equals $`\mu_v`$ by using the uniform coordinate $`(w_v/a_v)x`$ modulo one.

For complex functions $`B_i`$ on $`\mathbb T`$ bounded by one with total variation at most $`N^D`$, we claim, uniformly,

```math
\frac1N\sum_v\left|\int_{\mathbb T^2}
(Y_v(x)-\mu_v)\prod_{i=1}^k B_i(u_i x)\,dx\right|=o(1). \tag{6}
```

Choose a prime $`P\in[N^A,2N^A]`$ with $`A>10D+10`$ fixed, and put $`G=\mathbb Z/P\mathbb Z`$. Replacing each integral by the mean over points $`x/P`$ with $`x\in G^2`$ costs $`O_k(N^{3D}/P)`$. Indeed in either variable the variation of each composed $`B_i`$ or of $`Y_v`$ is $`O(N^{2D})`$, uniformly in the other variable. For $`Y_v`$ this follows by counting endpoints and multiplying by the height bound $`N^D`$. Use the product rule for variation and one-dimensional quadrature in succession. We henceforth use the grid, writing $`x`$ for the column in $`G^2`$ and allowing arbitrary functions $`F_i`$ on $`G`$ bounded by one in place of the sampled $`B_i`$.

Define

```math
H_v(x)=Y_v(x/P)-\mu_v,\quad
J_v=\{t\in G:t/P\bmod1\in I_v\bmod1\},\quad
W_v(x)=1+\ell_v^{-1}\mathbf1_{J_v}(w_v x).
```

We have $`|H_v|\le W_v`$ and $`\mathbb E_x W_v=2+O(N^D/P)`$. Moreover $`H_v`$ is a function of $`w_v x`$ in $`G`$. Indeed $`(w_v/a_v)x`$ is determined there by this value, since $`a_v`$ is invertible. The covector pairs required to be nonparallel remain independent over $`G`$ since their nonzero determinants have absolute value smaller than $`P`$.

## 2. Ordering the tests

Write $`[u,w]`$ for the determinant of two covectors. Call an index exceptional at $`j`$ if its integer value $`[u_j,w_v]`$ occurs more than $`N^{1-\kappa/4}`$ times. There are at most $`N^{\kappa/4}`$ exceptional values per position. Indices exceptional at two positions number $`O_k(N^{1-\kappa/2})`$, by the multiplicity bound since the two determinant values determine $`w_v`$. Discard them at cost $`o(1)`$ by the first moment of $`W_v`$.

Partition the remaining indices into $`k`$ parts according to their unique exceptional position, choosing arbitrarily when there is none. Work along subsequences, in one part at a time of size $`\gg N`$, since a part of size $`o(N)`$ is negligible. By relabeling take its designated position to be $`1`$, and write $`\mathbb E_v`$ for the uniform average in this part.

For each $`i<j`$ use the step

```math
d_j(v)=\frac{[u_j,u_i]}{[u_j,w_v]}
```

in $`G`$, suppressing the dependence on $`i`$. These steps satisfy [the Fourier hypothesis (1)](boxes.md#1-setting). Indeed, given nonzero $`b\in G`$, the condition $`|b d_j(v)|_P\le N^{D+1}`$ requires an integer $`m`$, $`0<|m|\le N^{D+1}`$, with

```math
m[u_j,w_v]\equiv b[u_j,u_i]\pmod P.
```

Its left side has absolute value smaller than $`P/2`$ and is thus one fixed nonzero integer. This integer has $`N^{o(1)}`$ signed divisors. Since $`j>1`$, each possible determinant occurs at most $`N^{1-\kappa/4}`$ times. Thus we can use (1) with $`\xi=\kappa/5`$.

## 3. Replacing a test

Proceed in the order $`i=1,\ldots,k`$. Assume each $`F_j`$ for $`j<i`$ has been replaced by a bounded-complexity [periodic nilsequence](cubes.md#1-conventions) of modulus at most one, using the same notation. We show that the average over $`v`$ of

```math
|T_v(f)|=\left|\mathbb E_{x\in G^2} H_v(x) f(u_i x)
\prod_{j\ne i} F_j(u_j x)\right|
```

is arbitrarily small for $`|f|\le1`$ of sufficiently small $`U^l`$ norm with $`l`$ fixed suitably. All choices here can depend on the complexity at the start of this step.

Write $`u^\perp=(-u_2,u_1)^T`$ for a row $`u=(u_1,u_2)`$. Translate first by $`s w_v^\perp`$ for $`s`$ uniform on $`G`$ and average inside the expectation in $`x`$. This leaves $`H_v`$ unchanged. Cauchy gives

```math
|T_v(f)|^2\le 3\mathbb E_x W_v(x)
  \left|\mathbb E_{s\in G}\!
  \left(f(u_i x)\prod_{j\ne i} F_j(u_j x)\right)
\bigg|_{x\mapsto x+s w_v^\perp}\right|^2.
```

Expanding uses two independent draws of $`s`$, the second copy conjugated. The shifts on $`f`$ are full uniform draws because $`[w_v,u_i]\ne0`$. This first step has removed the entire mask.

Take $`L=\lfloor\delta P/N^D\rfloor`$ for fixed $`0<\delta<1/10`$. For $`j=i+1,\ldots,k`$ in turn, translate by

```math
n u_j^\perp/[u_j,w_v],\qquad n\in[L].
```

This fixes all copies of $`F_j`$, adds $`d_j(v)n`$ on the distinguished argument, and adds $`n`$ to $`w_v x`$. The change in $`W_v`$ has $`L^1`$ norm at most $`2L/(P\ell_v)\le2\delta`$. Restore the original weight at this cost, average in $`n`$ and apply Cauchy in $`x`$ and all previous draws with weight $`W_v(x)`$. This removes all copies of $`F_j`$ at a bounded factor since their moduli are at most one. Expanding the square gives two independent values of $`n`$, conjugating the second copy of the translated product.

At the end, put $`b=1+k-i`$. We have bounded $`|T_v(f)|^{2^b}`$ by $`O_k(\delta)`$ plus a bounded factor times the weighted average of copies of $`f`$ and of the structured tests. Each earlier additive error is still $`O_k(\delta)`$ after raising to powers, by boundedness of the weighted averages. The copies of $`f`$ give

```math
f_{\mathbf h}(y)=
  \prod_{\omega\in\{0,1\}^b}
{\mathcal{C}}^{|\omega|} f\left(y+\sum_{j=1}^b h_j^{\omega_j}\right),
  \qquad y=u_i x,
```

with $`\mathbf h`$ drawn in pairs from $`G`$ and $`d_j(v)[L]`$ for $`j>i`$ as in the [box average](boxes.md#1-setting).

For fixed translation draws and $`w_v x=t`$, the coordinate $`y`$ is uniform and determines $`x`$ affinely. The remaining structured tests form one periodic nilsequence in $`y`$ of bounded complexity uniformly in all parameters. Thus [the cube estimate (4)](cubes.md#3-testing-by-a-nilsequence), followed by averaging in $`t`$ with the bounded total mass of $`W_v`$, gives

```math
|T_v(f)|^{2^b}\ll_k\delta+\eta+
  C_\eta\mathbb E_{\mathbf h}
\|f_{\mathbf h}\|_{U^r}.
```

Here $`r\ge2`$ and the constants from (4) are fixed once the earlier complexity bounds and the tolerance $`\eta`$ are given.

Average over $`v`$. By the power mean inequality it suffices to control $`\mathbb E_{v,\mathbf h}\|f_{\mathbf h}\|_{U^r}^{2^r}`$. This is precisely the average box quantity with the preceding $`b`$ directions and $`r`$ further copies of $`G`$, by expanding the norm. Choose $`\delta,\eta`$ small, then use [the box lemma (2)](boxes.md#1-setting) to find the asserted $`l`$ and the required upper bound on $`\|f\|_{U^l}`$.

Now [approximate](cubes.md#2-approximation) $`F_i`$ by a periodic nilsequence of modulus at most one. Apply the estimate just proved to half the residual, at the desired tolerance. We may therefore perform all $`k`$ replacements with arbitrarily small total error in the mean absolute value. Each step only needs the complexity bounds already chosen.

## 4. The structured terms

The product of all replacements is a bounded-complexity periodic nilsequence $`\Psi`$ on $`G^2`$ by affine substitution. Expand the mask by Möbius inversion,

```math
\omega_v(\gcd(a_v,n))
  =\sum_{d\mid a_v}\lambda_{v,d}\mathbf1_{\{d\mid n\}},
  \qquad |\lambda_{v,d}|\le\tau(a_v)=N^{o(1)},\qquad
\mu_v=\sum_{d\mid a_v}\lambda_{v,d}/d.
```

The term for $`d`$ in $`H_v`$, including subtraction of the mean, is $`\lambda_{v,d}/d`$ times

```math
\frac d{\ell_v}\mathbf1_{\{(w_v/d)x/P\bmod1\in (I_v/d)\bmod1\}}-1.
```

The cyclic interval tested here has density $`\ell_v/d+O(1/P)\ge 1/(2N^{2D})`$. Thus the correlation of the displayed expression against $`\Psi`$ is the difference of its conditional and full test means up to $`O(N^{2D}/P)`$. For each fixed $`d`$ in the sum, apply [the strip comparison (5)](periodic.md#1-the-comparison) on the sublist with $`d\mid a_v`$. Its vectors $`w_v/d`$ have the same multiplicity bound and the estimate is uniform in $`d`$.

The contribution after summing is at most

```math
N^{o(1)}\sum_{d\le N^D}
  \frac{N^{-c}+N^{2D}/P}{d}=o(1).
```

Taking the approximation tolerance arbitrarily small proves (6).
