# Counting returns by filtering Fourier orders

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Suppose the bad intervals in the Lonely Runner problem almost cover the circle. At radius $`1/N`$, we bound the measure of times at which most speeds return to their starting positions, up to a factor $`\exp(O((\log\log N)^2))`$. The same argument reduces the number of speeds needed to represent a whole ball of signed sums to **$`O((\log\log N)^2)`$**. We impose no height bound on the original speeds.

## 1. Results

Take at most $`N`$ distinct positive integer speeds $`V=V_N`$. For uniform $`t`$ modulo one, and distance $`\|\cdot\|`$ to the nearest integer, assume

```math
p_N(V)=\Pr(\|vt\|>1/N\text{ for all }v\in V)\to 0.
```

This is an almost cover. Use either setting of [Returns at arbitrary height](../return-orders/README.md#1-results).

* In general take $`m_0=\lfloor .51N\rfloor+1`$, and $`b=1/2+\kappa`$ for the absolute $`0<\kappa<.001`$ of [the uniform departure comparison](../uniform-turnover/transfer.md#1-a-common-comparison).
* If every set of the first $`\lfloor CN\rfloor`$ positive multiples of a single positive integer contains only $`o_C(N)`$ speeds, uniformly for each fixed $`C`$, take $`m_0=\lceil .749 N\rceil`$ and $`b=.50023`$.

Let $`B`$ be the $`m_0`$th smallest speed and $`G`$ the largest integer dividing at least $`m_0`$ speeds. These exist for all large $`N`$ as in the cited result. Write $`R=\log\log N`$ and let $`\operatorname{den}`$ mean reduced positive denominator.

**Theorem 1.** Suppose $`X\to\infty`$, $`X=N^{o(1)}`$ and the positive integer $`Q`$ satisfies

```math
(\log(3Q)+R)R=o(\log X).
```

Let $`\psi`$ be real. Suppose for all but at most $`bN`$ speeds there are rationals $`a_v/d_v`$ of denominator at most $`Q`$ such that

```math
|v\psi-a_v/d_v|\le1/(NX).
```

Then there are $`W\subseteq V`$ and a rational $`r`$ with

```math
\begin{aligned}
  p_N(W)&\to0,\qquad |\psi-r|\le1/(BNX^{1/2}),\\
  |v(\psi-r)|&\le1/(NX^{1/2})\qquad(v\in W),\\
  vr&=a_v/d_v\qquad\text{at every approximated speed in }W.
\end{aligned}
```

The denominators of $`Gr`$ and all $`vr`$ for $`v\in W`$ are at most $`\exp(o((\log X)/R))`$. For at most $`(b-\epsilon)N`$ failures, with fixed $`0<\epsilon<.009`$, one has $`\operatorname{den}(Gr)\ll Q^{1/\epsilon}`$.

**Theorem 2.** Fix $`0<\epsilon<.009`$ and $`0<\xi\le1/2`$. For

```math
\mathcal R_\rho=\{\theta\in\mathbb R/\mathbb Z:
\#\{v\in V:\|v\theta\|>\rho\}\le(b-\epsilon)N\}
```

there are constants $`c,C>0`$ such that uniformly over $`0<\rho\le N^{-\xi}`$ for all large $`N`$,

```math
\boxed{\displaystyle
  \frac{c\rho G}B\le|\mathcal R_\rho|
  \le\frac{\rho G}B(1+N\rho)^C\exp(CR^2).}
```

The upper bound comes from at most $`G(1+N\rho)^C\exp(CR^2)`$ arcs of radius $`C\rho/B`$, increasing $`C`$ as necessary. This replaces the earlier loss $`\exp(O(\sqrt{\log N}))`$.

**Common samples.** In [Theorem 1 on common samples](../common-sample/README.md#1-the-common-samples) one can take samples of at most $`CR^2`$ speeds each and at least $`\lfloor cN/R^2\rfloor`$ disjoint samples. In particular there is a single set of target speeds $`T`$ with $`|T|\ge(.51-\alpha/4)N`$, losing at most a prescribed $`\alpha>0`$ in the probability of a private hit. Each sample $`S_i\subseteq V\setminus T`$ still has fixed integral coefficient bounds $`H_{i,s}`$ with sum at most $`CN`$ for which

```math
\left\{\sum_{v\in T}n_v v:
n_v\in\mathbb Z,\ \sum |n_v|\le N\right\}
\subseteq
  \left\{\sum_{s\in S_i}a_s s:
a_s\in\mathbb Z,\ |a_s|\le H_{i,s}\right\}.
```

Here a private hit is a time hit by only one speed in the original list. These are necessary conditions on almost covers. The Lonely Runner Conjecture remains open.

## 2. Proofs

1. [The Fourier filter](filter.md) uses the order of a character on a cyclic group, equal to the reduced denominator of its frequency. Imaginary powers of that order are unitary. Inside a fixed congruence class only the part of the order shared with its modulus matters for the conditional norm. A compactly supported multiplier exploits this estimate to compare unions of congruence classes in one direction.
2. [The reverse comparison](comparison.md) conditions on a hit and applies the first estimate to the union of earlier hits. We integrate over the original time and a fractional shift. Different directions then give independent phases, and in a single direction earlier hits with the same center and the same reduced ratio denominator collapse to one test. We obtain a comparison at two times too.
3. [The return and sample bounds](returns.md) apply these estimates in the earlier return argument. Each stage at a new tolerance uses $`O(R)`$ additional labels. The $`O(R)`$ stages give the claimed bounds.

## 3. Finite checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_orders.py
```

[The checks](check_orders.py) verify 16,506 order identities and 15,942 conditional norm identities using a multiplicative phase taking fourth-root values. They also integrate 281 pairs of directions exactly and check 11,789 restricted congruence classes, including 5,465 duplicate removals. The analytic bounds for the filter are proved separately.
