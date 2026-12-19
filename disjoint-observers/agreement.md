# Agreement on a single winning center

[Main results and proof index](README.md)

We prove [the theorem](README.md#2-the-result). The same observed lists need to satisfy the activity and accuracy bounds simultaneously. We choose them at the end of the proof.

## 1. One certain hit for all observers

Use the process $`R`$ of the low-energy remainder $`W`$ at the scale $`B`$ in [Sparse prediction](../sparse-prediction/support.md#1-parts-and-processes). For the ordinary hit window $`B_*`$ there, write

```math
a_s=A_R(\{s\}\times (B_*)_s).
```

By [the certain-hit proposition](../sparse-prediction/cover.md) choose $`c>0`$ and an integer $`D_0>0`$ so that both the limiting winning mass of $`W`$ and the probability of some $`a_s=1`$ in $`[-D_0,D_0]`$ are greater than $`8c`$. Let $`S`$ be the first such time there, with fallback $`D_0+1`$. Put $`D=D_0+2`$. On $`\{S\le D_0\}`$, almost surely there is an actual ordinary root giving a hit at $`S`$.

Fix the parameters of the theorem and put $`\zeta=c\epsilon/20`$. Choose a compact positive interval $`J_0=[b_0,b_1]`$ with rational endpoints so that an ordinary witness at $`S`$ has $`x\in J_0`$ except for probability less than $`\zeta`$ on the issue event, measured unconditionally. This follows by exhaustion. Choose an integer $`D_1>D+L`$.

Assign each root occurrence independently to one of the $`m`$ observers, with probability $`u(x)`$ of assignment to each, leaving it unassigned with probability $`1-mu(x)`$. Use [the rates (1)](sampling.md#1-the-process-and-the-kernel) with $`\lambda`$ so small that

```math
m\lambda<t/2,\qquad 2m D_1 d_0\lambda<\zeta,\qquad 2m\lambda<\zeta.
```

Each observer separately has exactly the sampled process of [Sampling §1](sampling.md#1-the-process-and-the-kernel). Consequently $`A_R`$ is predictable in **each** observer's own filtration. So is $`S`$, by the predictable cumulative count of the atoms of mass one in this interval as in [the announcement argument](../sparse-prediction/transfer.md#1-announcing-a-certain-hit).

## 2. Finite decisions

Choose $`0<\rho<\min(1,\delta/b_1)`$. In each observer's filtration announce $`S`$ by stopping times strictly below it increasing to it. For a sufficiently late approximation and sufficiently fine rational grid, round the approximation strictly upward, with abstention for outputs beyond $`D_0+1/2`$. Start the shifted time axis at $`-D_0-1`$ and keep offsets in $`[-D,D]`$. As in [Sparse prediction, Transfer §1](../sparse-prediction/transfer.md#1-announcing-a-certain-hit), outside an arbitrarily small error the observer issues exactly on $`\{S\le D_0\}`$ and has $`0<S-q_i<\rho`$ there. The decision at grid value $`q`$ uses only the event that the approximation is strictly below $`q`$, available from the strict past at $`q`$. Approximate each such event by finite histories in that past. Take the total probability of all these errors across the $`m`$ observers less than $`\zeta`$, by the union bound. This works for every fixed $`\rho>0`$.

Use a common speed interval, modulus divisible by $`d_0`$, bins and caps by refinement. Ignore entries of each sampled process whose finite coordinate $`a`$ is in $`d_0^{-1}\widehat{\mathbb Z}`$ and whose time is in $`[-D_1,D_1]`$. By [Sampling (3)](sampling.md#3-a-finite-cost-for-excluding-all-ordinary-speeds), the probability this changes any observer's history is less than $`\zeta`$. In the finite system the test on the entry is exactly $`(d/d_0)\mid r`$. One may split intervals at the fixed endpoints, remove these entries, and discard empty marks. These operations are determined by the binned, capped data after refinement. This realizes the required deletion (A), with a possible enlargement.

The resulting activity probability is greater than $`8c-2\zeta`$. The probability of activity without all observers issuing at offsets within $`(S-\rho,S)`$ with a common ordinary witness from $`J_0`$ is less than $`3\zeta`$ in the limit. In particular, except for that error, the offsets have a common ordinary witness from $`W`$ in $`[-D_0,D_0]`$, with the tested accuracy. These bounds use the sampled processes marginally for approximation and then the union bound. No independence between the $`m`$ decisions is needed.

## 3. Returning to finite lists

At finite $`N`$, assign each speed in $`W`$ independently to at most one observer, with the same probabilities $`u(v/B)`$. On every fixed compact speed interval $`J`$ and fixed denominator $`d`$, successive eligible centers of that speed are spaced by at least

```math
N/(d\max J)
```

in the scaled time coordinate. Thus in the bounded range containing every observation and scoring window, a speed supplies at most one entry for all sufficiently large $`N`$. Conditional on the original finite configuration, assignments to the visible root occurrences are independent, with the required probabilities even at shared centers. This works as well at the larger speed window used for checking winners below.

Grouped convergence on fixed windows now passes the activity and common ordinary witness bounds to the finite lists. For precision one may first restrict the total number of roots to a fixed large bound at small probability cost by the first moment, then use the finite assignment law. Rate discontinuities occur only on dyadic cuts, which carry zero limiting measure by the choice of scale. All time boundaries have zero intensity, including the tested accuracy boundaries at a fixed speed. Thus, averaging over the sublists as well as $`T`$, the activity probability exceeds $`8c-3\zeta`$, and the probability of activity without a common ordinary witness as above is less than $`4\zeta`$ for large $`N`$. The assertion used here asks only for the existence of a common ordinary root, with all issued offsets within $`\rho`$ strictly below its time. The limiting variable $`S`$ is no longer needed.

By [the original winner argument](../sparse-prediction/transfer.md#2-keeping-the-original-election), enlarging the speed interval downwards if needed, the common center has its winning speed in $`W`$ and in this interval except for probability less than $`\zeta`$ for large $`N`$. This argument bounds the probability of any exception in the whole fixed range, uniformly over the decisions. Passing to a smaller speed at the same center only enlarges the permitted time error. The probability that any original winner giving a hit belongs to a sampled sublist is at most

```math
\frac2N\sum_{v\in W}\omega_v\,m u(v/B)\le2m\lambda<\zeta.
```

Finally take $`\alpha=\zeta/2`$. Winners with $`\omega_v<\alpha`$ cost at most $`\zeta`$ in probability. Thus the total probability of activity with failure is less than $`7\zeta`$. We have required a common winning center, including $`|s|\le D`$, throughout the final score.

## 4. Deterministic choices

For deterministic assigned lists write $`p`$ for the probability of activity and $`e`$ for that of activity with failure. The preceding bounds give

```math
\mathbb E_{\mathrm{lists}}(p-e/\epsilon)>8c-3\zeta-7\zeta/\epsilon>7c
```

for all sufficiently large indices. The expected total number assigned is at most $`m\lambda N<tN/2`$, and the variance is at most $`N`$ by independence of assignments across speeds. Thus the probability of assigning more than $`tN`$ speeds tends to zero. The score $`p-e/\epsilon`$ is bounded above by one. Consequently there is a deterministic choice of pairwise disjoint lists within the budget with $`p-e/\epsilon>c`$. This gives both strict inequalities in the theorem.
