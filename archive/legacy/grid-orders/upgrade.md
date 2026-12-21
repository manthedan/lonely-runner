# Transfer with a lower order cutoff

[Main results and proof index](README.md)

Use the [exact divisibility theorem](../high-order/high-transfer.md) for almost covers, keeping all its hypotheses except for the admissibility test. Fix $`\xi>0`$. We claim its conclusions, including simultaneous exact divisibility, when admissibility is replaced by

```math
\boxed{
  r_v\le N\exp(-A_\xi\sqrt{\log N\log\log N}),\qquad
  d_v>N^\xi\max\{N^2/r_v,(N/r_v)^\beta\}
  }\tag{1}
```

with $`\beta=2.7139795787\ldots`$ as before, for a sufficiently large constant $`A_\xi`$.

## 1. The new harmonic estimate

First take polynomially bounded speeds and modulus as in [the earlier estimate](../high-order/harmonics.md#1-counting-hypotheses), now under (1) with a sufficiently large constant $`A_{\xi,C}`$ depending on the order margin and the polynomial height exponent $`C`$. Count the harmonics

```math
av-bw=kg,\qquad 0<|a|,|b|\le KN
```

on the outside list, for

```math
1\le K\le R=\exp\big(\sqrt{\log N/\log\log N}\big).
```

We prove that after discarding $`o(N^2)`$ ordered pairs, the counts $`F(k)`$ satisfy

```math
\sum_{k\ne0}F(k)^2=o(N^4).\tag{2}
```

Partition by pairs of residue classes according to whether the solutions in the multiplier box are all on one line through the origin. Pairs having two independent solutions already satisfy (2) without discarding any labels by [the grid estimate](grid-harmonic.md#3-two-independent-solutions). Ignore pairs having no solutions.

On the collinear pairs take dyadic bands for the two residue multiplicities and for the maximum absolute coefficient in the shortest solution with positive first entry. Write $`m,n,H`$ for the corresponding lower endpoints and $`U=N/m,\ V=N/n,\ T=\max(U,V)`$. For a band write $`B`$ for the number of ordered pairs and $`f(k)`$ for its harmonic counts.

For a sufficiently large $`A_{\xi,C}`$, in each band either

```math
B<N^2/R\quad\text{or}\quad \sum_{k\ne0} f(k)^2<N^4/R.
```

Otherwise for each positive integer $`i`$ take $`A_{\xi,C}=i`$ and a failing band at some arbitrarily large $`N_i`$, making these indices increase. Thus

```math
B\ge N^2/R,\qquad \sum_{k\ne0}f(k)^2\ge N^4/R,\qquad
  \frac{\log T}{\sqrt{\log N\log\log N}}\longrightarrow\infty,
```

the last by the multiplicity limit in (1). Pass to a subsequence where $`\log_N T`$ has a limit. If that limit is zero, these estimates contradict [the small support bound](slow-harmonic.md#1-hypotheses), since the minimum order exceeds $`N^{1+\xi}`$.

If the limit is positive, use the argument of [the earlier estimate, Sections 1 through 4](../high-order/harmonics.md). Indeed

```math
\sum_{k\ne0} f(k)\le 2KN B/H
```

by collinearity. Since $`K\le R=N^{o(1)}`$, the maximum $`f_*`$ over nonzero $`k`$ satisfies $`f_* N/H\ge N^{2-o(1)}`$. We have precisely the bands contradicting its inequality (4). To check the changed hypotheses, the use of $`d_v>N^{2+\xi}`$ for collinearity is replaced by our split at the start. The order reductions there use the unchanged bound $`d_v>N^\xi(N/r_v)^\beta`$, and the new orders $`M`$ after dividing by a factor at most $`KN`$ still exceed $`N^\xi/K`$. The pair counts, bounds on nonzero $`k`$ and coefficient exponents there continue to hold since $`K=N^{o(1)}`$. The two exponent constraints first give

```math
\rho=\sigma=\ell,\qquad
\rho=\lim\log_N m,\quad \sigma=\lim\log_N n,\quad
\ell=1-\lim\log_N H
```

along subsequences. They require no upper bound on $`\rho,\sigma`$ besides one. Since $`\log_N T`$ has positive limit, this common exponent is strictly below one, so the contradiction for repeated classes or for a fixed nonzero determinant applies unchanged.

This proves the dichotomy. The number of bands is $`R^{o(1)}`$, so discard those of the first type and use Cauchy over the others to obtain (2).

## 2. Exact multiples

We indicate all changes to [the transfer proof](../high-order/high-transfer.md). After polynomial normalization and pruning, discard all classes that have shrunk by a factor greater than $`N^{\xi/(2\beta)}`$, as in that proof. This costs $`o(N)`$ labels. The multiplicity bound in (1) is inherited, and both order bounds hold with $`\xi/2`$ in place of $`\xi`$ because $`\beta>1`$. Choose $`A_\xi`$ at least $`A_{\xi/2,C}`$ from Section 1 for the absolute height exponent $`C`$ in polynomial normalization. Then (2) applies. Since $`d_v>N^{1+\xi/2}`$, the single-label errors still sum to $`o(1)`$, and the frequency cutoff $`K_NN`$ for the slowly growing $`K_N`$ is smaller than every order. The conditional pair calculation, departure comparison and the numerical threshold $`55/98`$ are unchanged.

Finally, in [simultaneous divisibility](../high-order/high-transfer.md#4-simultaneous-exact-divisibility), the active least common multiple now increases by a factor greater than $`N^{1+\xi}`$ because it is at least the original additive order of a violating label outside the common exceptional set. Thus the number of steps is still bounded in terms of the absolute polynomial normalization exponent. This proves the asserted extension.
