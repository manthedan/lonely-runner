# Concentration on private hits using sums of the remaining speeds

[Main results and proof index](README.md)

## 1. The lemma

Keep the [notation for hits and private sets](README.md#1-results). Take $`c,\tau>0`$ and a positive integer $`r`$. Suppose $`\mathcal R`$ consists of at least $`cN`$ disjoint groups $`R\subset V`$ of size at most $`r`$, each with a distinguished speed $`v_R\in R`$. Put $`U_R=\bigcup_{w\in R}E_w`$.

**Concentration lemma.** For $`\epsilon`$ sufficiently small and $`N`$ sufficiently large in terms of $`r,c,\tau`$, there is a group $`R`$ and a trigonometric polynomial $`d_R`$ with $`|d_R|\le2`$ such that

```math
\int_{P_{v_R}}(1-|d_R|^2)_+\le\tau/N,\qquad
\int_{\mathbb T\setminus U_R}|d_R|^2\le\tau/N,\qquad
\sum_{k\notin S_R}|\widehat d_R(k)|^2\le\tau/N.
```

Here, for a fixed $`C_0=C_0(r,c,\tau)`$,

```math
S_R=\left\{\sum_{w\in V\setminus R}m_w w:
m_w\in\mathbb Z_{\ge0},\quad \sum_w m_w\le C_0 N,\quad
\#\{w:m_w>0\}\le C_0\sqrt N\right\}\cap[0,C_0 D].
```

We will construct a product with almost all of its squared norm on times when no label outside $`R`$ hits. Subtracting a common product removes its contribution from times missed by the entire list. To control the frequencies introduced by that subtraction we count the groups each frequency needs in every short representation.

## 2. Analytic factors

Take $`0<\alpha,\theta<1/4`$ small and $`\lambda\ge1`$ large, all fixed. Write $`e(u)=e^{2\pi i u}`$. Use the even ramp $`a`$ equal to one through distance $`(1+\alpha)/N`$ from zero, zero from distance $`(1+2\alpha)/N`$ on and linear between. Put

```math
h(u)=\widehat a(0)+2\sum_{j>0}\widehat a(j)e(ju),\qquad
b(u)=\frac{1-\rho}{1+\rho}\frac{1+\rho e(u)}{1-\rho e(u)},\quad
A(u)=\Re b(u),\quad \rho=1-1/N.
```

Both functions have absolutely convergent Fourier series by square summability of the derivative coefficients. We have

```math
\Re h=a,\qquad A(u)=\frac{(1-\rho)^2}{|1-\rho e(u)|^2}
\asymp \frac1{1+N^2\|u\|^2},\qquad
|h|^2+|b|^2\ll_\alpha A,\qquad
\int(|h'|+|b'|)\ll_\alpha1. \tag{1}
```

Indeed $`|\widehat a(j)|\ll_\alpha\min(N^{-1},N/j^2)`$ for $`j>0`$ by the piecewise linear formula. Thus $`|h|\ll_\alpha1`$. At $`\|u\|\ge3/N`$, integrating the cotangent kernel against $`a`$ gives $`|h|\ll1/(N\|u\|)`$ and $`|h'|\ll1/(N\|u\|^2)`$. This follows by taking the radial limit of $`(1+z)/(1-z)`$ away from its pole. On the remaining interval use Cauchy and $`\|h'\|_2^2=2\|a'\|_2^2=4N/\alpha`$. The bounds for $`b`$ follow directly by differentiation.

Set

```math
g(u)=\exp(-\lambda h(u)-\theta b(u)),\qquad
g_0=\widehat g(0)=\exp(-\lambda\widehat a(0)-\theta\widehat b(0)).
```

It has only nonnegative frequencies and $`|g|\le1`$. Since $`1-\Re g\ge0`$, each positive Fourier coefficient has modulus at most $`2(1-g_0)\ll\lambda/N`$. Also

```math
|1-g(u)|^2+|g_0-g(u)|^2\ll_\alpha \lambda^2 A(u). \tag{2}
```

This follows from $`|1-e^{-z}|\le |z|`$ for $`\Re z\ge0`$, (1), and $`A(u)\gg N^{-2}`$.

Write $`g_w=g(wt+s)`$, $`B=\sum_w A(wt+s)`$ and

```math
\begin{aligned}
  F(t,s)&=\prod_w g_w,& G_R(t,s)&=\prod_{w\in R} g_w,\\
  F_R(t,s)&=\prod_{w\notin R}g_w,& D_R(t,s)&=F_R(t,s)-F(t,s)=(1-G_R)F_R.
\end{aligned}
```

By (2) and telescoping products of modulus at most one,

```math
|1-G_R|^2+|g_0^{|R|}-G_R|^2
  \ll_\alpha r\lambda^2\sum_{w\in R} A(wt+s).
```

Deleting at most two groups in $`F`$ leaves a product of modulus at most $`\exp(2r\theta-\theta B)`$. For distinct groups define

```math
Z_{R,R'}=(G_R-g_0^{|R|})(G_{R'}-g_0^{|R'|})
\prod_{w\notin R\cup R'}g_w.
```

By disjointness and the boundedness of $`B^j\exp(-2\theta B)`$ for $`j=1,2`$,

```math
\sum_R |D_R(t,s)|^2\ll_{\alpha,\theta,r}\lambda^2,\qquad
\sum_{R\ne R'}|Z_{R,R'}(t,s)|^2\ll_{\alpha,\theta,r}\lambda^4. \tag{3}
```

If $`t`$ is covered and $`\|s\|\le\alpha/N`$, then $`|F(t,s)|\le e^{-\lambda}`$. In the first sum of (3), restricting to groups with $`t\notin U_R`$ gives an additional factor $`e^{-2\lambda}`$ on the right, since some label outside $`R`$ hits.

At $`s=0`$ on $`P_{v_R}`$ outside the added margins of all arcs, we have $`|G_R|\le e^{-\lambda}`$ and $`|F_R|\ge\exp(-\theta B)`$. The margins have total length at most $`4\alpha`$, the distinguished private sets are disjoint and $`\int B(t,0)\,dt\le1`$. Thus

```math
\sum_R\int_{P_{v_R}}(1-|D_R(t,0)|^2)_+\,dt
  \ll \alpha+\theta+e^{-\lambda}. \tag{4}
```

## 3. Restricting the sums

Use a constant $`M\ge1`$. Average in $`s`$ against a nonnegative probability density $`K`$ proportional to the square of the Fejér kernel of order $`\lceil MN\rceil`$. Its degree $`L`$ is at most $`3MN`$, and its first absolute moment is $`O(1/(MN))`$. Indeed the normalized density is bounded by a constant times $`MN(1+MN\|s\|)^{-4}`$ by the sine formula and the lower bound on the unnormalized integral from $`|s|\le1/(4MN)`$. Denote the averages of $`F,F_R,D_R,Z_{R,R'}`$ by $`f,f_R,d_R,z_{R,R'}`$. Thus $`d_R=f_R-f`$ and $`|d_R|\le2`$.

Put $`\gamma=\epsilon+e^{-2\lambda}+1/(\alpha M)`$. Jensen's inequality, (3), and the mass of $`\|s\|>\alpha/N`$ give

```math
\|f\|_2^2\ll\gamma,\qquad
\sum_R\int_{\mathbb T\setminus U_R}|d_R|^2
  \ll_{\alpha,\theta,r}\lambda^2\gamma. \tag{5}
```

Moreover

```math
\sum_R\int_{P_{v_R}}(1-|d_R|^2)_+
  \ll \alpha+\theta+e^{-\lambda}+O_\alpha(\lambda/M). \tag{6}
```

For either product defining $`D_R`$ the derivative in $`s`$ is bounded by the sum of $`\lambda |h'|+\theta |b'|`$ at all the phases. At each $`t`$ at most one distinguished private set matters. Integrating along the shorter arc in $`s`$, using (1), and averaging gives
$`\sum_R\int_{P_{v_R}}|d_R(t)-D_R(t,0)|\ll_\alpha\lambda/M`$. Use $`|d_R|,|D_R|\le2`$ and (4).

We also have the frequency estimate

```math
\sum_R\sum_{k\ge0}k|\widehat d_R(k)|^2\ll_{\alpha,\theta,\lambda,r}D.
\tag{7}
```

Indeed $`D_R`$ has only nonnegative $`t`$ frequencies. For each $`s`$, its first spectral moment is $`(2\pi)^{-1}\int\Im(\overline D_R\,\partial_t D_R)`$ by Parseval. The terms differentiating $`1-G_R`$ sum in absolute integral to $`O_\alpha(\lambda D)`$ by (1) and disjointness. Differentiating $`F_R`$ gives a bound by

```math
\int\left(\sum_R |D_R|^2\right)\sum_w w
(\lambda |h'(wt+s)|+\theta|b'(wt+s)|)\,dt.
```

Apply the first bound of (3) and then Jensen in $`s`$.

Each averaged polynomial has support only on sums $`\sum m_w w`$ with nonnegative integers $`m_w`$ of total at most $`L`$, since each term carries $`s`$ frequency $`\sum m_w`$. For $`f`$, each $`f_R`$ and each $`z_{R,R'}`$, we may keep only terms using at most $`U\sqrt N`$ distinct labels with sum of absolute coefficient errors at most

```math
\sum_{j>U\sqrt N}\binom Nj\binom Lj (C\lambda/N)^j
  \le\sum_{j>U\sqrt N}\left(C'\lambda M N/j^2\right)^j
  \le N^{-10} \tag{8}
```

for $`U=U(\lambda,M)`$ sufficiently large and $`N`$ large. The first binomial chooses the distinct labels and the second counts their positive exponents of total at most $`L`$. Use the positive-frequency coefficient bound of §2 and $`|\widehat K|\le1`$. For $`z_{R,R'}`$ the two indicated groups must each have at least one label with a positive exponent.

## 4. Essential groups

Call a representation admissible when it obeys the two restrictions in (8), namely at most $`L`$ summands and at most $`U\sqrt N`$ distinct labels. Let $`T_R`$ be the integers admitting such a representation outside $`R`$, and put $`q(k)=\#\{R:k\notin T_R\}`$. For each averaged polynomial use a star to denote the expansion restricted to admissible terms.

If $`k\notin T_R`$, then $`\widehat f_R^*(k)=0`$. If also $`k\notin T_{R'}`$ for $`R'\ne R`$, then every admissible representation uses at least one label of each group. Therefore

```math
\widehat f^*(k)=\widehat z_{R,R'}^*(k).
```

This equality holds even if there is no admissible representation. Sum the squared coefficient over $`k`$ and ordered pairs of essential groups. Parseval, Jensen, (3) and (8) give

```math
\sum_k q(k)(q(k)-1)|\widehat f^*(k)|^2
  \ll_{\alpha,\theta,r}\lambda^4.
```

The error for an individual pair has squared norm at most $`N^{-20}`$ and there are at most $`N^2`$ pairs. Using $`q^2\le2+2q(q-1)`$ and (5), then Cauchy, yields

```math
\begin{aligned}
  \sum_R\sum_{k\notin T_R}|\widehat d_R(k)|^2
  &\le 2\sum_k q(k)|\widehat f^*(k)|^2+O(N^{-19})\\
  &\ll_{\alpha,\theta,r}\lambda^2\sqrt{\gamma}+o(1).
\end{aligned}\tag{9}
```

Indeed on missing frequencies $`\widehat f_R^*-\widehat f^*=-\widehat f^*`$, and the error of this difference is at most $`2N^{-10}`$ in norm per group.

Choose $`\alpha,\theta`$ sufficiently small, then $`\lambda`$ sufficiently large, then $`M`$ sufficiently large and $`\epsilon`$ sufficiently small. For large $`N`$ this makes the sum of the second bound in (5), (6) and (9) less than $`c\tau/2`$. The order of choices works since $`\lambda^2 e^{-\lambda}`$ tends to zero. By (7), for a sufficiently large $`C_0\ge\max(3M,U)`$ the total squared coefficient mass beyond $`C_0D`$ is below $`c\tau/2`$. As $`S_R`$ contains $`T_R\cap[0,C_0D]`$, the sum of the three errors in the lemma over all groups is below $`c\tau`$. This proves the lemma.
