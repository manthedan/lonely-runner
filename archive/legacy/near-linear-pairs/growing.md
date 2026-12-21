# Subpower primitive relations in the presence of grids

[Main results and proof index](README.md)

## 1. Statement

Use the three lists and the hypotheses on weights, coefficients and scales of [Growing §1](../near-linear-grid/growing.md#1-statement-and-preparation), but allow an arbitrary fixed lower bound $`N^{1+\lambda}`$ on all the pair heights, with $`\lambda>0`$, and take the maximum label at most $`N^{4/3+o(1)}`$. Replace the three grid exclusions there by the following conditions.

* Each role either has the fixed grid exclusion of [Geometry §1](../near-linear-grid/geometry.md#1-boxes-grids-and-maps), or is partitioned into $`N^{o(1)}`$ pieces, each on one assigned grid $`a[1,N^{1+o(1)}]`$, with a a positive integer. Call the two types ordinary and grid respectively.
* For some fixed $`\rho>0`$ and each grid step a, all ordinary labels paired with this piece in positive-weight triples, in each other role, obey

```math
\sup_{x\in\mathbb Z}\#\{w:\ w\in x+a[-N^{1+\rho},N^{1+\rho}]\}
  \le N^{1-\rho}. \tag{1}
```

Here the count uses integer indices on the progression. This is a condition on all such labels in that role combined.

Then the total weight is $`o(N^2)`$. Only the given cross-pair hypotheses are needed. In particular different pieces of one grid role need not have any separation condition.

## 2. Reduction to the shorter count

Take the grid exponent $`\kappa`$ sufficiently small compared with $`\lambda,\rho`$ and the ordinary exclusion exponents. Use [Growing §§1–2](../near-linear-grid/growing.md#1-statement-and-preparation) at that exponent. Suppose the result fails, and fix one of the six ordered pairs of roles $`x,y`$ for the recovery estimate (3) of [Freeze-short](../filtered-winners/freeze-short.md). Suppose this recovery estimate also fails.

If x and y are both ordinary, the argument of Growing §§2–4 applies in full. Indeed the shorter records there involve labels from x and two endpoints from y. Thus every list in that application of the shorter count has the grid exclusion. At §4 the lift of a label in the third role is defined directly from an edge and uniqueness in the x box, with no use of the third role's grid exclusion.

Otherwise use [Freeze-short §§3–6](../filtered-winners/freeze-short.md#3-local-factors-and-the-choice-of-path-length), writing X for the **polynomial** multiplier scale there. We obtain path weight $`\ge N^{2-o(1)}`$ at a fixed common divisor g and three fixed dyadic bands of divided labels. The upper bound per start is one. There is also a bound of one per endpoint pair $`(x,v_m)`$ before summing in x. Indeed remove all the walk restrictions and read paths backwards. At the first reversed step the sum of weights across the copies of the endpoint pair is at most one by the pair load and the unique copy assignment of each edge. At each later reversed step the incident weight at the chosen copy is at most one. This bounds the sum of products of edge weights over all the paths ending at that pair, independently of any restrictions at the other end.

Fix the identity of the assigned grid piece in each grid role of the record $`(x,v_0,v_m)`$, allowing different pieces at the two endpoints when y is a grid role. This loses only a subpower. By the two bounds just noted, each of the three record roles still has $`N^{1-o(1)}`$ labels. By the record bound of Freeze-short §5, we have at least $`N^2 X^{1-o(1)}`$ distinct equations on the divided labels with

```math
X=N^{\delta+o(1)},\quad \delta=\alpha/(1+\tau_0),\qquad
h_i=X^{1+\tau_0+o(1)},\qquad
\kappa/30\le\alpha\le1/3+o(1).
```

For a grid role write the original step as a. Since $`N^{1-o(1)}`$ of its labels are divisible by g, counting multiples in the grid gives $`g/(a,g)=N^{o(1)}`$. Hence the divided labels are on

```math
a'[1,N^{1+o(1)}],\qquad a'=a/(a,g).
```

We have $`a'=h_i N^{o(1)}`$ by the band and distinctness. An ordinary list inherits the ordinary grid exclusion by multiplication back. If one of x and y is a grid role and the other ordinary, then (1) gives, after division,

```math
\sup_{u\in\mathbb Z}
\#\{w':w'\in u+a'[-N^{1+\rho/2},N^{1+\rho/2}]\}
  \le N^{1-\rho}
```

for the paired record roles. Indeed multiplication by g changes the step to $`a\cdot g/(a,g)`$, a subpower integer multiple of a. The pairing hypothesis holds for both endpoints thanks to the first and last edges of the walk, respectively.

Any two grid steps among the divided roles are separated. For each record the gcd of any two divided labels divides the coefficient of the third, since the three labels together are primitive. The latter coefficient is nonzero and of magnitude at most X. Thus for steps $`a',b'`$ we have

```math
\frac{\max(a',b')}{(a',b')}\ge X^{\tau_0-o(1)}.
```

This argument also separates the two endpoints in the same original role.

## 3. Conclusion

Use [Shorter-count §§2–3](../filtered-winners/shorter-count.md#2-the-circle-integral) with [the trilinear estimate](trilinear.md#1-setup) for all terms having no center or exactly one. We can take in that estimate a fixed translate and separation parameter below $`\min(.001,\rho/4,\tau_0/10)`$. The shorter estimate applies at every fixed such parameter after choosing $`\tau_0`$ for the original ordinary gap. In particular neither the scalar shorter estimate nor the ordinary small-value estimate imposes a further upper bound on $`\tau_0`$ depending on the new test threshold. The terms with at least two centers use no structural assumption. Thus the power-saving conclusion of Shorter-count applies, a contradiction.

This proves the recovery estimate for all ordered pairs. Finish by [Freeze-short §7](../filtered-winners/freeze-short.md#7-finishing-the-weighted-theorem) unchanged.
