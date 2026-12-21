# Logarithmic moments of every order for the least hitting defect

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Write $`V`$ for a set of at most $`N`$ positive integers of unrestricted size. For $`S\subseteq V`$ let

```math
p(S)=\Pr_t(\|vt\|>1/N\text{ for every }v\in S)
```

at uniform time on the circle. Put $`P=p(V)`$ and $`u(P)=1/\log(2+1/P)`$, using $`u(0)=0`$.

## 1. Main theorem

Use the absolute positive $`\kappa`$ from [Uniform turnover, Theorem A](../uniform-turnover/README.md#1-simultaneous-restrictions). Let $`Q`$ be the least common multiple of any finite family of positive integers each having at most $`(1/2+\kappa)N`$ nonmultiples in $`V`$. The exceptional speeds may differ between conditions. For each $`v`$ define the defect

```math
D_v=Q/\gcd(Q,v).
```

This is the denominator of $`v/Q`$ in lowest terms.

**Theorem.** For sufficiently large $`N`$ and every real $`R\ge2`$ we have

```math
p(\{v\in V:D_v\le R\})\ll_k u(P)+(\log R)^{-k} \tag{1}
```

for every fixed $`k>0`$. More precisely, for large $`T=\log R`$ one can take the second term on the right to be

```math
\exp\!\left(-\frac{\log T\,\log\log T}{200\log\log\log T}\right)
```

with an absolute implied constant.

Writing $`\mathcal L(R)=\operatorname{lcm}(1,\ldots,\lfloor R\rfloor)`$, we also have

```math
p(\{v\in V:D_v\mid\mathcal L(R)\})
  \ll u(P)+\exp(-c\sqrt{\log R\,\log(2+\log R)})
```

for an absolute $`c>0`$. Here the latter condition says each prime power dividing $`D_v`$ is at most $`R`$. Both estimates remain valid on imposing also $`v\le RB`$, for any $`B>0`$ with at most $`(1/2+\kappa)N`$ speeds above $`B`$.

In particular an almost cover, meaning $`P\to0`$, survives both the product cutoff and the speed cutoff simultaneously for any $`R=R_N\to\infty`$. We use the qualitative result for simultaneous congruences only to reduce the count of nonmultiples of one modulus. When at most $`(1-\delta)N/2`$ speeds are nonmultiples of $`Q`$ itself, the estimates without a speed cutoff follow directly, with constants depending on $`\delta>0`$.

## 2. Proof

First assume at most $`(1-\delta)N/2`$ nonmultiples of $`Q`$, $`0<\delta<1`$ fixed.

* [Avoiding centers on a fiber](projections.md) handles a divisor $`G`$ of $`Q`$ with all prime factors at least $`Y`$. The miss for speeds divisible by $`G`$ is $`O_\delta(u(P)+Y^{-1/5})`$. A coupling prevents avoidance of heavily occupied centers from making other congruence tests much more likely. The proof uses [concentration of arithmetic projections](../center-frequency/support.md), including for intervals longer than a projected period.
* [Prime-power restrictions](layers.md) control all individual prime powers through successive relaxation, proving the second estimate. The [earlier comparison for one prime power](../center-frequency/adic-frequency.md#3-arithmetic-cuts) has a smaller error in $`P`$ in that setting.
* [A degree argument](width.md) treats the product of all prime powers and proves (1) at $`k=7/6`$. At fixed real coordinate the miss of speeds with defects supported on few primes has little high-degree Fourier mass on the discrete coordinates. The count for speeds requiring many such primes has little low-degree mass after centering.
* [Two restrictions and a squared polynomial](moment.md) localize that argument to the earlier miss events. The resulting recurrence gives (1) at every fixed order with the stated explicit tail.
* [A shorter alternative](random.md) proves (1) with any fixed exponent below one in place of $`7/6`$ by randomly testing selected primes.

For the general statement there are absolute constants $`A\ge2`$ and $`c_0>0`$ such that for all large $`N`$ and $`P\le c_0`$ there are at most $`.49N`$ nonmultiples of

```math
Q_A=Q/\gcd(Q,\mathcal L(A)).
```

Otherwise there is a sequence with $`P\to0`$, $`A\to\infty`$, $`N\to\infty`$ and fewer than $`.51N`$ multiples. By [Uniform turnover, Theorem A](../uniform-turnover/README.md#1-simultaneous-restrictions) at $`\mathcal L(A)`$ these multiples would almost cover, contrary to [the uniform miss for $`.51N`$ speeds](../uniform-turnover/transfer.md#1-a-common-comparison).

Apply the estimates to $`Q_A`$ with $`\delta=.02`$ and relaxation $`R/\mathcal L(A)`$, assuming $`R\ge\mathcal L(A)^2`$. The defect at $`Q`$ is the defect at $`Q_A`$ times a divisor of $`\mathcal L(A)`$. This suffices for both conclusions since $`\mathcal L(A)\mathcal L(R/\mathcal L(A))\mid\mathcal L(R)`$. The adjustment of $`R`$ changes $`\log R`$ by a bounded constant, which is absorbed in the stated exponential tails by decreasing the exponent coefficients. The cases $`P>c_0`$ or $`R<\mathcal L(A)^2`$ need only a larger absolute constant. Finally apply [the speed cutoff](../center-frequency/quantitative-scales.md#2-a-count-cutoff-beyond-half) to either surviving sublist, whose number of speeds above $`B`$ has only decreased. Its bound is linear in the miss of that sublist plus the faster error $`\exp(-c\sqrt{\log R\,\log(2+\log R)})`$ from the speed cutoff.

## 3. A single choice of speed

For $`P=0`$ choose at almost every time a hitting speed $`v(t)`$ minimizing

```math
Z(t)=\min_{v:\,\|vt\|\le1/N}\max(D_v,v/B).
```

Break ties by the smaller speed. For every $`\alpha>0`$,

```math
\int(\log Z(t))^\alpha\,dt\ll_\alpha1.
```

Indeed the theorem bounds $`\Pr(\log Z>x)\ll_\alpha x^{-\alpha-1}`$ for $`x\ge1`$. This bounds both $`\log D_{v(t)}`$ and $`\log^+(v(t)/B)`$ for the same choice, including their first moments. In particular the Shannon entropy of the denominator law $`q_d=\Pr(D_{v(t)}=d)`$ is bounded uniformly. Comparing it with the probability law proportional to $`d^{-2}`$ gives

```math
-\sum_d q_d\log q_d
  \le\log\left(\sum_{d\ge1}d^{-2}\right)
  +2\int\log D_{v(t)}\,dt.
```

The moment bound also holds for general $`P`$ after deleting an upper tail of $`Z`$ of measure $`\min(1,C u(P))`$, assigning infinity at a miss and splitting a tie measurably. Take $`C`$ at least one and at least the absolute implied constant in the explicit tail estimate with the speed restriction. The remaining tail again has measure $`O_\alpha(x^{-\alpha-1})`$ for large $`x`$. All these statements concern hits available at the original radius. They leave open the full Lonely Runner conjecture.

## 4. A limitation of the projection argument

In the rough-modulus step, the proof permits any event $`F`$ measurable in $`Qt`$ in place of the miss of the multiples of $`Q`$, with $`P`$ now the probability of $`F`$ and no outsider hit. The [fiber example](sharp.md) attains $`\Pr(F)\asymp 1/\log(1/P)`$ as $`P\to0`$, even for comparable speeds with very large prime defects. The [height refinement](heights.md) allows additive energy $`o(N^3)`$ and maximum speed at most $`N T_N`$ for any $`T_N\to\infty`$. Sharpness of the loss for actual miss events remains open.

## 5. Exact checks

With Python 3.10 or later run

```sh
python3 -IB check_clipping.py
python3 -IB check_moment.py
python3 -IB check_width.py
```

[The clipping check](check_clipping.py) compares direct lifts against the projected charges on endpoints and open cells, including multiple wraps, and tests the avoidance inequality on finite products. [The degree check](check_width.py) verifies the Gram matrices of the two Fourier averages on product alphabets, decodes prefixes in the switching argument and checks the exponent margin. [The moment check](check_moment.py) tests the second restriction, polynomial truncation and the long-step recurrence. All scripts use the standard library and exact arithmetic.
