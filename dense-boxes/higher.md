# Transverse triples in at least three dimensions

[Main results and proof index](README.md)

## 1. The lattice of levels

Use [the determinant setup](transverse.md) with $`d\ge3`$. We prove the transverse estimate

```math
\mathbb E\sum_{\text{transverse hits}}\text{score}
  \le(2|V|/N)^3+o(1). \tag{1}
```

We specify the scale hierarchy to avoid dependencies on implicit exponents. Put

```math
\eta=\frac{\sigma}{10^4 d},\quad
\theta_0=\frac{\eta}{100d},\quad
\tau=\frac{\theta_0}{100d},\quad
\zeta=\frac{\tau}{100d},\quad
\rho=\frac{\zeta}{10^5d},\qquad r=H^{-\rho}.
```

We record the relevant lattice estimates. The lattice $`\Lambda_L=\Lambda/L`$ lies in $`\alpha^\perp`$ with covolume $`|\alpha|H/K`$. Indeed before scaling the covolume is $`|n|`$, by taking a basis of $`\Lambda`$ and adjoining an integral vector of dot product one with $`n`$. After scaling apply the same argument with the full lattice of covolume $`1/(NK)`$ and the normal $`nL`$. By Minkowski's second theorem the product of successive minima is $`O_d(H/K)`$. Thus the largest minimum is at most $`H^{1-\sigma/2}`$, using $`d\ge3`$. For $`H^{\sigma/2}\le Y\le H`$ write

```math
\mathcal C(Y)=\frac{Y^{2-d}}{K}
\#\{\nu\in\Lambda:0<|\nu/L|\le C'_d Y\}.
```

Here $`C'_d`$ can be any sufficiently large fixed constant. Then

```math
\mathcal C(Y)\ll H^{o(1)}(Y/H+H^{-\sigma}). \tag{2}
```

If these vectors span the full plane $`\alpha^\perp`$, then the lattice has covering radius $`O_d(Y)`$ by rounding in a set of independent vectors. Compare volumes of the Voronoi cells to the ball enlarged by this radius. If their span has dimension at most $`d-2`$, the count is $`O_d((Y/H^\sigma)^{d-2})`$ by packing, including when the count is zero. This proves (2).

## 2. The two multiplier ranges

