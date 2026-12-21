# Weighted triples above the linear threshold

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

The [additive criterion for weighted triples](../power-heights/README.md#1-statement) previously required $`\mu\ge1+2\alpha`$. We prove the same criterion throughout the range $`\mu>1+\alpha`$ subject to the upper bounds below. Combined with [Fourier coefficients at many rational denominators](../denominators/README.md#1-statement), this excludes large families in that range without assuming additive structure of any list.

## 1. Statement

Write $`[z]=\lim\log_N|z|`$ for a uniform limiting exponent. Use $`\lesssim,\gtrsim,\asymp_*`$ to allow uniform factors $`N^{o(1)}`$.

Take three lists of at most $`N`$ distinct positive integer labels each, of polynomial height in $`N`$. A record consists of one label $`x_i`$ from each position, together with a primitive integer triple $`a`$ satisfying $`a_1>0`$ and

```math
a_1 x_1+a_2 x_2+a_3 x_3=0.
```

Put $`g=(x_1,x_2,x_3)`$. Suppose uniformly on records

```math
[a_i]=\alpha\in(0,1/3),\qquad
[\max x_i/g]=\mu,\qquad 1+\alpha<\mu<3-\frac6{\lceil1/\alpha\rceil}.
```

Assume the larger of the two largest labels is at most a subpower times the other. Require $`(x_i,x_j)\lesssim g`$ whenever $`i\ne j`$. Give nonnegative weights $`w(x,a)`$ to the records, with the opposite divisor bound in all three positions. At every fixed pair of labels in the other positions and every positive integer $`d`$ require

```math
\sum_{x_i,a:\ d\mid a_i} w(x,a)\lesssim1/d.
```

**Theorem 1.** There is a fixed $`\xi>0`$ such that eventually the total weight is at most $`N^{2-\xi}`$.

In particular the exponent range includes $`1+\alpha<\mu`$ with $`\mu+6\alpha<3`$. The slightly larger upper bound here comes from choosing the length in a repeated path estimate directly in terms of the limiting exponent.

[The application to short relations](../power-heights/README.md#1-statement) now excludes all restrictions with the exponents above, by the same conversion of the opposite divisor bounds. This leaves cases including $`\mu=1+\alpha`$ and does not prove the unrestricted single-grid theorem for almost covers or the exact Lonely Runner conjecture.

## 2. Proof

Suppose instead on a subsequence the total weight is $`\gtrsim N^2`$. Use the [reduction in the additive criterion](../power-heights/reduction.md). Its arguments preceding the exclusion of energy saving use only polynomial height, fixed exponents, the pair and opposite divisor bounds, and $`\mu>1+\alpha`$ in excluding translated progressions at the end of §3. We may therefore fix $`g`$, divide all labels by $`g`$, and retain a family of weight $`\gtrsim N^2`$ meeting that reduction's (4) and (5). In particular all coefficient pair gcds on records are subpower, and labels in any two different retained lists have pair gcd subpower even off the records. Prune labels by incident weight as in that reduction. Each list now has $`\gtrsim N`$ labels. None contains $`\gtrsim N`$ labels on a translated arithmetic progression of length $`\lesssim N`$, even along a subsequence.

[The analytic inputs](inputs.md) and [the new treatment of rational centers](centers.md) rule out a fixed power saving in the additive energy of any one of these lists. By [the extraction in the reduction, §2](../power-heights/reduction.md#2-crossing-between-positions), first take a subset of the first list of size $`\gtrsim N`$ and difference set size $`\lesssim N`$. Its incident weight is $`\gtrsim N^2`$ by the pruning. Repeat after restriction and fresh pruning for the second and then the third list. Every step preserves all the hypotheses and the upper difference bounds already obtained. Thus all three divided lists have small additive growth on a retained family of weight $`\gtrsim N^2`$.

Now $`\alpha<1/3<1/2`$ by the displayed range. The exponent $`\beta=(\mu-1)/\alpha`$ is greater than one, and the divided labels satisfy exactly the hypotheses of [the theorem at many denominators](../denominators/README.md#1-statement). This contradicts the retained weight. As usual, taking a diagonal sequence with all exponent losses tending to zero also gives a finite power version for fixed $`\alpha,\mu`$ and a fixed polynomial label bound.

## 3. Verification

See [Checks](checks.md) for finite identities and parameter comparisons.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
