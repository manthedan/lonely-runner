# A bound for the far speeds

[Main results and proof index](README.md)

## 1. The estimate

Continue with the speeds and parameters of [the center estimates](centers.md), including (1) there, $`U\le N^C`$ and $`\log\log(3F)=o(\log Y)`$. Use any sublist of these speeds, $`N\le N'=O(N)`$ and integer $`H=N^{o(1)}`$, $`Y\to\infty`$ with $`Y\le H^{1/2}`$. Assign to each speed its rational $`r`$, if present, with

```math
\operatorname{den}(vr)\le (N')^{1/20},\qquad
|v(\vartheta-r)|\le (N')^{-1+1/20}.
```

Spacing gives uniqueness. Suppose every assigned speed satisfies

```math
\begin{aligned}
  &|v(\vartheta-r)|>Y/(N'H),\qquad\text{or}\\
  &|v(\vartheta-r)|\le1/(N'YH),\qquad \operatorname{den}(vr)>Y.
\end{aligned} \tag{1}
```

Group the second alternative by identical $`r`$. At each real center retain the least speed, allowing the choice to be made on a larger list. For the retained count $`C(t)`$ at radius $`1/N'`$ and $`\mu=\int C`$, we show

```math
\int_0^1\sum_{\alpha\in\mathcal R_B}
  \left|\mathbb E_{0\le m<H}(C(t+m\vartheta)-\mu)e(-m\alpha)\right|^2dt
  =o(1) \tag{2}
```

whenever $`B\ge1`$ and $`\log(2B)=o(\log Y)`$. Here $`e(x)=\exp(2\pi i x)`$ and $`\mathcal R_B`$ consists of the reduced fractions modulo one of denominator at most $`B`$. The same estimate holds for a fixed common translation of $`t`$, uniformly even when the translation varies with $`N`$.

