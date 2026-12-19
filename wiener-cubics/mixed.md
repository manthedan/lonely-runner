# Mixed integrals on three scales

[Transfer and notation](transfer.md#1-the-speed-scales-and-the-gcd)

## 1. Reduction

Use [Transfer §§1–2](transfer.md#2-smooth-tensors), with $`h=h_1\ge H^{\kappa/8}`$, $`M_i\le h`$ and $`M_1\ll h_2`$. We show that in Transfer (8), still imposing $`\gcd(w_1,w_2,w_3)=1`$, the total error in replacing $`G_1 G_2 G_3`$ by $`Z_1 Z_2 Z_3`$ is

```math
\ll H^{-\delta}\sum_d\rho_{gd}
```

for some fixed $`\delta>0`$. We use $`\lesssim`$ for upper bounds up to subpower factors in $`H`$.

All central intervals from different roles are either disjoint or have the same reduced center. Indeed with $`D_i=h_i M_i`$ an interval has half-length $`H^\eta/(N D_i)`$ and denominator $`q\le D_i H^\eta`$. The sum of two half-lengths times the product of the two denominators is at most

```math
2H^{3\eta}\max_i D_i/N \le 2H^{2+3\eta}/N=o(1).
```

There is no requirement that every factor have a central interval. In particular $`Z_i=0`$ at $`M_i<H^\gamma`$.

For terms with at most one $`Z`$ expand the gcd condition by Möbius inversion as indicated in Transfer. Fix $`d`$ and impose $`d\mid w_i`$ in each role. All three relative masses are bounded by $`\rho=\rho_{gd}`$. Use the same letters for the restricted functions. We have

```math
\int |R_i|^3\ll
\begin{cases}
  H^{-\delta_0}\rho h/N& (M_i\ge H^\gamma),\\
  H^{2\gamma}\rho/N & (M_i<H^\gamma),
\end{cases} \tag{1}
```

for a fixed $`\delta_0>0`$, by [the residual estimate](residual.md#1-hypotheses) in the first case. In the second case use $`|G_i|\ll M_i`$ and $`\int|G_i|^2\lesssim \rho M_i/N`$ by Parseval and divisors, allowing a subpower factor also on the second line of (1).

We will use

```math
\int |Z_j|^2 |R_i|
\lesssim \frac{\rho h}N
\begin{cases}
  1 & (M_i\ge H^\gamma),\\
  H^\gamma & (M_i<H^\gamma).
\end{cases} \tag{2}
```

Once this is proved, Cauchy–Schwarz gives

```math
\int |Z_j| |R_i|^2
  \le \left(\int |Z_j|^2 |R_i|\int |R_i|^3\right)^{1/2}
  \ll H^{-\delta}\rho h/N
```

since $`3\gamma<\kappa/8`$. Another Cauchy–Schwarz for two residuals against one central factor, or Hölder for three residuals by (1), gives the required error after multiplying by $`N/h`$ and summing over $`d`$.

## 2. A residue sum with the origin removed

On each central interval for role $`j`$, set $`t=a/q+u/(N D_j)`$ with $`|u|\le H^\eta`$. Let $`\nu_q`$ be the relative mass of that role divisible by $`q`$ in the restricted list. Thus $`q\nu_q\le h_j`$ and $`\sum_q\nu_q\lesssim\rho`$. By (5) of [Residual](residual.md#3-rational-assignments),

```math
|Z_j|\ll M_j \nu_q(1+|u|)^{-2}.
```

For $`M_i\ge H^\gamma`$ we claim

```math
\sum_{a\bmod q,\ (a,q)=1}
\int_{|u|\le H^\eta}(1+|u|)^{-4}|R_i(t)|\,du
  \ll q. \tag{3}
```

Apply Poisson summation to a label $`w=w_i`$, writing $`\lambda=w/(N D_j)`$, $`r=q/(q,w)`$ and $`M=M_i`$. Its sum before the $`1/N`$ normalization is bounded by a constant times

```math
\sum_{n\in\mathbb Z} M(1+M|wa/q+\lambda u-n|)^{-6}.
```

For $`wa/q-n\ne0`$ we can use all $`a\bmod q`$ in this upper bound. These differences run over the nonzero points $`k/r`$ with multiplicity $`q/r`$. Put $`L=\max(M^{-1},\lambda)`$. For every real $`z`$,

```math
\int_{\mathbb R}(1+|u|)^{-4} M(1+M|z+\lambda u|)^{-6}\,du
  \ll L^{-1}(1+|z|/L)^{-2}.
```

Indeed $`(1+|z|/L)^2`$ is at most $`(1+|u|)^2(1+M|z+\lambda u|)^2`$ and the remaining integral is $`O(\min(M,1/\lambda))`$.
Summing this over $`z=k/r`$ with $`k\ne0`$ costs $`O(r)`$ by comparison with an integral, giving $`O(q)`$ per label including the multiplicity. This estimate is uniform over all positive ratios of the two physical scales.

The omitted zero differences for unit $`a`$ require $`q\mid w`$. When $`q\le D_i H^\eta`$ the label is removed from $`R_i`$ throughout $`|u|\le H^\eta D_j/D_i`$. Outside that range we have $`M|\lambda u|\ge H^\eta/2`$, so the zero difference costs $`O_A(H^{-A})`$ for each fixed $`A>0`$ by using arbitrarily high Poisson decay. For $`q>D_i H^\eta`$ the normalized sum over all such labels costs $`O(M h_i/q)=O(H^{-\eta})`$ at each $`a,u`$. This proves (3).

For $`M_i<H^\gamma`$ use $`|R_i|\ll H^\gamma`$ instead, allowing the extra factor $`H^\gamma`$ in (3). With or without this factor the remaining bound in (2) follows from

```math
\frac{M_j^2}{N D_j}\sum_q q\nu_q^2
  \lesssim \frac{M_j}N\rho
  \le \frac{h}N\rho.
```

## 3. Two central factors

For $`Z_j Z_k R_i`$ return to the exact gcd condition on the three divided labels and use (6) of [Transfer](transfer.md#1-the-speed-scales-and-the-gcd). Order $`j,k`$ so that $`h_j\ge h_k`$. We have $`M_i\ll h_j`$ by (7) there if the first role is noncentral, or because $`h_j=h`$ otherwise.

Both central terms use a common denominator $`q`$, with $`q\mid w_j,w_k`$. The gcd condition forces $`(w_i,q)=1`$. For $`q>1`$ the third factor on this intersection is the full sum on $`w_i`$. For $`q=1`$ it is the full sum or zero, according to membership in its own central interval.

At a fixed offset from the center, sum over the units $`a\bmod q`$ before taking absolute values. For each fixed speed triple the central factors are independent of $`a`$. In the third sum each multiplier $`m\ne0`$ acquires a Ramanujan sum at $`m w_i`$, bounded by $`(m,q)`$ up to subpowers by Möbius inversion. Hence the bound before the $`1/N`$ normalization on this role is

```math
\lesssim\sum_{0<|m|\ll M_i}(m,q)\lesssim M_i,
```

by summing over divisors of $`q`$. This also holds at $`q=1`$. The duration of the two central factors with their decay, divided by $`M_j M_k`$, is $`O(1/(N\max(D_j,D_k)))`$ for any fixed labels, again before label normalization. Thus the entire normalized contribution including $`N/h`$ is bounded by

```math
\lesssim
B\rho_g\sum_q\mu_{j,q}\mu_{k,q},\qquad
B=\frac{M_i M_j M_k}{h\max(D_j,D_k)}
  \le \frac{M_i}{h_j}\frac{M_k}{h}\ll1. \tag{4}
```

Put $`b=\kappa/20`$. When $`B\le H^{-b}`$ this suffices. Otherwise

```math
M_i\gg h_j H^{-b},\qquad M_k\gg h H^{-b}.
```

The terms with $`q\ge h_k H^{-2b}`$ in (4) save a fixed power since $`\mu_{k,q}\ll H^{-(\kappa-2b)/4}`$ by the energy estimate in Transfer (6). For $`1\le q<h_k H^{-2b}`$, on both central supports

```math
|w_i(t-a/q)|\le h_i H^\eta/(h_k M_k)
  \ll H^{\eta+b}/h_k=o(1/q).
```

Here $`M_i/q\gg H^b`$. For $`q>1`$ the remaining phase stays at distance $`\gg1/q`$ from an integer by coprimality, giving arbitrary power decay by Poisson summation. At $`q=1`$ we have $`M_i\gg H^b`$. When $`D_i H^\eta\ge1`$ the residual can survive only off its own central interval, where $`M_i |w_i(t-a/q)|\ge H^\eta/2`$, giving the same decay. If $`D_i H^\eta<1`$ instead then $`h_i\ll H^{-b}`$, so in (4) we may replace the outer $`\rho_g`$ by $`\mu_{i,1}\le h_i`$ and gain a power using $`\sum_q\mu_{j,q}\lesssim\rho_g`$. This proves the estimate in all cases.
