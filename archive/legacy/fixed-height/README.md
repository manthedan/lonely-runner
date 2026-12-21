# One polynomial height suffices for almost covers

**AI-assisted preprint for independent review, 17 December 2026.** If the bad intervals of a list of $`N`$ integer speeds almost cover the circle at radius $`1/N`$, then some sublist still almost covers after discarding all but polynomially bounded speeds up to a common factor. A **single absolute exponent** works while the uncovered fraction tends to zero. The main ingredient is a transfer theorem for any majority of multiples, even without height bounds.

Write

```math
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}(\|vt\|>1/N\text{ for every }v\in V)
```

for uniform time $`t`$, where the norm means distance to the nearest integer. Use the original $`N`$ on every sublist. The sets $`V=V_N`$ consist of at most $`N`$ distinct positive integers. An almost cover has $`p_N(V)\to0`$ along a sequence $`N\to\infty`$.

**Theorem 1.** There is an absolute $`C<\infty`$ such that every almost cover has sublists $`U=U_N`$ with

```math
p_N(U)\longrightarrow0,\qquad
  \frac{\max U}{\gcd U}\le N^C.
```

In particular to show that for a fixed $`\delta>0`$ the avoidance fraction is bounded away from zero whenever $`|V|\le (1-\delta)N`$, it suffices to prove it at this one polynomial height. Indeed the same cardinality restriction holds for the extracted sublist and removing its common factor preserves the avoidance fraction. The reduction also applies to other restrictions inherited by sublists and normalization.

The input [Polynomial height, Theorem 1](../polynomial-height/README.md) gives a sublist of more than $`0.51N`$ speeds of height $`N^{C(\eta)}`$ with avoidance below $`\eta`$, for each fixed $`\eta>0`$. Here we need that result just once at a fixed tolerance. The new work transfers almost coverage from the original list while keeping the exponent bounded. We do not give an effective exponent, control every speed in a minimal counterexample, or prove the conjectured clearance.

**Theorem 2.** Fix $`\epsilon>0`$. Suppose $`p_N(V)\to0`$ and $`U_*\subset V`$ is any set of at least $`(1/2+\epsilon)N`$ speeds. Suppose $`g\ge1`$ divides every speed of $`U_*`$ and put $`B=\max U_*`$. The set

```math
U=\{v\in V:v\le R_N B,\ (g/D_N)\mid v\}
```

still has $`p_N(U)\to0`$ with a prescribed divisor $`D_N=D_N(g)\mid g`$ satisfying

```math
\log D_N\le2\log N\exp(-\sqrt{\log\log N}).
```

Here $`R_N\to\infty`$ can be prescribed arbitrarily slowly. The divisor is independent of both the list and the majority margin. With $`L=\log N`$, $`R=\log L`$, take

```math
P=L\exp(-\sqrt R)/R^3,\qquad
D_N(g)=\gcd\left(g,\prod_{\substack{p<P\\p\text{ prime}}}p^{\lfloor 2R^3/\log p\rfloor}\right).
```

We use the displayed bounds only for sufficiently large $`N`$.

**Theorem 1 follows.** Apply the earlier polynomial height theorem with, for example, $`\eta=1/10`$ and fix the resulting exponent $`C_0`$. Use Theorem 2 with the resulting $`U_*`$, $`\epsilon=1/100`$, $`g=\gcd U_*`$ and $`R_N=\log N`$. Then $`\max U/\gcd U\le D_N R_N N^{C_0}\le N^{C_0+1}`$ for all large $`N`$.

**Quantitative version.** Keep the data of Theorem 2 without assuming almost coverage. Write $`s=p_N(U)`$, $`\beta=2|V\setminus U_*|/N`$. Then

```math
p_N(V)\ge s\min\{1-\beta,\exp(-\beta/s)\}-o(1), \tag{1}
```

using zero at $`s=0`$. In particular avoidance bounded away from zero on the cut sublist forces avoidance bounded away from zero on the full list, uniformly when the majority margin is fixed.

**Theorem 3.** For each fixed majority margin we can impose all the divisibility conditions **simultaneously**. In particular, put $`m=\lfloor0.51N\rfloor+1`$, take $`B`$ to be the $`m`$-th smallest speed and $`g`$ the least common multiple of all integers dividing at least $`m`$ speeds. With these choices and $`R_N=\log N`$, the set $`U`$ of Theorem 2 still almost covers and has polynomial normalized height. This gives an explicit rule for extracting the sublist without knowing the absolute exponent.

## Proofs

1. [Cutting off large speeds](scales.md) proves that $`V\cap[1,R_N B]`$ still almost covers. This step just needs a numerical majority at speeds at most $`B`$. It uses an estimate of Koukoulopoulos, Maynard and Yang for the variance of reduced-fraction counts.
2. [Keeping a common divisor](fibers.md) proves the transfer of almost coverage to multiples of $`g/D_N`$. Apply that statement to the cut list from step 1, which still contains $`U_*`$. This proves Theorem 2. The [last section](fibers.md#5-quantitative-transfer) gives (1).
3. [Simultaneous divisibility](simultaneous.md) proves Theorem 3. We order the prime powers at random and count how often the first failed condition can change as the allowed divisibility loss increases.

For the second step, after a small change of the divisor, condition on $`x=(g/D)t`$ modulo one for a working divisor $`D`$ of $`D_N(g)`$. Each outside speed gives congruences on the indices of the possible lifts. Group the congruences by the reduced fraction in $`x`$ around which they occur. At centers of small total weight the sum of the conditional probabilities concentrates below one. Only finitely many centers can have large weight at a typical $`x`$ for a fixed cutoff. We can avoid all their congruences simultaneously, with little relative increase in each of the remaining probabilities. The key for a speed with very large denominator is to expose just enough complete prime powers to see a fine grid of phases.

The [extraction algorithm](extract.py) uses gcd and lcm comparisons without factoring the speeds. The [finite checks](check.py) illustrate these steps. They do not verify asymptotic or external theorems.