We apply the [far count argument](../period-grid/far.md) with the [large-prime estimate](large-prime.md) and both parts of [the energy estimate (4)](centers.md#2-two-energies). First we handle the terms from coincident centers after shifting.

## 2. Coincident projected centers

In the squared uncentered count, an assigned label with real center $`n/v`$ at shift $`m`$ belongs to the bin $`(r,n/v-mr)`$. The terms involving identical bins at both shifts are the sum over bins of the squared absolute values of the averages from those bins. We prove this contribution to (2) is $`o(1)`$. Separate the two alternatives of (1), using $`|a+b|^2\le2|a|^2+2|b|^2`$.

In the first alternative a fixed bin $`(r,w)`$ at fixed $`t`$ requires

```math
|t+m(\vartheta-r)-w|\le1/(N'v),
```

so $`m`$ lies in a window of length at most $`2H/Y`$ with the same midpoint for every participating speed. At most one interval contributes to a bin at each $`m,t`$. By Cauchy on this window, each rational frequency thus costs $`O(1/Y)`$ after integration and summation over bins, since the total first moment is at most two. This gives $`O(B^2/Y)=o(1)`$ over all frequencies.

For the groups in the second alternative, replace the shift $`m\vartheta`$ by $`mr`$ within each group. At each $`m`$ the integrated sum of absolute changes over bins is $`O(1/Y)`$ by (1) and the symmetric differences of intervals. Both bin counts lie between zero and one, so this costs $`O(B^2/Y)`$ in the contribution under study.

Write $`r=p_0/s`$ and use the coordinates and individual profiles of [Centers §2](centers.md#2-two-energies). At fixed $`x,y`$ the coordinate of a bin is $`z=sw-y`$. For the exact shifts the count in this bin is $`f_{r,z}(x,y+mp_0)`$. Summing over all real bins permits this reindexing separately at each $`y`$, with only finitely many nonzero terms. By Parseval in $`y`$, a squared Fourier coefficient at $`k\bmod s`$ is therefore multiplied by

```math
L(k)=\sum_{\alpha\in\mathcal R_B}
  \left|\mathbb E_{0\le m<H}
e\big(m(kp_0/s-\alpha)\big)\right|^2.
```

Put $`T=(2B)^{10}Y^{1/\sqrt{\log Y}}`$. For orders $`d=s/\gcd(s,k)\le T`$, the multiplier is $`O(1)`$. Indeed the frequencies $`\alpha`$ have spacing at least $`1/B^2`$ on the circle. Apart from one possible nearest frequency, every summand is $`O(B^4/H^2)`$ by the geometric sum. The total contribution from these orders tends to zero by the first line of Centers (4) with cutoff $`T`$, since $`\log(2T)=o(\log Y)`$.

For larger orders, the Fourier coefficients of $`f_{r,z}`$ have constant magnitude on each order. This follows from [the translated gcd description](../period-two/cyclic.md#1-a-projected-center) for the projected center. In fact, after a single translation of $`y`$ at each prime, the valuations of $`y+z`$ capped at the exponents of $`s`$ determine the test and the marks. If the prime divides the denominator of $`z`$ its valuation in $`y+z`$ is constant instead. Thus a translated function is invariant under multiplication by units modulo $`s`$.

As $`k`$ ranges over characters of order $`d`$, $`kp_0/s`$ ranges over reduced residues divided by $`d`$. The fraction within $`H^{-1/2}`$ of any $`\alpha`$ is $`O(H^{-1/2}+\tau(d)/\varphi(d))`$, by inclusion-exclusion over divisors of $`d`$. Elsewhere the geometric sum squared is $`O(1/H)`$. Since $`\tau(d)=d^{o(1)}`$ and $`\varphi(d)\ge d/\tau(d)`$, the mean of $`L(k)`$ on order $`d>T`$ is

```math
O\big(B^2(H^{-1/2}+d^{-1+o(1)})\big)=o(1)
```

uniformly. The unweighted sum of squared coefficients integrated and summed over bins is at most two by Parseval and the unit cap. This proves the required $`o(1)`$ estimate.

## 3. Remaining pairs

Choose $`Z\to\infty`$ with $`\log(2B)=o(\log Z)`$ and $`\log Z=o(\log Y)`$. Take $`H^*=H`$. The groups defined by (I1) of the [ideal comparison](../period-grid/ideal.md) are exactly the groups in the second alternative of (1). The assignments agree as well. In the proof from [Far §§1–3](../period-grid/far.md#1-the-comparison), after the identical bins have been removed, apply the [extended ideal comparison](large-prime.md) at $`N'`$ in each residue class. The hypotheses hold since $`H\ge Z^{10^9}`$ for large $`N`$ and the winning masks satisfy the center and monotonicity assumptions. The class coefficients there have total absolute cost $`O(B\log(2B))`$, so the summed error is $`o(1)`$.

For clarity, the comparison uses the identity

```math
\sum_{\alpha\in\mathcal R_B}e(j\alpha)=
  \sum_{d\le B,\ d\mid j} d\,a_d,\quad
a_d=\sum_{l\le B/d}\mu_{\mathrm{Mob}}(l),\qquad
\sum_{d\le B,\ n\mid d} a_d=\mathbf1_{n\le B}\quad(n\ge1).
```

The pairs outside common groups contribute products of their means up to the preceding error. On a common group the full ideal average after the signed summation keeps only Fourier orders at most $`B`$, with an additional convolution that cannot increase individual Fourier magnitudes. The excluded terms there have nonnegative sum after this same signed summation by [Far §3](../period-grid/far.md#3-the-excluded-terms-have-a-sign-after-summation). Thus each group contributes at most

```math
\mu_r^2+
  \sum_{\substack{k\in\mathbb Z\setminus\{0\}\\o_s(k)\le B}}
|\widehat C_r(k)|^2.
```

The last terms sum to $`o(1)`$ by the second line of Centers (4). Indeed $`(N')^{1/20}\le N^{1/16}`$ and the grouped errors are at most $`1/N`$, so Centers (2) holds. This bounds the uncentered energy by $`\mu^2+o(1)`$. Centering removes the constant in $`t`$ at each frequency and subtracts $`\mu^2`$ at frequency zero, proving (2).
