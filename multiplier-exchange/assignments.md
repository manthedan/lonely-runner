# Assignments with one decreasing bit

[Main results and proof index](README.md)

## 1. The finite experiment

Use the second sparse list $`V`$ and masks of [the statement](README.md#1-statement). Draw a label $`w`$ with mass $`1/N`$ per label and a uniform numerator $`n`$ at the finite primes. This is a finite measure of bounded mass. The mask $`f_w`$ depends only on the valuations truncated at those of $`w`$, by periodicity and monotonicity. Indeed two residues with the same gcd with $`w`$ are multiples of each other modulo $`w`$.

Omit the exceptional primes $`\mathcal B`$ in (2) and those dividing $`m`$. For $`B>R`$ use a set $`S`$ of the remaining primes between $`R`$ and $`B`$, specified in §2. Independently for each $`p\in S`$, put it in $`A`$ or $`D`$, each with probability

```math
r_p=(1-1/p)^3/p,
```

or in neither. Set $`\Omega=A\cup D`$. Conditional on $`\Omega`$, the assignment $`D\subset\Omega`$ is uniform. Form the table

```math
F(D)= f_w\big(n\text{ with valuations on }S
\text{ set to }1\text{ on }D,\ 0\text{ elsewhere}\big). \tag{4}
```

It is decreasing in $`D`$. The table on all subsets of $`S`$ is independent of $`\Omega`$ and the assignment. Only its values on subsets of $`\Omega`$ are used.

Write $`P_D=\prod_{p\in D}p`$. Fix $`P>1`$ and $`\epsilon>0`$. **Assignment lemma.** There are blocks with $`R\to\infty`$ such that one can couple two uniform assignments $`D,D'`$ given $`\Omega,F`$, always preserving $`F(D)=F(D')`$, with

```math
P\le P_{D'}/P_D\le(1+\epsilon)P \tag{5}
```

except on mass tending to zero. Use the limiting distribution of the tables after extraction in $`N`$ at each fixed block. The coupling may be chosen as a deterministic rule depending only on $`\Omega,F`$. The same assertion holds along any subsequence after further extraction.

We prove this by comparing the two colored distributions of the logarithm of the product with their translates. The factor $`2\log 2>1`$ enters in estimating pairs of assignments that agree on all the largest primes.

## 2. Blocks and the cost of removing one prime

Use an upper endpoint $`B=\exp(e^k)`$ with integer $`k`$. Call

```math
e^{-j-1}\log B<\log p\le e^{-j}\log B
```

shell $`j`$. Take shells $`0\le j<J_B=k-k_0`$, where $`R=\exp(e^{k_0})`$ is a large fixed lower cutoff for now. Omitted primes have harmonic mass $`o(1)`$ in each fixed shell along suitable choices of $`k`$. More precisely we can arrange that the first $`j`$ shells have omitted mass $`\le\delta_k j`$ for every $`1\le j\le J_B`$, with $`\delta_k\to0`$. Indeed for any $`\delta>0`$ take successive record lows of the cumulative omitted mass through $`\exp(e^k)`$ minus $`\delta k`$, using (2). This expression is unbounded below. Then diagonalize as $`\delta\to0`$. By the prime number theorem the full harmonic mass in each shell is $`1+o_{k_0\to\infty}(1)`$ uniformly.

For each $`p`$, at fixed label $`w`$ let $`\Delta_{p,w}`$ be the difference of the mean mask at $`p\nmid n`$ and at $`p\mid n`$. It is nonnegative. Bessel's inequality for the centered prime indicators gives

```math
\sum_p (1-1/p)\Delta_{p,w}^2/p\le1.
```

Extract the limits of the averages with label mass $`1/N`$ for all fixed primes. Their squares are summable with weights $`1/p`$ by Cauchy–Schwarz. Consequently for each fixed $`J`$, in the stated limit order,

```math
\mathbb E\sum_{\substack{p\in D\\j(p)<J}}
|F(D)-F(D\setminus\{p\})|=o(1). \tag{6}
```

In detail, conditional on $`p\in D`$ the other assignment bits are independent with probabilities $`r_q`$ of belonging to $`D`$. Replacing them in (4) by actual independent valuations of the numerator costs $`O(\sum_{q>R}q^{-2})`$ in expectation, since $`|r_q-1/q|\ll q^{-2}`$ and powers of exponent at least two have this cost. At $`p`$ the difference for exponent one is bounded by the difference for an exponent conditioned to be positive. Thus the bound follows from Cauchy–Schwarz on the first $`J`$ shells of bounded total harmonic mass, first sending $`k\to\infty`$, then $`k_0\to\infty`$.

## 3. Histograms

Fix a nonnegative smooth density $`\phi`$ supported on a short interval $`[-a,a]`$, where $`4a<\log(1+\epsilon)`$. Put $`h=\log P+\frac12\log(1+\epsilon)`$. For $`b=0,1`$ let

```math
g_b(t)=2^{-|\Omega|}\sum_{D\subset\Omega}
1_{\{F(D)=b\}}\phi(t-\log P_D).
```

We show

```math
\mathbb E\sum_b\|g_b-g_b(\cdot-h)\|_1\longrightarrow0. \tag{7}
```

Indeed this suffices for the assignment lemma. Match the overlap of each shifted density with the corresponding unshifted density and disintegrate back to the assignments. The matched pairs obey (5) by the choice of $`a`$. Couple the leftover mass within each bit value in any fashion. This is a finite rule on $`\Omega,F`$.

Let $`n_j`$ be the number of occupied primes in shell $`j`$. Up to arbitrarily small probability we can impose, for all $`0\le j\le J_B`$,

```math
\sum_{i<j}n_i\ge \alpha j-C,\qquad
n_j\le C(j+1)^2\quad(j<J_B),\qquad
1/\log2<\alpha<2. \tag{8}
```

Here $`C`$ is large and we take $`k_0,k`$ sufficiently large. The mean of the first sum is at least $`(2-o(1))j`$ by §2. An exponential lower-tail bound for sums of independent indicators, then summation for large $`j`$, gives the first condition. The second follows by summing Markov bounds.

Here are details ensuring the sampling bound uniformly even near the lower cutoff. Discard every shell with omitted mass greater than $`1/4`$ from $`S`$. There are at most $`4\delta_k j`$ such shells among the first $`j`$. Their deletion therefore preserves all the preceding estimates. On each remaining shell impose $`n_j\le \exp(e^{-j-1}\log B)/100`$. By Markov the total exceptional probability over these shells is $`o_{k_0\to\infty}(1)`$. Given the counts, occupied sets are independent between shells. In one shell they have the law of sampling $`n_j`$ distinct primes with weights $`2r_p/(1-2r_p)`$, the probability of a set proportional to the product of the weights. Label the sampled slots in uniform random order. Conditional on all other slots, a single slot has probabilities proportional to these weights among remaining primes. The total of eligible weights after removal of other slots is bounded above and below by positive constants. Thus the probability for $`\log p`$ to lie in any interval of fixed length is

```math
O(e^j/\log B) \tag{9}
```

by the prime number theorem. The same bound holds for any fixed larger interval length, with a constant depending on that length.

Under (8), all histograms and their translates have support of length $`O_{C,h}(\log B)`$ inside a common interval. By Cauchy–Schwarz it suffices to show that the expected squared $`L^2`$ differences on these good count events are $`o(1/\log B)`$. The omitted events cost at most twice their mass in (7), and we can let $`C`$ increase last.

## 4. Two assignments

Draw $`D,E`$ independently given $`\Omega`$ by fair assignment of each occupied slot. The sum of the squared $`L^2`$ differences in §3 is their conditional expectation, given $`\Omega,F`$, of

```math
1_{\{F(D)=F(E)\}} K(\log P_D-\log P_E),
```

where $`K`$ is the autocorrelation of $`\phi-\phi(\cdot-h)`$. It is smooth, bounded and compactly supported with integral zero. We estimate the expectation over the prime choices as well.

Condition on good counts and the assignment bits on the slots. If the first shell with a differing slot is $`j`$, use (9) on one such slot to bound the expected absolute contribution by $`O(e^j/\log B)`$, ignoring the bit test. The chance of agreement on all earlier shells is at most $`2^{C-\alpha j}`$. Hence the contribution from $`j\ge J`$ is at most

```math
\frac{O_C(1)}{\log B}\sum_{j\ge J}(e\,2^{-\alpha})^j.
```

If there is no difference at all, the probability is at most $`2^{C-\alpha J_B}=o(1/\log B)`$ at fixed $`k_0`$.

It remains to consider $`j<J`$ fixed. Choose one differing slot $`p`$ there, say $`p\in D\setminus E`$. We may also assume there is a slot $`q\in E\setminus D`$ in the first $`J'`$ shells, with $`J'>J`$ fixed large. Otherwise (9) using $`p`$ gives a contribution

```math
O_{C,J}\big((3/4)^{\alpha J'-C}/\log B\big),
```

by the independent assignment bits. Include both possible orientations in this estimate. Choose slots by the counts and assignment bits, before revealing their prime values.

Replace $`F(D)`$ by $`F(D\setminus\{p\})`$. The cost is $`o(1/\log B)`$ for fixed $`J,J'`$ in the stated order of limits. Indeed the bit difference is independent of the value assigned to the $`q`$ slot given all other slots and the table, since neither argument of this difference contains $`q`$. Apply (9) on that slot to bound the contribution of $`|K|`$, then apply (6) after removing the good-event restrictions in the nonnegative cost. This use of an oppositely assigned prime permits a decreasing bit with arbitrary dependence on the other primes in $`D`$.

Both bits now ignore the value in the $`p`$ slot. Average $`K`$ over it. For clarity, write the argument as $`\log p-t_0`$, up to sign, with $`t_0`$ fixed by the other slots. On the first $`J`$ shells the weights are $`2/p+O(1/p^2)`$. The total error from replacing the weighted sum in the numerator of this conditional average by the sum over **all** primes in the shell is $`o(1/\log B)`$ after the remaining expectations. For omitted primes this follows by summing their $`o(1)`$ harmonic mass against the bound (9) on the $`q`$ slot for the support of $`K`$. Conditional on all slots except $`p,q`$, the marginal bound for $`q`$ follows by averaging (9) over the $`p`$ slot. The other occupied slots remove only boundedly many primes there, each of weight $`o(1/\log B)`$. The denominator of the conditional average stays bounded below.

For the full sum, partial summation and the prime number theorem replace it, uniformly in $`t_0`$, by

```math
2\int_{e^{-j-1}\log B}^{e^{-j}\log B} K(u-t_0)\,\frac{du}{u}
  +o(1/\log B).
```

Indeed only a bounded length of logarithms meets the support and the lower endpoint grows proportionally to $`\log B`$ here. Away from a fixed neighborhood of the two endpoints this integral is $`O_J((\log B)^{-2})`$ since $`\int K=0`$. Near either endpoint it is $`O_J(1/\log B)`$ and the probability is $`O_{J'}(1/\log B)`$ by (9) on $`q`$. These estimates are unchanged with the other sign of the argument.

This proves the required squared bound, taking the limits in $`k,k_0`$ first, then $`J'`$ large and $`J`$ large for each fixed $`C`$. Thus (7) holds and proves the lemma.
