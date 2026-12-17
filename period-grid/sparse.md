# More exceptions when short progressions are sparse

[Main results and proof index](README.md)

Write $`d[L]=\{dj:1\le j\le L,\ j\in\mathbb Z\}`$ for $`d\in\mathbb N`$. We strengthen the [grid inclusions](grid.md) under a restriction on short progressions. In this chapter use

```math
m_*=\lceil .749N\rceil,\qquad
\mathcal R_\rho=\{\theta:\#\{v\in V:\|v\theta\|>\rho\}\le .50023N\},
  \qquad
\mathcal M_\rho=\{\theta:\#\{v\in V:\|v\theta\|\le\rho\}\ge m_*\}.
```

Let $`B`$ be the $`m_*`$-th smallest speed and $`g`$ the largest integer dividing at least $`m_*`$ speeds.

**Proposition.** There are an absolute integer $`K\ge1`$ and $`\eta>0`$ such that for all sufficiently large $`N`$, if $`V`$ consists of at most $`N`$ distinct positive integers with

```math
p_N(V)\le\eta,\qquad
  \sup_{d\ge1}|V\cap d[KN]|\le\eta N, \tag{1}
```

then $`B,g`$ exist. For every $`0\le\rho\le1/(N(\log N)^K)`$ and $`\theta\in\mathcal R_\rho`$ the unique nearest point $`r`$ on $`(Kg)^{-1}\mathbb Z`$ satisfies

```math
|\theta-r|\le K\rho/B,\qquad
\#\{v\in V:vr\in\mathbb Z,\ |v(\theta-r)|\le\rho\}>.2497N. \tag{2}
```

