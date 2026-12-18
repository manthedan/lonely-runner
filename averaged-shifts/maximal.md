# Simultaneous approximation of short averages

[Main results and proof index](README.md)

## 1. A maximal version

For a test as in [Theorem A](README.md#1-the-averaged-shift-theorem) and $`H>0`$ write

```math
U_H F_N(t)=\frac1H\int_0^H F_N(t+r)\,dr.
```

We also allow the opposite orientation $`t-r`$. A bounded sequence will be called approximable if, to each fixed accuracy on a further subsequence of every subsequence, it is approximable in $`L^2`$ by tests at the original time. The accuracy criterion is (1) there with the bounded sequence in place of $`P_NF_N`$.

**Proposition.** Suppose $`F_N`$ is approximable, with $`|F_N|\le1`$. For every $`\epsilon>0`$, after extraction from any subsequence, one can partition $`H>0`$ into a bounded number of intervals, with endpoints allowed to vary with $`N`$, and assign to each interval an original-time test $`G_{i,N}`$ bounded by one, so that

```math
\limsup_N
  \left\|\sup_{H>0}|U_H F_N-G_{i(H),N}|\right\|_2
  <\epsilon. \tag{1}
```

Here $`i(H)`$ is the index of the interval containing $`H`$.

**Proof.** We give the argument for the positive orientation. The operators are on the time circle of length $`N!`$, and the one-sided maximal operator has an absolute $`L^2`$ bound independent of the period, by dilation and the Hardy–Littlewood maximal theorem. Averages longer than the period are bounded by twice the mean absolute value. Thus it suffices to prove the claim for the compact continuous chart tests in [the reduction](reduction.md#1-scales-and-moving-frames) and finite linear combinations. When necessary use a fixed finite uniform bound on such an approximation, truncating the final output to the unit disk. For a real input in $`[0,1]`$ one can truncate to that interval.

Use induction on the number of offsets plus the number of factors. The empty case is constant. For a nonempty system put

```math
\sigma_N=\max_i N(|a_i|+|h_i|),
```

using the norm of the physical linear form. The argument for [the shorter average](reduction.md#2-cancellation-on-a-moving-line) at normalization $`\sigma_N`$ gives the following. Given $`\rho>0`$, after extraction there exist a fixed $`T>0`$ and a test $`D_N`$ on a strictly smaller system with

```math
\limsup_N\|U_{T/\sigma_N}F_N-D_N\|_2<\rho.
```

Indeed take $`b_N=1`$ in that argument. The physical coefficient norm tends to infinity since $`a_i`$ takes a nonzero integer value on some shrinking basis vector. For $`H\ge A T/\sigma_N`$ with fixed $`A>1`$,

```math
\left|U_H F_N-U_H D_N\right|
  \le 2\|F_N\|_\infty/A+
  U_H\big|U_{T/\sigma_N}F_N-D_N\big|.
```

Thus the supremum of the error on this range has upper limiting $`L^2`$ norm $`O(\rho+\sup_N\|F_N\|_\infty/A)`$. Induction on $`D_N`$ handles the entire large range.

For $`0<H\le A T/\sigma_N`$, write $`l=\sigma_N H`$. The averages are now continuous functions of the original observation and $`l\in[0,A T]`$, including $`l=0`$ by continuity. Indeed they integrate the test under the normalized shears up to time $`l`$. The normalized rows can be assumed to converge, as in the shorter average. On a compact set of original observations of arbitrarily large probability these functions converge uniformly to the limiting continuous readings, jointly for all $`l`$. This follows by continuity of the action on compacta, since the sheared observations of this compact set over the fixed time interval remain in a common compact set. A fixed sufficiently fine partition of $`[0,A T]`$ and one limiting reading per interval therefore suffice to control the supremum error. First take the initial approximation sufficiently close, then $`\rho`$ small and $`A`$ large and finally use the induction and the compact partition with arbitrarily small errors. The reversed orientation uses the negatives of the normalized rows. This proves the proposition.

## 2. Consequences

Finite products of approximable sequences are approximable. So is

```math
\int F_N(t+r)\,d\nu_N(r) \tag{2}
```

when $`\nu_N`$ is a mixture of uniform probabilities on intervals $`[0,H]`$ or $`[-H,0]`$, allowing an atom at zero. Indeed apply (1) and use the masses of the finitely many bins as coefficients, extracting their limits. Boundedness makes coefficient changes harmless. In particular this works for any integrable probability density nonincreasing away from zero on each side. Write it as a mixture by its superlevel sets on each half-line. One may restrict such a density to an interval of displacements **without renormalizing**. This follows by subtracting the readings for restrictions to shorter intervals next to zero, which are multiples of readings of the original kind. These assertions allow varying densities and endpoints and bounded nonnegative measures in place of probabilities.

The first moment in [the outside formula](application.md#1-average-first-and-second-moments) thus has the following consequence. For any two approximable bounded sequences $`A_N,B_N`$ and the single count $`X_N`$ there,

```math
\mathbb E X_N B_N U_H A_N
  =(\mathbb E X_N)\,\mathbb E B_N U_H A_N+o(1)
```

for every sequence $`H>0`$, with $`\mathbb E B_N U_H A_N`$ denoting the integral of the product. In fact $`B_N U_H A_N`$ is approximable and we have the uniform second moment of $`X_N`$. Deterministic row multipliers in $`[0,1]`$ are also allowed, by integration of their superlevel sets and the uniform choice of intervals. For each such superlevel use empty intervals on the excluded labels. Equivalently extract a proposed sequence of failures before applying the first moment to the bounded tests.

In particular [averaging at moving ends](../grid-span/averages.md#1-the-averaging-formula), equation (1) there, holds with $`A=A_N`$, $`B=B_N`$ and any $`W`$ meeting the outside hypotheses. Indeed (1) above gives the simultaneous approximation needed in [that proof](../grid-span/averages.md#3-applying-the-first-moment). One can choose actual representative lengths as there, paying at most twice the supremum error by the triangle inequality, and apply the formula just established. The rest of the calculation uses only the Lipschitz bounds on the endpoints, finite partitions and the uniform second moment. All formulas remain valid on the longer time circle by periodizing the centers. For tests on the unit circle this yields exactly the original normalization.
