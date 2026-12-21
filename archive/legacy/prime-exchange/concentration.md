# A uniform bound for averages of a decreasing test

[Main results and proof index](README.md)

## 1. The estimate

Keep the setting of [Influence](influence.md). Call $`P`$ any product choosing one prime from each block of a schedule. Averages in $`Q`$ continue to use independent uniform choices from the same blocks. In particular

```math
e^{-1/k}\le Q/P\le e^{1/k}.
```

Use $`A=20`$ in (2) of that chapter. There are sets of schedules of probability tending to one on which

```math
M^{-1}\int_{\{g>e^{-20k}\}}g\,d\tau=o(1) \tag{1}
```

uniformly. This follows from Markov's inequality with a sufficiently slowly vanishing threshold.

**Proposition.** There are events of probability tending to one in the ordinary Poisson law on which, uniformly over these schedules and all their $`P`$,

```math
\mathbb E_Q F(D_{Q/P}Z)\le\mathbb E F(Z)+o(1).
\tag{2}
```

No independence of the schedule, or $`P`$, from the observation is assumed in this conclusion.

## 2. Poisson concentration

We give the estimate we need. Let $`X`$ be a Poisson process on a space of finite diffuse measure $`\nu`$. Let $`W(X)`$ be bounded, and suppose a single point $`x`$ can change it upon insertion by at most $`h(x)`$, with $`0\le h\le b`$ and $`\int h\,d\nu\le C_0`$, where $`b>0`$ and $`C_0\ge1`$. Then for $`0<z\le1`$,

```math
\Pr(W-\mathbb E W>z)\le\exp(-z^2/(4C_0 b)). \tag{3}
```

Indeed, partition into small cells, and in each independently keep the Poisson configuration if its size is one, otherwise keep nothing. For the resulting function expose one cell at a time and use the martingale of conditional expectations. Compared with an empty cell the change is at most $`h(x)`$ for a cell occupied by $`x`$. Thus each centered increment has absolute value at most $`2b`$ and conditional variance at most the integral of $`h^2`$ on its cell. For $`0\le t\le1/(2b)`$ use $`e^y\le1+y+y^2`$ for $`|y|\le1`$ to bound the centered moment generating function by $`\exp(t^2 C_0 b)`$ by successive conditioning. As the maximum cell mass tends to zero, the probability of discarding any point tends to zero. Pass to the limit using boundedness and take $`t=z/(2C_0 b)`$.

## 3. Applying the estimate

Fix a schedule satisfying (1) and a product $`P`$. For this product work on the process $`D_{1/P}Z`$, which has the original law, and use $`D_Q`$ for the remaining dilation. If $`F`$ uses times in $`[-R,R]`$, all the times read before dilation by $`Q`$ are in $`[-2R/P,2R/P]`$ for large $`k`$. A point at such a time with mark $`C`$ can change the average by at most $`g(C)`$. The possible marks form a finite union of sets $`Q^{-1}U`$ of finite measure.

First delete all points in this region with $`g>e^{-20k}`$. The average can only increase by the monotonicity of $`F`$. The expected increase is at most

```math
(4R/P)\int_{\{g>e^{-20k}\}}g\,d\tau=o(1),
```

since $`M\le 2uP`$. The original average has expectation $`\mathbb E F(Z)`$ by dilation invariance. Apply (3) after the deletion with $`b=e^{-20k}`$, $`C_0=1+8Ru`$ and $`z=1/k`$.

The logarithm of the number of choices of a schedule with $`P`$ is $`O(e^{12k})`$, since in each band one may specify a prime or skip that band. The union bound proves (2). If $`u=0`$ the assertion holds directly for all schedules.

The argument gives the corresponding lower deviation bound for increasing tests by complementation. No upper deviation estimate for an increasing test is used.
