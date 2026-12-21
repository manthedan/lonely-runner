# Removing low valuations

[Main results and proof index](README.md)

We begin the proof of [Theorem C](README.md#4-pair-estimates-given-a-missed-list). Fix $`\mathcal R`$ and the two intervals for each pair. For a subfamily $`D\subseteq\mathcal R`$ and $`q\ge1`$, let $`Y_{vw,q}`$ be defined with intervals $`I_{vw}/q,J_{vw}/q`$ and write

```math
Y_{D,q}=\sum_{(v,w)\in D}Y_{vw,q},\qquad
Y_D=Y_{D,1},\qquad r_D=|D|/N^2.
```

Keep the original winners in $`V`$ throughout.

## 1. Unconditioned means and changes of marks

For any fixed $`q`$ we have

```math
\mathbb E Y_{D,q}=\frac1{q^2N^2}\sum_{(v,w)\in D}
\omega_v\omega_w |I_{vw}|\,|J_{vw}|+o(1)
  = q^{-2}\mathbb E Y_D+o(1). \tag{16}
```

This is [the marked pair estimate (6)](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers), applicable by our (6). Indeed at signed displacement $`x`$ take the overlap of the intervals $`I_{vw}/(qNv)`$ and $`x+J_{vw}/(qNw)`$. This trapezoidal function has sup norm and total variation $`O_K(1/(N\max(v,w)))`$, support in $`|x|\le2K/(N\min(v,w))`$ and integral $`|I_{vw}||J_{vw}|/(q^2 N^2vw)`$. Use the two signs separately, reversing the ordered pair for negative displacements. The mark indicating a winning numerator depends only on its gcd with the speed. Zero displacement is excluded, and one can test only the indicated family of pairs by making all other tests zero.

For bounds valid also at varying $`q`$, we have from [(8)](void.md#1-three-estimates)

```math
\mathbb E Y_{D,q}\le 4K^2 r_D/q^2.
```

Write $`A_q(t)`$ for the number of distinct centers from all of $`V`$ hit at radii $`K/(qNv)`$. Put $`A=A_1`$. We use

```math
Y_{\mathcal R,q}\le A_q(A_q-1),\qquad
\mathbb E A_q(A_q-1)\le4K^2/q^2,\qquad
  \lim_{L\to\infty}\limsup_{N\to\infty}\mathbb E[A^2\mathbf1_{A>L}]=0. \tag{17}
```

The last assertion is the [uniform integrability theorem](../cluster-pairs/README.md#1-the-theorems).

A numerator $`n_v`$ wins if and only if

```math
v/\gcd(v,u)\nmid n_v\quad\text{for every }u\in V,\ u<v.
```

For a prime $`p`$, relax the marks by omitting the tests with divisor divisible by $`p`$. Still require the two centers to be distinct. Use a tilde to denote the resulting pair count. Then

```math
0\le\mathbb E (\widetilde Y_{D,q}-Y_{D,q})
  \le 8K^2 r_D/(p q^2). \tag{18}
```

A change requires $`p\mid v,\ p\mid n_v`$, or the corresponding condition for $`w`$. In the former case the same center is hit for speed $`v/p`$ with radius $`K/(pqN(v/p))`$. Use (8) for that speed and $`w`$ at distinct centers, and handle the latter case the same way. In particular (18) does not need (6).

If $`p^h`$ divides both $`v,w`$, every translation by $`a/p^h`$ preserves the relaxed pair indicator. The numerators increase by $`va/p^h,wa/p^h`$ and all the remaining divisibility tests are unchanged. Both centers translate by the same amount.

## 2. Removing part of a missed list

For any $`T\subseteq S`$ let

```math
\mathcal I(D,T)=\mathbb E[e^{m(T)}Y_D F_T].
```

Use $`T_{<h},T_{\ge h}`$ for the split at $`\nu_p=h`$. If $`p^h`$ divides both labels in every pair of $`D`$ then, with $`h\ge1`$ allowed to vary with $`N`$,

```math
\limsup_{N\to\infty}|\mathcal I(D,T)-\mathcal I(D,T_{\ge h})|
  \le \varepsilon_K(p),\qquad\varepsilon_K(p)\to0\quad(p\to\infty). \tag{19}
```

The limsup is taken first for fixed $`p`$ and the bound can be taken independent of the sublists, pair families and thresholds.

To prove this, relax the marks, average the integrand over the translations by $`a/p^h`$, and restore the original marks. This costs $`O_K(1/p)`$ by (18). Since $`F_{T_{\ge h}}`$ is invariant, this has replaced $`F_{T_{<h}}`$ by its translation average. By [(13)](void.md#4-averaging-over-a-prime-power) that average differs from $`\exp(-m(T_{<h}))`$ by at most $`p^{-1/2}`$ in limiting $`L^2`$ norm. On $`A\le L`$ the resulting error in the integral has limsup at most $`e^2 L^2/\sqrt p`$. On $`A>L`$ use (17). Taking $`L`$ to infinity slowly with $`p`$ and using [(10)](void.md#1-three-estimates) to split the exponential factor proves (19).

## 3. A finite subdivision

Fix $`0<\delta<1`$. Starting on any subsequence of $`N`$, we can pass to a further subsequence and construct finitely many subfamilies $`D_l`$ partitioning $`\mathcal R`$, with lists $`T_l\subseteq S`$, such that

```math
\begin{aligned}
  &\limsup_N\left|\mathcal I(\mathcal R,S)-\sum_l\mathcal I(D_l,T_l)\right|
    \le\delta, \\
  &\limsup_N\sum_l r_{D_l} c_{l,p}\le\delta\qquad
    \text{for every sufficiently large fixed prime }p,
\end{aligned} \tag{20}
```

where

```math
c_{l,p}=\min_{h\in\mathbb N_0}
  \left(\frac{|(T_l)_{<h}|}N+
  \frac{\#\{(v,w)\in D_l:\rho_p(v,w)>h\}}{|D_l|}\right),
  \qquad \rho_p(v,w)=\min(\nu_p(v),\nu_p(w)).
```

Set $`c_{l,p}=0`$ for an empty family. These quantities and the subfamilies and lists may vary with $`N`$. Their number is bounded solely in terms of $`\delta`$.

Begin with one class $`(\mathcal R,S)`$. Use the potential

```math
\Phi=\sum_l r_{D_l}|T_l|/N\le1.
```

Suppose the second bound in (20) fails for arbitrarily large primes. Choose one such $`p`$, and pass to a subsequence with $`\sum_l r_{D_l}c_{l,p}>\delta`$. For a class with $`c=c_{l,p}>0`$ choose the least $`h\ge1`$ such that $`|(T_l)_{<h}|/N\ge c/2`$. Such $`h`$ exists by testing a sufficiently high threshold in the minimum. Testing $`h-1`$ shows that at least a fraction $`c/2`$ of the pairs have $`\rho_p(v,w)\ge h`$. Split off this subfamily and on it replace $`T_l`$ by $`(T_l)_{\ge h}`$. Keep the old list for the other pairs. Leave a class with $`c=0`$ unchanged, allowing empty classes to pad the subdivision.

Make the splits simultaneously. The potential drops by at least

```math
\frac14\sum_l r_{D_l} c_{l,p}^2 \ \ge\ \frac{\delta^2}4,
```

using Cauchy–Schwarz and $`\sum_l r_{D_l}\le1`$. This can happen at most $`B=\lceil4/\delta^2\rceil`$ times. At every split choose $`p`$ large enough in (19) that the limsup of the total error over at most $`2^B`$ classes is at most $`\delta/B`$. If a class is split only for some $`N`$, use the empty high subfamily for all other $`N`$. The bound in (19) still holds. Summing the errors proves the first part of (20), and termination gives the second part.
