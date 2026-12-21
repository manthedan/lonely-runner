# A return test at a rough denominator

[Main results and proof index](README.md)

Use [the denominator choices](denominators.md). Suppose in addition

```math
\frac{\max_i L_i |n_i|}{\gcd(n_1,\ldots,n_d)}\ge N^{1+\delta},
  \qquad n\cdot z\ne0\quad
(0\ne z\in\mathbb Z^d,\quad |z_i|\le P^{20d}L_i).
```

We prove

```math
\Pr_t(\|t\,n\cdot b\|>1/N\text{ for every }b\in U)
  \ge P^{-30d^2}. \tag{1}
```

All implied constants in this proof may depend on $`d`$. We may assume $`|U|\ge N/4`$ since otherwise the union bound suffices. Thus $`B\ge N/(4\cdot 3^d)`$ by counting all coefficient vectors.

## 1. A pair estimate

Put

```math
J_i=\lceil P^{16d}L_i\rceil,\qquad \mathcal B=\prod_i J_i.
```

Apply the [pair bounds](ratio.md) to the enlarged box with lengths $`2J_i`$. Indeed its volume is between $`N/4`$ and $`N^{1+\sigma}`$ for all large $`P_0,N`$ by $`P\le N^{\sigma/(100d^2)}`$. The required zero tests follow from $`4J_i\le P^{20d}L_i`$. Write $`Z(q,r)`$ for the resulting number of nonzero pairs. In particular [the summed bound (3)](ratio.md#1-estimates) applies with $`T=P^{100d^2}\le N^\sigma`$ and with $`T=1`$.

## 2. The kernel

Take

```math
F_j(x)=\left|\frac1j\sum_{a=0}^{j-1}e^{2\pi i a x}\right|^2,\qquad
f_j=F_j^2,\qquad
W_q(t)=\prod_i f_{J_i}(q n_i t).
```

Then $`0\le f_j\le F_j\le1`$, with

```math
\widehat F_j(a)=j^{-1}(1-|a|/j)_+,\qquad
c_j=\int f_j=(2j^2+1)/(3j^3),\qquad
c_j-|a|/j^2\le \widehat f_j(a)\le c_j.
```

For the last assertion convolve the coefficients of $`F_j`$ with themselves and use that consecutive coefficients differ by at most $`1/j^2`$. Also $`\widehat f_j(a)\ge0`$ and it vanishes for $`|a|\ge2j`$.

For $`q\in\mathcal Q`$ use

```math
D_q(t)=
\begin{cases}
  W_q(t) & p=1,\\
  W_q(t)-W'_q(t) & p>1,
\end{cases}
\qquad W'_q(t)=\prod_i f_{pJ_i}((q/p)n_i t).
```

The identity $`F_{pj}(x)=F_p(x)F_j(px)`$ shows $`0\le D_q\le W_q`$. Put $`I=\prod_i c_{J_i}\asymp1/\mathcal B`$. The zero tests on $`n`$ give

```math
\int W_q=I,\qquad \int W'_q=\prod_i c_{pJ_i}=I\omega,
  \qquad
\omega=p^{-d}(1+O(N^{-2\delta})).
\tag{2}
```

Here $`2pJ_i\le P^{20d} L_i`$.

Call the point central at $`q`$ if $`q n_i t=m_i+u_i`$ with integral $`m_i`$ and $`|u_i|\le\Delta/(d L_i)`$ for every $`i`$. Outside this region the integral of $`W_q`$ is $`O(IP^{-24d})`$. Indeed outside the $`i`$th constraint the geometric progression bound gives

```math
f_{J_i}(q n_i t)
  \le \frac{d^2 L_i^2}{4J_i^2\Delta^2} F_{J_i}(q n_i t).
```

After replacing this one factor the integral again uses only the constant coefficients, with $`(1/J_i)/c_{J_i}\le3/2`$.

## 3. Detecting the forbidden congruences

At a central point, a hit $`\|t\,n\cdot b\|\le1/N`$ for $`b\in U`$ forces $`q\mid b\cdot m`$. The distance from $`b\cdot m`$ to a multiple of $`q`$ is at most $`q/N+\Delta<1`$. In the case $`p=1`$, dividing $`b`$ by $`g_b`$ when $`g_b\le T`$ preserves the congruence since $`q`$ has no prime divisor at most $`T`$. Thus a hit at a central point implies $`\|t\,n\cdot b\|\le\Delta/q`$ for some $`b\in U_*`$. On this smaller arc $`F_q(t\,n\cdot b)\ge1-O(\Delta^2)`$ by the cosine expansion.

For $`q\in\mathcal Q`$ put $`R_q=\sum_{0<|h|<q,\ H(h,q)>T} Z(q,h)`$. We have

```math
\sum_{b\in U_*}\int W_q(t)F_q(t\,n\cdot b)\,dt
  \le \frac Iq\Big(|U_*|+R_q+E_p\Big),\tag{3}
```

where $`E_1=0`$ and $`E_p=(p-1)\#\{b\in U_*:p\mid g_b\}`$ for $`p>1`$.

To see this, expand $`F_q`$ at frequencies $`h`$ and $`W_q`$ using vectors $`c`$ with $`|c_i|\le2J_i`$. The zero frequency $`h=0`$ gives $`I/q`$ per tested vector. Every term with $`h\ne0`$ needs $`q\,n\cdot c+h\,n\cdot b=0`$. For $`H(h,q)>T`$ count all terms in $`R_q`$, each at most $`I/q`$. Otherwise the reduced denominator is $`p>1`$, so $`h=j q/p`$ with $`0<|j|<p`$. The zero test at $`p c+j b`$ forces $`p c=-j b`$, since $`p(2J_i+L_i)\le P^{20d}L_i`$. This requires $`p\mid g_b`$, and the sum of $`1-|j|/p`$ over these $`j`$ is $`p-1`$. This proves (3).

For $`p>1`$ the subtraction gives the lower bound

```math
\sum_{b\in U_*}\int W'_q(t)F_q(t\,n\cdot b)\,dt
  \ge \frac{I\omega}q\, p |U_*|(1-O(P^{-16d})).\tag{4}
```

Indeed retain the nonnegative terms indexed by $`h=j q/p`$, $`c=-j b`$, including $`j=0`$. The coefficient of $`f_{pJ_i}`$ at $`-j b_i`$ is at least $`(1-O(P^{-16d}))c_{pJ_i}`$. The sum of $`1-|j|/p`$ is now $`p`$.

## 4. A power lower bound

By the pair estimate,

```math
\sum_{q\in\mathcal Q}R_q\ll N\mathcal B/T
  \ll N^2 P^{16d^2+1-100d^2}.
```

Thus at least half the denominators satisfy $`R_q\le\Delta N`$, by [the bound on their number](denominators.md#2-rough-numbers). Let $`E`$ be the avoiding event in (1). For each such denominator we have

```math
\int_E W_q\ge\int_E D_q\ge\kappa I/4 .\tag{5}
```

For $`p=1`$, divide by $`I`$, drop the noncentral tail and use (3). The lower bound is at least

```math
1-O(P^{-24d})-(1+O(\Delta^2))\frac{(1-\kappa/2+\Delta)N}q
  \ge\kappa/4.
```

For $`p>1`$, subtract (4) from (3), using $`U_*=U`$ and [the choice of the prime](denominators.md#1-a-small-prime-or-fewer-directions). The quotient by $`I`$ is at least

```math
1-\omega-\left[(1-p\omega)\frac{|U|}N+\frac{p-1}{8p^d}\right]
  -O(\Delta+P^{-16d})
  \ge \frac{7(p-1)}{8p^d}-O(\Delta+N^{-2\delta}).
```

This proves (5) since $`2\le p\le P^2`$.

Finally put $`W=\sum_{q\in\mathcal Q}W_q`$. Expanding the products and using (3) of [the pair estimate](ratio.md#1-estimates) at threshold one shows

```math
\int W^2\le I^2\sum_{q,r\in\mathcal Q}(1+Z(q,r))
  \ll I^2(N^2+N\mathcal B)\ll I^2 N\mathcal B.
```

Cauchy's inequality and (5) give

```math
\Pr(E)\gg \frac{\kappa^2|\mathcal Q|^2}{N\mathcal B}
  \gg \frac{P^{-6d-8d-4-16d^2-1}}{(\log P)^2}
  \ge P^{-30d^2}
```

for sufficiently large $`P_0(d)`$. This proves (1).
