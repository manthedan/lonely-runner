# Grouping all active labels of a rational center

[Main results and proof index](README.md)

## 1. The partition

Take at most $`N`$ positive integer labels $`v\le N^C`$ for fixed $`C`$. Let $`n`$ be uniform modulo $`v`$ in each single-label calculation and define the reduced denominator

```math
D_v(n)=v/(n,v).
```

Write $`P=\lfloor(\log N)^{1-\delta}\rfloor`$, with $`0<\delta\le1/2`$. Fix any positive integer $`K`$ and put

```math
Q=\operatorname{lcm}(1,2,\ldots,P)^K.
```

We partition all positive integers into cells with index $`\kappa`$. Each cell consists of integers of the form $`b d`$, $`d\mid Q`$, for some positive $`b`$ depending on the cell. In particular the ratio of any two members in lowest terms has both numerator and denominator dividing $`Q`$.

There is such a partition satisfying

```math
\frac1N\sum_v\Pr_n\{\kappa(v)\ne\kappa(D_v(n))\}
  \ll \delta+K^{-1}+o_C(1). \tag{3}
```

The implied constant is absolute. In particular for any fixed positive tolerance the right side can be made smaller than this tolerance, while

```math
\log Q\le(\log N)^{1-\delta/2} \tag{4}
```

eventually. The partition uses no coverage or sparsity assumption.

For a prime $`p\le P`$ take

```math
k_p=K\lfloor\log P/\log p\rfloor,
```

and an independent uniform integer $`s_p`$ in $`[0,k_p-1]`$. Use as coordinates of $`\kappa(v)`$

```math
\left\lfloor\frac{\nu_p(v)+s_p}{k_p}\right\rfloor
  \quad(p\le P),\qquad \nu_p(v) \quad(p>P).
```

Thus the largest and smallest allowed exponents at $`p\le P`$ differ by at most $`k_p-1`$. Taking the least possible exponent at each prime gives the required $`b`$. The crude estimate $`\log Q\le K P\log P`$ gives (4).

For fixed $`n`$, the two coordinates can disagree at $`p\le P`$ with probability at most $`\nu_p((n,v))/k_p`$ over the offset. Averaging over $`n`$, and including the primes above $`P`$, gives expected failure probability at most

```math
\sum_{p\le P}\frac1{k_p(p-1)}
  +\sum_{\substack{p\mid v\\p>P}}\frac1p. \tag{5}
```

Indeed for $`p^i\mid v`$ the chance that $`p^i\mid n`$ is $`p^{-i}`$. The first sum is $`O(1/K)`$ since $`k_p\ge K\log P/(2\log p)`$ and $`\sum_{p\le P}\log p/(p-1)=O(\log P)`$.

For the second sum set $`L=\log N`$. The primes above $`L`$ cost at most $`C/\log L`$, since $`v\le N^C`$. From $`P`$ to $`L`$, grouping into dyadic intervals gives a bound

```math
O\left(\frac{1+\log(L/P)}{\log P}\right)
  = O(\delta)+o(1).
```

Both dyadic estimates follow from $`\sum_{m<p\le2m}\log p\le 2m\log2`$ for integers $`m\ge1`$, by the central binomial coefficient. Averaging (5) over labels and fixing offsets proves (3).

## 2. Comparing cells with hits

Use uniform $`t`$ modulo one at radius $`1/N`$. For $`N>2`$ a hit by $`v`$ has a unique numerator modulo $`v`$. Its conditional distribution given that hit is uniform. Call the hit *crossing* if $`\kappa(v)\ne\kappa(D_v(n))`$. The expected number of crossing hits is twice the left side of (3).

At any time, all noncrossing hits at a given center $`n/v`$ belong to a single cell, since the reduced denominator depends only on the center. The statement also applies after multiplying **every** speed by a common positive integer $`g`$. Use the partition on the divided labels and evaluate it at $`gt\bmod1`$. The numerator for the divided speed is congruent to the original numerator modulo that divided speed. Active real centers correspond under this rescaling, using real lifts around the time of interest.

We record also the elementary two-label estimate used below. The probability that two distinct labels hit at different centers is at most $`4/N^2`$. For positive speeds $`v,w`$, the center differences lie on a mesh of step $`1/[v,w]`$ with multiplicity $`(v,w)`$, where $`[v,w]`$ is the least common multiple. The overlap length for a given real difference is even and nonincreasing on the positive half-line. Its integral is $`4/(N^2vw)`$. Dropping the zero difference makes the mesh sum at most $`vw`$ times this integral, by comparison on each half-line. Here one may use real lifts of the second set of centers about each of the first centers and integrate over a period.
