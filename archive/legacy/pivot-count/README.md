# Changing representatives at a hit center

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

When two labels give the same hit center, the numerator of the first contains the prime powers lost in passing to the second. We show that the number of such losses has a square-root bound when the multiplicity at the center is bounded. We apply the estimate to the prime gap problem for three hits, allowing a widely varying gcd of the two anchor labels relative to the third.

## 1. A count at a pair

Take at most $`CN`$ distinct positive integer labels, with uniform $`t\bmod1`$, using one common real lift. For $`0<s\le T`$ call $`|xt-n_x|\le s/N`$ with integer $`n_x`$ a hit at $`x`$, and call $`n_x/x`$ its center. Here $`C,T>0`$ are fixed and $`N>2T`$. At each time write $`R_s`$ for the total number of hits.

Given a pair $`x,z`$ with hits at distinct centers, let $`\mathcal C_z`$ be all labels giving hits at the center of $`z`$, including $`z`$. Use parentheses for gcd and write $`\Omega_{\mathcal P}`$ for the number of prime factors in a finite set $`\mathcal P`$ of primes counted with multiplicities. Write $`\nu_s`$ for the measure $`s^{-2}dt`$ summed over ordered individual hit pairs at distinct centers.

**Theorem 1.** With any $`K\ge1`$ and nonnegative weights $`\beta_r`$ on $`\mathcal P`$,

```math
\int 1_{\{|\mathcal C_z|\le K\}}
\sum_{r\in\mathcal P}\beta_r
\max_{w\in\mathcal C_z}\nu_r\!\left(\frac{(x,z)}{(x,z,w)}\right)
\,d\nu_s
  \ll_C K\left(\sum_{r\in\mathcal P}\frac{\beta_r^2}{r}\right)^{1/2}. \tag{1}
```

Here $`\nu_r(m)`$ with prime subscript and integer argument denotes the exponent of $`r`$ in $`m`$. For constant weights one this bounds the mean of the largest $`\Omega_{\mathcal P}`$ of any of the displayed quotients by $`O_C(K\sqrt{\sum_{\mathcal P}1/r})`$ on the indicated event. There are no conditions on the magnitudes of the labels or prime powers.

## 2. Lost primes

Take $`s=T`$ and $`N\to\infty`$. On a triple $`x,y,z`$ of hits at three distinct centers write

```math
\begin{aligned}
  G&=(x,y,z),&u&=(x,y)/G,&D_0&=\max(x,y,z)/G,\\
  D_{xy}&=(x n_y-y n_x)/(x,y),&
  d&=\gcd(D_{xy},D_{yz},D_{zx}),& f&=|D_{xy}|/d.
\end{aligned}
```

Fix $`A,\kappa>0`$, $`0<\delta<1`$ and $`0<\beta<1/2`$. Let $`p`$ be the largest prime dividing $`f`$ with $`p\le d^{1-\delta}`$, with default one.

**Theorem 2.** For any $`P_N\to\infty`$, the probability that any such triple has

```math
D_0\le N^A,\qquad d\ge N^\kappa,\qquad p\ge P_N,\qquad
\omega(u)\le\exp((\log\log p)^\beta) \tag{2}
```

tends to zero. Here $`\omega`$ counts distinct prime factors.

In particular, for any fixed $`k`$ we can require $`\omega(u)\le(\log\log p)^k`$, allowing the primes and their powers to be arbitrarily large within the reduced height limit. For bounded $`\omega(u)`$ the whole part of $`f`$ supported on primes at most $`d^{1-\delta}`$ is tight, using also the [individual-pair bound](../prime-gap/inputs.md#1-projection-to-a-pair) on powers of fixed primes. The estimates are simultaneous for all roles and transfer to expectations of nonnegative scores of uniformly integrable total by truncation.

## 3. Argument and checks

[The variance argument](count.md) proves Theorem 1. For Theorem 2 we follow [Last prime](../last-prime/README.md) until the comparison of directions, without requiring a prediction of the scale of $`u`$. The [pairing](pairing.md) still has bounded density at the output even for coincident directions. In that case the two extra labels give hits at one center. Use Theorem 1 to [limit the number of changes of levels](directions.md). For primes much larger than the lost prime, a [translation at one input](shift.md) tests the size of the product of the changing prime powers. This gives the required deletion cost.

Run [the finite checks](check.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

The recorded output covers 540 covariance trials with 16,605 translations, 1,440 pairs in repeated directions and 3,283 translations in (13). The tests include high prime powers, cases where the exceptional prime in (12) is necessary, rank decreases and shifts giving additional hits. The asymptotic bounds use the proofs. Whether Theorem 2 holds with no bound on the number of primes in $`u`$ remains open here.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
