# Concentration in the column coordinates

[Theorem](README.md) · [Transfer](transfer.md#2-the-exact-transfer) · [Aggregation](aggregate.md)

## 1. Pruning the columns

Keep the notation of (5). Let $`T^*`$ be the number of enclosing columns. We may keep just $`T^*\le P^{1+\tau}`$. For each $`p`$ we may also discard columns $`i\sim p`$ at which more than $`P^\tau`$ columns $`j\sim p`$ have $`c_{pj}=c_{pi}`$. Write $`M_{pi}`$ for the zero-one indicator that $`i\sim p`$ and passes both tests. It is ordinary.

Indeed we have

```math
\mathbb E(T^*)^2\ll P^2,\qquad
\mathbb E\#\{i,j\sim p:c_{pi}=c_{pj}\}\ll P. \tag{6}
```

These are the [column-pair bounds](../phase-filter/transfer.md#2-a-second-moment) at comparable broad width and modulus. For linearly independent columns the full cost before the residue test is $`O(P^2)`$ and matching two uniform numerators against unit speeds costs $`1/p`$. Proportional columns cost $`O(P)`$ even without the test, using $`D\ge3`$. The expected number discarded at each $`p`$ is therefore $`O(P^{1-\tau})`$. By the conditional means from (5) this costs $`O(P^{-\tau}/k)`$ in that equation.

## 2. Vectors for individual hits

Let $`\mathcal A`$ denote the family of subsets of primes in (1). We can assume this family fixed after extraction since $`P`$ is fixed. For $`A\in\mathcal A`$ and a hit $`x`$ of the enclosing second count put

```math
a_x(A)_i=\sum_{\substack{p\in A\\ x\sim p}}
e_p\,\frac Pp\, M_{pi}
  \left(1_{\{u_{px}=c_{pi}\}}-\frac1p\right), \tag{7}
```

where $`|e_p|\le1`$ are arbitrary fixed real numbers. Terms with $`M_{pi}=0`$ are taken as zero. The superscript $`*`$ below indicates the enclosing counts.

**Lemma.** Except on an event of probability at most $`\exp(-P^{2\tau})`$, simultaneously for every $`A\in\mathcal A`$ and all hits in the enclosing second count,

```math
\begin{aligned}
  \|a_x(A)\|_2^2&\le P^{1+9\tau},\\
  |\langle a_x(A),a_y(A)\rangle|&\le \sqrt k\, P^{8\tau}
    \qquad (x\ne y).
\end{aligned} \tag{8}
```

To prove the lemma, condition on $`\mathcal Z`$. In the single-hit intensity we can first fix all membership bits $`x\sim p`$. At the primes where they hold the residues $`u_{px}`$ are independent uniform residues. Indeed for each fixed choice of bits the tests consist of fixed sublists and interval pieces, and at primes with $`p\nmid w_x`$ the mask at $`w_x`$ has period prime to $`p`$. Counting numerator residues gives the assertion by the conditional identities and CRT. For two different hits the same statement holds independently for both vectors under their pair intensity. Their centers differ by the election, and the conditional pair identities apply to all the finitely many residue tests. These statements about intensities do not require any independence of an entire random list of hits.

For fixed $`A`$ and single-hit membership bits, each coordinate in (7) has mean zero, independent summands of magnitude at most one, and variance at most $`k/P\le2`$. The probability of magnitude exceeding $`P^{4\tau}`$ is at most $`2\exp(-cP^{4\tau})`$ by the elementary Bernstein inequality. With at most $`P^{1+\tau}`$ coordinates on the retained frames this gives the first assertion up to the union bound below.
For the second assertion fix both sets of membership bits, then fix the first vector with all coordinates bounded by $`P^{4\tau}`$. In the inner product with the second vector we still have independent centered summands over $`p`$. Each summand is bounded by

```math
P^{4\tau}\left(P^\tau+P^{1+\tau}/p\right)
  \le 2P^{5\tau}.
```

Here we used the pruning of repeated residues. Thus the probability of exceeding $`\sqrt k\,P^{8\tau}`$ in absolute value is at most $`2\exp(-cP^{6\tau})`$ by the bounded-sum inequality.

For both elementary tails one may use $`\Pr(|\sum_i X_i|>t)\le 2\exp(-c t^2/(V+Bt))`$ for independent centered real variables bounded by $`B`$, where $`V`$ is an upper bound for the sum of variances. This follows by bounding the exponential moment at $`s`$ by $`\exp(Cs^2 V)`$ for $`|s|\le1/B`$ by Taylor expansion, then taking $`s`$ of order $`t/(V+Bt)`$ with a sufficiently small constant and both signs. In the second use $`V=4kP^{10\tau}`$ and $`P^{3\tau}\le\sqrt k`$.

Finally the total single and pair intensities are $`O(P)`$ and $`O(P^2)`$. These factors and the at most $`\exp(P^\tau)`$ choices of $`A`$ are absorbed in the claimed exceptional probability, by bounding the expected number of failures. This proves (8).
