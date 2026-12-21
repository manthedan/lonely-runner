# Information cost of the reconstruction

[Results](README.md) · [Quantized disclosure](counts.md) · [Conditional locations](locations.md)

We use the [entropy rate for the lattice $`L`$](../prime-entropy/entropy.md#1-rates). For a stationary selection $`Y`$ of $`X`$ write $`Q_Y(m)`$ for the count partition in $`D`$ by real bins $`\lfloor ms\rfloor`$ and $`h_Y(m)`$ for its rate. We first prove

```math
h_Y(m)=o(\log m) \tag{11}
```

for any selection contained in $`\{w_t>\xi\}`$ of [Scales (3)](scales.md#1-projecting-around-a-point), at fixed rational $`t`$ and $`0<\xi<1`$. Stationary here means that the selection and process are jointly stationary. Selections in stationary extensions are allowed.

## 1. A record per tile

Use independent disclosure with fixed $`\theta>0`$. Fix $`R=2`$, $`B>|t|+b+4`$ and a sufficiently small $`\alpha`$ in terms of $`\xi`$ as in [Quantized disclosure §2](counts.md#2-a-positive-fraction-of-empty-tests). Fix one typical dictionary for which all the almost sure conclusions needed there hold, possible by Fubini. We take one such dictionary for the entire argument at this $`\theta`$.

For dyadic $`n_0\le n`$ use all the measurements of [§3](counts.md#3-comparing-at-one-scale) from dyadic scales $`n_0`$ to $`n`$. More precisely, a common partition $`P_n`$ in the base tile consists of the number of disclosed points there, and for each of them in time order

* time rounded at mesh $`\delta_n`$,
* length rounded at mesh $`1/n`$,
* label modulo the least common multiple of $`M_h`$ for dyadic $`n_0\le h\le n`$.

Their translations by the finite collection of lattice sites in §3 for these scales determine all required records because the meshes are nested and the time roundings are relative to the tiles. Write $`W_n`$ for this finite collection of translated measurements. Each translates the same per-tile record, including the translations where that resolution is finer than necessary. Since $`\sum_h L_h\le2L_n`$ for these scales, for sufficiently large $`n_0`$

```math
H(P_n)\le O_c(1)+C_1\theta c L_n. \tag{12}
```

Indeed the count has bounded entropy by comparison with a geometric random variable at the same mean. The number of possible codes per disclosed point has log at most $`C_1 L_n`$ by the [dictionary bound](scales.md#2-the-prime-products), with $`C_1`$ independent of $`\theta,n_0`$. The rate $`h(W_n)=h(P_n)`$ when the origin is included, as we assume, since any finite number of fixed translates preserves the rate. The limit defining the rate is always taken first at each fixed $`n`$.

## 2. A short conditional list of time bins

Set $`m_n=\lfloor e^{\tau L_n/2}\rfloor`$, where $`\tau=\alpha/32`$. For any $`\gamma>0`$ and all sufficiently large fixed $`n_0`$ we claim

```math
H(Q_Y(m_n)\mid W_n)\le O_{n_0}(1)+\gamma\log m_n \tag{13}
```

for dyadic $`n\ge n_0`$. The constant can also depend on all the fixed parameters.

Indeed draw a second realization with its disclosure bits independently given $`W_n`$. Both marginal laws are unchanged. Call the comparison successful if the following hold at all dyadic scales from $`n_0`$ to $`n`$.

1. Both realizations have the simultaneous uniqueness between adjacent scales of [Scales §3](scales.md#3-a-simultaneous-exception-bound), and the bounds (9) needed for [the finite comparison](counts.md#3-comparing-at-one-scale).
2. Every point of $`Y`$ in $`D`$ in the first realization is exceptional at its rounded candidate and satisfies (10) of [Quantized disclosure](counts.md#2-a-positive-fraction-of-empty-tests).

The failure probability tends to zero uniformly for $`n\ge n_0`$ as $`n_0`$ increases, by the almost sure eventual statements separately in each marginal. In the second condition there are almost surely only finitely many points to test. By the bounded second moment of the total number in $`D`$, the expected count in the first realization multiplied by the indicator of failure is at most $`\gamma`$ for large $`n_0`$.

On success, each undisclosed point $`x`$ of $`Y`$ in $`D`$ has a matching exceptional point of the second realization at every scale used. It is the same point $`y`$ throughout by adjacent uniqueness for the common reference label $`\lambda_x`$. Thus

```math
g_y\in [-R-B,R+B]\times p^{-K_{n_0}}\mathbb Z_p,\qquad
|s_y-s_x|\le B e^{-\tau L_n}+\delta_n<1/m_n.
```

Each disclosed point in the first tile has a disclosed match there in the second realization with the same rounded time at mesh $`\delta_n`$. This gives the same bounds.

Let $`Z`$ be the full count of the second realization in the displayed window. Its second moment is bounded in terms of $`n_0`$, independently of $`n`$. Given $`W_n`$ add the second realization as side information, leaving the conditional entropy in (13) unchanged by conditional independence. Send one success bit and the count $`M`$ of $`Y`$ in $`D`$ with bounded expected cost. On success there are at most $`3Z`$ candidate real bins for every point. The resulting additional entropy is at most $`\mathbb E[M\log(1+3Z)]`$, bounded by Cauchy–Schwarz. On failure use all $`m_n`$ bins per point with expected cost at most $`\gamma\log m_n`$. This proves (13).

## 3. Vanishing logarithmic growth

By the chain rule on finite words, (12) and (13) give

```math
h_Y(m_n)\le H(P_n)+H(Q_Y(m_n)\mid W_n).
```

Divide by $`\log m_n`$ and take $`n\to\infty`$. The upper limit is at most $`2C_1\theta c/\tau+\gamma`$. Here $`\tau`$ and the resolution sequence are fixed before $`\theta`$ is chosen. Letting $`\gamma,\theta`$ tend to zero gives (11) on this sequence. For $`m_n\le m\le m_{2n}`$ the finer partition at $`m_{2n}`$ leaves at most two choices of a bin at $`m`$ per point. This costs at most $`c\log 2`$ per tile, and $`\log m_{2n}/\log m_n`$ stays bounded. This proves (11) in full.

Finally $`A`$ is a countable union of these selections by [Scales (3)](scales.md#1-projecting-around-a-point). Take a disjoint enumeration by stationary differences. Every finite union in this enumeration satisfies (11) by subadditivity. A remainder of intensity $`v`$ costs at most $`v\log m+O_c(1)`$ per tile by coding the total and then one bin per point. Sending $`v`$ to zero proves [(2)](README.md#2-results).
