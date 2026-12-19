# Removing dispersed levels without changing the normalized law

[Main results and proof index](README.md)

## 1. One prime

For a sublist $`U\subseteq Y`$ write $`X(U)`$ for its distinct hit count at radius $`1/N`$, $`m(U)=\mathbb E X(U)`$ and

```math
G(U,z)=e^{(1-z)m(U)} z^{X(U)},\qquad 0\le z\le1,
```

using $`0^0=1`$. For any two lists differing by $`b`$ labels we have

```math
|m(U)-m(U')|\le 2b/N,\qquad
\mathbb E|G(U,z)-G(U',z)|\le 4 e^{2C}b/N. \tag{5}
```

Indeed a change of count is bounded by the number of changed labels giving hits. For the second inequality also use the derivative of the exponential and $`|z^n-z^m|\le|n-m|`$ for nonnegative integers.

**Lemma 2.** Suppose $`D\subseteq U\subseteq Y`$ has, for some fixed prime $`p`$,

```math
\max_j\#\{v\in D:\nu_p(v)=j\}=o(N).
```

For every slow observation of [Theorem 1](README.md#1-setting),

```math
\mathbb E\,|\mathbb E_B(G(U,z)-G(U\setminus D,z))|
  \to0\qquad(0\le z\le1). \tag{6}
```

To prove this, multiply the difference by any $`\mathcal B_N`$-measurable $`f_N\in[-1,1]`$. We prove convergence to zero in expectation against $`f_N`$, allowing in particular the sign of the conditional expectation. Pass to further subsequences starting with any subsequence. At tolerance $`\delta>0`$ take the finite reduction of [the dispersed deletion proof](../profile-clocks/classes.md#1-removing-a-dispersed-part). Its hypotheses on speeds and heights hold for $`U`$ by inheritance. To recall the calculation, after compact speed restriction and omission of a tail of positive-mass valuation levels up to a slowly growing rank, one obtains finitely many bounded-width bands and dispersed parts between them, separated by valuation differences tending to infinity. Delete all $`D`$ labels in the selected bands by the displayed level bound. All these deletions cost $`O_C(\delta N)+o(N)`$ labels. The size bound $`CN`$ is allowed as in [the scale calculation](../residual-occupancy/scale.md#2-a-finite-window-of-other-roots), by multiplying $`N`$ by a fixed integer and keeping the original process scale and hit intervals.

Keep the two colors, for labels in $`D`$ and outside $`D`$, and form the joint limit on this compact reduction. By the [downward induction for dispersed labels](../profile-clocks/classes.md#1-removing-a-dispersed-part), the process $`Z`$ of times carrying at least one $`D`$ root, with the entire mark, is Poisson and independent of the process $`R`$ of all other times. This conclusion precedes any assumption of almost coverage in that argument. Include $`f_N`$ in the joint convergence with limit $`f`$. By (1), simultaneous real shifts of the processes preserve the joint law with $`f`$ fixed. Shifting $`t`$ across the ends of the representative interval has probability $`o(1)`$ for each fixed displacement.

Consequently $`Z`$ is independent of $`(R,f)`$ jointly. Indeed for a bounded centered cylinder function $`h`$ of $`Z`$ supported on a bounded time interval and a bounded function $`b`$ of $`R`$, the expectation of $`fh b`$ equals that after replacing $`h b`$ by its average over the first $`n`$ integer time translates. The average tends to zero in mean square, since the translated products have zero covariance once the two $`Z`$ time intervals are disjoint, by independence of $`Z`$ and $`R`$. The same holds replacing $`f`$ by any bounded function of $`f`$, which proves the joint independence by exhaustion and a monotone class argument.

Let $`R_0`$ count ordinary hitting clusters in $`R`$. In $`Z`$ let $`Z_0`$ count all ordinary hitting clusters and let $`Z_1`$ count those giving an ordinary hit using a label outside $`D`$. All counts are distinct-center counts. Then $`Z_i`$ is Poisson with some mean $`\lambda_i`$ and is independent of $`(R_0,f)`$ for $`i=0,1`$. This uses two separate restrictions on the same Poisson marks and does not require independence of $`Z_0,Z_1`$.

The two hit counts on the compact reduction tend jointly with $`f_N`$ to $`R_0+Z_0,R_0+Z_1`$. This follows by [compact grouping](../poisson-observers/process.md#3-passage-to-the-limit) with the null time boundaries of the ordinary gate. The means converge by uniform integrability. For example on the original circle for any $`U\subseteq Y`$

```math
\mathbb E X(U)^2\le 2C+4C^2=:C_2 \tag{7}
```

by the [different-center estimate](../diffuse-speeds/void.md#1-three-estimates). The limits of the two normalized expectations against $`f_N`$ are therefore

```math
e^{(1-z)(\mathbb E R_0+\lambda_i)}
\mathbb E[f z^{R_0+Z_i}]
  = e^{(1-z)\mathbb E R_0}\mathbb E[f z^{R_0}]
  \qquad(i=0,1).
```

The cancellation uses the actual change of the merged mean at the two gates. It would generally be incorrect to charge the full intensity of the process carrying $`D`$. Formula (5) restores the compact reduction at cost $`O_C(\delta)`$ in the upper limit. Decreasing $`\delta`$ proves (6).

## 2. All primes

Select $`W`$ using the [ranking and diagonal construction](../clock-occupancy/profiles.md#1-choosing-a-sublist-of-the-observed-speeds) on $`Y`$. No coverage requirement is imposed. For completeness, pass to limits of the population divided by $`N`$ at every rank for each prime, ordering levels by decreasing population. For ranks with positive limit, take limits of level differences, group ranks by bounded differences and use the level of a representative as $`m_{p,j,N}`$. Distinct classes thereby have diverging differences. A slow cutoff in the positive ranks, with the sum of population errors through it tending to zero, leaves tight pairs of index and offset and removes $`D_{p,N}`$ satisfying Lemma 2. If some prime has no positive rank use $`D_{p,N}=Y`$ there and take $`W`$ empty, assigning a dummy class at each prime where needed.

For the first $`k`$ primes put $`R_{k,N}`$ equal to the union of their removed sets. Pass to limits $`\alpha_k`$ of $`|R_{k,N}|/N`$, and let $`\alpha=\lim_k\alpha_k`$. Choose $`k_N\to\infty`$ so slowly that $`|R_{k_N,N}|/N\to\alpha`$. Take $`W=Y\setminus R_{k_N,N}`$. Arbitrary index assignments at primes after the first $`k_N`$ do not affect any fixed prime eventually. For every fixed $`k`$, iteration of Lemma 2 gives (6) between $`Y`$ and $`Y\setminus R_{k,N}`$. The remaining changes cost at most $`4e^{2C}(\alpha-\alpha_k)`$ in the upper limit by (5). Letting $`k`$ increase proves

```math
\mathbb E\,|\mathbb E_B(G(Y,z)-G(W,z))|\to0 \tag{8}
```

for every $`z`$ and every slow observation. This selection is independent of the observation.

We also have the [shared-hit bound](../clock-occupancy/profiles.md#2-shared-ordinary-hits). With probability $`1-o(1)`$ no ordinary hit of $`W`$ shares its center with an ordinary hit of $`Y\setminus W`$. For every fixed finite set of primes, with probability $`1-o(1)`$ any two ordinary hits of $`W`$ at the same center have identical indices there. These conclusions use only the selection, with no almost-cover assumption. They allow transfer to the original winner.
