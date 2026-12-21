# A distortion test on the line

[Statements](README.md) · [Reconstruction](reconstruction.md)

## 1. Distances and subdivisions

Use $`U=\mathbb R`$. Give the points any finite-valued random pseudometric $`D_{ij}`$, with the joint invariances of [§1](README.md#1-differences-on-points), scaling the distances by $`q`$ under dilation by $`q`$. Assume the triangle inequality, symmetry and zero diagonal. In particular we can take absolute values in (2).

As in [Reconstruction §1](reconstruction.md#1-the-ratio-law) the conditional law of $`D_{ij}/|u_j-u_i|`$ in the pair measure given the two positions is constant. Write $`R`$ for a random variable with this law. Put

```math
L=\liminf_{t\to\infty}t\Pr(R>t).
```

We take distances $`D(a,b)`$ at deterministic inputs by sampling near them as in [Reconstruction §2](reconstruction.md#2-selecting-the-map).

**Theorem 4.** Suppose $`L<\infty`$. There is a constant $`0\le c\le L/\log 2`$ such that for every fixed subdivision $`a_0<a_1<\cdots<a_k`$, with $`h=a_k-a_0`$ and $`p_i=(a_i-a_{i-1})/h`$,

```math
\mathbb E\left[\sum_{i=1}^k D(a_{i-1},a_i)-D(a_0,a_k)\right]
  =c h\sum_{i=1}^k p_i\log(1/p_i). \tag{11}
```

If $`c=0`$, in particular if $`L=0`$, there is a finite random variable $`A\ge0`$ such that almost surely $`D_{ij}=A|u_j-u_i|`$ for all the actual points. For $`D_{ij}=|J(u_j)-J(u_i)|`$ with a chart preserving Haar measure, $`c=0`$ forces $`J`$ to be the identity or reversal up to null sets.

The expectation in (11) is taken **after** subtraction. The separate terms can all have infinite expectation.

## 2. Passing to fixed inputs

Use the choices $`i_n(a)`$ of (6). There and in (7) replace $`d(c_{ij},0)`$ by $`\min(D_{ij},1)`$ and use $`\sup_{u\in B}\mathbb E\min(|u|R,1)`$ in place of $`e(B)`$. These comparisons still hold since the only distribution used was the pair law. The triangle inequality gives a Cauchy sequence in probability of the sampled distances between each two inputs. The limit $`D(a,b)`$ is stochastically continuous and independent of the sampling choices. A jointly measurable version exists by the same uniform subsequence argument. Every fixed finite tuple satisfies the pseudometric axioms almost surely.

In fact

```math
D(a,b)\ \overset{\mathrm{law}}=|a-b|R. \tag{12}
```

For distinct inputs use disjoint boxes and independent uniform choices in them. For a bounded continuous test of distance, replacing the sample average by the sum over pairs divided by the product of the mean counts costs $`o(1)`$ in expectation. The product of the counts divided by that same product converges to one in $`L^1`$ by mean square convergence of the individual ratios. Apply the pair law and send the input widths to zero. Equality for coincident inputs is immediate. Comparing arbitrary choices of boxes gives stationarity and rational scaling of all finite-dimensional laws. Stochastic continuity gives positive real scaling as well.

For chart distances we can use $`D(a,b)=|J(b)-J(a)|`$ at each fixed pair of good evaluations, with approximate values at the inputs. Indeed given the chart the sample counts have the original means and variances. The probability of selecting a point in a chart-measurable subset of its box is at most twice the relative volume plus $`4/m_n`$, by the half-mean cutoff. Apply approximate continuity at each input. Fixed inputs are good almost surely by [Origins §1](../free-charts/origins.md#1-actions-on-charts).

## 3. Refinement

For $`0<x<1`$ put $`e(x)=\mathbb E[D(0,x)+D(x,1)-D(0,1)]`$. First cap each of the three distances at $`t`$. The resulting expression is nonnegative by the triangle inequality. With $`A(t)=\mathbb E\min(R,t)`$ its expectation by (12) is

```math
x A(t/x)+(1-x) A(t/(1-x))-A(t)\le t\Pr(R>t).
```

Indeed use $`A(b)-A(t)\le(b-t)\Pr(R>t)`$ for $`b\ge t`$. By Fatou along a sequence attaining the lower limit, $`0\le e(x)\le L`$. Refining an interval of length $`h`$ at proportion $`x`$ adds a nonnegative cost of expectation $`he(x)`$ by scaling and stationarity. Costs add exactly under refinement.

Here is the elementary entropy argument, related to [the grouping rule for entropy](https://arxiv.org/abs/1106.1791). Write $`H_n`$ for expected cost on $`n`$ equal pieces of a unit interval. Then $`H_{nm}=H_n+H_m`$. If the two numbers of pieces are within a fixed factor $`B`$, refine both subdivisions to their union. Each initial subinterval requires at most $`\lceil B\rceil+1`$ splits, so their costs differ by $`O_B(L)`$. For integers $`m,n\ge2`$ compare $`m^k`$ with $`n^{\lfloor k\log m/\log n\rfloor}`$, and divide by $`k`$. It follows that $`H_n=c\log n`$ for all $`n`$, with $`c=H_2/\log 2`$. Refining a split of rational lengths to equal pieces gives

```math
e(x)=c\left(x\log(1/x)+(1-x)\log(1/(1-x))\right).
```

Stochastic continuity and Fatou along rational approximations give the corresponding upper bound everywhere, so $`e`$ tends to zero at both endpoints. For $`0<x<y<1`$ the common refinement gives

```math
e(x)+(1-x)e((y-x)/(1-x))=e(y)+y e(x/y).
```

Thus $`e`$ is continuous in the interior, proving equality. Further subdivision gives (11).

## 4. Equality at zero

If $`c=0`$ then distances add almost surely along every increasing rational triple. On two successive intervals the ratios to length and their length-weighted average all have the same law by (12). Apply strict convexity of $`s\mapsto e^{-s}`$ on the nonnegative reals. Equality of expectations forces the two ratios to agree almost surely. Therefore all rational intervals have the same ratio $`A=D(0,1)`$ simultaneously, and the equality extends to each fixed pair by stochastic continuity.

This gives the assertion for the actual points too. In a fixed box perturb their inputs independently by small uniform shifts as in (7). At these perturbed inputs the sampled distances tend in probability to the distances in §2, by local convergence in measure after first bounding the number of points. The limiting distances equal $`A`$ times the perturbed separations by Fubini. Sending the perturbation radius to zero and using (7) for the distances to their samples proves the assertion by the triangle inequality.

For a chart, §2 gives $`|J(a)-J(b)|=A|a-b|`$ for Haar almost every pair, almost surely. Distances to two fixed distinct typical inputs determine the image almost everywhere whenever $`A>0`$. Volume preservation excludes $`A=0`$ and forces $`A=1`$. The normalization at zero leaves just the two stated maps. This proves Theorem 4.

## 5. A nonlinear example

Take the real chart of [Four Cosets §1](../four-cosets/maps.md#1-on-the-line), independently of a homogeneous Poisson process on $`G`$. It permutes the two children of each interval independently in a stationary dyadic hierarchy with a uniform logarithmic offset. Let $`W(a,b)`$ be the length of the smallest common interval of $`a,b`$, and write $`W=W(0,1)`$. For $`t\ge2`$ the largest mesh length $`s\le t`$ has logarithm uniform on $`(\log(t/2),\log t]`$. The probability of crossing a boundary at that scale is $`1/s`$. Thus

```math
\Pr(W>t)=\frac{1}{\log 2}\int_{t/2}^t\frac{ds}{s^2}
  =\frac1{t\log 2}.
```

Given the input hierarchy the output separation divided by the common length has the law of the distance between independent uniform points in the left and right halves of a unit interval. Indeed after the children separate the two remaining bit paths use independent permutations. The ratio is at most one and has mean $`1/2`$. Hence

```math
\Pr(R>t)=\frac1{2t\log 2}\qquad(t\ge2).
```

For the split at $`x\in(0,1)`$, the larger of $`W(0,x),W(x,1)`$ is $`W`$. Conditional on the hierarchy the expected detour is half the smaller length, by the same separation law. Its unconditional value can be computed by first capping all three lengths at $`t\ge2`$. The sum of the two capped lengths minus the capped maximum increases to the minimum. Write $`A_W(t)=\mathbb E\min(W,t)`$. By scaling their expected capped difference is

```math
x A_W(t/x)+(1-x)A_W(t/(1-x))-A_W(t)
  =\frac{x\log(1/x)+(1-x)\log(1/(1-x))}{\log 2}.
```

This gives $`c=L=1/(2\log 2)`$. Thus a reciprocal tail really can occur for nonlinear volume-preserving charts.
