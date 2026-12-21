# A shorter sum on all lifts

## 1. Statement

Use [Grid lifts, Rational §1](../grid-lifts/rational.md#1-statement-and-scale) with

```math
N^\delta\le H\le N^{2/3+o(1)},\quad d=H N^{o(1)},\quad
M=H/P,\quad P=N^{p+o(1)},\qquad 0<p<\delta/10^5,
```

for a fixed $`0<\delta<.1`$. Write $`\lesssim`$ for bounds up to $`N^{o(1)}`$. Thus

```math
F(\theta)=N^{-1}\sum_{u\in(Nh/2,Nh]} f(u)e(u\theta),\qquad
G(\theta)=\sum_{\substack{m\ge1\\(m,d E)=1}}\psi(m/M)F(m\theta)
```

with $`e(y)=\exp(2\pi i y)`$, $`h^{\pm1},|f|\lesssim1`$, $`f`$ supported on units modulo $`d`$ and $`\psi`$ in a bounded smooth family supported on a fixed compact subset of $`(0,\infty)`$. The extra integer $`E`$ is restricted here to $`E\lesssim1`$, $`(d,E)=1`$. Put

```math
\mathcal L_d G(x)=\frac1d\sum_{j\bmod d}|G((x+j)/d)|.
```

**Theorem.** It is impossible to have

```math
\mathcal L_d G(x)\gtrsim1
  \qquad\text{on a set of measure }\gtrsim M/N. \tag{1}
```

The proof uses an estimate for the complete sum in the multiplier variable, simultaneous for all differences of two multipliers. This gives a rational assignment satisfying two bounds. One bound controls the sum over denominators and the second ensures spacing at each denominator.

## 2. Squaring in the labels

At $`x`$ choose $`b=(b_j)_{j\bmod d}`$ of normalized $`\ell^2`$ norm at most one, with additive Fourier support on $`U_d`$, such that

```math
\mathcal L_d G(x)=d^{-1}\sum_j\bar b_j G((x+j)/d).
```

Indeed take the phases of the lifted values and project onto those frequencies, using $`(mu,d)=1`$. We also have $`\|b\|_\infty\lesssim1`$ since the projection is a sum by Möbius inversion of at most $`\tau(d)`$ averaging operators with signs.

Use a fixed nonnegative Schwartz function $`W`$ with compact Fourier support majorizing one on $`[-1,1]`$. For example square the modulus of a Schwartz function nonvanishing at zero with smooth compact Fourier transform, rescaling both argument and magnitude. Cauchy in $`u`$ and extension of the squared sum give

```math
(\mathcal L_d G(x))^2\lesssim
  \frac1N\sum_{u\in\mathbb Z}W(u/(Nh))
  \left|\frac1d\sum_j\bar b_j
\sum_{(m,dE)=1}\psi(m/M)e(um(x+j)/d)\right|^2.
```

For $`a=m-n`$ in the expansion, Poisson summation in $`u`$ requires some $`\ell\in\mathbb Z`$ with

```math
|a|\le C M,\qquad |a x-\ell|\le C d/(Nh),\qquad
m j-n k+\ell=0\bmod d, \tag{2}
```

where $`j,k`$ are the two lift indices. The factor from $`W`$ depends only on $`a,\ell,x`$ and is bounded up to subpowers. The last congruence fixes $`k=j+\bar n(a j+\ell)`$.

Write $`\Lambda_x`$ for the integer pairs in the first two ranges of (2). By [Characters §3](characters.md#3-simultaneous-decomposition) and the preceding calculation,

```math
(\mathcal L_d G(x))^2\lesssim
  \frac Md+\frac1d
\sum_{\substack{(a,\ell)\in\Lambda_x\\a\ne0}}
  \left|\sum_{(n(n+a),dE)=1} w_a(n/M)
\langle b,U_{\bar n}^{a,\ell} b\rangle\right|,\tag{3}
```

where $`w_a(t)=\psi(t+a/M)\overline{\psi(t)}`$. The initial term bounds $`a=\ell=0`$.

## 3. Completing the multiplier

For fixed $`a\ne0`$, split the extra coprimality into at most $`E`$ residue classes $`n=c+E z`$. Complete the smooth sum in $`z`$ modulo $`d`$. At integer frequency $`r`$ we obtain up to a phase

```math
\frac M{d E}\widehat w_a\left(\frac{r M}{d E}\right)
\sum_{n,n+a\in U_d}e_d(r\overline E n)
\langle b,U^{a,\ell}_{\bar n} b\rangle.
```

All transforms have uniform rapid decay.

For $`r=0`$ the inner sum is $`\lesssim(a,d)`$. Indeed at each $`j`$ sum $`b(j+t(a j+\ell))`$ over $`t,1+a t\in U_d`$. Expanding both restrictions by Möbius inversion gives subpower many single residue classes of $`t`$ modulo divisors $`c'`$ of $`d`$, omitting empty classes. Unit Fourier support gives zero on each such class unless $`d/c'\mid a j+\ell`$, in which case the length is at most $`(a j+\ell,d)`$.

Take absolute values using the sup norm of $`b`$, and average over $`j`$ by summing divisors. This gives the stated bound. As (2) allows at most one $`\ell`$ for each $`a`$, the total contribution to (3) is

```math
\lesssim\frac M{d^2}\sum_{1\le a\le C M}(a,d)\lesssim M^2/d^2.
```

Enclose $`\Lambda_x`$ in a box

```math
t_1(u,v)+t_2(u',v'),\qquad |t_i|\le L_i
```

in unimodular coordinates, $`L_1\ge L_2\ge1`$. For $`r\ne0`$ use [Characters (4)–(5)](characters.md#3-simultaneous-decomposition) with the same weights for every pair in the box. The unit $`\overline E`$ leaves $`(r,d)`$ and $`(r,D)`$ unchanged. Summing the absolute complete sums over (2) gives

```math
\lesssim\sqrt{d\,(r,d)}L_2\left(d^{1/4}+L_1\sqrt{(r,d)}\right).
```

For $`R=d E/M\ge1`$, summing over multiples of divisors gives

```math
R^{-1}\sum_{r\ne0}(1+|r|/R)^{-3}(r,d)\lesssim1.
```

Thus, including the first two terms,

```math
(\mathcal L_d G(x))^2\lesssim
M/d+M^2/d^2+d^{-1/2}L_2(d^{1/4}+L_1). \tag{4}
```

## 4. Assigning points

If $`\Lambda_x`$ spans the plane we can take $`L_1 L_2\lesssim M d/N`$. To see this map the box (2) to a unit square about zero by the linear coordinates $`a/(C M),(a x-\ell)/(C d/(Nh))`$. In the resulting lattice take a shortest vector of length $`\lambda`$, primitive, and complete it to a basis, reducing the parallel component of the second vector to at most $`\lambda/2`$. Its perpendicular length $`\rho`$ satisfies $`\rho\ge\sqrt{3}\lambda/2`$ by minimality. Both lengths are bounded by spanning, and $`\lambda\rho`$ is the covolume. The two coefficients in this basis are $`O(1/\lambda)`$ and $`O(1/\rho)`$ respectively, as required.

But $`M d/N\lesssim\sqrt d\, N^{-p}`$ by $`H\le N^{2/3+o(1)}`$. Since $`L_2\le\sqrt{L_1 L_2}`$, (4) rules out every such point from (1). Rank zero is also impossible. In rank one take a primitive generator $`(q,c)`$ with $`q>0`$, $`L_1`$ the maximal multiple in (2), and $`L_2=1`$. It follows that $`L_1\gtrsim\sqrt d`$. Put $`Z=N M/d`$. Then

```math
q\max(1,Z|x-c/q|)\lesssim M/\sqrt d. \tag{5}
```

Indeed both inequalities of (2) hold for $`L_1(q,c)`$, with the subpower $`h^{\pm1}`$ allowed.

Use the assignments on a set in (1), taking $`U_q`$ the supremum of the offset factors in (5) at each used denominator, enlarged by subpowers as needed. We obtain

```math
\sum_q q U_q\lesssim M^2/d,\qquad
d q U_q\lesssim M\sqrt d\lesssim N^{1-p}. \tag{6}
```

## 5. Rational estimate

Apply [Grid lifts, Short §2](../grid-lifts/short.md#2-the-rational-bound-here) using (6). We detail the change in scales. Over each assigned $`x`$ write

```math
\frac{x+j}d=\frac{c+jq}{d q}+\frac{x-c/q}d,\qquad g=(c+jq,d).
```

For $`g\mid d`$ the condition $`g\mid c+jq`$ holds at most on a fraction $`1/g`$ of lifts by $`(c,q)=1`$. Since $`\int |G|^2\lesssim M/N`$ by divisor counting, the set in (1) has measure $`\lesssim M/N`$, and Cauchy discards lifts with $`g`$ above a sufficiently large subpower at negligible integrated cost. Fixing $`g\lesssim1`$ therefore retains integrated absolute value $`\gtrsim M/N`$. The retained lifts are on arcs at reduced numerators with denominators $`s=(d/g)q`$ and scaled offsets $`t=Nh M(\theta-c'/s)`$ bounded by $`U_q`$ after subpower enlargement. Counting all such arcs with multiplicity in $`dt`$, the integral of $`|G|`$ is $`\gtrsim M^2`$ while the measure is $`\lesssim\sum_q d q U_q\lesssim M^2`$. This forces integrated square $`\gtrsim M^2`$.

On one dyadic band $`q\asymp Q`$, $`U_q\asymp U`$, $`T=Q U`$, the integrated square for each denominator is

```math
\lesssim M^2/s+M(d T)^{1/3}.
```

This is the individual estimate in the cited section, using the character operator and Parseval on disjoint arcs. The requisite spacing is $`sU`$ smaller than $`N`$ by a power, supplied here by the **second** bound of (6). The earlier sufficient inequality $`M^2\ll N`$ is unnecessary. The **first** bound of (6) gives $`\lesssim\min(T,M^2/(d T))`$ denominators. Thus the total is

```math
\lesssim M^2/d+M d^{1/3}(M^2/d)^{2/3}
  =M^2/d+M^2(M/d)^{1/3},
```

a contradiction. This proves the theorem.

## 6. Prime sums

For $`N^\delta\le H\le N^{2/3+o(1)}`$, $`d=H N^{o(1)}`$, $`P=N^{p+o(1)}`$ with $`0<p<\delta/10^6`$, $`0<\delta<.1`$, let $`\pi\asymp P`$ run over primes coprime to $`d`$. Allow $`f`$ without any coprimality restriction and take $`L=H N^{o(1)}`$. Then

```math
B(\theta)=\sum_\pi a_\pi\sum_{n\ge1}\psi(\pi n/L)F(\pi n\theta),
  \qquad |a_\pi|\lesssim1
```

cannot have $`\mathcal L_d B(x)\gtrsim1`$ on a set of measure $`\gtrsim H/N`$. The same conclusion holds with $`F`$ replaced by $`F(-\cdot)`$, and for tests with subpower bounds on all fixed derivatives.

Indeed [Grid lifts, Short §3](../grid-lifts/short.md#3-consequence-for-prime-sums) separates the smooth test and the two exact gcds $`g=(u,d)`$ and $`h'=(n,d)`$. A hypothetical event of this size gives a corresponding event up to subpowers for the separated sum at $`g h'\lesssim1`$, with $`d,H`$ replaced by $`d'=d/(d,g h')`$ and $`L/h'`$. The shorter multiplier $`m=n/h'`$ must satisfy $`(m,d/h')=1`$. As $`d/h'`$ divides $`g d'`$, the product of its primes outside $`d'`$ is at most $`g`$. Thus the extra modulus $`E`$ required here is subpower. Apply [Grid lifts, Transfer §1](../grid-lifts/transfer.md#1-statement) with $`\delta/2`$ in place of $`\delta`$ to obtain (1) with those new parameters, impossible by the theorem.
