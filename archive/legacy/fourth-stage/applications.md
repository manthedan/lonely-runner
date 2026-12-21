# Consequences for pair heights and moments

[Main results and proof index](README.md)

Use $`b`$ from [Theorem 1](README.md#1-weighted-triples). We specify the substitutions in the earlier results. The distinction between $`N^{b-o(1)}`$ and $`N^{b+\xi}`$ matters here. The following proofs use [the endpoint estimate for actual hit weights](displacement.md#1-the-qualitative-endpoint).

## 1. Small pair heights or a dense equation

The [dense equation dichotomy](../dense-equations/README.md#1-the-dichotomy) holds with $`\beta`$ replaced by $`b`$. In detail, for some absolute $`\delta>0`$, $`B,C<\infty`$, all sufficiently large $`N`$ and any set $`V`$ of at most $`N`$ distinct positive integers of arbitrary size with

```math
\Pr(\|vt\|>1/N\text{ for all }v\in V)<\delta,
```

at least one of the following holds.

1. At least $`\delta N^2`$ ordered pairs in $`V^2`$ have $`H(x,y)\le N^{b-\delta}`$, and some positive integer $`g`$ satisfies

```math
\#\{v\in V:g\mid v,\ v/g\le N^{b-\delta}\}
  \ge N\exp(-C\log N/\log\log N).
```

2. For one fixed primitive triple of nonzero integer coefficients of absolute values at most $`B`$, at least $`\delta N^2`$ ordered triples in $`V^3`$ solve the corresponding homogeneous linear equation with all three pair heights greater than $`N^{b-\delta}`$.

Indeed at fixed polynomial height the [central score proof](../dense-equations/proof.md) uses the earlier threshold in removing polynomially large coefficients in §2, where the new endpoint estimate applies. The preceding deletions and truncations work without change as $`b>5/2`$, and the designated pair has an absolute completion cap. The remaining estimates in §3 use [freezing](../freeze/README.md) with $`\nu=1/2`$ and [the three retained](../rescaled-triples/README.md) or [one discarded](../mixed-triples/README.md) estimates. The available pair heights $`N^{b-o(1)}`$ suffice for all of them. The [transfer to arbitrary heights](../dense-equations/README.md#2-proof), including the change of margin in the equation alternative, uses the new threshold throughout.

All [additive consequences](../dense-equations/README.md#3-additive-consequences) follow with the same replacement. In particular the equation alternative forces $`E(V)\gg N^3`$ by Cauchy–Schwarz. This gives the conclusions of [Long paths](../long-paths/README.md) and [Divisor paths](../divisor-paths/README.md) with the new pair and grid exponent, including the difference set conclusions by their sublist argument. Indeed the energy alternative now implies $`E(V)>N^3\exp(-(\log N)^\kappa)`$ for every fixed $`\kappa>0`$ and all sufficiently large $`N`$, including $`\kappa=.773`$. This deduction avoids changing the numerical cutoff in the original divisor-path calculation.

## 2. Conditional moments

In [the three-center bound](../joint-moments/triples.md#1-an-upper-bound-at-three-different-centers) require a pair of height at least $`N^{b-o(1)}`$ in each positive triple. The positive-power deletion follows again from the endpoint estimate, with absolute completion caps throughout and unchanged exponents after scaling $`N`$ by a fixed factor. The triple height dominates that pair height. The initial speed and gcd deletions then give the same lower exponent at each of the other two pairs. The remaining central contribution is disposed of as in the cited proof, including its sparse-input condition for bounded equations. Consequently the uniform integrability and additional lattice window results of §§2–3 there hold with the new exponent.

More explicitly, in the following theorems replace the hypothesis on small pairs by

```math
\#\{(v,w)\in W^2:H(v,w)<N^{b-\eta_N}\}=o(N^2)
  \quad\text{for some }\eta_N\downarrow0,
```

where $`W`$ is the sparse list. Keep every other hypothesis, including the energy and polynomial size conditions where imposed.

* [Conditional second moments](../joint-moments/README.md#1-statement) and [pairs with nilmanifold marks](../marked-pairs/README.md#1-the-result).
* The pair statements for [arbitrary index colors](../ray-colors/README.md#2-theorems) and [colors at critical relation length](../shorter-colors/README.md#1-statement).

These use the three-center estimate and its consequences above. The pair-height parameter places no further restriction on the shift, approximation or prime-averaging arguments.

For [the conditional gap theorem](../conditional-gap/README.md#1-statement) and [its colored version](../shorter-colors/README.md#6-application-to-almost-covers), impose the displayed pair condition on the **full** list $`V`$ as in the original theorems. The condition passes to every speed prefix, the conditional moment estimates are available as above, and the remaining small-pair exclusions work since $`b>2`$.

Finally [the planar remainder theorem](../planar-remainder/README.md#1-result) holds with $`\beta=b`$ in both alternatives, including the height tests on every pair of every counted progression. In §2 there the lower bound on relation length becomes $`N^{b-\eta_N}/(2KN)`$ for a fixed volume factor $`K`$, still growing faster than $`N`$. Thus the colored application still works. The progression counting and arbitrary-height argument in §§3–4 just discard pairs up to the new threshold.
