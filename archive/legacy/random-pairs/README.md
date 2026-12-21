# Poisson statistics for independent thinning with decreasing probabilities

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Select each positive integer $`n`$ independently with probability $`p_n`$. We allow any nonincreasing sequence of probabilities with $`\sum_n p_n=\infty`$. List the selected integers in increasing order $`a_1,a_2,\ldots`$ and put $`W_N=\{a_1,\ldots,a_N\}`$. We determine exactly when the points $`ta_j`$ on the circle have Poissonian local statistics for almost every $`t`$. No regular variation assumption on $`p_n`$ is needed.

## 1. Results

Use Lebesgue measure on $`\mathbb R/\mathbb Z`$ and write $`\langle u\rangle`$ for the representative in $`[-1/2,1/2)`$. For $`k\ge2`$ and bounded intervals $`I_1,\ldots,I_{k-1}`$ on the real line, define

```math
R_k(N,t;I_1,\ldots,I_{k-1})
  =\frac1N\sum_{x_0,\ldots,x_{k-1}\in W_N}^{\!*}
\prod_{h=1}^{k-1}\mathbf1_{I_h}(N\langle t(x_h-x_0)\rangle),
```

where the sum is over ordered tuples of distinct entries. Poissonian correlations of all orders mean convergence to $`\prod_h|I_h|`$ simultaneously for every such choice. The metric Poissonian pair correlation property asks for $`R_2(N,t;[-s,s])\to2s`$ at all $`s>0`$ for almost every $`t`$. Write

```math
E(W_N)=|\{(x,y,z,w)\in W_N^4:x-y=z-w\}|.
```

**Theorem.** Almost surely the sequence is infinite and the following conditions are equivalent.

1. $`\sum_n p_n/n<\infty`$.
2. $`\sum_N 1/a_N<\infty`$.
3. $`\sum_N E(W_N)/N^4<\infty`$.
4. The sequence has the metric Poissonian pair correlation property.
5. For almost every $`t`$ it has Poissonian correlations of all orders.
6. For almost every $`t`$, ordering the first $`N`$ points cyclically, the empirical distribution of any fixed number of consecutive gaps multiplied by $`N`$ converges to independent exponential variables of mean one.

In the divergent case, for almost every $`t`$ there is a common subsequence on which all fixed numbers of successive scaled gaps converge in distribution to the zero vector, and every $`R_k`$ with $`I_h=[-s,s]`$, $`s>0`$, tends to infinity. This last obstruction holds for **every** increasing sequence of positive integers with divergent reciprocal sum.

These equivalences are specific to the random model. [Two deterministic examples](../pair-counterexample/README.md) even have the same energy equivalent and convergent energy series, yet opposite pair correlation behaviour. In the model of [Bloom, Chow, Gafni and Walker, Theorems 1.5 and 1.6](https://arxiv.org/pdf/1709.02634#page=4), $`p_n=1/(\log n\,(\log\log n)^b)`$ eventually. For every fixed real $`b`$ the dividing line here is $`b>1`$. The proof extends [the short-interval rotation estimate](../pair-counterexample/random.md#2-rotation-counts-in-short-intervals) to arbitrary decreasing weights.

## 2. Proof map

1. [The reciprocal sum](reciprocals.md) deals with conditions 1–3 and proves the deterministic obstruction by clustering modulo a good rational denominator.
2. [Weighted rotations](rotation.md) show that, apart from a short initial segment, the expected number of selected points in each interval of length $`s/M`$ is $`s+o(1)`$ uniformly in its position. Here $`M`$ is the expected population. The choice of a summable majorant depending on fourth roots allows large downward jumps in the probabilities.
3. [Joint counts](correlations.md) give all correlation limits. A connected pair of tuples can be counted by exposing its common point first. This gives summable variance bounds along suitable subsequences. Factorial moments then give the joint gap laws.

## 3. Finite checks

The [exact checks](check_counts.py) expand moments by summing over every random subset in four small models. They also verify the weighted interval calculation for several step functions and the deterministic clustering bound for subsets of an integer interval. The asymptotic arguments are independent of these computations.

```sh
python3 -IB check_counts.py
# Energy identities 4 joint moments 156 overlaps 24892
# Weighted rotation tests 25920 cutoffs 129600
# Cluster and gap tests 16289
```