The lower inclusion and both measure bounds of [the grid argument](grid.md#2-lower-inclusion-and-a-common-list) hold with these definitions as well, allowing the smaller avoidance threshold there. In particular the progression hypothesis in (1) holds eventually at each fixed $`K,\eta`$ if the additive energy of $`V`$ is $`o(N^3)`$, by Cauchy on sums inside a progression.

## 1. The core and the avoided tests

We first prove the [line proposition](transfer.md) with at most $`.50023N`$ exceptions, under

```math
\sup_{d\ge1}|V\cap d[LN]|=o_L(N)\quad\text{for every fixed }L>0. \tag{3}
```

Use its hypotheses on almost coverage, polynomial size of the speeds and the parameter $`X`$. By the [pruning lemma](../scale-mass/README.md#2-reduction-to-large-reduced-ratios), pass to a sublist still almost covering and satisfying

```math
\#\{(v,w)\in V^2:\max(v,w)/\gcd(v,w)\le LN\}=o_L(N^2)
```

for every fixed $`L`$. Continue to call it $`V`$. Pruning can only decrease the number of exceptions.

Carry out [the constructions through the projected centers](transfer.md#1-three-classes-of-speeds). With $`t`$ uniform on the circle and $`m`$ independently uniform in $`[0,H)\cap\mathbb Z`$, the actual time is $`t+m\vartheta`$. After the resonant approximation the core depends only on $`t`$. Its hole set is $`F`$, of measure $`\pi_N`$. Suppose on a subsequence that $`\pi_N\to\pi>0`$. Denote the remaining outside labels by $`W_0`$, including the far labels. Their total mass satisfies

```math
M_N=2|W_0|/N\le1+\delta,\qquad\delta=.00046.
```

Write $`\beta_1,\beta_2,\beta_f`$ for the masses of the two resonant outside groups and the far group. Use the first group's weights $`c_z(t)`$ and $`\Lambda(t)`$ from [the projected center argument](transfer.md#2-projected-centers). For a fixed integer $`J_0\ge2`$ choose $`\lambda=2^{-j}`$ with $`J_0\le j<2J_0`$ so that

```math
\int \sum_{z:c_z(t)>\lambda}\lambda\,dt\le4/J_0.
```

Indeed at each center the sum over all these thresholds below $`c_z(t)`$ is at most $`2c_z(t)`$ and $`\int\Lambda=\beta_1\le2`$. Put

```math
H_*(t)=\sum_{z:c_z(t)>\lambda}c_z(t),\qquad h_*=\int H_*.
```

The first clipped profile now has integral at most $`\beta_1-h_*+4/J_0`$.

Let $`\mathcal A`$ require $`t\in F`$, $`\Lambda(t)\le J_0`$, exclusion of the exceptional times in the projected center argument, and avoidance by $`m`$ of all active tests at heavy centers of the first group. Let $`b_*(t)`$ be the corresponding ideal probability including the restrictions on $`t`$. We claim

```math
\begin{aligned}
  \Pr(\mathcal A)&\ge \pi_N e^{-h_*/\pi_N}-o(1),\\
  \Pr(\mathcal A,\ \text{some outside hit})&\le(M_N-h_*)\Pr(\mathcal A)+o(1).
\end{aligned} \tag{4}
```

Here and below take $`J_0\to\infty`$ sufficiently slowly.

Indeed, for fixed $`J_0`$ the [conditional estimate (8)](transfer.md#3-conditioning-and-the-far-speeds) for any subfamily gives ideal conditional probability at most $`(1+o(1))/q_v`$ of each successive heavy hit given the earlier avoidances. The reciprocal sum is $`H_*(t)\le J_0`$ on the retained times and each $`q_v\ge P\to\infty`$. Thus $`b_*(t)\ge\exp(-(1+o(1))H_*(t))`$ there. The actual probability is $`\int b_*+o(1)`$ by [the interval sieve](sieve.md). Jensen on $`F`$, losing at most $`2/J_0+o(1)`$ for the time restrictions, gives the first bound.

For the second, use [the same light and far estimates](transfer.md#3-conditioning-and-the-far-speeds), retaining the improved bound on the first clipped integral. Light hits of the two groups together cost at most

```math
(\beta_1+\beta_2-h_*+4/J_0)\int b_*+O(2^{-J_0/4})+o(1).
```

First-group heavy hits are excluded, second-group heavy hits cost $`o(1)`$ and far hits cost at most $`\beta_f\int b_*+o(1)`$. We may use the approximated or actual resonant hits throughout, at cost $`o(1)`$. This proves (4), choosing the slow growth also to accommodate the uniform estimates below.

Since $`h_*\le M_N`$, the first probability in (4) stays bounded below. Almost coverage shows that the two probabilities differ by $`o(1)`$. Consequently

```math
0\le h_*\le M_N-1+o(1)\le\delta+o(1).
```

The core therefore has mass at most $`1+o(1)`$. Its pruned pair bound and [the uncovered length estimate (11)](../scale-mass/README.md#6-one-scale-must-carry-a-majority) yield

```math
\pi\ge 1/2-\log(3/2)>.0945,\qquad \Pr(\mathcal A)\ge\pi-\delta-o(1). \tag{5}
```

## 2. Narrowing the far intervals

Use the actual outside intervals without merging. With $`0\le u\le4/N`$ set

```math
\mathcal A_u=\mathcal A\cap\{t+u\in F\},\quad
\ell_v=\frac2{Nv},\quad S(u)=\sum_{v\in W_0}v\min(u,\ell_v).
```

Let $`Z`$ count the outside intervals covering $`t+m\vartheta`$ and $`t+m\vartheta+u`$ with the same real lift of the center. We claim uniformly in $`u`$ that

```math
\Pr(\mathcal A_u,\ Z>0)\le (M_N-S(u))\Pr(\mathcal A_u)+o(1). \tag{6}
```

The coefficient on the right is $`\sum_{v\in W_0}v(\ell_v-u)_+`$.

On the resonant rows use the same approximation as before. The union of the errors costs $`O(D/Y^2)`$ since the phase displacement is unchanged and the overlap intervals are narrower. A projected test at $`z`$ keeps the original congruence, with the condition on $`t`$ replaced by

```math
|t+u/2-z|\le(\ell_v-u)/2,
```

using compatible real lifts. This implies the original condition at the first time. Keep the light and heavy classification there, so the previous bounds on heavy hits still apply. For light hits use the conditional estimate with ideal weight $`b_*(t)\mathbf1_F(t+u)`$. Their active reciprocal sum is bounded by the narrowed profile clipped at $`\lambda`$, since the narrowed sum at any originally light center is at most $`\lambda`$. This profile still uses identical radii at all reduced numerators of a denominator, with a common translation by $`u/2`$. Thus [the variance bound (7)](transfer.md#2-projected-centers) applies, and the integral before clipping is $`\sum_v v(\ell_v-u)_+`$ in the group since each label contributes $`q_v v`$ centers of weight $`1/q_v`$. This gives the resonant contributions to (6), with error $`O(2^{-J_0/4})+o(1)`$.

For a far label the required phase radius at the midpoint is $`c_v/N`$ with $`c_v=(1-Nvu/2)_+`$. We may omit zero radii up to null sets. Round each positive $`c_v`$ up to a multiple $`c`$ of $`1/J_0`$ and use the larger radius $`1/N'`$ where $`N'=\lfloor N/c\rfloor`$. In each of the at most $`J_0`$ bins use the [far count proposition](far.md) with $`N'`$ in place of $`N`$ and $`H^*,H,Y`$ unchanged. Indeed $`N\le N'\le J_0N`$ and

```math
|v\vartheta-a/q|>Y/(NH^*)\ge Y/(N'H^*)\qquad(1\le q\le Y).
```

Retain the least speed at each center within that bin so the count detects every enlarged hit there. The mean of this count is at most $`2/N'`$ times the bin size.

Apply [the weighted sieve estimate (5)](sieve.md#2-prescribed-residues-and-far-counts) with the decision $`\mathcal A_u`$ expressed in the midpoint variable $`t'=t+u/2`$, substituting $`t=t'-u/2`$ in the decision. For fixed $`J_0`$ the number of towers per prime is still bounded by $`J_0/\lambda`$. The ideal probability integrates to $`\Pr(\mathcal A_u)+o(1)`$. Summing the means over bins gives at most

```math
\sum_{v\ {\mathrm{far}}} v(\ell_v-u)_+ + O(1/J_0+1/N)
```

by rounding. Multiplying by $`\Pr(\mathcal A_u)`$ and adding $`o(1)`$ bounds the far contribution. All estimates for fixed $`J_0`$ hold for arbitrary sequences of $`u`$ in the given range and hence uniformly. A common slow choice of $`J_0`$ now proves (4) and (6).

## 3. Seventeen times

Let $`B_1,C_1`$ count departures and arrivals among those same outside intervals. On $`\mathcal A_u`$ the approximated core misses both times. Except for probability $`o(1)`$ each time therefore has an actual outside hit. If $`Z=0`$, at least one departure and one arrival occur. By (6),

```math
(S(u)-\delta)\Pr(\mathcal A_u)\le \mathbb E B_1 C_1+o(1).
```

For $`S(u)>\delta`$ replace the probability on the left by the smaller

```math
J_{\mathcal A}(u)=\Pr((t,m)\in\mathcal A,\ (t+u,m)\in\mathcal A).
```

For $`u`$ uniform on $`[h,(1+\zeta)h]`$, $`0<h\le2/N`$, fixed $`0<\zeta<1`$, the [two-time calculation](../near-half/divisor.md#3-departures-from-a-hole-in-the-core) gives

```math
\mathbb E_{u,t,m} B_1 C_1=\mathbb E_u S(u)^2+o_\zeta(1).
```

Indeed $`t+m\vartheta`$ is uniform even for fixed $`m`$, the pruned pair bound holds for $`W_0`$ and intervals with the same center are nested.

Take $`S(h)=5\delta/4`$. Continuity and $`M_N\ge1-o(1)`$ give such an $`h`$, and $`16h<2/N`$ by concavity. The [seventeen-time estimate](../near-half/divisor.md#4-seventeen-times) now applies on the product space with translations $`(t,m)\mapsto(t+u,m)`$. In detail, for $`1\le k\le16`$ we have $`5\delta/4\le S(kh)\le5k\delta/4`$. Using the two-time calculation at $`ku`$ and convexity of $`s^2/(s-\delta)`$ gives

```math
\mathbb E_u J_{\mathcal A}(ku)\le(1+\zeta)^2\delta c_k+o_\zeta(1),\qquad
c_k=\max\left(\frac{25}4,\frac{25k^2}{4(5k-4)}\right).
```

For $`T=\sum_{k=0}^{16}\mathbf1_{\mathcal A}(t+ku,m)`$ take expectations of $`T(T-1)\ge2(T-1)`$. Sending $`N\to\infty`$ and then $`\zeta\downarrow0`$ gives by (5)

```math
1.19736=2(17(.0945-\delta)-1)
  \le 2\delta\sum_{k=1}^{16}(17-k)c_k<2590\delta=1.1914.
```

The contradiction proves that the core almost covers. Apply [the integer lift](transfer.md#4-the-integer-lift) unchanged to finish the strengthened line proposition.

## 4. The fixed rank

First there are constants $`K_0,\eta_0`$ for which (1) implies $`|V|\ge m_*`$ for large $`N`$. Otherwise counterexamples with $`K_0=i`$ and $`\eta_0=1/i`$ along a sequence tending to infinity contradict the [retained mass bound](../scale-mass/README.md#6-one-scale-must-carry-a-majority) of $`(3/4-o(1))N`$ labels under (3) and almost coverage. We can require $`K\ge K_0`$ and $`\eta\le\eta_0`$ below.

Suppose the upper inclusion fails. As in [the general grid proof](grid.md#1-upper-inclusion), take counterexamples with $`K=i!`$, $`\eta=1/i`$, $`N=N_i`$ arbitrarily large with $`\log\log N>K^2`$, and $`X=(\log N)^K`$. These lists satisfy (3), which is inherited by sublists and by division by any common factor. Use [the polynomial-height reduction](../fixed-height/README.md) and the strengthened line proposition above. Undoing the normalization gives a rational $`r`$ and a sublist $`W`$ still almost covering such that for $`v\in W`$ with $`\|v\theta\|\le\rho`$ we have

```math
vr\in\mathbb Z,\qquad |v(\theta-r)|\le\rho.
```

Here again the nearest integer within $`1/(NX)`$ is the one within $`\rho`$. Since $`|W|\ge(.75-o(1))N`$, the displayed properties hold for at least $`(.24977-o(1))N>.2497N`$ labels.

Write $`s`$ for the reduced denominator of $`r`$. In $`W`$ at most $`.50023N`$ labels fail divisibility by $`s`$, and when $`\theta\ne r`$ at most that many exceed $`\rho/|\theta-r|`$, which is then positive. Apply [simultaneous tightness under (3)](../near-half/simultaneous.md#2-all-divisors) to $`W`$, with size multiplier $`i`$ and $`L_i=\lfloor\sqrt i\rfloor!`$, omitting the size restriction if $`\theta=r`$. The resulting almost cover consists of multiples of $`s/\gcd(s,L_i)`$ with $`v|\theta-r|\le i\rho`$. It inherits (3), so again has at least $`(.75-o(1))N\ge m_*`$ labels.

Thus $`B|\theta-r|\le i\rho`$. Let $`Q`$ be the lcm of all divisors with at most $`.50023N`$ failures in the original $`V`$. Then $`s/\gcd(s,L_i)\mid Q`$. By [bounded ratios](../near-half/simultaneous.md#3-bounded-ratios) with $`\epsilon=.001`$, $`Q/g`$ is a bounded integer. Hence $`s\mid L_iQ\mid Kg`$ eventually. Since $`B/g\ge2m_*-N\ge .498N`$, the bound $`|\theta-r|\le K\rho/B`$ gives uniqueness of the nearest grid point. This contradiction proves (2).

For a fixed $`\tau>0`$ take $`D`$ and the smaller avoidance threshold by [the lower grid argument](grid.md#2-lower-inclusion-and-a-common-list), using $`B,g`$ at rank $`m_*`$ and targeting error less than $`\min(\tau,\eta_0)`$. Indeed at most $`.251N`$ speeds exceed $`B`$ and at most that many fail divisibility by $`g`$, so the same [simultaneous tightness](../tight-divisor/strength.md#2-arbitrarily-many-divisors) applies. The resulting $`U`$ inherits the progression restriction at $`K_0,\eta_0`$, hence has at least $`m_*`$ labels. The lower inclusion, both measure bounds and the common list assertion follow as there. The [preservation of relations](grid.md#3-further-consequences) follows directly from (2).

Under (3) and almost coverage, $`B/g`$ divided by $`N`$ tends to infinity, since $`V`$ contains at least $`.498N`$ multiples of $`g`$ at or below $`B`$. Consequently $`|\mathcal R_\rho|=o(\rho/N)`$ for positive tolerances in the stated range.
