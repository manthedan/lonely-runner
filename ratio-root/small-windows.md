# Control in the small windows used by the prime comparisons

[Statement and proof index](README.md)

Use [the cluster pair projections](cluster-levels.md), its notation $`R_s,C_s,c,c_0,\mathbb E_s,I_p`$ and the [abstract distinct-time bound](abstract-tail.md). Fix a bounded real horizon $`T>0`$. For $`0<s\le T`$, $`A\ge2`$ use

```math
T_s(A)=\Pr_s\{C_s>A\}
  \ll_T (1+\log^+(1/s)) A^{-3/4}. \tag{1}
```

This is (1) there with exponent $`1/4`$.

## 1. The exceptional level patterns

Call a configuration in the window of length $`s/p`$ exceptional at $`p`$ if either of these holds.

* At some occupied time there are two different levels at $`p`$.
* Three occupied times have a unique minimum among their three maximal levels at $`p`$.

For $`0<s\le T`$ and $`1+\log^+(1/s)\le p^{1/1000}`$ we claim

```math
\Pr_{s/p}\{\text{exceptional at }p\}\ll_T p^{-1/100}. \tag{2}
```

On the complement, if there are at least three times then all levels are equal except for at most one higher time. Indeed two levels strictly above a minimum would give the second exception.

We sharpen the cutoff argument using divisible pairs. In (6) of [the cluster estimate](cluster-levels.md#2-frequency-comparison-and-tails), replace the charge to the last two terms by

```math
E_p(s)\le T_{s/p}(A)+
  \frac{p}{c^2s^2}\,
\mathbb E\big[C_s\min(A^2,D_p^*)\big]. \tag{3}
```

Here $`D_p^*`$ counts ordered **raw** pairs in the larger window at different times with both marks divisible by $`p`$. Its expectation is $`c_0^2s^2/p^2`$. Count each lower witness time in the smaller configuration, restricted to $`C_{s/p}\le A`$. Reorder using the first time and the lower witness, then lift by the projection identity. Only the selected subset at the larger configuration is needed to record the original three times. The original two base times have strictly higher levels than the witness, hence have divisible representatives. Moreover every time with a divisible root **strictly above the maximal level of the witness** belongs to the selected subset. That subset has at most $`A`$ times. Thus for each possible witness time there are at most $`\min(A^2,D_p^*)`$ choices of the original ordered pair. Its maximal level is unchanged by the projection, so the recovery of the witness level and shear digit costs no extra choices. This proves (3).

Split the expectation at $`C_s=p^{3/4}`$. By (1),

```math
E_p(s)\ll_T
(1+\log^+(p/s))A^{-3/4}+
  p^{-1/4}+
  A^2(1+\log^+(1/s)) p^{-5/16},
```

using $`C_s1_{\{C_s>p^{3/4}\}}\ll p^{-3/4}(C_s)_2 1_{\{C_s>p^{3/4}\}}`$. Take $`A=p^{1/12}`$. If a unique minimum occurs for three times and $`C_{s/p}\le p^{1/60}`$, at least one of at most $`p^{2/60}`$ ordered base pairs has a lower witness. The probability of the second exception is therefore at most

```math
T_{s/p}(p^{1/60})+p^{2/60} E_p(s).
```

The exponents are at most $`1/1000-1/80`$, $`2/60+1/1000-1/16`$, $`2/60-1/4`$ and $`2/60+2/12+1/1000-5/16`$. All are below $`-1/100`$. The first exception is bounded by (8) of the cluster estimate with $`A=p^{1/60}`$. This proves (2).

## 2. Uniform average over later primes

For $`L\to\infty`$ let the block $`B`$ consist of primes $`p`$ with

```math
L\le\log\log p<2L.
```

Then

```math
\sum_{p\in B}\frac1p\,\mathbb E_{T/p} R_{T/p}^{1/10}
  \ll_T L. \tag{4}
```

Here the expectation is under the ordered pair of times, although $`R`$ counts raw roots. There is no assumption of a moment above one for raw multiplicities.

First bound the corresponding average for $`C_{T/p}^{1/5}`$. Take arbitrary fixed root representatives for the two times in the window at $`T`$, and write $`J_p`$ for their agreement as in (3) of [the cluster estimate](cluster-levels.md#2-frequency-comparison-and-tails). For $`A\ge4`$,

```math
\frac{T_{T/p}(A)}p
  \ll_T p^{-1-1/100}+
  \mathbb E_T[J_p1_{\{C_T>A\}}]. \tag{5}
```

Indeed outside (2) at least half the ordered pairs of the smaller configuration have both levels equal to its minimum. All roots survive their cut. Lift these pairs with a nonzero shear digit, retaining $`(1-1/p)`$ of the projection identity. On both lifted times the representatives from the smaller window now have unit marks. Thus every other eligible root there has at least as high a level, by within-time compatibility. Their agreement forces agreement of arbitrary chosen representatives. The larger window contains all the smaller configuration's times. This proves (5). To impose the condition on the minimum one may simply test in the larger window that the selected subset has more than $`A`$ times and that the two selected maximal representatives have unit marks. The described smaller configurations all contribute to this test.

The second moment of $`\sum_{p\in B}J_p`$ is $`O(L^2)`$ uniformly in the real window, by raw pair domination and independent Bernoulli indicators. Thus summing (5) gives

```math
\sum_{p\in B}\frac{T_{T/p}(A)}p\ll_T
\sum_{p\in B}p^{-1-1/100}+L A^{-3/8}
```

by Cauchy and (1). Integrate against $`A^{1/5-1}`$ from $`4`$ to $`e^{8L}`$. Beyond $`e^{8L}`$ use (1) with its factor $`O_T(e^{2L})`$, so the contribution there is $`O_T(L e^{2L-8L(3/4-1/5)})`$. This proves the desired bound for $`C^{1/5}`$. To pass to raw roots use

```math
\mathbb E_s (R_s/C_s)\le c_0^2/c^2,\qquad
\mathbb E_s R_s^{1/10}\le
  (\mathbb E_s(R_s/C_s))^{1/10}
(\mathbb E_s C_s^{1/9})^{9/10}.
```

For the first estimate, $`(C_s-1)R_s`$ is at most the number of ordered distinct-time raw pairs. This proves (4). The same argument using (1) directly gives the individual bounds

```math
\mathbb E_s R_s^\eta\ll_T(1+\log^+(1/s))^{10\eta}
  \qquad (0<\eta\le1/10). \tag{6}
```
