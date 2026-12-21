# Divisibility with a bounded change of real scale

[Main results and proof index](README.md)

Use the red process of [the information argument](entropy.md), on a gate $`U=I\times\mathcal C_0`$ of (3) with $`I=[-R,R]`$, $`R>0`$. Write its intensity as $`dt\,\tau(dz)`$, $`z=(s,C)`$. By real stationarity of the marginal Poisson process,

```math
\tau(dz)=ds\,\tau_0(dC).
```

In particular the real coordinate in the gate is uniform independently of the other marks under normalized $`\tau|_U`$ when this measure is nonzero.

## 1. The choice of primes

Use primes $`\ell\le e^L`$ outside a fixed finite set, excluding $`p`$. Take $`k=k(\ell)`$ so that

```math
q=q_\ell=\ell/p^k\in[1/p,1),\qquad
\gamma_\ell=p^{-k}=q/\ell.
```

Multiplication by $`q`$ expands the time measure on $`\mathbb Q_p`$ by $`p^k`$, and the other marks obey

```math
\tau(qE)=\gamma_\ell\tau(E),\qquad qU\subseteq U.
```

Write $`T=\sum_\ell1/\ell=\log L+O(1)`$ and $`T_*=\sum_\ell\gamma_\ell`$, so $`T/p\le T_*\le T`$.

Choose one root of $`C\in\mathcal C_0`$ measurably from the defining root window and put $`a_0(C)=d a`$ for its outside coordinate. Its measure is dominated by a constant times Haar probability on $`\widehat{\mathbb Z}^{(p)}`$ by the raw intensity bound. At $`z\in U`$ let

```math
A_\ell(z)=\mathbf1_{qU}(z),\qquad
B_\ell(C)=\mathbf1_{\{a_0(C)\in\ell\widehat{\mathbb Z}^{(p)}\}},
  \qquad B'_\ell(z)=\mathbf1_{q I}(s) B_\ell(C).
```

We have $`B'_\ell\le A_\ell`$ since $`p`$ is a unit in every remaining coordinate.

Under Haar probability the divisibility indicators are independent and have means $`1/\ell`$. For any subfamily $`\mathcal P`$ of the primes in use, put $`T_{\mathcal P}=\sum_{\ell\in\mathcal P}1/\ell`$. The centered sum of the $`B'_\ell`$ over this subfamily, centered by $`\mathbf1_{qI}(s)/\ell`$ term by term, has squared $`L^2(\tau|_U)`$ norm $`O_U(T_{\mathcal P})`$ by first fixing $`s`$. On the other hand

```math
\int_U A_\ell\,d\tau
  =\gamma_\ell\tau(U)
  =\int_U\frac{\mathbf1_{q I}(s)}{\ell}\,d\tau.
```

Consequently

```math
\begin{aligned}
  &\sum_{\ell\in\mathcal P}\int_U(A_\ell-B'_\ell)\,d\tau
    \ll_U \sqrt{T_{\mathcal P}},\\
  &\left\|\sum_{\ell\in\mathcal P}
    \left(A_\ell-\frac{\mathbf1_{q I}(s)}{\ell}\right)\right\|_{L^1(\tau|_U)}
    \ll_U \sqrt{T_{\mathcal P}}.
\end{aligned} \tag{6}
```

In sums the letter $`q`$ always uses the indicated prime $`\ell`$.

## 2. Dividing the outside coordinates

Use a finite test vector $`v(C)`$ of capped root counts on an enlarged root window with label space $`\mathcal L_{j'}\supseteq\mathcal L_j`$ and outside coordinates in $`(d')^{-1}\widehat{\mathbb Z}^{(p)}`$, $`d\mid d'`$. Use all bins of a finite partition into label sets and residues of $`d'a`$ modulo a fixed $`M`$ prime to $`p`$. Use the same cap for all counts. These tests generate the marks by refinement. Exclude primes $`\ell`$ dividing $`M`$. Write $`\pi_\ell`$ for the permutation of count vectors induced by multiplication by $`p^k/\ell\bmod M`$, allowing all possible vector names even when some have zero mass.

For any functions $`b_\ell(s,v)`$ bounded in absolute value by one,

```math
\sum_\ell\int_U A_\ell(z)b_\ell(s,v(C))\,d\tau
  =\sum_\ell\frac1\ell\int_{U\cap\{s\in qI\}} b_\ell(s,v(C))\,d\tau
  +o(T). \tag{7}
```

Indeed replace $`A_\ell`$ by $`B'_\ell`$ via (6). For each fixed vector name $`v`$, the weighted centered sum with coefficients $`b_\ell(s,v)\mathbf1_{qI}(s)`$ has $`L^2`$ norm $`O_U(\sqrt T)`$ by independent divisibility under the dominating Haar measure. Integrate it on the vector cell, using Cauchy–Schwarz, and sum over the finitely many names.

We also have

```math
\sum_\ell\int_{qU}
\mathbf1_{\{v(C/q)\ne\pi_\ell v(C)\}}\,d\tau(z)=o(T). \tag{8}
```

In fact $`v(C/q)\le\pi_\ell v(C)`$ coordinatewise since each root in the divided window comes from a root in the original one. For $`H(C)`$ the sum of the capped counts the discrepancy is bounded by $`H(C)-H(C/q)`$. By (7) and the product form of $`\tau`$ the sum of integrals of the first term is

```math
T_* \int_U H(C)\,d\tau(z)+o(T).
```

The sum for the second term equals the same leading term exactly by dilation. This proves (8).
