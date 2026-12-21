# Transporting a selected partner

[Overview](README.md) · [Probability weights](vectors.md)

Use the [selected pairs](other.md) with positive real gap. Each root is the earlier point. The selected status is preserved by any change of scale retaining both points and carrying every chosen primitive vector to a primitive vector of the new lattice. Indeed the [alignment tests](../prime-joinings/README.md#3-the-joint-law) on its direction can change at only finitely many primes in a fixed rational change.

## 1. A family of averages

Fix the preliminary data of [Vectors §1](vectors.md#1-working-at-fixed-class-intensities) and an integer $`D\ge1`$. Average the probability laws $`P_{\beta,pD}`$ as follows. Choose $`0<\sigma<1/4`$, and define disjoint prime blocks

```math
Q_j=\{p:2^j\le p\le(1+\sigma)2^j,\ p\text{ prime}\}.
```

Start at a fixed $`j_0`$ large enough to exclude all primes of $`D`$. Write

```math
\mathcal P_J=\bigcup_{j_0\le j\le J}Q_j,\qquad
H_J=\sum_{p\in\mathcal P_J}\frac1p,\qquad
H_j^*=\sum_{p\in Q_j}\frac1p.
```

For fixed $`\sigma`$, $`H_j^*\sim\log(1+\sigma)/(j\log 2)`$ by the prime number theorem and partial summation, so $`H_J\to\infty`$. Increase $`j_0`$ if necessary so all blocks are nonempty. Choose $`p`$ with probability $`1/(p H_J)`$ on $`\mathcal P_J`$, and independently take $`\log\beta`$ uniformly on $`[2\log\epsilon,\log\epsilon]`$. Write $`\mathbb P_{D,\epsilon,\sigma,J}`$ for this average law, with the corresponding root probability as in [Vectors §4](vectors.md#4-comparing-two-primes).

## 2. The matching test

Fix a bounded interval of positive gaps. The root probability that there is a selected partner in this interval with **different** residue modulo the sampled $`p`$ tends to zero as $`J\to\infty`$, at fixed $`D,\epsilon,\sigma`$. This uses the same prime-count cutoff as [the simultaneous contact estimate](../prime-total/average.md#2-the-pair-estimate). We give the details since we use counts of all tuples with extra congruences.
For $`x\in K`$ write $`\omega_J(x)=\sum_{p\in\mathcal P_J}1_{\{x\in pK\}}`$. We may impose

```math
\omega_J(\lambda_i(w_i))\le2H_J
  \quad(1\le i\le b) \tag{9}
```

at a vanishing cost in root probability. In fact the root observation of these vectors has exactly the same distribution as under the lattice weighting alone, by [the first intensity identity](vectors.md#2-the-probability-weights). For each fixed sampled prime $`p`$ the test at $`p`$ holds automatically, while all other tests in the count are independent with probabilities $`d_{r_i}(\ell)\le1/\ell`$ at primes $`\ell\ne p`$ by primitive unfolding. Chebyshev gives failure probability $`O_b(1/H_J)`$.

On the original pair measure up to a fixed real gap, almost surely

```math
\frac{\omega_J(a)}{H_J}\to1,\qquad
  \frac{\omega_J(\lambda_i(v))}{H_J}\to1
```

for the finite displacement $`a`$ and every primitive vector $`v`$ in each lattice. The first statement uses Haar finite differences. The second holds before weighting by pairs by enumerating the lattice vectors given each real lattice, using independent prime probabilities $`d_{r_i}(\ell)=1/\ell+O(\ell^{-2})`$. Both convergence arguments use variance $`O(H_J)`$, Chebyshev at the first crossings of the squares by $`H_J`$, Borel–Cantelli and monotonicity. Weighting by pairs on bounded windows preserves the lattice null sets. Consequently at almost every pair with aligned direction $`v`$ in factor $`i`$ we have

```math
\sum_{p\in\mathcal P_J}
1_{\{p\mid\lambda_i(v),\ p\nmid a\}}=o(H_J), \tag{10}
```

since all but finitely many primes of $`a`$ also divide $`\lambda_i(v)`$ by [the lattice theorem](../prime-joinings/README.md#3-the-joint-law).
After inserting (9), count all such pairs, disintegrating the unweighted pair measure as in [the other-pair estimate](other.md#4-pair-domination). For a pair whose alignment is in factor $`i`$, all the other factors contribute their full normalizations as an upper bound. In factor $`i`$ the selected vector must be the prescribed $`v`$. Since $`M_i(\beta,pD)^{-1}\ll_{D,\epsilon,r_i}p`$ over our widths, the remaining averaged contribution per unit pair mass is bounded by a fixed constant times

```math
\frac{1_{\{\omega_J(\lambda_i(v))\le2H_J\}}}{H_J}
\sum_{p\in\mathcal P_J}1_{\{p\mid\lambda_i(v),\ p\nmid a\}}.
```

This is at most two before the constant and tends to zero by (10). Dominated convergence on the bounded-gap pair measure and division by $`c`$ prove the assertion.

## 3. A change of distance

At a complement root use the set $`S`$ of base-two logarithms of the positive real distances to all its selected partners. For a continuous compactly supported $`f:\mathbb R\to[0,1]`$, put

```math
U_f=\sup_{x\in S} f(x)
```

with empty supremum zero. Then

```math
\limsup_{\epsilon\downarrow0}
  \limsup_{\sigma\downarrow0}\limsup_{J\to\infty}
\big|\mathbb E^{\mathrm{root}}_{D,\epsilon,\sigma,J} U_f
  -\mathbb E^{\mathrm{root}}_{D,\epsilon,\sigma,J}
U_{f(\cdot+1)}\big|=0. \tag{11}
```

To see this, if $`p`$ was sampled in block $`Q_j`$, choose $`q`$ in $`Q_{j+1}`$ with probabilities proportional to $`1/q`$. Then $`|\log_2(q/p)-1|\ll\sigma`$. Realize $`U_f`$ by choosing one partner giving the maximum if it is positive, breaking ties by the earliest time. There are only finitely many positive candidates by local finiteness.
Discard the score when the chosen partner fails the test of §2, or when a hidden marking of the tuple has no unit at $`q`$. These changes cost $`o(1)`$ in the averaged root expectation as $`J\to\infty`$ by §2 and (4) of [the tuple comparison](vectors.md#4-comparing-two-primes). For the remaining roots, whenever the score is positive, the partner survives the comparison (6) there, with log distance increased by $`\log_2(q/p)`$. The target score $`U_{f(\cdot-1)}`$ is therefore at least the source score up to the modulus of continuity of $`f`$ at $`O(\sigma)`$. One can subtract this error from the source score, truncating at zero. The factor in (5) there gives a further $`o(1)`$ error on averaging at fixed $`\sigma,\epsilon`$.

The target law now has width $`q\beta/p`$ and test integer $`qD`$. Returning the log width to its original uniform interval costs $`O(1/\log(1/\epsilon))`$ in total variation, uniformly in these ratios. The law of $`q`$ differs in total variation by $`o(1)`$ from that of $`p`$ as $`J\to\infty`$ for fixed $`\sigma`$. Indeed the conditional laws inside blocks are unchanged, while consecutive reciprocal sums $`H_j^*`$ have ratio tending to one. The two end blocks have vanishing weight. This proves the desired upper comparison to $`U_{f(\cdot-1)}`$. Using the previous block instead, discarding the first block, gives the upper comparison to $`U_{f(\cdot+1)}`$. Combining the comparisons for translates of $`f`$ proves (11).
