# Individual prime coordinates

[Main results and proof index](README.md)

Use [the narrow pair measure](narrow.md#2-pair-measure-and-irregularity). Set

```math
\mathcal A=\{p\text{ prime}:P^{\epsilon/2}<p\le P\}.
```

These primes exceed all primes of $`\mathcal Q`$ for large $`P`$. At a pair $`x,y`$ put

```math
e_p=\min(\nu_p(x),\nu_p(y)),\qquad
I_z=\{p\in\mathcal A:\nu_p(z)<e_p\}.
```

For each selected extension,

```math
P^\epsilon/2\le |I_z|\le P. \tag{5}
```

## 1. The product measure

At fixed $`x,y`$, the indicator of the narrow pair at distinct centers is invariant under translations by $`1/p^{e_p}`$, $`p\in\mathcal A`$. Use a fundamental interval for the group of these translations, of length $`1/\prod_{p\in\mathcal A}p^{e_p}`$. Conditional on its coordinate, write time as this coordinate plus

```math
\sum_{p\in\mathcal A}\frac{j_p}{p^{e_p}}
\pmod1.
```

The $`j_p`$ are independent uniform residues modulo $`p^{e_p}`$ under $`\nu`$, by the Chinese remainder theorem. A coordinate with $`e_p=0`$ is trivial. We use conditional expectations on this product space, keeping the labels $`x,y`$ and fundamental interval coordinate fixed.

A hit at $`z`$ persists, translated by the same amount as time, on changing any coordinates outside $`I_z`$. Its center differences with the first two labels are unchanged. Additional selection conditions need not persist.

## 2. Rare large conditional counts

For $`p\in\mathcal A`$ and $`e\ge1`$, let $`Y_{p,e}`$ count narrow hits at labels of $`p`$-valuation below $`e`$ and rank at most $`K`$. Write $`\bar Y_{p,e}`$ for its average over translations by $`j/p^e`$, $`0\le j<p^e`$. Take $`\bar Y_{p,0}=0`$. We have

```math
\mathbb E\bar Y_{p,e}\ll 1/Q,\qquad
\sum_{e\ge1}\operatorname{Var} \bar Y_{p,e}
  \ll_\eta\frac{1}{Q p^{1-2\eta}} \tag{6}
```

for fixed $`0<\eta<1/10`$. Here expectation is ordinary uniform time.

Indeed at exact valuation $`f<e`$ let $`\rho_f`$ be the label count divided by $`N`$. The projected variance of this part is

```math
\ll_{\eta,K,C,T} \frac{\rho_f}Q
p^{-(e-f)(1-2\eta)}
```

by [the conditional variance proof](../gcd-primes/levels.md#2-the-conditional-variance) with rank cap $`K`$. That proof uses only the row weight bound $`K p^{f-e}`$ after projection and the [relative variance bound](../projection-cuts/scales.md). It does not require polynomial label sizes or a bound on $`Q`$. To sum, use the triangle inequality on centered functions, then take the sequence norm in $`\ell^2(e)`$. The shifted copies of $`(\sqrt{\rho_f})_{f\ge0}`$ have norm at most $`\sqrt C`$, and the weights $`p^{-j(1/2-\eta)}`$ for $`j=e-f\ge1`$ sum to $`O_\eta(p^{-1/2+\eta})`$. This proves (6).

Set $`\lambda=Q^{-1/2}`$. At a pair and time call $`p`$ bad if $`\bar Y_{p,e_p}>\lambda`$. The number of bad primes on any time event restricted to $`R_s\le K`$ satisfies

```math
\int 1_{\{R_s\le K\}}\#\{p\in\mathcal A:\ p\text{ bad}\}\,d\nu
  \ll_\eta Q^2 P^{2\eta}. \tag{7}
```

In fact we may test the inequality at any $`e\ge1`$. Chebyshev and (6) give probability $`O_\eta(p^{-1+2\eta})`$ per prime after summing all levels. There are at most $`K^2`$ individual pairs at times retained in (7). Take $`\eta=\epsilon/20`$, so (7) is at most $`P^{\epsilon/5}`$ eventually, since $`Q=P^{o(1)}`$.

## 3. Divisible hits

Call a hit at $`v`$ divisible at $`p`$ if $`p\mid v`$ and $`p\mid n_v`$. For any prime $`p`$ the $`\nu`$-measure with a divisible first or second hit is $`O(1/p)`$, and with both divisible is $`O(1/p^2)`$, by [the pair estimate](../common-factors/projection.md#1-windows-and-pair-integrals). Also $`\nu`$-measure of selected triples with the third hit divisible is $`O_K(1/p)`$, by using a pair with the third hit and bounding multiplicity on $`R_s\le K`$.
