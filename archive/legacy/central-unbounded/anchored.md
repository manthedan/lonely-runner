# Reducing bounded triple heights to bounded labels

[Main results and proof index](README.md)

## 1. A common denominator on a full-exponent family

Take at most $`N`$ distinct positive integer labels per role, with no size bound. Use nonnegative weights on ordered triples with total $`\gg N^2`$ and total at most one above any fixed pair of labels in specified roles. Suppose uniformly on the triples that, with $`G=\gcd(x_1,x_2,x_3)`$,

```math
D=\max_i x_i/G\le N^C,\qquad
u_i=\gcd(x_j,x_k)/G=N^{o(1)}\quad(\{i,j,k\}=\{1,2,3\}).
```

Here $`C>0`$ is fixed. On a subfamily of weight $`N^{2-o(1)}`$ one common positive rational scaling takes all participating labels into $`[1,N^{6C}]`$.

First discard labels in any role of current incident weight below $`cN`$, iterating until stable. With $`c>0`$ sufficiently small the surviving weight is still $`\gg N^2`$, since this removes at most $`3cN^2`$. Choose a surviving label $`x_*`$ in the first role. It has at least $`cN`$ neighbors in the second role by the pair bound. Retain all triples through these neighbors, of weight at least $`c^2N^2`$. Every label $`v`$ retained is at distance at most two from $`x_*`$ in the original surviving pair graph. Thus write

```math
v=x_* p_v/q_v,\qquad \gcd(p_v,q_v)=1,\quad
p_v,q_v\le N^{2C}.
```

Indeed every edge ratio has numerator and denominator at most $`N^C`$ before multiplying along the path.

Let $`\kappa\to0`$ sufficiently slowly. Use the integer $`P`$ containing each prime power $`p^a`$ dividing at least $`\kappa N`$ of the denominators in the three lists, taking the maximum exponent at each prime. As lower powers are included,

```math
\log P\le 6C\kappa^{-1}\log N,\qquad
\tau(P)=N^{o(1)}.
```

For the latter use the divisor bound first for fixed $`\kappa`$, then diagonalize. Give a power $`p^a`$ weight $`\log p`$. For fixed roles $`i,j`$, the total over pairs of the weight of powers outside $`P`$ dividing both denominators is $`O(\kappa N^2\log N)`$, by summing first over powers at the first label. By the pair cap, deleting $`o(N^2)`$ total weight makes this sum of powers at most $`\sqrt\kappa\log N`$ on every pair of each retained triple.

At any prime, the number of powers in $`q_i`$ and neither $`q_j`$ nor $`q_k`$ is at most $`\nu_p(u_i)`$. Indeed, $`\nu_p(q_i)=(\nu_p(x_*)-\nu_p(x_i))_+`$ and the excess above the larger other denominator valuation is bounded by $`(\min(\nu_p(x_j),\nu_p(x_k))-\nu_p(x_i))_+`$. Consequently

```math
q_i/\gcd(q_i,P)\le u_i N^{2\sqrt\kappa}.
```

There are $`N^{o(1)}`$ possibilities for each $`q_i`$. Fix the three denominators at subpower cost. The common scaling $`q_1 q_2 q_3/x_*`$ now works.

## 2. Application to central scores

Use the setting of [the polynomial cutoff](polynomial.md) with either minimum relation height tending to infinity or one list of energy $`o(N^3)`$. Fix $`2.70<b\le2.702`$ strictly above the [weighted threshold](../ordered-slots/README.md#1-weighted-triples) $`2.702-\zeta`$ for exponents of the coefficients at least $`1/2`$. Suppose on positive scores

```math
D\ge N^{b-o(1)},\qquad u_i=N^{o(1)},\qquad
  \frac{\text{largest speed}}{\text{second largest speed}}=N^{o(1)}.
```

Then the total expectation is $`o(1)`$. As in the polynomial cutoff use weights $`w`$ after normalization with all pair bounds at most one, $`w\le1/h`$, and assume $`h\le N\log N`$, $`\min h\to\infty`$ and $`D\le N^5`$. All deletions cost $`o(N^2)`$ weight.

For any fixed $`\gamma>0`$, a positive-mass family with $`h\ge N^\gamma`$ is impossible. First impose

```math
|x_jn_k-x_kn_j|\ge N^{-o(1)}\max(x_j,x_k)/N
```

for every pair by cutting the scores to these hits. The loss is $`o(N^2)`$ in $`w`$ by [the pair parametrization](../xi/test.md#1-uniform-upper-bound) and the completion cap. In fact at cutoff $`\varepsilon`$ instead of $`N^{-o(1)}`$ the mass lost at each pair is $`O(\varepsilon)`$ since the displacement integer must be nonzero. On each remaining positive triple the cross product of the speed and numerator vectors is a nonzero multiple of the relation, so $`|a_i|=hN^{o(1)}`$ follows from comparability of the two largest speeds. The [opposite divisor bound](../xi/test.md#2-a-fixed-slope-and-the-vector-bound) for $`|a_i|/u_i`$ gives that for $`|a_i|`$ at cost $`N^{o(1)}`$. Indeed if $`m\mid a_i`$, then $`m/\gcd(m,u_i)\mid a_i/u_i`$, and there are only $`N^{o(1)}`$ possibilities for this gcd, each at most $`N^{o(1)}`$.

Apply §1. Scaling preserves the three pair heights, $`D,u_i`$, and the equations and weight conditions. Participating triples have distinct labels because a speed cannot give two distinct centers at a time. Use parameter $`3N`$ for the union of the lists, keeping any one copy of each distinct ordered triple. Positions are specified, so this does not reduce the weight. The [weighted upper bound](../ordered-slots/README.md#1-weighted-triples) contradicts the retained weight. Indeed the same threshold works for every fixed $`\gamma>0`$ by [the reduction for smaller exponents](../return-pairs/threshold.md).

It remains to consider $`h=N^{o(1)}`$ by sending $`\gamma`$ slowly to zero. Apply [the polynomial proof](polynomial.md) on these triples, including its argument for arbitrarily slow growth of $`h`$. In §2 and (3) of that proof we have $`H(x_j,x_k)\ge N^{b-o(1)}`$ by the hypotheses here. The calculation through (9) works with the right side in (9) replaced by $`.69+2g+R`$, since the assumed exponent for $`D`$ is at least $`b-o(1)`$. Here the parameter $`\xi`$ in the choice of path length can be set to $`.01`$. In this case $`R=o(1)`$ and $`g=1+o(1)`$. For every $`k\ge1`$ the final comparison gives

```math
E+k(2R-B_0)\le 2E+.001+2R-B_0\le 2g+.001+o(1).
```

For $`k=1`$ the first bound uses $`E\ge-o(1)`$, and for $`k>1`$ it uses minimality. Thus the same contradiction applies.
