# The law on nonzero levels

[Corollary 3 and notation](README.md#2-nonzero-levels-and-marks)

## 1. Excluding bounded height relative to $`N`$

Under the hypotheses of Corollary 3, only $`o_C(N^3)`$ triples have $`h\le CN`$ for any fixed $`C`$. Otherwise Theorem 1 gives one of its two conclusions. For the first, pair sums map to pair sums of speeds, so the sparse list contains $`\gg N`$ speeds with $`O(N)`$ pair sums, violating the energy bound by Cauchy–Schwarz.

For the second, fix $`u`$ in (1). Whenever it is used the common linear form takes a positive integer value $`w`$ on it, since $`w=d v`$. A hit $`\|vt\|\le R/N`$ requires $`w t`$ within $`O(D/N)`$ of an integer divisible by some $`d\asymp D`$ with $`d\mid w`$. These integers form a periodic set modulo $`w`$ of density at most the natural density $`\tau(D)`$ of integers having a divisor in the given range. Its covered time has measure $`O((D/N)\tau(D))`$ by summing intervals, also if the intervals overlap. We have $`\tau(D)\to0`$ by [the multiplication table estimate in Scale Mass §2](../scale-mass/README.md#2-reduction-to-large-reduced-ratios). Summing over $`O(N/D)`$ values of $`u`$ contradicts (3).

A useful sufficient condition for (3) is to retain a fixed positive fraction of the numerators modulo each $`v`$, with a fixed bound on retained multiplicity at each rational center. Indeed the retained count of hits at radius $`R/N`$, $`R>0`$, has first moment bounded below on each positive-density sublist. Its second moment is bounded by the cap at common centers and $`O_R(N^{-2})`$ per ordered pair of labels at distinct centers by [Scale Mass §3](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers). Apply Cauchy–Schwarz.

## 2. Comparing congruences

Fix a triple. Write $`Q=h/N`$, $`\omega=a/h`$, and

```math
F(r)=|\omega|^{-1}\operatorname{area}
\{z\in\prod I_i:\omega\cdot z=-r\}.
```

This has bounded sup norm, variation and support in terms of $`R`$. Indeed choose a coefficient $`\pm1`$ and integrate the corresponding interval indicator over the remaining two variables. This also gives $`\int F=\prod|I_i|`$. The contribution on the left of (4), multiplied by $`N^3`$, is

```math
Q^{-1}\sum_{\ell\ne0}F(\ell/Q)
\mathbb E_\ell\prod_i f_i(n_i). \tag{26}
```

It is $`O_R(1)`$, since nonzero levels in range number $`O_R(Q)`$.

Suppose $`Q\to\infty`$. At level $`\ell`$ the three gcds decompose into independent prime components by CRT. At a prime $`p`$ take Haar coordinates on the $`p`$-adic plane $`a\cdot n=\ell`$. Equivalently draw two free coordinates independently and solve for one with unit coefficient. Compare their three valuations with the valuations of independent Haar variables. Only valuations truncated at exponents in $`v_i`$ are needed. We use total variation, so the estimates apply to arbitrary gcd marks simultaneously.

First replace all prime components above $`y=\lambda^2=(\log Q)^2`$ by their independent models. If at least two coefficients are units modulo $`p`$, each coordinate has Haar marginal. For two coordinates the probability both are divisible by $`p`$ is at most

```math
p^{-2}+p^{-1}\mathbf1_{p\mid\ell}.
```

Indeed the two are independent if the remaining coefficient is a unit. Otherwise both coefficients of the tested coordinates are units, and modulo $`p`$ only one coordinate is free in the pair.

The same expression up to a constant bounds the local total variation. Outside states with at least two positive valuations the distribution is determined by the marginals and those discarded states. Explicitly their total masses bound the errors on singleton supports, hence also on the all-zero vector. When just one coefficient is a unit use instead $`O(p^{-1}+\mathbf1_{p\mid\ell})`$, since the two other coordinates are free and this one is divisible by $`p`$ exactly when $`p\mid\ell`$.

Add the total variation costs and average as in (26). There are $`O_R(Q/p)`$ nonzero levels divisible by $`p`$ in range. The error is therefore

```math
O_R\left(\sum_{p>y}p^{-2}+
  \sum_{\substack{p>y\\p\mid(a_i,a_j)\ \text{for some }
  i\ne j}}\frac1p\right). \tag{27}
```

## 3. Averaging the remaining primes

For each $`p\le y`$ the local law depends only on $`\nu_p(\ell)`$ since multiplication by a unit preserves all gcd valuations. Independently averaging $`\ell`$ with its Haar law at that prime recovers three independent Haar coordinates by the free-coordinate parametrization.

Over nonzero levels in (26) the valuation vectors through $`y`$ have this product law up to $`o_R(1)`$ total mass error, with total mass factor $`\int F`$. Here are details to include the variation in $`F`$. On $`1\le \ell\le T\le C_R Q`$ the vector counts agree with $`T`$ times the product law to $`o_R(Q)`$ in summed absolute errors, uniformly in $`T`$. This is [the small-prime estimate in Scale Mass §3](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers). Indeed the sum over levels of the log of the prime power part through $`y`$ is $`O_R(Q\sum_{p\le y}\log p/(p-1))`$ and the model has the same bound.
The levels where the product exceeds $`Q^{1/4}`$ thus cost $`o_R(Q)`$. At each prescribed product below that cutoff use the two consecutive Bonferroni bounds of orders $`\lfloor\sqrt{\log Q}\rfloor`$ and one larger on the remaining quotient. Per product the rounding error is at most $`(1+y)^{O(\sqrt{\log Q})}=Q^{o(1)}`$, and summed over products the reciprocal-sum remainder is bounded by

```math
O_R\left(Q(1+\log Q)
\sum_{j\ge\lfloor\sqrt{\log Q}\rfloor}
  \frac{(\sum_{p\le y}1/p)^j}{j!}\right)=o_R(Q).
```

This proves the asserted uniformity. Negative levels give the same valuation counts. Partial summation on both sides of zero proves the weighted version.

Thus (26) differs from $`\prod_i(|I_i|\mathbb E_{n_i\bmod v_i}f_i(n_i))`$ by $`o_R(1)`$ plus (27), uniformly as $`Q`$ grows. By §1 we can restrict to $`\lambda\ge L\to\infty`$ sufficiently slowly at a cost $`o(1)`$ after multiplying by $`N^{-3}`$ and summing. Theorem 2 shows that (27) is $`o(1)`$ in measure on the triples with this restriction. Both expressions under comparison are bounded before the $`N^{-3}`$ normalization. Hence even the sum of absolute differences in (4) tends to zero.
