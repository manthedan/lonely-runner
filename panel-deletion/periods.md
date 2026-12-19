# Fixed periods and reduced numerators

[Deletion theorem](README.md) · [Application to a valuation band](bands.md)

Let $`A`$ be any list of at most $`N`$ distinct positive integers. Use the hypotheses in [equation (2)](README.md#1-a-local-deletion-theorem) with $`A`$ in place of $`H`$ and every weight $`\alpha_v`$ there set to one. Fix a positive integer $`M`$ and $`R>0`$, and take $`T`$ uniform modulo $`M`$. Elect the least speed in $`A`$ giving each center $`n/v`$. Consider the elected hits

```math
|N(vT-n)|\le R
```

using consistent real lifts. Give each hit one of finitely many colors, allowing the coloring to depend on

```math
v,\quad g=\gcd(n,v),\quad n/g\bmod M
```

and on the position of $`N(vT-n)`$ in a partition of $`[-R,R]`$ into a bounded number of intervals chosen using these three data. All choices may vary with $`N`$. An unused color is permitted.

**Proposition.** The law of the vector of counts differs in total variation by $`o(1)`$ from the product of Poisson laws of their actual means.

## 1. Sampling identity

Take subsequential limits of the [one-time record](../divisor-profiles/marks.md#1-limiting-records) with the colors as types, passing first to a subsequence on which the normalized distribution of label frequencies converges. Keep the frequencies, induced order and all intersection probabilities $`d(S)`$ on the finite collection of hits. Take a weak limit $`\rho`$ of the expected counting measures on the space of individual marks, meaning frequency and color. The uncolored count is periodic in $`T`$ with period one, so its square is uniformly integrable by the [uniform square theorem](../cluster-pairs/README.md#1-the-theorems). In particular $`\rho`$ is the limiting intensity. A single label costs at most $`2R/N`$, so the limiting record almost surely has no frequency in $`E`$. At any two different points $`i,j`$ in the record, almost surely

```math
d(\{i,j\})=a_i a_j.
```

Indeed the probability of simultaneous hits at distinct centers for a fixed ordered pair of speeds is $`O_R(N^{-2})`$ as in the one-time record, and the pair hypothesis applies. As there all $`d(S)`$ are simultaneously realized by intersection probabilities of events on an auxiliary space.

Draw $`s\ge1`$ independent samples of $`D`$ and write $`G`$ for their lcm. In the record keep just the points at speeds divisible by $`G`$, with their induced data. This sampling still makes sense in the limit, since the probabilities of keeping subsets $`S`$ are $`d(S)^s`$. Denote the sampled record by $`K`$. The identity

```math
\mathbb E\!\left[F(K)\sum_{y\notin K}h(y)\right]
  =\mathbb E[F(K)]\int h(y)(1-a_y^s)\,d\rho(y) \tag{4}
```

holds for nonnegative tests of the sampled record and of the individual marks, respectively. We verify the changes to [the original sampling proof](../divisor-profiles/marks.md#2-sampling-the-record).

First take bounded continuous tests on the individual mark space and on each fixed cardinality stratum, with the test of $`K`$ bounded uniformly across strata. At fixed draws, the count outside $`K`$ with weights $`h`$ has conditional expectation given $`GT\bmod M`$ within $`o(1)`$ in $`L^2`$ of its time mean. Apply the [residue projection theorem, (1) and (2)](../residue-variance/README.md#1-conditional-first-moments), splitting into the bounded number of interval choices if necessary. The election allows at most one label per center. For each outside speed $`v`$, $`G/\gcd(G,Mv)`$ has a prime factor of $`G`$ for all sufficiently large $`N`$, since $`w(G)=o(1)`$ uniformly and $`(G,M)=1`$ eventually. Thus the divisor union probability is at most $`w(G)`$.

For the test of the inside record replace $`g`$ by $`g_0`$, its part coprime to $`G`$, in the election and the color rule, using $`n/g_0\bmod M`$ as reduced numerator. Extend the rule arbitrarily to unused argument combinations. For $`G\mid v`$, translation by $`Mj/G`$ adds $`Mjv/G`$ to $`n`$ at every raw hit, preserving its real error. It preserves $`g_0`$, since at every prime outside $`G`$ the increment is divisible by the full corresponding part of $`v`$. Also $`g_0\mid v/G`$, so $`n/g_0\bmod M`$ remains unchanged. The modified record is therefore measurable in $`GT\bmod M`$. It agrees with the original sampled record except on a set of probability at most $`2R w(G)`$ by counting raw inside hits at numerators divisible by some prime of $`G`$. A bounded test may be defined arbitrarily on invalid records. Cauchy–Schwarz and the bounded second moment justify the replacement and its reversal when paired with the outside count.

Finally the time mean of the weighted inside count concentrates over the draws, by summing covariances using

```math
|d(\{v,w\})^s-a_v^sa_w^s|\le s|d(\{v,w\})-a_va_w|.
```

Each label's time mean before sampling is bounded by $`2R\|h\|_\infty/N`$. Its sampling probability is $`a_v^s`$. Subtracting from the full mean and passing to the limit gives (4). The identity extends by equality of finite measures and monotone convergence.

## 2. No dependent sets

By [the direct sum and extension argument](../divisor-profiles/absence.md#1-a-direct-sum-over-frequencies), (4) and the pair equality yield a simple matroid on the limiting points. A circuit has a single frequency $`a`$, with $`d(S)=a^{|S|-1}`$ on its point set $`S`$. Expected numbers of ordered independent tuples with specified mark conditions are the products of the corresponding intensities by [identity (7)](../divisor-profiles/absence.md#2-testing-the-closure).

In particular the intensity on ordered pairs is product measure, so equal frequencies in a pair occur almost surely only at atoms of the frequency marginal of $`\rho`$. For each such atom $`a`$ track it by a sufficiently slowly shrinking band of labels around $`a`$, as in [the limiting construction](../divisor-profiles/marks.md#1-limiting-records). These labels have homogeneous divisibility frequency $`a`$ up to $`o(1)`$, and inherit the pair assumption. Moreover every original winner there stays elected on the restricted list. Forgetting the colors, the test for a dependent set of size $`k`$ at this atom is ruled out by [the homogeneous Poisson theorem, (1)](../panel-poisson/README.md#1-statement). Indeed $`1/a`$ is not a prime power, the uncolored test is periodic modulo one, and $`a^{k-1}`$ exceeds the threshold there strictly. Thus a circuit at this atom with positive probability would give violations of that test with probability bounded away from zero on the band. Applying this at countably many atoms and sizes proves that every subset is independent almost surely.

The mixed falling factorial moments of the limiting counts now equal the corresponding products of powers of the means. They give the joint Poisson law by the [nonnegative expansion](../panel-poisson/README.md#3-counts-and-colors). On the discrete count space this gives total variation convergence along the subsequence, including comparison with the product law at the finite means, which converge. Every subsequence has such a further subsequence. This proves the proposition without any higher moment convergence assertion on the finite lists.
