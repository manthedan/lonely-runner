# Restriction to large prime factors

[Main results and proof index](README.md)

Use the [notation of Theorem 1](README.md#1-the-two-divisors). Put

```math
T_0=\exp((\log\log N)^{10^7+1}),\qquad
J=(x n_y-y n_x)/g.
```

Write $`J_0`$ for the part of $`|J|`$ supported on primes at most $`T_0`$, with multiplicities.

## 1. The rough version

Fix $`\epsilon>0`$ and call an integer rough if it is positive and has no prime factors at most $`N^\epsilon`$. This includes $`1`$. We first prove the following version, in [State](state.md), [Switch](switch.md) and [Density](density.md).

**Lemma 3.** Theorem 1 holds with all the following changes together.

* Require $`B,D`$ rough. In part 2 require $`B>1`$.
* Allow lists indexed by $`x,y,D,J_0`$. Use $`3\kappa`$ in place of $`\kappa`$ in both list sizes and the number of dyadic intervals for (2).

In [State](state.md) the value of $`J_0`$ is determined by $`S=[J]`$ at a fixed positive threshold exponent, since $`T_0`$ is subpower. Thus the same list is used for the two paired extensions.

## 2. Removing the restriction

We deduce Theorem 1. We use (1) at the original parameters and take $`0<\epsilon<\delta/10`$ in Lemma 3. As in [Prime gap](../prime-gap/inputs.md#1-projection-to-a-pair), the cost of $`0<|J|<\lambda W`$ at any pair is $`O(\lambda)`$ in total. Keep the rest for fixed small $`\lambda>0`$.

Write $`D_{xz}=(x n_z-z n_x)/(x,z)`$. The cross product gives

```math
|D_{xz}|/b_*=|J|/c_*\ge\lambda N^\delta.
```

Hence both pairs have their upper scales divided by the respective reduced coefficients at least $`N^{\delta/2}`$, for large $`N`$. By [Prime gap, Corollary 2](../prime-gap/README.md#1-statement) we may discard a set of times of measure $`o(1)`$ so that at every such triple the parts of $`b_*,c_*`$ supported on primes at most $`N^\epsilon`$ are at most $`T_0`$ each.

We can also require

```math
\tau(J_0)\le(\log N)^\kappa
```

simultaneously, where $`\tau`$ denotes the number of positive divisors. Indeed the logarithm is at most $`\log 2`$ times the total number of prime factors with multiplicity. By the pair count, summed over powers of primes at most $`T_0`$, the expected sum of this logarithm over all pairs with distinct centers is

```math
O\left(\sum_{p\le T_0}\frac1{p-1}\right)
  = O(1+\log\log T_0)=o(\log\log N).
```

Use Markov.

Replace the revealed $`D`$ by its rough part $`D'`$ and the predicted $`B`$ by its rough part $`B'`$. Thus $`D/D'`$ divides $`J_0`$, since $`D\mid c_*`$ and $`c_*\mid J`$ by the cross product. At each $`x,y,D',J_0`$ use all the lists for $`D=D'd`$ with $`d\mid J_0`$, taking rough parts of their entries. Use the empty list if the divisor count would exceed the retained bound. This costs at most the factor $`(\log N)^\kappa`$. As the two removed parts are at most $`T_0`$, (1) holds with $`\delta/2`$ on the new data. In part 2 the allowed dyadic ranges for $`B'D'/c_*`$ can be enlarged by a factor $`O(1+\log T_0)=(\log N)^{o(1)}`$ in number. If $`B'=1`$ use part 1 of Lemma 3 with the single prediction 1. All other cases are covered by the corresponding parts of Lemma 3. Let $`\lambda`$ tend to zero to conclude.
