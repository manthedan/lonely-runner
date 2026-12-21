# Transferring almost coverage below half

[Main results and proof index](README.md)

Assume the [main hypotheses](README.md). Thus $`V`$ has at most $`N`$ distinct positive integer speeds, $`p_N(V)\to0`$ and for every fixed $`A`$,

```math
\sup_{q\ge1}|V\cap q[AN]|=o_A(N). \tag{1}
```

Call $`L_N`$ admissible if every fixed positive integer divides it eventually. Write $`g:L=g/\gcd(g,L)`$.

**Proposition.** If $`g=g_N`$ is a positive integer with at most $`.50023N`$ nonmultiples in $`V`$, then $`V\cap (g:L_N)\mathbb Z`$ still almost covers for every admissible $`L_N`$.

We use the [single divisor argument](../tight-divisor/proof.md) and its [estimate for heavy centers](../tight-divisor/strength.md#1-keeping-the-heavy-mass). The extra observation is that an interval covering both of two nearby times is tested by the same congruence with a smaller radius. We compare 17 times.

## 1. The core and the outside intervals

Suppose, passing to a subsequence, that the desired list misses a fixed positive measure. Apply [the pruning lemma](../scale-mass/README.md#2-reduction-to-large-reduced-ratios) to achieve

```math
\#\{(v,w)\in V^2:H(v,w)\le AN\}=o_A(N^2),\qquad
H(v,w)=\max(v,w)/\gcd(v,w) \tag{2}
```

for every fixed $`A`$. The pruned list still almost covers, and its multiples of $`g:L_N`$ still miss at least the stated measure. We keep the name $`V`$ for it.

Use [the exposure of small prime powers](../tight-divisor/proof.md#1-removing-small-prime-powers) with $`L_N`$ in place of the factorial. This is possible by admissibility. Delete $`o(N)`$ labels as there and let $`G=g/D`$ with $`D\mid g`$ and $`D\mid L_N`$ be the resulting divisor. Write $`t=(x+y)/G`$ with $`x`$ uniform in $`[0,1)`$ and $`y`$ independently uniform modulo $`G`$. The core consists of the multiples of $`G`$. Its hit tests depend only on $`x`$. Let $`F`$ be the set of $`x`$ missed by the core, and $`P_N=|F|`$. Since $`g:L_N`$ divides $`G`$, we have $`P_N\to P>0`$ on a further subsequence.

Let $`W`$ be the remaining labels outside the core, and let

```math
m_N=2|W|/N\le1+\delta,\qquad \delta=.00046.
```

Use the notation of [the heavy mass argument](../tight-divisor/strength.md#1-keeping-the-heavy-mass). In particular $`A`$ is the event that $`x\in F`$, the projected sum $`\Lambda(x)`$ of the good short rough rows is at most the chosen cutoff, and the active congruences at their heavy centers are avoided. Write $`H_*(x)`$ for the sum at those heavy centers and $`h_*=\int H_*`$. Then

```math
\Pr(A)\ge P_N e^{-h_*/P_N}-o(1),\qquad
\Pr(A\text{ and some outside hit})\le(m_N-h_*)\Pr(A)+o(1). \tag{3}
```

The upper bound uses the actual mass of the remaining outside labels. The integrals in [the estimates for short and long rows](../tight-divisor/proof.md#5-the-remaining-short-rows) sum to $`m_N`$ before clipping, and the dyadic choice of the heavy threshold saves $`h_*-o(1)`$.

Since $`h_*\le m_N`$, the first bound in (3) is bounded below by a positive constant. The two probabilities differ by $`o(1)`$ by almost coverage. Thus

```math
0\le h_*\le m_N-1+o(1)\le\delta+o(1). \tag{4}
```

The core has at most $`(1/2+o(1))N`$ labels and hence retained mass at most $`1+o(1)`$. By (2) and [the uncovered length bound (11)](../scale-mass/README.md#6-one-scale-must-carry-a-majority),

```math
P\ge1/2-\log(3/2)>.0945,\qquad
\Pr(A)\ge P-\delta-o(1). \tag{5}
```

The logarithmic estimate follows by bounding the exponential at $`.4055`$ below by its Taylor polynomial through degree five. The second inequality uses (3) and $`e^{-v}\ge1-v`$.

## 2. Intervals covering both times

Keep all outside intervals, with no merging. At times $`t`$ and $`t+u`$, $`0\le u\le4/N`$, let $`Z(t,u)`$ count those covering both times, with the same real lift of the center. The counts $`B(t,u),C(t,u)`$ of departures and arrivals count those covering just the first or just the second time. With $`\ell_v=2/(Nv)`$ set

```math
S(u)=\sum_{v\in W}v\min(u,\ell_v),
  \qquad \mathbb E Z(t,u)=m_N-S(u).
```

For large $`N`$ the common interval has length $`(\ell_v-u)_+`$ when tested at $`t+u/2`$. Put

```math
A_u=A\cap\{x+Gu\in F\}.
```

We claim the following uniformly for these shifts,

```math
\Pr(A_u,\ Z(t,u)>0)\le (m_N-S(u))\Pr(A_u)+o(1). \tag{6}
```

We detail the changes to [the fiber estimates](../tight-divisor/proof.md#3-a-positive-event). In each group's coordinates $`t=(z+w)/U`$, $`v/U=a/b`$ in lowest terms, the original test uses an integer $`j`$ with

```math
|az-j|\le b/N,\qquad aw\equiv-j\pmod b.
```

The test for both times uses the same congruence and

```math
|a(z+Uu/2)-j|\le b/N-aUu/2. \tag{7}
```

A negative right side gives the empty test. For fixed $`z`$ the original $`x`$ is determined, so the additional restriction $`x+Gu\in F`$ in $`A_u`$ is fixed. Thus the [conditional probability bound](../tight-divisor/proof.md#3-a-positive-event) gives joint probability with $`A_u`$ at most $`(1+o(1))\Pr(A_u\mid z)/b`$ for each active congruence, with the same parameter choices as in (3).

For the short rows, keep the original classification into light and heavy centers at the first time. In the good short rough group heavy hits are excluded by $`A_u`$. In the other groups heavy hits cost $`o(1)`$ altogether by [the original bounds](../tight-divisor/proof.md#5-the-remaining-short-rows), since (7) implies the first test. At a light center the sum of active weights for (7) is at most the original threshold. It is therefore bounded by the profile of the narrowed intervals clipped at that threshold, summed over all centers. The narrowed profile still uses the same radii at all reduced numerators of a given denominator. It has just been translated by $`Uu/2`$, common throughout that group. Its variance satisfies exactly the same bound, and its integral is at most

```math
\sum_{v\text{ in group}}v(\ell_v-u)_+.
```

Indeed a label contributes $`a`$ projected intervals of weight $`1/b`$ and length $`(2b/(Na)-Uu)_+`$ before clipping. Applying Cauchy–Schwarz with $`\Pr(A_u\mid z)`$ as in the short-row proof therefore gives the group's term in (6), with the same summable errors.

For the long rows, sum over all integers $`j`$ in (7). Each term for a label $`v`$ after weighting by $`1/b`$ has mean $`v(\ell_v-u)_+`$. The pointwise counting error is still at most $`1/b`$ and the nonconstant Fourier coefficients at harmonics $`l`$ of $`az`$ are still bounded by $`1/(\pi b|l|)`$. The frequency multiplicities are unchanged as upper bounds. Thus [the long-row calculation](../tight-divisor/proof.md#6-long-rows) applies uniformly. This proves (6), since all the error bounds used for the slow choice of parameters in (3) are uniform in $`u`$ as well.

## 3. Departures from a hole in the core

On $`A_u`$ the core misses at both times. Outside a set of probability $`o(1)`$ both times then have outside hits, by almost coverage. If no outside interval covers both, there must be at least one departure and one arrival. By (6),

```math
(S(u)-\delta)\Pr(A_u)\le\mathbb E_t[B(t,u)C(t,u)]+o(1). \tag{8}
```

Write $`J_A(u)=\Pr(t\in A,\ t+u\in A)`$. We have $`J_A(u)\le\Pr(A_u)`$, so for $`S(u)>\delta`$ we may insert $`J_A(u)`$ on the left of (8). This step uses the fixed event $`A`$ from the first time. Only membership of $`x+Gu`$ in $`F`$ was imposed at the second time in (6).

For any $`0<h\le2/N`$ take $`u`$ uniform on $`[h,(1+\theta)h]`$ for fixed $`0<\theta<1`$. The [two-time pair calculation](../short-relations/moments.md#1-two-nearby-times) gives

```math
\mathbb E_{u,t}[B(t,u)C(t,u)]
  =\mathbb E_u S(u)^2+o_\theta(1). \tag{9}
```

The calculation uses only (2) and omission of identical centers. Here outside intervals with the same center are nested. One cannot depart while another at that center arrives, since the first time lies in the departing interval only and the second time lies in the arriving interval only. Thus no identical-center term occurs, even with all intervals counted.

## 4. Seventeen times

Put $`J=17`$ and choose $`h>0`$ with $`S(h)=5\delta/4`$, possible since $`S`$ increases continuously from zero to $`m_N\ge1-o(1)`$. For $`1\le k<J`$ put $`s_k=S(kh)`$. By concavity

```math
5\delta/4\le s_k\le5k\delta/4.
```

Thus $`(J-1)h<2/N`$ for large $`N`$, since $`S((J-1)h)\le20\delta<m_N`$.

Take $`u`$ uniform on $`[h,(1+\theta)h]`$. Then $`s_k\le S(ku)\le(1+\theta)s_k`$. Use (8) and (9) at step $`ku`$, which is uniform on the corresponding interval beginning at $`kh`$. We obtain

```math
\mathbb E_u J_A(ku)
  \le(1+\theta)^2\frac{s_k^2}{s_k-\delta}+o_\theta(1)
  \le(1+\theta)^2\delta\,c_k+o_\theta(1),
  \qquad c_k=\max\left(\frac{25}4,\frac{25k^2}{4(5k-4)}\right).
```

Indeed $`s^2/(s-\delta)`$ is convex for $`s>\delta`$.

At each $`u`$ the integer $`T=\sum_{k=0}^{J-1}\mathbf1_A(t+ku)`$ satisfies $`T(T-1)\ge2(T-1)`$. Taking expectations in $`t`$ and $`u`$ gives

```math
2(J\Pr(A)-1)\le 2\sum_{k=1}^{J-1}(J-k)\mathbb E_u J_A(ku).
```

Let $`N\to\infty`$ and then $`\theta\downarrow0`$. By (5),

```math
2\big(17(.0945-\delta)-1\big)
  \le 2\delta\sum_{k=1}^{16}(17-k)c_k<2590\delta.
```

This is impossible at $`\delta=.00046`$ since the left side is $`1.19736`$ and the rightmost bound is $`1.1914`$. This proves the proposition.
