# Removing nonzero classes of shifts

[Main results and proof index](README.md)

Refer to [the classes of shifts](laws.md#2-forming-the-classes). Denote by $`\mathcal A`$ the observations from the zero representatives, now including the extra constant columns in horizontal dimension at least two and all linear grid marks needed for the readings. Denote by $`\mathcal H`$ the remaining representatives, including their extra columns and marks. In this proof first take any fixed finite extension of the horizontal marks needed. We may retain more such data by extraction. In particular $`\mathcal T`$ is measurable in the combined observations, and all the original ordinary observations $`Z`$ are in $`\mathcal A`$.

## 1. Different prime dilations

Take a product $`H_N`$ of bounded chart tests on the nonzero classes. After discarding finitely many primes, for any fixed finite list of distinct primes the variables $`H_N(pt)`$ converge along further subsequences to independent variables. They have the same marginal limit as $`H_N(t)`$ and are jointly independent of the family consisting of

```math
\mathcal A_N(t),\quad \mathcal A_N(pt),\quad
\Omega_N(Gt),\quad \Omega_N(pGt)
```

at these primes. Here the weight terms are omitted if absent.

Indeed a representative at shift $`\tau`$ evaluated at $`pt`$ is read by a prime operation on a representative at $`\tau/p`$ on original time. Its linear frame is transformed using the usual new line and $`J_p=\operatorname{diag}(I_d,p)`$, and its actual offset columns at source time $`t+\tau/p`$ undergo $`J_p`$, giving their values at $`pt+\tau`$. These are [the ordinary prime maps](../progressions/bases.md#3-qualitative-mixing-of-one-prime-step). On a constant vertical column $`W`$, use

```math
W\longmapsto J_p W/p.
```

This equals $`W`$ in physical coordinates, and modulo $`m`$ times the new lattice it is read from $`W`$ modulo $`mp`$ times the old lattice. All these operations use fixed finer levels at each fixed prime. The horizontal grid marks are read as in [the prime pullback](../grid-companions/relative.md#2-a-centered-product). The same descriptions at zero shift read $`\mathcal A_N(pt)`$ from the source zero representatives with enlarged observations.

By [the rational classification](laws.md#2-forming-the-classes), every shifted phase $`\tau/p`$ of a nonzero class is still separated from zero. Different classes of the same base retain separation at the same prime. For different primes $`p,q`$, failure of separation between $`\tau/p`$ and $`\tau'/q`$ requires

```math
q[\tau]=p[\tau']
```

in the rational vector space of classes. Since both are nonzero, this is possible for at most one ordered pair of distinct primes at any given pair of representatives. Exclude all primes of these finitely many exceptions. The assertion now follows from [the separated law](laws.md#1-separated-copies). The marginal claim also follows directly from multiplication of time modulo $`N!`$.

## 2. Removing the nonzero classes

For either of the counts in [the first moment statements](README.md#2-first-moments), we claim

```math
\mathbb E[X\mid\mathcal A,\mathcal H,\Omega]
  =\mathbb E[X\mid\mathcal A,\Omega]. \tag{1}
```

In fact $`\mathcal H`$ is independent of $`\mathcal A,\Omega`$ by the separated law. For bounded chart tests $`B_N`$ of the zero representatives and a bounded test of the weight data, it therefore suffices to prove

```math
\mathbb E X_N B_N(t)\Omega_N(Gt)
(H_N(t)-\mathbb E H_N)=o(1). \tag{2}
```

All factors except the count may be taken of modulus at most one before centering. We can use products of such tests by approximation and uniform integrability.

For outside counts this follows directly from [prime averaging and the fourth moment](../grid-companions/external.md#4-shifts-of-the-designated-grids). At any fixed block of primes, §1 makes the transformed products conditionally independent and centered in the limiting law, given the transformed zero-class and weight data. Their maximal partial sum has fourth norm $`O(\sqrt Q)`$ on $`[Q,2Q)`$. The enclosing winner count has $`4/3`$ norm $`O(Q^{-3/4})`$ as there. This gives a summable dyadic bound, unchanged by the finite exclusion.

For selected progression counts reduce to a primitive incidence in a fixed integral layer, with an arbitrary bounded mark of the original horizontal index. Use precisely [the primitive reduction and prime comparison](../grid-companions/relative.md#3-comparing-primes), allowing the fixed congruences and position test there. All extra bounded weights are common to every preimage of a given target and may be retained. Use the same choice of primes, omitting the finite exceptions above. Their reciprocal sum diverges. For a dyadic block $`[Q,2Q)`$ let $`\sigma_N`$ be time times the unmarked counting measure of the primitive source points in the fixed horizontal box and $`|z|\le K/Q`$. Its upper limiting mass is $`O(1/Q)`$.

In the block sum move the summation over primes inside this integral. Apply Cauchy–Schwarz dropping the original horizontal mark. This bounds the squared cost by

```math
\|\sigma_N\|\int\left|
\sum_p F_{p,N}(t,u)(H_N(pt)-\mathbb E H_N)
\right|^2 d\sigma_N, \tag{3}
```

where $`F_{p,N}`$ includes the transformed zero-class tests, the weight at $`pGt`$, and the point tests at $`J_p u`$, with the usual primitivity condition. At fixed primes all these factors and point positions are read from the zero representatives and the weight vector. The integral passes to the joint law by uniform integrability of the full-window count, local frame charts and compact exhaustion. Thus by §1 the off-diagonal entries tend to zero and each diagonal entry costs $`O(1/Q)`$ in upper limit. With $`L`$ primes the original block costs $`O(\sqrt L/Q)`$, summable over dyadic $`Q`$. After normalization by the divergent prime reciprocal sum and removal of the prime comparison error, this proves (2) and (1).
