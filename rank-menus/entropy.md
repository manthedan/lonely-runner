# Keeping the conditional information after restrictions

[Main results and proof index](README.md)

Suppose Theorem 1 fails. Restrict to a family admitting (2) of total weight $`\gg N^2`$, fixing one eligible assignment per record. We work throughout along a sequence with $`N\to\infty`$. Write

```math
S/2\le\log h\le S,\qquad H=e^S,\qquad B=\log S
```

for a band with $`S`$ a power of two, $`S\le2C\log N`$ and $`\log N\le S^{2000}`$. Choose such a band carrying at least $`N^2 B^{-2}`$ weight, possible since the sum of $`B^{-2}`$ over powers of two above any growing threshold tends to zero.

## 1. Admissible divisors

As in [the arithmetic of the slope path](../slope-path/arithmetic.md#2-weighted-triples), call an integer through $`H`$ admissible if its part on primes up to $`P=\exp((\log S)^2)`$ is at most $`\exp(\sqrt S)`$. We may insist that all $`C_i`$ are admissible. At a fixed pair (1) bounds the deleted weight by

```math
e^{-\sigma\sqrt S}\prod_{p\le P}(1-p^{-1+\sigma})^{-1},
  \qquad \sigma=(\log S)^{-2}.
```

This decays faster than any inverse power of $`S`$ by the reciprocal prime bound, since $`p^\sigma\le e`$. Every nonzero integer of polynomial size in $`N`$ has at most $`H^{o(1)}`$ admissible divisors. The small prime part costs at most $`\exp(\sqrt S)`$ possibilities. The rest uses at most $`S/(\log S)^2`$ factors with repetition chosen from $`O(\log N)=O(S^{2000})`$ primes.

## 2. A conditional entropy estimate

Use $`\eta=10^{-6}`$ and write $`u=(u_1,u_2,u_3)`$. On a subfamily of admissible records of mass at least $`N^2 B^{-600}`$, use probability proportional to the weights. We have

```math
\sum_{\{j,k\}} \mathcal H(u\mid x_j,x_k)
  \le (1-\eta/2)\mathbb E\sum_i\log u_i+o(S), \tag{4}
```

where $`\mathcal H`$ denotes entropy with natural logarithms.

This is [the slope path entropy estimate, §§1–2](../slope-path/entropy.md#1-prime-supports). Here are the details checking its use without a progression, with several relations per triple and with $`H`$ allowed to grow polynomially in $`N`$.

* Its prime set $`\mathcal P`$ uses primes dividing at least $`N/S^{2500}`$ labels in any role. The labels here have $`O_C(S^{2000})`$ prime divisors by the lower bound on $`S`$. Thus $`|\mathcal P|\le S^{5000}`$ eventually. Pairs sharing a prime outside $`\mathcal P`$ cost $`O_C(N^2 S^{-500})`$ weight by fixing one label and using the pair cap. The remaining $`u_i`$ are supported on $`\mathcal P`$, with the exact valuation formula there.
* For every pair the weight at each opposite slope $`a_j/a_k`$ is summed over **records**. The split at $`S^{-10000}`$ and the two deletions in that argument apply by the two bounds in (1). In particular the second deletion uses at most $`S^{10000}`$ heavy slopes per pair and the bound at a single slope with $`d\mid a_i`$. The loss in §1 above is smaller than all needed powers of $`B^{-1}`$. After fixing a common light-slope pattern the weight is still at least $`N^2 B^{-4}`$ for large $`S`$.

* The [partition and valuation argument](../rescaled-triples/entropy.md#4-partitioning-the-labels-in-the-remaining-cases) uses weighted cuts and conditional draws at fixed pairs. These draw records here. The determinant comparing two coefficient slopes at one pair is a nonzero integer when the slopes differ, with log absolute value at most $`2S+\log 2`$, whether or not the two draws have the same third label. Its valuation bound uses the two scalar equations. The probability of equal slopes in an indicated light position is at most $`B^{600}S^{-10000}`$ in the retained block. As in the cited estimate only primes through $`H`$ are needed, giving total equal-slope error $`O(B^{600}S^{-10000} S^{5000} S)=o(1)`$. Thus the same median bound and encoding give (4), dropping the restriction to the light positions in its nonnegative right side. The cases with at most one light position use just the specified slopes and the reciprocal-weight encoding there.
* These steps use the polynomial label bound and $`\log N\le S^{2000}`$. The subpower height and progression hypotheses of the slope path theorem enter separate determinant arguments that are not used here.

## 3. Pointwise cost on a positive portion

Let $`p_{jk}(u\mid x_j,x_k)`$ denote the three posterior laws in (4), and put

```math
Q=\sum_{\{j,k\}}-\log p_{jk}(u\mid x_j,x_k).
```

On the support of this law every term is finite. Since $`u_i\le h`$, (4) implies

```math
\mathbb E(3\log h-Q)\ge(3\eta/2)\mathbb E\log h-o(S)
  \ge 3\eta S/4-o(S).
```

The quantity inside that expectation is at most $`3S`$. Thus a fixed positive fraction of the weight satisfies

```math
Q\le 3\log h-\eta S/3. \tag{5}
```

Keep these records. Their weight is at least $`N^2 H^{-o(1)}`$. On **any** further restriction of positive mass use primes on the entropy and expectation symbols for its renormalized weighted law. Nonnegativity of relative entropy against the original conditional laws gives

```math
\sum_{\{j,k\}}\mathcal H'(u\mid x_j,x_k)
  \le \mathbb E' Q\le3\mathbb E'\log h-\eta S/3. \tag{6}
```

In particular we need not repeat the valuation argument after the graph restrictions that follow.
