# Recovering the constant subspace

[Main statement](README.md)

## 1. A matrix test

Continue with [Channels](channels.md) after removing good vertical variables. We construct positive contractions commuting with $`C,C^*`$. Put

```math
H_g=\sum_{p\in\mathcal G}1/p,\qquad H_b=\sum_{p\in\mathcal B}1/p,\qquad
H=1+H_g+H_b.
```

We may take $`x`$ arbitrarily large after fixing $`R`$. Fix a finite list of unit characters $`\chi`$ below $`R`$ and a fixed $`M>0`$. In $`[-M,M]`$ take a grid of spacing at most $`1/(H\log x)`$ and size $`O_M(H\log x)`$. For each $`s`$ on the grid and each character, at prime phases $`\theta=(\theta_p)_{p\in\mathcal G}`$ with $`|\theta_p|=1`$, test

```math
S(\chi,s)=2\sum_{p\in\mathcal G}p^{-1/2}
\operatorname{Re}(\theta_p\overline{\chi(p)}p^{-is})
  >2H_g+H_g^{1/4}. \tag{12}
```

If $`H_g`$ is below a large absolute constant, accept all candidates. For a given $`T`$ let $`M_T(\theta)`$ be the orthogonal projection onto the span of the unit vectors

```math
2^{-|T|/2}(\chi(q_A) e^{is\log q_A})_{A\subset T}
\tag{13}
```

of accepted candidates. This is measurable, for instance by Gram–Schmidt with zero vectors skipped. Apply the matrix via the joint spectral calculus of the commuting good generators, giving the projection $`M_T(U)`$. The positive contraction

```math
Q=W^*\left(\bigoplus_T M_T(U)\right)W
```

commutes with $`C,C^*`$ by [Channels §3](channels.md#3-three-outcomes-per-bad-prime).

At Haar phases $`\int e^{S(\chi,s)}\,d\theta\le e^{H_g}`$ by multiplying the one-prime estimates $`\sum_{n\ge0}p^{-n}/(n!)^2\le e^{1/p}`$. The rank is at most the number of accepted candidates. Thus using $`\log x\ll_R e^{H_g+H_b}`$, from the Euler product bound for the harmonic sum,

```math
\int\|M_T(\theta)\|_{\mathrm{HS}}^2\,d\theta
  \ll_{R,M,\mathrm{list}} H e^{H_b-H_g^{1/4}}. \tag{14}
```

The convention of automatic acceptance at bounded $`H_g`$ affects only the constant.

## 2. Centered tests

For $`G`$ from [Decay §1](decay.md#1-the-test-class), Cauchy–Schwarz using (9) and (14) gives

```math
\langle QG,G\rangle
  \ll H^{1/2} e^{(H_b-H_g^{1/4})/2}
\sum_T \kappa_T\,2^{|T|/2}\prod_{p\in T}(1+C_0p^{-2\delta})^{1/2}.
```

The sum factors and is at most

```math
\prod_{p\in\mathcal B}
  \left((1-1/p)^2+\frac{\sqrt2}{p}(1+C_0p^{-2\delta})^{1/2}\right)
  \ll_G \exp(-(2-\sqrt2)H_b).
```

Since $`2-\sqrt2>1/2`$, we get $`\|QG\|\to0`$ as $`x\to\infty`$ for every fixed sufficiently large $`R`$. We used that $`Q^2\le Q`$, and that either $`H_g`$ or $`H_b`$ diverges. The conclusion holds also for fixed finite sums of these tests.

## 3. The signal on the constant subspace

Take a vector $`F`$ of $`\mathcal D`$ with the reference factors of [Channels §4](channels.md#4-the-vectors-independent-of-the-auxiliary-observations) above a fixed cutoff, supported in the indicated characters and real frequencies $`|\tau|\le M`$. Such tests, increasing the lists and cutoffs, have dense union. At each $`\chi,\tau`$ choose a nearest grid point $`s`$. Under the independent law (8) the expectation of $`S(\chi,s)`$ is $`2H_g+O(1)`$ and the variance is $`2H_g+O(1)`$, uniformly. In detail the phase errors are at most $`1/H`$ at each prime. Use $`\mathbb E Z_p=p^{-1/2}`$ in the mean, and $`\mathbb E Z_p^2=1/p`$ in the second moments. Each centered summand is bounded by $`4/\sqrt p`$, so the fourth moment of the centered sum is $`O(H_g^2)`$ when $`H_g\ge1`$. By Hölder its first absolute moment is $`\gg\sqrt{H_g}`$ when $`H_g`$ is sufficiently large. The mean positive part equals half that moment, so Cauchy–Schwarz gives probability at least some absolute $`c>0`$ of a positive deviation larger than $`c\sqrt{H_g}`$. This proves an absolute lower bound $`c`$ for acceptance in (12), taking the automatic cutoff large enough.

The squared distance between the ideal normalized vector (7) at $`\tau`$ and (13) at $`s`$ is bounded by

```math
\frac{(\sum_{p\in T}\log p)^2}{(H\log x)^2}.
```

Its sum with weights $`2^{|T|}\kappa_T`$ is $`O(H^{-2})`$. Indeed the weights total $`\prod_{p\in\mathcal B}(1+p^{-2})`$ and after normalization correspond to independent selections of probabilities at most $`2/p`$. Chebyshev's prime count estimate and partial summation give $`\sum_{p\le x}(\log p)^j/p\ll(\log x)^j`$ for $`j=1,2`$.

Whenever accepted, the candidate vector lies in the projected span, so the squared norm lost on that event is bounded by this distance estimate. Integrating the good phases, characters and real frequencies gives a lower bound $`(c-O(H^{-2}))\|F\|^2`$ on the ideal squared norm after projection. By [Channels (6)](channels.md#4-the-vectors-independent-of-the-auxiliary-observations) we obtain for all sufficiently large fixed $`R`$

```math
\liminf_{x\to\infty}\langle QF,F\rangle
  \ge (c/2)\|F\|^2. \tag{15}
```

## 4. The operator conclusion

Take $`G\in\mathcal D^\perp`$ and decompose $`C G=F_0+G_0`$ along $`\mathcal D`$ and $`\mathcal D^\perp`$. Approximate $`G,G_0`$ within $`\epsilon`$ by fixed centered tests as in §2 and $`F_0`$ within $`\epsilon`$ by a fixed signal test of §3. Choose $`R`$, the character list and $`M`$ to handle these finitely many approximations. Then

```math
\|Q^{1/2}F_0\|\le
  \|C\|\|Q^{1/2}G\|+\|Q^{1/2}G_0\|
```

by commutation, with upper limit at most $`(1+\|C\|)\epsilon`$. The lower bound (15) and $`0\le Q\le1`$ now give $`F_0=0`$ on sending $`\epsilon`$ to zero. Apply the same argument to $`C^*`$ to obtain the [separation lemma](channels.md#1-the-representation).
