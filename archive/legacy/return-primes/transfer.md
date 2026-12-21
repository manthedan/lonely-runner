# Averaging outside hits and recovering one direction

[Main results and proof index](README.md)

We prove [Theorem 2](README.md#2-a-criterion-depending-on-the-return). Throughout, $`N`$ is unchanged on sublists.

## 1. Preparing the speeds and the shift

By the [polynomial height reduction](../fixed-height/README.md) take a sublist still almost covering, with speeds bounded by $`N^C`$ after dividing by their common gcd $`a`$. Use these divided speeds, and replace $`\theta`$ by $`a\theta`$. In the second setting also apply the [pruning lemma](../scale-mass/README.md#2-reduction-to-large-reduced-ratios) so that, for every fixed $`L`$,

```math
\#\{(v,w):\max(v,w)/\gcd(v,w)\le LN\}=o_L(N^2). \tag{9}
```

The progression hypothesis passes to the divided speeds by multiplying any progression back by $`a`$. The prime condition is inherited, since after restriction and division the individual speeds divided by their part gcd are divisors of their original counterparts. All phases in (3) are unchanged. Retain the notation $`V,\theta`$ for the new data.

Take integers $`P\to\infty`$ so slowly that $`(P!)^P\le X_0^{1/100}`$. In the denominator case, choose $`P`$ still more slowly if needed so that $`D\le(P!)^P`$ satisfies the logarithmic restrictions in [the concentration estimate, §4](centers.md#4-concentration-from-the-denominator-condition). This is possible by a diagonal choice over the countably many fixed families of ranges.

First record for each $`v`$ the denominator $`d`$ of an approximation to $`v\theta`$ with denominator at most $`N^{1/10}`$ and error at most $`N^{-9/10}`$, if present. Such a rational is unique by spacing. Among

```math
D_i=(P!)^i,\qquad 1\le i\le P,
```

at most one index for each label has $`1<d/\gcd(d,D_i)\le P`$, since the next factor $`P!`$ then clears the remaining denominator. Choose $`D=D_i`$ at an index having at most $`N/P`$ such labels and remove them. Put $`\vartheta=D\theta`$.

Now assign each label $`v`$ its rational $`r`$ with

```math
q_v=\operatorname{den}(vr)\le N^{1/16},\qquad
|v(\vartheta-r)|\le N^{-1+1/16}
```

if one exists. Again uniqueness holds. Dividing $`vr`$ by $`D`$ recovers the first rational by the size and error bounds, whence $`q_v=d/\gcd(d,D)`$ is either $`1`$ or greater than $`P`$.

Choose $`H`$ among $`\lfloor X_0^{1/2}P^{4j}\rfloor`$ for $`1\le j\le J_0`$, with $`J_0\to\infty`$ chosen so slowly that $`H\le X_0^{3/4}`$. The ranges

```math
1/(NPH)<|v(\vartheta-r)|\le P/(NH)
```

are disjoint, so choose $`H`$ for which only $`o(N)`$ assigned labels are in the range, and remove those. All deletions together cost $`o(1)`$ in covered measure. The **core** consists of the assigned labels with $`q_v=1`$ and $`|v(\vartheta-r)|\le1/(NPH)`$. Call the remaining labels outside the core **far**. Every near label survives the two deletions and belongs to the core, with $`vr=D\operatorname{round}(v\theta)`$, by $`DPH\le X`$.

Take independent uniform $`t,x\in[0,1)`$ and $`m'\in\{0,\ldots,H-1\}`$. Use the time

```math
T=t+(x+m')\vartheta.
```

For core labels replace the hit tests at $`T`$ by

```math
\|vt+(vr)x\|\le1/N.
```

These are integral forms on the two-torus. The replacement costs $`O(1/P)`$ in probability of any discrepancy by the phase error bound and summation of the interval symmetric differences. The same holds after adding any common offset to $`t`$ in both tests. Write $`F(t,x)`$ for the event of no core hit in the replaced tests.

## 2. A bound for arbitrary contractions

For any measurable event $`A(t,x)`$, any real offset $`u`$, and numbers $`0\le\lambda_v\le1`$, uniformly,

```math
\Pr(A,\ \exists v\ \mathrm{far}:\|v(T+u)\|\le\lambda_v/N)
  \le\Pr(A)\frac2N\sum_{v\ \mathrm{far}}\lambda_v+o(1). \tag{10}
```

First consider any subset of the far labels and a common fixed $`\lambda\in(0,1]`$. Increase the radius $`\lambda/N`$ to $`1/N'`$ with $`N'=\lfloor N/\lambda\rfloor`$. In the denominator case keep this subset together. In the prime case, for fixed $`\eta`$ use the partition in (1) and restrict it to the subset, leaving aside at most $`\eta N`$ exceptional labels. Work separately on each part, with its speeds divided by the original part gcd $`a_i`$ in the current list and $`t,\vartheta`$ replaced by $`a_i t,a_i\vartheta`$. This preserves the tests, multiplying the offset by $`a_i`$ as well. It preserves the rational assignments with $`r`$ multiplied by $`a_i`$, the errors unchanged. The first coordinate after division is still uniform modulo one and independent of $`x`$.

Use the [cyclic averages lemma](../period-two/cyclic.md) with $`N'`$ and $`Y=\sqrt P`$, keeping the smallest speed at each real center in the current part. These winning masks depend only on the gcd of the numerator with the speed, since a smaller speed competes exactly when it is divisible by the reduced denominator of the center. Increasing this gcd by divisibility can only remove the win. The masks thus have the required monotonicity, and the union at this radius is unchanged.

The two conditions of that lemma hold. Indeed every approximation it assigns satisfies the looser bounds of §1 since $`N'\asymp N`$ and $`1/20<1/16`$. Errors at most $`1/(NPH)`$ are at most $`1/(N'YH)`$ for large $`N`$. All other assigned errors exceed $`P/(NH)\ge Y/(N'H)`$. No far label of denominator at most $`Y`$ can occur with a smaller error, by the definition of the core and the denominator gap.

For the groups entering the cyclic averages, (5) holds. In the prime case (4) holds on each divided part, even after arbitrary further restrictions. In the denominator case the approximation $`vr/D`$ in the undivided list of §1 has error at most $`1/(DNPH)\le1/(NX_0^{1/2})`$, as required in [the concentration estimate](centers.md#4-concentration-from-the-denominator-condition). Thus in both cases $`J=o(1)`$ by (8).

By (3) and equality up to $`o(1)`$ in (7) of [the cyclic averages lemma](../period-two/cyclic.md#3-the-full-approximation), the mean over $`m'`$ of the retained count in this part differs in $`L^2(t,x)`$ by $`o(1)`$ from its constant mean. This conclusion also follows directly from the second moment bound (5) there. Translation of $`t`$ by $`u`$ leaves the error norm unchanged. The constant mean is at most $`2/N'`$ per label. The estimate remains in $`L^2(t,x)`$ in the original coordinates by measure preservation. Thus the probability of $`A`$ and a hit in the part is bounded above by this mean times $`\Pr(A)`$ plus $`o(1)`$.

For general $`\lambda_v`$ round positive values up to multiples of $`1/L`$ for a fixed positive integer $`L`$. Zero values have zero hit probability. In the prime setting remove the same exceptional labels once across all classes, at cost at most $`2\eta`$. Apply the preceding argument to each class and each part, a bounded number of uses. The error from rounding and from the integer choice of $`N'`$ is at most $`2/L+o(1)`$. Taking $`\eta\downarrow0`$ and $`L\to\infty`$ gives (10). All the estimates apply to arbitrary sequences of the events, subsets, offsets and contraction parameters, giving the stated uniformity.

## 3. Several nearby times

Let $`\beta=2\#\{v\ \mathrm{far}\}/N\le2b`$ and $`p=\Pr(F)`$. By almost coverage and the core replacement, (10) gives $`p\le\beta p+o(1)`$ at full radius.

Assume along a subsequence that $`p\to p_0>0`$. Then $`\beta\ge1-o(1)`$ and the total mass of the core is at most $`1+o(1)`$. In the general setting use [the uniform comparison lemma](../uniform-turnover/transfer.md#1-a-common-comparison) on the space of $`(t,x,m')`$ with translations $`t\mapsto t+u`$ modulo one. Use the above $`T`$ and take $`E=F`$ in that lemma. We have $`p\ge p_*-o(1)`$ for its absolute $`p_*`$ since at most $`.51N`$ labels belong to the core for large $`N`$, and $`T`$ is uniform. By almost coverage and the core replacement, on $`F`$ there is a far hit except with probability $`o(1)`$. A common interval at $`T,T+u`$ is tested by the contraction $`(1-Nvu/2)_+`$ at $`T+u/2`$, up to a null set. Thus (10) with event $`F(t,x)\cap F(t+u,x)`$ gives precisely (1) of the lemma, a contradiction.

In the second setting we keep the explicit allowance $`b=.50023`$. By (9) and [the uncovered length bound (11)](../scale-mass/README.md#6-one-scale-must-carry-a-majority) applied to this core on the circle,

```math
p_0\ge1/2-\log(3/2)>.0945.
```

Indeed $`T`$ is uniform and the replaced core has the same missed measure up to $`o(1)`$.

We follow [the comparison at seventeen times](../near-half/divisor.md#3-departures-from-a-hole-in-the-core). For $`0\le u\le4/N`$, put

```math
\begin{aligned}
  F_u&=F(t+u,x),\qquad J_F(u)=\Pr(F\cap F_u),\\
  S(u)&=\sum_{v\ \mathrm{far}}\min(vu,2/N),\qquad
    \delta=.00046.
\end{aligned}
```

Count departures $`B_1`$ and arrivals $`B_2`$ at $`T,T+u`$ among all far intervals with their real lifts, without merging. An interval covering both times is equivalent to a hit at $`T+u/2`$ with contraction $`(1-Nvu/2)_+`$, up to a null set. Thus the probability of such a common interval and $`F\cap F_u`$ is at most $`(\beta-S(u))J_F(u)+o(1)`$ by (10).

On $`F\cap F_u`$ both times must have far hits up to probability $`o(1)`$, by almost coverage and the core replacements. Without a common interval this requires $`B_1 B_2\ge1`$. Since $`\beta\le1+\delta`$,

```math
(S(u)-\delta)J_F(u)\le\mathbb E B_1 B_2+o(1).
```

For $`u`$ uniform in $`[h,(1+\zeta)h]`$ with $`0<h\le2/N`$ and fixed $`0<\zeta<1`$, the [departure and arrival calculation (9)](../near-half/divisor.md#3-departures-from-a-hole-in-the-core) gives $`\mathbb E_{u,T}B_1 B_2=\mathbb E_u S(u)^2+o_\zeta(1)`$. Its hypotheses hold by (9) here. In particular concentric intervals are nested, so no departure and arrival can have identical centers.

Choose $`h>0`$ with $`S(h)=5\delta/4`$, possible by continuity since $`S(2/N)=\beta\ge1-o(1)`$. By concavity $`16h<2/N`$, since $`S(16h)\le20\delta`$. For $`1\le k\le16`$,

```math
5\delta/4\le s_k=S(kh)\le5k\delta/4,\qquad
s_k\le S(ku)\le(1+\zeta)s_k.
```

Use the last two estimates for the overlap at step $`ku`$ and convexity of $`s^2/(s-\delta)`$ above $`\delta`$. This gives

```math
\mathbb E_u J_F(ku)
  \le(1+\zeta)^2\delta\, c_k+o_\zeta(1),\qquad
c_k=\max\left(\frac{25}4,\frac{25k^2}{4(5k-4)}\right).
```

The count $`R`$ of events $`F(t+ju,x)`$ for $`0\le j\le16`$ satisfies $`R(R-1)\ge2(R-1)`$. Taking expectations, then $`N\to\infty`$ and $`\zeta\downarrow0`$, gives the contradiction

```math
2(17\cdot.0945-1)<2(17p_0-1)
  \le 2\delta\sum_{k=1}^{16}(17-k)c_k
  <2590\delta<2(17\cdot.0945-1).
```

Thus $`p\to0`$ in both settings.

## 4. Returning to the speeds

Apply [the common-start theorem on the two-torus](../torus-lines/README.md) to the core forms $`(v,vr)`$. They are distinct and share the origin. Since $`p\to0`$, one direction alone almost covers. Its labels have a common rational $`r`$, and its missed measure on the two-torus differs by $`o(1)`$ from that of these speeds on the circle by the core replacement. Take $`W`$ equal to the corresponding original labels. Undoing the two multiplications of the angle gives $`r/(Da)`$ as the rational required in Theorem 2.
