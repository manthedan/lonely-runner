# Counting the divisors that may move

[Main results and proof index](README.md)

Use [the output measure (12)](weights.md#2-agreement-and-transfer).

## 1. Recovery at a fixed output pair

Fix $`x,z_i`$ and their hits at $`t'`$. The identity [Fractional switch (18)](../fractional-switch/density.md#1-a-fixed-pair-of-labels) reads

```math
|D'_{x z_i}|=\frac{[b_{*,i}]S}{[c_{*,i}]}
E_i M_{i'} r. \tag{13}
```

Here $`[c_{*,i}]`$ divides $`S`$. For $`n\ne0`$ let $`\tau_0(n)`$ be the number of divisors supported on primes in $`(Y,R^{2A+4}]`$. By (5) and the range of $`r`$, the number of choices of $`E_i,r`$ in (13) is at most $`\tau_0(D'_{x z_i})^2`$. They determine $`M_{i'}`$ since the first factor in (13) is supported on primes at most $`Y`$. In particular $`M_{i'}`$ itself may have unrestrictedly many prime factors above $`R^{2A+4}`$.

Fix these data and $`B`$. Write $`Z_0=M_{i'}r/B`$. By the displacement test,

```math
Z_0\asymp W/(S D M_i)\asymp |V|,\qquad
R^{1-\delta/10}\ll Z_0\ll R^2. \tag{14}
```

There are $`O(\ell^2 Z_0/L)`$ possible signed $`V`$ by (8). At each such value,

```math
\begin{aligned}
  B V n'_x&\equiv M_{i'}r n_x\bmod x,\\
  N(x t-n_x)&=\frac{B V}{M_{i'} r}N(x t'-n'_x).
\end{aligned}
```

These are the numerator identity and the error scaling from the transfer. The right multiplier in the congruence is coprime to $`x`$. Hence the original time is unique modulo one. The choice made at that time identifies the state and the first extension, including $`y`$.

The formula for $`w_i`$ in [Weights §1](weights.md#1-the-state) charges at most $`O(L/Z_0)`$ per possible $`V`$, while $`\sum w_{i'}\ll\ell^2`$ at the specified state and $`M_{i'}`$. Thus at this pair the total output weight for a fixed $`E_i,r,B`$ is $`O(\ell^4/B)`$.

For $`j=0`$ we sum $`1/B`$ over $`O(L)`$ dyadic intervals by (14). For $`j=1`$ only $`L^{2\kappa}`$ intervals are required, by (7) applied to the second extension. Use (8) and $`B>1`$. The total weight at each pair of labels is therefore bounded by

```math
O\big(L^{-j+3\kappa}\tau_0(D'_{x z_i})^2\big),
\tag{15}
```

absorbing the fixed powers of $`\ell`$ into $`L^\kappa`$.

## 2. The maximum over hit pairs

At uniform time write $`Z`$ for the number of distinct hit centers. Let $`T_0`$ and $`M_0`$ be the maxima of $`\tau_0(D)`$ and $`\omega(D)`$ respectively over the nonzero displacements of hit pairs. Set the maxima to zero if no such pair exists. For each fixed positive integer $`a`$,

```math
\mathbb E T_0^a\ll_a \ell^{O_a(1)}. \tag{16}
```

Indeed at each prime in the range of $`\tau_0`$, expand

```math
(\nu+1)^a=1+
  \sum_{k\ge1}((k+1)^a-k^a)1_{\{\nu\ge k\}}.
```

Using this at $`\nu=\nu_p(|D|)`$, sum the products over all pairs. By the displacement bound for prescribed divisibility, the resulting estimate is

```math
\ll\prod_{Y<p\le R^{2A+4}}(1+O_a(1/p))
  \ll_a\ell^{O_a(1)},
```

by Mertens and $`\log R/\log Y=\ell^2`$. This step prices just the factors $`E_i,r`$, avoiding any moment bound on the number of ways to decompose the entire rough part.

The [one-pair moment argument](../prime-gap/surplus.md#3-charging-the-output) applied to $`\mathcal Q`$ gives

```math
\mathbb E M_0^a\ll_a h^a,\qquad
\Pr(M_0\ge7h/5)\ll e^{-h/20}.
```

In particular the second bound follows by expanding $`(7/5)^{\omega(D)}`$ with the same prescribed divisibility estimate. Also $`\mathbb E Z^{5/2}\ll1`$ by [Distinct tails, Theorem 1](../distinct-tails/README.md#1-the-bound).

By (11), (15) and the ranks at $`x,z_i`$, the integrand of (12) is at most

```math
O_K\left(L^{-j+3\kappa} Z^2 T_0^2 M_0
  1_{\{M_0\ge7h/5\}}\right).
```

Use Hölder with exponents $`5/4,10,10`$ and then Cauchy in the middle moment of $`T_0^2 M_0`$. By (16) the integral is at most

```math
L^{-j+3\kappa}\ell^{O(1)} h\, e^{-h/200}
  =o(h L^{-j-4\kappa}),
```

since $`h\ge(\log L)/70`$ eventually and $`7\kappa<1/14000`$. This contradicts (12).
