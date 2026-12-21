# Joint counts and consecutive gaps

[Main results and proof index](README.md)

## 1. At the expected scale

Continue with a fixed $`t`$ as in the [weighted rotation estimate](rotation.md). Let $`X`$ tend to infinity, $`M=\sum_{n\le X}p_n`$, $`R=\lfloor\sqrt M\rfloor`$ and $`A_X`$ the random subset of $`[1,X]`$. For the moment let $`T`$ be the unnormalized count defining [$`R_k`$](README.md#1-results) on $`A_X`$ with the scale inside the indicators set to $`M`$. Fix $`k`$ and bounded intervals $`I_h`$.

The expectation is a sum with weights $`\prod_{i=0}^{k-1}p_{x_i}`$ on distinct tuples. First restrict to $`x_i>R`$. At each anchor $`x_0`$ the product of the sums of weights in the remaining $`k-1`$ slots, allowing repetitions for now, is

```math
\prod_{h=1}^{k-1}|I_h|+o(1)
```

uniformly, by the first estimate of (1) in [weighted rotations](rotation.md). Each possible equality between slots costs $`O(p_{R+1})=o(1)`$ at that anchor, since all other sums are bounded and a repeated label contributes one extra factor at most $`p_{R+1}`$. This includes collisions with the anchor. The anchor weights above $`R`$ sum to $`M+O(R)`$.

For tuples with at least one index at most $`R`$, fix that index first. Each other point lies within circle distance $`C/M`$ of the fixed one for a suitable constant $`C`$. By the second rotation estimate this part contributes $`O(R)=o(M)`$. Consequently

```math
\mathbb E T/M\longrightarrow\prod_h|I_h|.
```

To estimate the variance, pairs of tuples with no common index contribute zero by independence. On each of the boundedly many remaining equality patterns, the joint inclusion probability is the product of the weights over the distinct indices in the union. Fix a common index first, with total weight $`M`$. The remaining at most $`2k-2`$ indices are all within $`C/M`$ of this point, increasing $`C`$ if necessary. Hence

```math
\operatorname{Var}(T)\ll M.
```

## 2. Returning to every prefix

Let $`X_j`$ be the least $`X`$ with $`M_X\ge j^2`$, so $`M_{X_j}=j^2+O(1)`$. Chebyshev's inequality and Borel–Cantelli give

```math
N_j=|A_{X_j}|\sim j^2,\qquad
T(X_j)/M_{X_j}\longrightarrow\prod_h|I_h|
```

almost surely, using $`\operatorname{Var}(N_j)\le M_{X_j}`$. Take these limits simultaneously for all $`k`$ and intervals with rational endpoints. Fubini gives a set of realizations of full probability on which this holds for almost every $`t`$.

For $`N_j\le N\le N_{j+1}`$ we have $`M_{X_j}/N,M_{X_{j+1}}/N\to1`$. The count for $`W_N`$ at scale $`N`$ is between the two counts on $`A_{X_j},A_{X_{j+1}}`$ at their respective expected scales, taking fixed rational intervals strictly inside the prescribed ones for the lower bound and slightly larger rational intervals for the upper bound. Indeed the dilation ratios eventually preserve these inclusions, and the sets of points are nested. Divide by $`N`$ and let the intervals approach the prescribed ones. A zero length needs only the upper estimate. This proves condition 5, hence 4, in the [theorem](README.md#1-results).

## 3. From correlations to gaps

Fix a realization and an irrational $`t`$ with all the limits above. Choose the anchor uniformly among the $`N`$ points and count other points at positive scaled distances in finitely many disjoint bounded half-open intervals $`J_1,\ldots,J_l\subset(0,\infty)`$. These are clockwise distances on the circle multiplied by $`N`$, which agree with the signed convention on these intervals for large $`N`$. Write $`Y_i`$ for the counts.

For every choice of nonnegative integers $`d_i`$ the mixed falling factorial moment of orders $`d_i`$ tends to $`\prod_i|J_i|^{d_i}`$. Indeed, repeat $`J_i`$ in $`d_i`$ slots of the correlation, with the all-zero case immediate. The count vectors are tight by the first moments. Any subsequential limit has the same indicated moments by uniform integrability, using the bounds for all higher moments of the total count. For such a limit $`Y`$ expand the product of $`(1+u_i)^{Y_i}`$ by the binomial theorem. For nonnegative $`u_i`$ the expectation of the expansion equals $`\exp(\sum_i |J_i|u_i)`$ by the factorial moments. Thus the expansion is absolutely integrable also for signed $`u_i`$, giving the probability generating function of independent Poisson variables. This identifies the unique limit.

In particular the first $`d`$ positive scaled arrival distances converge jointly to those of a unit rate Poisson process. For any positive thresholds, the events that the corresponding arrivals occur by these thresholds are given by lower bounds on the cumulative counts up to those positions. One can partition at all the thresholds and use the preceding convergence on integer vectors. Taking successive differences gives independent exponential gaps of mean one. Indeed the first $`d`$ arrival times of this process have joint density $`e^{-u_d}`$ on $`0<u_1<\cdots<u_d`$, by the independent Poisson counts. Subtracting consecutive times starting at zero factors this density. The uniform choice of anchor gives exactly the empirical distribution in condition 6.
