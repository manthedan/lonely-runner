# Sufficient analytic bounds

[Main results and proof index](README.md)

We separate the hypotheses on the one-list estimates from the proof with three lists. This allows extensions in the upper exponents whenever those estimates hold.

## 1. One list

Take $`V`$ with at most $`N`$ distinct integers in $`(Y/2,Y]`$, with $`[Y]=\nu>1`$. Write $`h=Y/N`$ and $`[M]=\alpha`$, $`0<\alpha<1/2`$. All heights are polynomial. Use the even nonnegative smooth $`\psi`$ of [the Fourier expansion](../power-heights/centers.md#2-expanding-the-integral), supported on $`1/4\le|v|\le2`$ and at least one for $`1/2\le|v|\le1`$. Put

```math
G(t)=\frac1N\sum_{x\in V}\sum_{m\in\mathbb Z}
\psi(m/M)e(mxt),
  \qquad e(t)=\exp(2\pi i t).
```

Fix $`0<\theta<\alpha/20`$ small enough that $`4\theta+2\alpha<1`$. For a reduced fraction $`a/q`$ modulo one with $`1\le q\le hMN^\theta`$, on the arc $`\|t-a/q\|\le N^\theta/(YM)`$ take $`Z_{a/q}`$ to be the part of $`G`$ from labels divisible by $`q`$. Choose $`Z`$ from zero and the available $`Z_{a/q}`$ to minimize $`|R|`$ where $`R=G-Z`$. Use a measurable tie rule. This is the low cutoff zero of [the residual estimate](../power-heights/fourier.md#1-the-estimate). In particular $`|R|\le|G|`$ everywhere.

Here are sufficient estimates for one list.

1. **Cubic bound.** We have

```math
\int |R|^3\lesssim M/N. \tag{1}
```

If for some fixed $`\xi>0`$ the additive energy of $`V`$ is at most $`N^{3-\xi}`$, then the bound saves a fixed power of $`N`$.
2. **Assignment bound.** Assume no translated arithmetic progression of length $`\lesssim N`$ contains $`\gtrsim N`$ labels, even on a subsequence. Put $`K=hM^2`$, $`X=YM`$. On a set of measure $`\gtrsim M/N`$ where $`|G|\gtrsim1`$, one cannot have an assignment

```math
t=a/q+u/X\bmod1,\qquad (a,q)=1,\qquad
q\in\mathcal D\subset[Q,2Q],
```

```math
|u|\asymp_* U,\qquad Q,U\ge1,\quad QU\lesssim K,\quad
|\mathcal D|\lesssim K/(QU). \tag{2}
```

Here when $`U\lesssim1`$ allow all $`|u|\lesssim1`$, and require the same lower bound on $`|G|`$ after omission of multiples of $`q`$. We need the result only when $`q`$ divides no label.

## 2. Available range

The two estimates hold for $`0<\alpha<1/3`$ and

```math
1<\nu<3-6/J,\qquad J=\lceil1/\alpha\rceil.
```

We give the checks for the extension of the earlier range. The assumption $`\nu\le2`$ used for disjointness of the low denominator arcs in [the previous setup](../power-heights/centers.md#2-expanding-the-integral) is unnecessary here since the low cutoff is zero.

* The assignment bound is [the assignment lemma](../power-heights/projection.md#1-statement) with the ordinary test at $`L=M`$. Its proof also gives the assignment lemma for both tests at all $`0<[L]\le\alpha`$ needed in the residual argument. The scale conditions there are $`K=o(Y)`$ for $`K=h L^2`$, and $`4j\rho<1-2\alpha`$ for a fixed $`j`$ and a sufficiently small auxiliary $`\rho`$. Both hold whenever $`\alpha<1/2`$. The exceptional entry calculation and progression exclusion use no smaller bound on $`\alpha`$.
* In [the power levels of the residual proof](../power-heights/fourier.md#2-power-levels) there is no mandatory subtraction. Thus the case involving the exponent $`5\theta+3\alpha-1`$ never arises. The rest through [the tests at saturation](../power-heights/fourier.md#3-reduction-at-saturation) uses the raw tail bound and projection at saturation, a band of size at most $`M`$ up to subpowers, and Parseval. These parts require no comparison to $`N^{1/4}`$. The bound on the size of the possible denominator and offset of a single most populated center uses only the dyadic location of $`V`$ and distinctness. At subpower levels the mandatory set is empty. This proves (1) and reduces the power saving to the same two tests in that proof.
* For the [path inequalities](../power-heights/paths.md), write $`b=\nu-1`$. The sampling uses $`K/X=L/N`$ and $`K^3/X^2=h L^4/N^2`$, both saving fixed powers. The latter has exponent at most $`b-2+4\alpha<0`$ since $`4\alpha<4/(J-1)\le 6/J`$ for $`J\ge4`$. Thus the sampling and occupancy estimates hold, and we have the same reduction to the three ratios (21) there. Their derivation uses polynomial ranges, the occupancy and bin count, and the bound $`D'/X=o(1)`$ implied by the third ratio. The [repeated step estimates](../joint-large-values/paths.md#2-repeated-multiplier-choices) leading to the endpoint calculation require no comparison of $`Y`$ with $`N^2`$.

For clarity, choose the length in (21) directly using the limiting exponents. At a power level of the path multiplicity write

```math
s=[S_0]>0,\qquad f=[B]\ge0,
  \qquad S_0=L/(R B).
```

Here $`R,B,S_0`$ are local to the cited path calculation and $`s\le\alpha`$. The three ratios

```math
\frac{K}{(D')^2 B^k},\qquad
  \frac{K D'}{R^2 X B^k},\qquad
  \frac{(D')^2}{R X},
  \qquad D'=R S_0^k
```

have exponents respectively

```math
b-2(k-1)s+(2-k)f,\quad
(k+1)s-1-(k-1)f,\quad
(2k-1)s-1-b-f.
```

Take the least integer $`k\ge2`$ with $`b<2(k-1)s`$. Then the first exponent is negative and the third is at most $`3s-1-f<0`$ by minimality and $`b>0`$. With $`J_s=\lceil1/s\rceil\ge J`$ we have

```math
b<2-6/J\le 2-6/J_s\le 2(J_s-3)s.
```

Thus $`k\le J_s-2`$, so the second exponent is at most $`(J_s-1)s-1<0`$. This is a fixed length after passing to limiting exponents. The cited proof now rules out this power level. Its final fourth moment calculation excludes the remaining subpower levels by the energy hypothesis.

## 3. Conditional range

More generally suppose $`0<\alpha<1/2`$ and $`\mu>1+\alpha`$ are fixed, and the two estimates in §1 hold at this $`\alpha`$ for every fixed $`\nu\in(1,\mu]`$, with a common sufficiently small $`\theta`$ for the three lists under consideration. Then Theorem 1 holds at $`\alpha,\mu`$ without any further upper bound on $`\mu`$. Indeed [the rational-center argument](centers.md) uses these two estimates under just these conditions, and the remainder of [the proof](README.md#2-proof) needs only $`\alpha<1/2`$, $`\mu>1+\alpha`$ and polynomial height.
