# The random lists in the original time variable

[Main results and proof index](README.md)

Use Theorem 2. The $`K`$ possible speeds lie in $`[M,2M]`$, and each distinct pair has $`H(v,w)\ge M/K`$ since its gcd divides the difference. This proves the height claim.

For the additive energy, count solutions of $`x+y=z+u`$ among the offsets. With four distinct entries there are at most $`K^3`$ possible quadruples and each survives with probability at most $`(N/K)^4`$. With any repeated entry, every realized quadruple is determined by a choice of repeated positions and at most two entries, giving $`O(N^2)`$. This proves an expectation $`o(N^3)`$, and Markov gives the assertion in probability.

Let $`J(t)`$ be the count of hits at radius $`1/N`$ among the $`K`$ possible speeds. Its mean for uniform time is $`2K/N`$. Two different hit indicators have covariance $`O((K/M)^2)`$ by the Fourier estimate in [the proof of Theorem 1](leakage.md#1-a-strict-reciprocal-bound). Hence

```math
\operatorname{Var}_t J\le 2K/N+O(K^4/M^2),\qquad
J/(K/N)\longrightarrow 2
```

in probability, since $`K/N\to\infty`$. For $`t`$ fixed the probability of missing every hit in the random subset is

```math
\frac{\binom{K-J(t)}N}{\binom KN}
  =\prod_{i=0}^{N-1}\left(1-\frac{J(t)}{K-i}\right).
```

This tends to $`e^{-2}`$ in probability over $`t`$, by taking logarithms on $`J\le 3K/N`$. Boundedness gives convergence of the mean. For two independent times, the expected number of possible labels hitting both is $`4K/N^2=o(1)`$. Thus the union of their hit sets has size $`(4+o(1))K/N`$ in probability. The same product for this union shows that the second moment of $`p_N(V)`$ tends to $`e^{-4}`$. This proves the claimed concentration and completes Theorem 2.
