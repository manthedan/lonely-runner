# Distinct hits with no factor depending on list size

[Statement and notation](README.md#1-counts-and-orders)

## 1. Full distinct count

**Theorem 3.** Under the stronger condition $`\Theta\le b\le1`$, for $`L\ge 2^{18}\max(\mu,b)`$ and $`0<\epsilon<1`$ we have

```math
\Pr_x(F_q Y\ge L)\ll_\epsilon
b\mu^2 L^{-3}(L/b)^\epsilon (1+\log^+(b/\mu)).
\tag{1}
```

Here $`\mu>0`$. Neither the number of speeds nor their heights enter (1). The improvement concerns large values, aside from the [mean square projection theorem](../projection-cuts/README.md#1-the-projection-theorem) for bounded phase windows and weights.

**Proof.** Use the projection (2) of [Theorem 1](README.md#2-a-conditional-cubic-estimate). Discard $`d_v r_v\ge1/2`$ as there, at cost at most $`2\mu`$ in conditional mean. For each projected center $`z`$ let $`p_z`$ be the fraction of branches with a remaining hit projecting to $`z`$. Then

```math
\sum_z p_z\ge F_q Y-2\mu,\qquad p_z\le\Theta\le b.
```

Sample the same independent radii at the contracted speeds. At each $`z`$ the activation probabilities $`a_w(|wx-m|)/b`$ for $`m/w=z`$ sum to at least $`p_z/b`$, since the union over branches for each fixed $`w`$ has probability at most $`a_w(|wx-m|)`$. Hence $`z`$ occurs in the sampled list with probability at least

```math
1-\exp(-p_z/b)\ge (1-e^{-1})p_z/b.
```

At fixed $`x`$ these indicators are independent over the centers, since each $`w`$ admits at most one $`m`$. Thus if $`F_qY\ge L`$, their sum has mean at least $`L/(2b)`$. By Chebyshev and Markov, with probability at least $`1/2`$ the sampled list has at least $`L/(4b)`$ distinct centers at $`x`$ and mean count $`\mu'\le8\mu/b`$. Reverse the averaging as before and apply the [distinct-center tail estimate](../ratio-root/unequal.md#1-statement) at level $`L/(4b)`$. This proves (1).

The same result applies to a count after deleting any hits, or with nonnegative weights summing to at most one at each original center. For such counts it suffices to have $`b`$ bound the conditional weight at any one projected center uniformly in $`x`$, by using these conditional weights in place of $`p_z`$ throughout. The original radii still give the envelope $`a_w`$ and determine $`\mu`$.