Apply [the preliminary cuts](transverse.md#3-the-multiplier-cuts) with $`\rho,\zeta`$ as above. Thus

```math
g\le H^\rho,\qquad r^2 R\le |h_i|\le 2d R. \tag{3}
```

Writing $`m_0=\gcd(h_1,h_2,h_3)`$ and $`t=h/m_0`$ we can require

```math
\gcd(t_i,t_j)\le H^\zeta\qquad(i\ne j). \tag{4}
```

If $`m_0\le H^\tau`$, bound from above by counting all transverse hits with

```math
\gcd(h_i,h_j)\le H^{2\tau}. \tag{5}
```

For $`m_0>H^\tau`$ keep (4) and primitivity of $`t`$ and sum over $`m_0`$ separately. In the latter case $`Y=R/m_0`$ satisfies $`Y\ge H^{\sigma/2}`$, since $`\sum t_i b_i`$ is a nonzero vector of $`\Lambda`$ of scaled length $`O_d(Y)`$.

## 3. The counting estimates used

For a parameter $`Y`$ and functions $`f_i`$ on the coefficient box supported on labels of $`V`$, bounded by $`H^{o(1)}`$, put

```math
\mathcal A(Y)=\frac1{N^2Y}\sum_{b_1,b_2,b_3}\prod_i f_i(b_i)
\sum_{\substack{t_i/Y\in E_i,\ t\in\Omega\\0\ne\sum t_i b_i\in\Lambda}}1.
\tag{6}
```

Here $`E_i`$ are intervals in $`[-3d,3d]`$ with $`|s|\ge r^2/2`$ for every $`s\in E_i`$. There are two estimates.

* If $`H^{\sigma/2}\le Y\le H`$ and $`\Omega`$ requires (4) and primitivity, then

```math
|\mathcal A(Y)|\ll H^{-\sigma/100}
  + H^{20d\zeta+o(1)}(Y/H+H^{-\sigma}). \tag{7}
```

* If $`Y=R=H/g`$ with $`1\le g\le H^\rho`$, and $`\Omega`$ requires (5) on the multiplier triple $`t`$ with no primitivity restriction, then

```math
\mathcal A(R)=\frac1{N^3}\sum_{b_1,b_2,b_3}
\prod_i f_i(b_i)\,
  \frac1{|u|}\int_{u^\perp}\prod_i\mathbf1_{E_i}(a_i)\,d\mathcal H^2(a)
  +O(H^{-\zeta}). \tag{8}
```

For (8) require $`u_i\ge r/2`$ and [the truncated speed gcd condition (7)](transverse.md#4-determinant-formula-and-support-weights) on the product of the supports. These product conditions are available with the weights constructed there.

To deduce (1), use [the determinant identity (6)](transverse.md#4-determinant-formula-and-support-weights). The kernel $`\mathcal K_u(h/R)`$ is $`O_d(r^{-1})`$. At $`m_0>H^\tau`$, use (7) with intervals containing the allowed multipliers, separated by sign. There is an extra factor $`1/m_0`$ in (6) since $`Y=R/m_0`$. Thus the total from these multipliers is at most a constant times

```math
H^{2\rho}
\sum_{H^\tau<m_0\le H} m_0^{-1}
  \left[H^{-\sigma/100}+H^{20d\zeta+o(1)}
  (m_0^{-1}+H^{-\sigma})\right]=o(1),
```

where one factor $`H^\rho`$ accounts for summing over $`g`$.

For the other multipliers use cells in the six coordinates $`u_i`$ and $`a_i=h_i/R`$ of mesh $`r^{20}`$. Keep cells meeting the cuts $`u_i\ge r`$, $`r^2\le|a_i|\le2d`$. The supremum of $`\mathcal K_u(a)`$ in each such cell costs $`O_d(r^{-1})`$ and exceeds the actual value by $`O_d(r^{10})`$ by the kernel estimate there. Use (8) with these supremum weights and the bit separation. The total error over $`O_d(r^{-120})`$ cells and $`H^\rho`$ gcd choices is $`o(1)`$. For fixed labels the plane area of the used portions is bounded, so the real main term is bounded by

```math
\frac1{|u|}\int_{u^\perp}\mathcal K_u(a)\,d\mathcal H^2(a)
  +O_d(r^9)=8+O_d(r^9)
```

by the volume Jacobian of the map $`(a,s)\mapsto (u\times a)/|u|^2+s u`$. Each label triple occurs for at most one $`g`$ under the truncated gcd condition. This proves (1) subject to (7)–(8).

## 4. Fourier variables and the minor arcs

Write $`e(z)=\exp(2\pi\mathrm i z)`$ and

```math
G_i(\omega)=N^{-1}\sum_b f_i(b)e(b\cdot\omega).
```

The [sampling estimate](fourier.md#1-sampling-and-rational-boxes) bounds the sum of squared enlarged suprema over $`1/L`$ frequency rectangles by $`H^{o(1)}`$.

Choose a smooth compactly supported real $`\chi`$ on $`\mathbb R^d`$ equal to one on the ball of radius $`10d^{3/2}`$ and bounded by one. Put

```math
\mathcal P_Y(\omega)=\sum_{0\ne\nu\in\Lambda}
\chi(\nu/(YL))e(-\nu\cdot\omega).
```

This function is invariant under $`\omega\mapsto\omega+n s`$ for $`s\in\mathbb R`$ and has $`L^1`$ norm $`O_d(1)`$. Indeed before omitting $`\nu=0`$ it is the average over $`0\le s\le1`$ of the analogous sum over the full integer lattice at $`\omega+n s`$, whose $`L^1`$ norm is bounded by the integral of $`|\widehat\chi|`$ by Poisson summation. By orthogonality (6) is exactly

```math
NY^2\int_{\mathbb T^d}\mathcal P_Y(\omega)\frac1{Y^3}
\sum_{\substack{t_i/Y\in E_i\\t\in\Omega}}
\prod_i G_i(t_i\omega)\,d\omega. \tag{9}
```

The cutoff is one on every frequency that can contribute by the support of the labels and multipliers. In particular

```math
\frac{Y^{2-d}}K \|\mathcal P_Y\|_\infty\le \mathcal C(Y)
```

for a suitable fixed $`C'_d`$ in (2).

Consider

```math
\omega=\gamma/q+w/(YL),\qquad \gcd(\gamma_1,\ldots,\gamma_d,q)=1,\quad
q\le C_d H^2,\quad\|w\|_\infty\le C_d H^2/q. \tag{10}
```

Use [the rational boxes](fourier.md#1-sampling-and-rational-boxes), with all coordinates long. These boxes are disjoint. On the complement use [product weights](fourier.md#3-product-weights-and-sums-over-divisors) to separate the pair gcds for each of the at most $`H^{6\tau}`$ choices of pair divisors, with additional three-bit weights to impose primitivity in (7). For fixed choices the pairwise gcds between the three multiplier supports are at most $`H^{2\tau}`$. The resulting factors

```math
B_i(\omega)=Y^{-1}\sum_{t/Y\in E_i}w_i(t)G_i(t\omega)
```

have weights $`H^{o(1)}`$ in absolute value. We have the strengthened integral bound

```math
NY^2\int |\mathcal P_Y|\,|B_i|^2
  \ll Y H^{o(1)}. \tag{11}
```

Average the integrand along $`\omega\mapsto\omega+n s`$. For fixed $`\omega`$ the new nonzero frequencies in $`s`$ are $`t(n\cdot b)`$, of multiplicity $`H^{o(1)}`$. Each such frequency determines at most $`2\tau(|t|)\tau_{\le H^4}(n\cdot b)`$ signed divisors through $`3dH`$, hence at most this many representations by distinct speeds. Use [the preliminary deletion](transverse.md#2-divisors-and-exceptional-pairs). Parseval gives the right side with the stated normalization uniformly in $`\omega`$. Use the invariance and $`L^1`$ bound just proved. Therefore the portion where some $`|B_i|\le Y^{-1.1}`$ costs $`Y^{-.1}H^{o(1)}`$ per choice by Cauchy–Schwarz.

For the rest use sums restricted to $`|G_i(t\omega)|\ge Y^{-1.2}`$ for positions one and two, keeping the full absolute sum for position three. The [angular estimates](fourier.md#2-outside-the-rational-boxes) give the following.

* At each rectangle in $`\omega`$ with sides $`1/\lceil YL_j\rceil`$, use one representative outside (10). The $`t`$ times this representative give different $`1/L`$ rectangles. Hence the absolute sum at position three before dividing by $`Y`$ is at most $`Y^{1/2}H^{o(1)}`$.
* Each pair of selected $`1/L`$ rectangles fixes the rational ratio $`t_1/t_2`$ by exclusion of (10), using multipliers $`O_d(Y^2)`$ and errors $`O_d(Y/L)`$ coordinatewise. This leaves $`O(H^{2\tau})`$ choices of the two integers.
* Given those integers, comparison of two representatives puts their difference within $`O_d(1/(r^2 YL))`$ of a vector of denominator dividing $`\gcd(t_1,t_2)`$. Thus at most $`O_d(H^{2d\tau+2d\rho})`$ rectangles in $`\omega`$ occur.
* The sum of enlarged suprema over each selected family is at most $`Y^{1.2}H^{o(1)}`$ by the squared sampling bound.

Each $`\omega`$ rectangle in (9) costs at most $`\mathcal C(Y)`$ before the three normalized averages. Including the pair divisor choices gives an overall bound

```math
Y^{-.1} H^{6\tau+o(1)}
  +\mathcal C(Y)Y^{-3+2.4+.5}H^{(8+2d)\tau+2d\rho+o(1)}
  \ll H^{-\sigma/100}. \tag{12}
```

## 5. Counting rational residues with repeated multipliers

This section proves the needed estimates on (10) except for $`Y=R`$ with $`q,\|w\|_\infty\le H^\eta`$. The argument uses only the pair restrictions, and works for either family $`\Omega`$. Write

```math
\beta=\begin{cases}
  \zeta &\text{in (7)},\\
  2\tau &\text{in (8)}.
\end{cases}
```

For each choice of $`q`$ and $`d_i=\gcd(t_i,q)`$ require $`\gcd(d_i,d_j)\le H^\beta`$. Once this is imposed take absolute values and drop the other restrictions on the multipliers. Write $`s_i=q/d_i`$ and for a primitive residue vector $`\gamma_i\bmod s_i`$ let

```math
C_i(\gamma_i,w)=\frac1Y\sum_{\substack{t/Y\in E_i\\(t,q)=d_i}}
  \left|G_i\left(\frac{(t/d_i)\gamma_i}{s_i}+\frac tY\frac wL\right)\right|.
```

Define $`A_i(s)^2`$ to be the sum of squared enlarged suprema of $`G_i`$ over $`1/L`$ rectangles meeting any primitive center of denominator $`s`$ within $`(3d C_d H^2/s)/L`$ coordinatewise. Use the [dyadic overlap bound](fourier.md#1-sampling-and-rational-boxes) for $`s\le C_d H^2`$. Thus $`\sum_s A_i(s)^2\le H^{o(1)}`$, taking the functions zero above this range.

Use counting norms on the primitive residues modulo $`s_i`$ and Lebesgue norms on the box for $`w`$. Then

```math
\begin{aligned}
  \|C_i\|_{L^2_w\ell^2_{\gamma_i}}&\ll H^{d\rho} A_i(s_i)/d_i,\\
  \|C_i\|_{L^\infty_w\ell^2_{\gamma_i}}&\ll A_i(s_i)/d_i,\\
  C_i(\gamma_i,w)&\ll \frac{A_i(s_i)}{d_i}
    \min\left(1,\min(s_i,Y/d_i)^{-1/2},
    \min(U,Y/d_i)^{-1/2}\right),\qquad
    U=\max(1,\|w\|_\infty).
\end{aligned} \tag{13}
```

For the first two bounds apply the triangle inequality, the permutation of primitive centers by multiplication by $`t/d_i`$ and the $`O_d(Y/d_i)`$ summands. The first norm alone needs the real Jacobian, giving $`(Y/|t|)^{d/2}\ll H^{d\rho}`$. For the last bound use the repeated-rectangle counts of [Fourier estimates (5)](fourier.md#1-sampling-and-rational-boxes). In detail, the denominator fixes $`t/d_i`$ modulo $`s_i`$ once the rational center is known because $`\gamma_i`$ is primitive. A given rectangle occurs at most $`O_d(1+Y/q)`$ times and also at most $`O_d(1+Y/(d_i U))`$ times by the real offset at the coordinate of largest $`|w|`$. Use Cauchy–Schwarz for these two savings.

Here is a counting inequality that avoids paying for a large lift of one residue when two other positions determine its digits. Write

```math
e_0=\gcd(d_1,d_2,d_3),\quad
s_i=M P_{ij}P_{ik}U_i,\quad
q=e_0 M P_{12}P_{13}P_{23}U_1U_2U_3.
```

As in [Fourier estimates (7)](fourier.md#3-product-weights-and-sums-over-divisors) take the minimum of the three exponents at each prime into $`M`$, the next common part into the corresponding pair factor, and any surplus into its single factor. Then $`d_i=e_0P_{jk}U_jU_k`$, so $`e_0,U_i\le H^\beta`$. For fixed $`w`$,

```math
\sum_{\gamma\bmod q}^{*}\prod_i C_i(\gamma\bmod s_i,w)
  \le e_0^d (U_1U_2U_3)^{d/2}\prod_i\|C_i(\cdot,w)\|_2. \tag{14}
```

Extend the functions by zero on nonprimitive residues and bound by the sum over all residues. In Chinese remainder coordinates, each prime-power digit of $`\gamma`$ seen by none of the positions costs its full multiplicity, each digit seen by just one costs the square root of that multiplicity, and each digit seen by two or three costs no extra factor. This follows by summing one digit at a time with Cauchy–Schwarz or $`\sum abc\le\|a\|_2\|b\|_2\|c\|_2`$, replacing each participating function by its $`\ell^2`$ norm in the digit. The unused digits give $`e_0^d`$. The digits seen by just one give the other factor displayed.

After changing variables in (9) to $`w`$ and bounding the lattice sum by its maximum, the normalization costs $`\mathcal C(Y)`$. Apply (14), the first two bounds of (13) and Cauchy–Schwarz in $`w`$. Apart from this normalization the cost at fixed $`q,d_i`$ is

```math
\ll H^{2d\rho}\,
  \frac{e_0^{d-3}(U_1U_2U_3)^{d/2-2}}{P_{12}P_{13}P_{23}}
\prod_i A_i(s_i). \tag{15}
```

For fixed $`e_0,U_1,U_2,U_3`$,

```math
\sum_{M,P_{12},P_{13},P_{23}}\prod_i A_i(MP_{ij}P_{ik}U_i)\le H^{o(1)}.
```

This is (8) there with singleton ranges. Thus after summation over $`e_0,U_i`$ and including their powers in (15), the cost is at most $`H^{5d\beta+o(1)}`$ apart from $`\mathcal C(Y)`$. This and (2), (12) prove (7).

For (8) consider now the region $`\max(q,U)>H^\eta`$. If some $`d_i>H^{\theta_0}`$, the corresponding $`P_{jk}`$ exceeds $`H^{\theta_0-3\beta}`$. Keep that saving from (15). Thus this part costs $`O(H^{-\theta_0/2})`$. If every $`d_i\le H^{\theta_0}`$, use the pointwise bound of (13) at the first position for a saving of $`H^{-(\eta-\theta_0)/2}`$, since $`Y=R\ge H^{1-\rho}`$. Sum and integrate the other two positions by Cauchy–Schwarz. Lifting to residues modulo $`q`$ costs at most $`d_i^{d/2}`$ in each such norm. For fixed $`d_i`$ the sum over $`q`$ of $`\prod_i A_i(q/d_i)`$ is bounded by $`H^{o(1)}`$ using their $`\ell^2`$ bounds. There are at most $`H^{3\theta_0}`$ choices of these divisors. The total in this case is at most

```math
H^{-(\eta-\theta_0)/2+d\theta_0+2d\rho+3\theta_0+o(1)}
  \ll H^{-\eta/4}.
```

This proves the needed savings on all intermediate boxes.

## 6. Averaging the kernel on the small boxes

It remains to prove (8) at $`Y=R`$, $`q,U\le H^\eta`$. Let $`P=\alpha^\perp`$ and let $`\chi_P`$ be the restriction of $`\chi`$ to $`P`$. Denote orthogonal projection to $`P`$ by $`\pi`$. Fourier transforms use the negative sign in $`e`$. Uniformly on these boxes,

```math
\frac{Y^{2-d}}K\,\mathcal P_Y(\gamma/q+w/(YL))
  =\frac{\mathbf1_{\{\gamma\bmod q\in(\mathbb Z/q)n\}}}{g|\alpha|}
\widehat{\chi_P}(\pi w)+O(H^{-\sigma/3}). \tag{16}
```

Indeed first include the zero vector, changing the normalized expression by at most $`Y^{2-d}/K\le H^{-1+O(\rho)+o(1)}`$ because $`d\ge3`$. On each residue class of $`\Lambda/q\Lambda`$, average the scaled lattice sum by integration on $`P`$. The scaled lattice $`q\Lambda_L/Y`$ has covering radius $`O_d(q H^{1-\sigma/2}/Y)`$ by the independent vector bound in Section 1. Voronoi quadrature on the support of $`\chi`$ for the test $`\chi(z)e(-z\cdot w)`$ therefore has absolute error in the integral $`O_d((1+|w|)q H^{1-\sigma/2}/Y)`$ in each translate. The same bound holds for averaging these estimates with phases. The total density of the scaled lattice before partition is $`Y^{d-1}K/(|\alpha|H)`$, giving normalized factor $`1/(g|\alpha|)`$. The finite character average over the classes is zero unless $`\gamma`$ annihilates $`\Lambda`$ modulo $`q`$. Since $`n`$ is primitive, the exact sequence for dot product with $`n`$ splits over the integers, and this annihilator is precisely $`(\mathbb Z/q)n`$. This proves (16).

The total error from (16) in (9) is $`O(H^{-\sigma/4})`$ since there are $`O(H^{(d+1)\eta})`$ primitive rational centers in this range, the $`w`$ volume is $`O(H^{d\eta})`$, and the normalized multiplier expression is $`H^{o(1)}`$. For surviving residues write $`\gamma=l n`$ modulo $`q`$, with $`l`$ a unit. For fixed labels the arithmetic phase at $`t`$ is now

```math
e(l(v_1 t_1+v_2 t_2+v_3 t_3)/q).
```

This reduction to one residue variable makes it possible to remove the pair restrictions even though their threshold is smaller than the box cutoff.

## 7. The pair divisors in the main term

Write $`T=H^{2\tau}`$ and define

```math
c(k)=\sum_{\substack{a\mid k\\a\le T}}\mu(k/a).
```

Then $`\mathbf1_{\gcd(t_i,t_j)\le T}=\sum_{k\mid t_i,t_j}c(k)`$, with $`c(1)=1`$, $`c(k)=0`$ for $`1<k\le T`$ and $`|c(k)|\le\tau_{\mathrm{div}}(k)`$, the divisor count. Expand all three pair conditions in (5), with indices $`k_{ij}`$. Discard terms with any $`k_{ij}>H^{a_*}`$ where $`a_*=10(d+1)\eta`$. Before summing over $`q,l`$ or integrating in $`w`$, the cost in the normalized multiplier sum is $`H^{-a_*+o(1)}`$ by the divisor bound for the other indices and counting nonzero multiples at that pair. This error is still $`O(H^{-a_*/2})`$ after the $`O(H^{(d+2)\eta})`$ volume and residue factor.

At fixed indices set $`D_i=\operatorname{lcm}(k_{ij},k_{ik})`$, so that $`D_i\mid t_i`$. We have for each position

```math
\begin{aligned}
  \frac1Y\sum_{\substack{t/Y\in E_i\\D_i\mid t}}
    e(l v_i t/q+(t/Y) x_i\cdot w)
  &=
    \frac{\mathbf1_{q\mid D_i v_i}}{D_i}
    \int_{E_i}e(s x_i\cdot w)\,ds+O_d(q(1+U)/Y).
\end{aligned}
```

Use Riemann sums on the residue classes of $`t/D_i`$ modulo $`q`$. Summing the errors in the products, even with the $`H^{3a_*+o(1)}`$ bound on the total count with weights, costs $`O(H^{-1/2})`$ including the small box volumes.

The resulting integral factor is independent of $`l,q,k_{ij}`$ and is evaluated in Section 8. In the arithmetic sum, the indices all equal to one give exactly

```math
\sum_{\substack{q\mid v_1,v_2,v_3\\q\le H^\eta}}\varphi(q)
  =g
```

by the support condition, since $`g\le H^\rho`$ and the part of the common gcd supported on primes through $`H^4`$ equals $`g`$. Employ the subscript $`\le H^4`$ for this small-prime part. For all other terms the arithmetic sum, including the factor $`1/g`$ from (16), is bounded in absolute value by

```math
\sum_{(k_{12},k_{13},k_{23})\ne(1,1,1)}
  \frac{\prod_{i<j}|c(k_{ij})|}{D_1D_2D_3}\,
  \frac{\gcd(D_1v_1,D_2v_2,D_3v_3)_{\le H^4}}g.
```

Set $`M=\operatorname{lcm}(k_{12},k_{13},k_{23})`$ and $`D_*=\gcd(D_1,D_2,D_3)`$. At every prime the largest exponent in $`M`$ occurs in at least two of the $`D_i`$. Thus $`D_1D_2D_3=M^2D_*`$ and

```math
\frac{\gcd(D_1v_1,D_2v_2,D_3v_3)_{\le H^4}}g
  \le D_*\,\gcd(M,v_1v_2v_3).
```

For the latter inequality on prime exponents, the left side divides $`M`$ by the truncated gcd condition and its valuation is at most the minimum $`D_i`$ valuation plus the valuation of $`v_1v_2v_3`$. Each $`M`$ has $`H^{o(1)}`$ possible weighted factorizations in our range and we have $`M>T`$ on contributing terms. Hence the error in the arithmetic sum is at most

```math
H^{o(1)}\sum_{T<M\le H^{3a_*}}\frac{\gcd(M,v_1v_2v_3)}{M^2}
  \ll H^{o(1)}/T. \tag{17}
```

Indeed expand the gcd by its divisors and use $`\sum_{M>T,\ a\mid M} a/M^2\ll1/T`$ for each divisor $`a\le H^{3a_*}`$ of $`v_1v_2v_3`$. There are at most $`\prod_i\tau_{\le H^4}(v_i)=H^{o(1)}`$ such divisors, by the preliminary deletion and the bound $`3a_*<4`$.

## 8. The real factor

After the cancellation of $`g`$ the real integral with the $`w`$ box extended to $`\mathbb R^d`$ is

```math
\frac1{|\alpha|}\int_{\mathbb R^d}
\widehat{\chi_P}(\pi w)\prod_{i=1}^3
  \left(\int_{E_i} e(s x_i\cdot w)\,ds\right)\,dw. \tag{18}
```

Write $`w=t\alpha+z`$, $`z\in P`$, so $`dw=|\alpha|\,dt\,dz`$. The absolute integral is $`O_d(r^{-3})`$ and the extension costs $`O_d(r^{-3}H^{-\eta})`$. To check both, the $`i`$th interval transform is bounded by a constant times $`\min(1,|t u_i+x_i\cdot z|^{-1})`$. For $`|t|\ge C_d(1+|z|)/r`$ all three give $`O_d(1/(r|t|))`$ by $`u_i\ge r/2`$. For smaller $`|t|`$ use boundedness. The transform $`\widehat{\chi_P}(z)`$ decays faster than any fixed power uniformly in the orientation of $`P`$. For the tail one can first discard $`|z|\ge H^{\eta/2}`$, and then use $`|t|\gg_d H^\eta`$ when $`\|w\|_\infty>H^\eta`$. These bounds also absorb the error (17).

For each fixed $`t`$ integrate the $`z`$ variable first. Fourier inversion on $`P`$ inserts $`\chi_P(\pi(\sum_i s_i x_i))`$. This is one throughout the three intervals since every such orthogonal projection is in the ball of radius $`10d^{3/2}`$. Thus (18) becomes

```math
\int_{\mathbb R}\prod_i\left(\int_{E_i} e(s u_i t)\,ds\right)\,dt
  =\frac1{|u|}\int_{u^\perp}\prod_i \mathbf1_{E_i}(a_i)\,d\mathcal H^2(a)
```

by one-dimensional Fourier inversion at zero. The product is integrable since each $`u_i\ge r/2`$. The three label normalizations supply $`N^{-3}`$, and the normalized total of the absolute weights is $`H^{o(1)}`$. The errors of Sections 4–8 are $`O(H^{-\zeta})`$, proving (8) and hence (1).
