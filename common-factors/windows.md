# Uniform estimates on narrower windows

[Main results and proof index](README.md)

Use [projection notation](projection.md). Put $`b(s)=1+\log^+(1/s)`$. For $`A\ge2`$ the distinct-center estimate [Theorem 1](../distinct-tails/README.md#1-the-bound) with exponent $`1/4`$ gives

```math
\mathcal E_s 1_{\{X_s>A\}}\ll b(s)A^{-3/4}. \tag{1}
```

Indeed $`\mu=2s|V|/N\le2Cs`$ and $`\mu^2(1+\log^+(1/\mu))\ll s^2 b(s)`$. In particular $`\mathcal E_s X_s^{1/5}\ll b(s)`$. Using [projection (2)](projection.md#1-windows-and-pair-integrals) and Hölder gives, for $`0<\eta\le1/10`$,

```math
\mathcal E_s R_s^\eta
  \le (\mathcal E_s(R_s/X_s))^\eta
(\mathcal E_s X_s^{\eta/(1-\eta)})^{1-\eta}
  \ll b(s)^{5\eta}. \tag{2}
```

Here one uses $`\mathcal E_s1\ll1`$ to interpolate the last power of $`X_s`$.

## 1. Rare level patterns

Call a configuration irregular at $`p`$ if some center has two different levels there, or among some three centers the minimum of the three maximal levels occurs only once. Otherwise, when there are at least three centers they all have just one level each, common across the configuration with at most one higher center.

We claim that for $`b(s)\le p^{1/1000}`$,

```math
\mathcal E_{s/p}1_{\{\text{irregular at }p\}}
  \ll p^{-1/100}. \tag{3}
```

For two levels at a center, one return there is divisible. On $`2\le X_{s/p}\le A`$ the number of ordered center pairs on this event is bounded by $`A`$ times the number of ordered individual pairs with the first divisible. Thus this part has integral $`O(b(s/p)A^{-3/4}+A/p)`$ by (1) and the raw pair bound. Take $`A=p^{1/60}`$, treating bounded primes by enlarging the constant.

For the other part count a pair in the narrower window with a third center strictly below both pair maxima. Denote its integral by $`E_p(s)`$. Let $`D_p^*`$ count ordered individual pairs at distinct centers with both returns divisible, in the **larger** window $`s`$. We have

```math
E_p(s)\le \mathcal E_{s/p}1_{\{X_{s/p}>A\}}+
  \frac p{s^2}\int_0^1 X_s\min(A^2,D_p^*)\,dt. \tag{4}
```

Indeed on $`X_{s/p}\le A`$ count all choices of the lower witness. Use that witness and the first high center as distinguished pair in [projection (5)](projection.md#3-exact-change-of-variables). Both high centers have returns above the cut, so the level restriction keeps them. Keep the upper bound $`A`$ on the number of centers of the restriction, dropping the size test on the rest. In the larger window each witness has its cut determined by its own maximal level and its digit by a maximal return there. Thus it prescribes a single selection. The two high centers must be in this selection, each with a divisible return. There are at most $`A^2`$ choices and also at most $`D_p^*`$. This proves (4).

Split the integral at $`X_s=p^{3/4}`$. Below this cutoff use $`\mathbb E D_p^*\ll s^2/p^2`$. Above it use (1) and $`X_s\ll p^{-3/4}X_s(X_s-1)`$. This gives

```math
E_p(s)\ll b(s/p)A^{-3/4}+p^{-1/4}+A^2 b(s)p^{-5/16}.
```

Take $`A=p^{1/12}`$. If a triple has a unique minimum and $`X_{s/p}\le p^{1/60}`$, at least one of at most $`p^{2/60}`$ ordered pairs has a lower witness. The integral for a unique minimum is thus

```math
\ll b(s/p)p^{-1/80}+p^{2/60}E_p(s)\ll p^{-1/100},
```

using $`b(s/p)\le b(s)+\log p\ll p^{1/1000}`$. This proves (3).

## 2. Averaging over the later primes

For $`B=\mathcal P_L`$, $`L`$ large, we have

```math
\sum_{p\in B}\frac1p\mathcal E_{T/p}R_{T/p}^{1/10}
  \ll L. \tag{5}
```

Here no moments above one are needed for multiplicities at a single center.

At fixed $`T`$ take arbitrary individual representatives of the distinguished centers, the same choices across primes. Let $`J_p`$ be their agreement indicator. If $`A\ge4`$, then

```math
\frac1p\mathcal E_{T/p}1_{\{X_{T/p}>A\}}
  \ll p^{-1-1/100}+\mathcal E_T[J_p1_{\{X_T>A\}}]. \tag{6}
```

Indeed outside (3) at least half the ordered pairs with more than $`A`$ centers have both levels minimal. All centers survive their cut. Lift them with nonzero digit for positive cut and every digit for cut zero, retaining a fraction at least $`1-1/p`$ of [projection (5)](projection.md#3-exact-change-of-variables). Neither distinguished center can then have any lower return. Thus $`J_p=1`$ for arbitrary representatives and the larger window has more than $`A`$ centers. Formally on the right one can count just successful selections with more than $`A`$ centers, both maximal levels equal to the cut, and either cut zero or nonzero digit. This test is recovered in the projection and includes all the retained contributions.

By [pair concentration](comparison.md#1-counting-prime-factors-on-one-pair), $`\mathcal E_T(\sum_{p\in B}J_p)^2\ll L^2`$. Summing (6), Cauchy and (1) give

```math
\sum_{p\in B}\frac1p\mathcal E_{T/p}1_{\{X_{T/p}>A\}}
  \ll\sum_{p\in B}p^{-1-1/100}+L A^{-3/8}.
```

Integrate against $`A^{1/5-1}`$ up to $`\exp(8L)`$. Beyond that use (1) with $`b(T/p)\ll\exp(2L)`$, giving total contribution there $`O(L\exp(2L-8L(3/4-1/5)))`$. Hence the average in (5) with $`X_{T/p}^{1/5}`$ is $`O(L)`$. The Hölder argument of (2) on the combined pair integral and prime sum proves (5).
