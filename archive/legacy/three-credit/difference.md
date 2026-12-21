# The difference between two elections

[Main results and proof index](README.md)

## 1. Another budget

Return to the [three-direction setting](README.md#1-one-winning-direction), with $`U=\bigcup_i U_i`$. For a sublist $`S\subseteq V`$ put

```math
J(V,S)=M(V)-M(S).
```

Thus at each center we charge only the extra width beyond the interval elected in $`S`$. Always

```math
0\le J(V,S)\le M_V(V\setminus S).
```

**Theorem.** For every $`\epsilon>0`$ there is a $`\delta>0`$ such that with

```math
J(V,U)\le1+\delta
```

in place of the last inequality in (A), there are an almost-covering $`W\subseteq V`$ and a given index $`i`$ such that eventually

```math
J(W,W\cap U_i)\le1+\epsilon,\qquad
M(W)-M_V(W)=o(1).
```

In particular (C) holds for an absolute positive allowance. In the [fixed-grid result](README.md#4-a-fixed-grid) one may use $`J(V,\bigcup_i U_{r_i}(\theta,\rho))\le1+\delta`$ as the admission test, with the lower bound at the nearest point then reading

```math
M_V(U_r(\theta,\rho))\ge\lambda,\qquad
|U_r(\theta,\rho)|\ge\lambda N/2.
```

Here the new positive constant $`\lambda`$ is absolute.

## 2. Changes to the argument

We use the same induction on the number of directions. For zero directions the occupancy bound applies and for one take $`W=V`$. The [height reduction](../weighted-returns/normalization.md#2-cost-of-repeating-the-election) gives the needed uniformity for this budget as well. Indeed if $`V'`$ is the kept list before division, then uniformly for $`S\subseteq V`$,

```math
J(V',V'\cap S)\le J(V,S)+o(1).
```

At a center with a winner in $`V'`$, any increase is bounded by the shorter of the winning length in $`V'`$ and the winning length in $`S`$, and can be positive only if the latter winner was removed. The cited bound permits just this choice of one removed competitor at each such center. At other centers the new contribution is zero. Integer division preserves both separate lengths in aggregate. The argument transferring $`M(W)-M_V(W)`$ is unchanged.

Deleting a speed from a core while keeping it in $`V`$ increases the budget by at most $`2/N`$. If the cores are trimmed to a total of $`\lfloor N/2\rfloor`$ speeds, the budget is at most $`1+1/N`$ by the count of remaining speeds outside them. Hence the [inductive reductions](README.md#2-reducing-heights) all apply.

In the prepared groups we have

```math
\begin{aligned}
  \int Z+\sum_i\int(R_i-C_i)
  &=M(V_0)+\sum_i M(W_i)-\sum_i M(U_i)\\
  &\le M(V)-M(U)+o(1).
\end{aligned}
```

Indeed $`M(V_0)+\sum_i M(W_i)\le M(V)+o(1)`$ by [the split elections](comparison.md#2-the-winning-lengths), and $`\sum_i M(U_i)\ge M(U)`$ by subadditivity. Each individual difference $`M(W_i)-M(U_i)`$ is nonnegative. Consequently each $`W_i`$ meets the new budget with $`\epsilon`$ in place of $`\delta`$ eventually when $`\delta<\epsilon/2`$. Its re-election discrepancy is still $`o(1)`$. This gives the same group-size bounds in a failed sequence. All inputs of [the limit argument](README.md#3-the-comparison-and-contradiction) now hold, proving the theorem.

In the deductions of (C) and the fixed grid use [simultaneous restrictions for $`J`$](../weighted-returns/README.md#3-simultaneous-restrictions), taking $`\epsilon`$ sufficiently small. Indeed $`J(W,T)\le J(W,W\cap U_i)`$ for any $`T`$ between $`W\cap U_i`$ and $`W`$. Both the divisor and the size condition give such lists. For the nearest grid point use

```math
M(U_{r_i}(\theta,\rho))\ge M(W\cap U_i)
  \ge M(W)-1-\epsilon\ge\tau/2
```

in the [same limiting proof](README.md#4-a-fixed-grid). By [the election lemma](elections.md), this gives an absolute positive lower bound for $`M_V(U_{r_i}(\theta,\rho))`$ as well. Use this lower bound for $`\lambda`$. The reverse inclusion follows as before.

## 3. Shared centers

For the [shared credit rule](../weighted-returns/README.md#1-which-centers-count), $`C_b(V,S)`$ charges the full length at a center only when the least speed giving it in $`S`$ exceeds $`b`$ times the original winner, or there is no such speed in $`S`$. For all $`b\ge1`$,

```math
J(V,S)\le C_b(V,S)+(1-1/b)(M(V)-C_b(V,S))
  \le 2-(2-C_b(V,S))/b.
```

This follows at each uncharged center by retaining at least $`1/b`$ of its original length. Thus for some absolute $`b_0>1`$ and $`\delta_0>0`$ all the grid conclusions of §1 hold with $`C_{b_0}(V,U)\le1+\delta_0`$. For example, given the grid allowance $`0<\delta<1`$, one can take $`\delta_0=\delta/2`$ and $`b_0=(1-\delta/2)/(1-\delta)`$. The same argument gives (C) for some absolute $`b_0>1`$ and $`\delta_0>0`$.
