# Nearly cubic additive energy beyond the four-thirds height exponent

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

For at most $`N`$ distinct positive integer speeds $`V`$, all starting at zero, put

```math
\begin{aligned}
  p_N(V)&=\Pr_{t\in\mathbb R/\mathbb Z}
    (\|vt\|>1/N\text{ for every }v\in V),\\
  E(V)&=\#\{(a,b,c,d)\in V^4:a+b=c+d\}.
\end{aligned}
```

Here time is uniform and $`\|\cdot\|`$ is distance to the nearest integer.

**Theorem.** There is an absolute $`\Delta>0`$ such that for every $`\kappa>0`$ there are $`\delta>0`$ and $`P_0`$ with

```math
P_0\le P\le N^{1/(3-\Delta)},\qquad
V\subset[1,NP],\qquad p_N(V)<\delta
  \quad\Longrightarrow\quad E(V)>N^3P^{-\kappa}.
```

In particular for some absolute $`\xi>0`$,

```math
\max V/\gcd V\le N^{4/3+\xi},\qquad p_N(V)\to0
  \quad\Longrightarrow\quad E(V)=N^{3-o(1)}.
```

Indeed take $`\xi=1/(3-\Delta)-1/3`$, divide by the common factor and use $`P=N^{1/(3-\Delta)}`$ with every fixed $`\kappa>0`$. Division preserves both quantities by cancellation and uniformity under multiplication of time. Also $`E(V)\le N^3`$.

The [earlier theorem](../four-thirds/README.md) applies below exponent $`4/3`$. The result here includes that endpoint and a fixed interval above it. The gain is qualitative. We give no practical value for $`\Delta`$. A positive constant lower bound on $`E(V)/N^3`$, arbitrary polynomial heights, and the Lonely Runner Conjecture remain open in this argument.

## 1. Proof of the theorem

Fix the absolute prime intervals and $`\Delta`$ of [the capped lower bound §3](cap.md#3-choice-of-windows). If the assertion fails for a fixed $`\kappa`$, taking $`P_0\to\infty`$ and $`\delta\to0`$ gives a sequence with $`P\to\infty`$, $`p_N(V)\to0`$ and $`E(V)\le N^3 P^{-\kappa}`$. Decrease $`\kappa`$ below $`.01`$ if necessary. We may assume $`N\le P^4`$ by the earlier theorem.

At each rational center keep the slowest interval, called the winner. Let $`X`$ be the number of winning hits at a uniform time on the pruned list, $`M=\mathbb E X`$. The [two-displacement argument](../short-relations/moments.md#4-two-displacements) forces an excess over $`M^3`$ in a triple count assigning at most eight units to each ordered pair of winners. We can therefore weight the determinant coordinate opposite such a pair by the number of its prime factors in a chosen window, normalized by the expected number. Large deviations cost little by the second moment of the prime count over the possible pair displacements. Where the displacement range is short, an arithmetic progression restriction is already available.

Specifically, [Cap (4)](cap.md#4-the-loss-on-winners) gives a lower bound $`M^3+.011-o(1)`$ for the weighted count of admissible winning triples. [Transfer (1)](transfer.md) gives an upper bound $`M^3+o(1)`$ for the very same count. This proves the assertion. We have used a selected weighted moment throughout. A full asymptotic for the unweighted raw third moment at these heights would be a stronger conclusion.

## 2. Organization of the upper bound

[Transfer](transfer.md) expands a nonnegative majorant of the winning mark into divisibility conditions. Their divisors are small enough to preserve all the prime tests. The [exact determinant formula](../speed-energy/README.md#2-an-exact-triple-identity) turns the count into a sum on an integral plane and then a circle integral of three multiplier sums. The continuous term is the corresponding real plane integral. Here is how the other chapters control that approximation.

* [The graph for prime multiples](prime.md) uses prime changes of angle to find a sparse family of rational approximations. Its alternative is a single prime witnessing the level. [The individual estimate](single.md) treats this at a shorter multiplier scale with the same physical height.
* [Operator estimates](operator.md) and [localization](localization.md) treat multipliers with a prime in a chosen range. [The projected cubic](projected.md) applies the estimates on the rational families. In particular it controls loss of separation on the physical side. [Signed tests](signed.md) allows a second window carrying random signs. [Decomposition](decomposition.md) gives a central part, a part with a cubic saving, and explicit short pieces.
* With one central term, [matching exact conductors](mixed.md) forces a shared divisor incompatible with the coprimality test. For three residual terms, [the sector estimates](alignment.md) isolate a possible diagonal. [The prime subtraction](diagonal.md) cancels it. This subtraction is implemented in the circle integral by averaging products of signs. Its physical cost is bounded independently in [Common](common.md).
* [A short opposite pair](short.md) replaces a prime test by a fixed divisor where required. With at least two central terms, [summation over the reduced numerators](central.md) leaves the real integral up to power savings and a controlled exception on rare label pairs. [Transfer §3](transfer.md#3-linear-restrictions) specifies when to restore the exact tuple conditions so the latter error is charged only where the pair is actually rare.

The notation $`\lesssim`$ permits subpower factors in the current large scale. All exponent gains are fixed after the relevant parameters are chosen. Auxiliary cutoffs such as the real smoothing exponent may depend on $`\kappa`$.

## 3. Finite checks

Run with Python 3.10 or later, standard library only, with assertions enabled.
```sh
python3 -IB check_prime.py
python3 -IB check_single.py
python3 -IB check_operator.py
python3 -IB check_winners.py
```

[The graph checker](check_prime.py) tests inverse branches, overlapping assignments and exponent margins. [The individual checker](check_single.py) tests exact divisors, projected lifts and path exponents. [The operator checker](check_operator.py) uses cyclotomic polynomial division for 25,585 projections, checks both prime-power cases of the subtraction, and tests the sign average and 303,525 exact progression conditions. [The winner checker](check_winners.py) compares direct interval integration with the rescaled determinant formula after expanding truncated masks on 1,544 label triples. Its toy tests use positive weights detecting divisibility by fixed small primes. They include 14 time cells on which the load cap is active. These checks concern finite identities and examples. The limiting estimates require the written proofs.
