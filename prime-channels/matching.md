# Prime matching and parallel hyperplanes

[Overview](README.md)

## 1. Simultaneous hyperplane tests

Work after [conditioning on possible users and deleting a set of finite reciprocal sum](capacity.md#4-discarding-composite-indices). Fix any finite list $`I`$ of the remaining label primes with minimum tending to infinity. Use the cutoff and tolerances in (6), (8), (13). Below all tolerances may increase to one common $`\gamma\to0`$ sufficiently slowly.

At typical environments the law of the integral tail of $`X`$ is close in total variation to uniform, counting any poles there as exceptions. The conditional probability of a pole in this tail given a realized value of $`Y_p`$ tends to zero in probability **simultaneously** for all $`p\in I`$. Apply the Bessel bound from [the posterior estimates](posteriors.md#4-estimates-simultaneous-over-independent-labels) to the indicator of any such pole. Its expectation tends to zero.

For each $`(p,z)`$ include a test if all of the following hold.
* The vector in (6) exists and gives prime index $`q=Q_p(z)`$ with $`p\in J_q`$ and $`|\log(q/p)|\le\gamma`$.
* The score (12) at $`(p,z,q)`$ is at least $`1-\gamma`$.
* The source tail error in total variation and the conditional probability of a pole given $`Y_p=z`$ are each at most $`\gamma`$.

With probability tending to one all the realized labels have included tests. This follows from [the one-label lemma](posteriors.md#5-the-one-label-indices), [the prime index conclusion](capacity.md#4-discarding-composite-indices) and the pole estimate above.

For an included test take the optimizing pair $`B\subset D`$ in (12), using a fixed measurable choice depending only on the source data and $`p,z,q`$. On $`\mathbb Z_q^r`$ the larger coset gives the whole module, since its unconditional probability is at least $`1-\gamma`$ and any proper intersection has Haar probability at most $`1/q`$. The smaller coset meets the module by the conditional pole bound and its conditional success probability $`1-\gamma`$ or higher. Its intersection is proper by the unconditional score bound. Consequently the test is an affine hyperplane in the first digit $`\mathbb F_q^r`$. Denote it by $`B_{p,z}`$, also using that notation for its inverse image in the integral tail.

Retract any nonintegral tail coordinates to zero. Given $`Y_p=z`$ the retracted sample passes an included test with probability at least $`1-2\gamma`$. The [simultaneous test lemma](bad.md#1-hypotheses-and-assertion) applies. Its conditional coset approximation for an independent uniform subset of $`I`$ is (2) followed by retraction and marginalization. The expected error tends to zero, since the subset is chosen independently and total variation is bounded. The least possible test index goes to infinity. Thus with probability tending to one the whole sample has included tests at every realized label and passes all of them.

## 2. A product bound

For each environment put

```math
E_p=\bigcup_{z\text{ included}} B_{p,z},\qquad
d_p=1-\operatorname{Haar}(E_p)
```

in the product of integral tail modules. The Haar probability of $`\bigcap_{p\in I}E_p`$ tends to one in probability over environments by §1 and the vanishing total variation error of the source tail. Each coordinate $`q`$ is used in at most $`r`$ of the events by [the deterministic lists](capacity.md#3-passing-to-deterministic-lists-of-possible-users). Hence

```math
\operatorname{Haar}\left(\bigcap_p E_p\right)
  \le \prod_p(1-d_p)^{1/r}
  \le \exp\left(-\frac1r\sum_p d_p\right).
```

For the first inequality integrate one coordinate at a time. Apply Hölder with exponents $`r`$ to the at most $`r`$ functions using that coordinate, filling any spare factors with ones. Each function becomes its partial $`L^r`$ norm, so the final bound is the product of the full $`L^r`$ norms. There are only finitely many coordinates involved. It follows that

```math
\sum_p d_p=o_{\Pr}(1). \tag{14}
```


## 3. Matching the primes

For each $`p`$, group its included labels according to $`q=Q_p(z)`$. Let $`b_{p,q}`$ be the Haar probability of the union in this group. We have

```math
d_p=\prod_q (1-b_{p,q}),\qquad
\sum_q b_{p,q}
  \le \sum_{z\text{ included}}\frac1{Q_p(z)}\le e^\gamma.
```

With probability tending to one there is a $`q_p`$ with $`b_{p,q_p}>1/2`$ for every $`p`$. Indeed, otherwise $`d_p\ge\exp(-2e^\gamma)`$ for some $`p`$, contrary to (14). For all other groups $`b_{p,q}`$ is at most $`e^\gamma-1/2`$, hence their product of complement probabilities has an absolute positive lower bound for sufficiently small $`\gamma`$. Consequently

```math
b_{p,q_p}\ge1-Cd_p
```

with an absolute constant $`C`$. Work on this high probability event and take arbitrary defaults outside it.

Let $`1-\alpha_p`$ be the fraction of all $`p`$ labels which are included and in the group $`q_p`$. The union bound gives $`b_{p,q_p}\le (1-\alpha_p)p/q_p`$. Taking logarithms and using (14), simultaneously for all $`p`$ with probability tending to one,

```math
\log(q_p/p)\le \log(1-\alpha_p)-\log(1-Cd_p)
  \le -\alpha_p+2Cd_p. \tag{15}
```

The count $`N`$ of observed labels outside these groups has conditional expectation $`\sum_p\alpha_p`$. Therefore

```math
\frac{\gamma N}{1+\sum_p\alpha_p}=o_{\Pr}(1).
```

On the event where all observed labels are included, the difference of $`\sum_p\log(q_p/p)`$ and $`\sum_p\log(Q_p(Y_p)/p)`$ has magnitude at most $`2\gamma N`$. The second sum tends to zero in probability by [the exact index calculation](indices.md#4-proof-of-7). Together with (14) and (15), this gives

```math
\sum_p\alpha_p=o_{\Pr}(1),\qquad
\sum_p|\log(q_p/p)|=o_{\Pr}(1). \tag{16}
```

Indeed (15) first bounds the sum of the $`\alpha_p`$ by $`o_{\Pr}(1)`$ plus $`o_{\Pr}(1)`$ times one plus that same sum. The error $`2\gamma N`$ is then $`o_{\Pr}(1)`$ and (15) also bounds the total positive part of the logarithms.

Whenever $`\alpha_p>0`$ its value is at least $`1/p`$. Whenever $`q_p\ne p`$ the absolute logarithm is at least $`1/(2p)`$ by integrality. Thus the total reciprocal weight of indices failing either $`\alpha_p=0`$ or $`q_p=p`$ tends to zero in probability.

## 4. The partitions in the first digit

At a remaining $`p`$ all $`p`$ tests are affine hyperplanes in $`\mathbb F_p^r`$. If there are repetitions, $`d_p\ge1/p`$. If there are distinct directions, choose a parallel group of size $`k`$, with $`1\le k<p`$, and suppose there are no repetitions. Each of the other $`p-k`$ hyperplanes meets the union of this group in normalized measure $`k/p^2`$. Even allowing the remaining parts to be disjoint gives

```math
d_p\ge k(p-k)/p^2\ge 1/(2p).
```

By (14), discarding all these cases again costs vanishing reciprocal weight in probability. We are left with exactly the level sets of a nonzero linear form on $`\mathbb F_p^r`$, assigned bijectively to the labels.

## 5. All primes

Use the same fixed choices of optimizing pairs at $`(p,z,p)`$ independently of the lists. If their intersections with the integral module give the distinct parallel hyperplanes of §4 for all $`z`$, take the resulting digit rule at $`p`$. It consists of the linear form, normalized by making its first nonzero coefficient one, followed by a permutation. Otherwise use a default rule. These rules depend only on the source environment.

For any finite list with minimum tending to infinity as above, the reciprocal sum of the discarded primes tends to zero in probability and the probability of any violation of a retained rule tends to zero. For the latter assertion use §1 and discard the event of any pole in the integral tail. The total reciprocal weight and the choice of which primes to discard depend only on the environment, not on $`X`$.

Here are details making the passage to an infinite set explicit. For each $`k`$ and a given finite list choose a subset to discard, measurably in the environment, to minimize the conditional probability of any violation of the remaining rules, among subsets of reciprocal weight at most $`2^{-k}`$. Break ties by the natural lexicographic order. For fixed $`k`$ the unconditional probability of such a violation tends to zero uniformly over these finite lists as their minimum tends to infinity, by the estimates above. Choose increasing thresholds $`P_k\to\infty`$ so that this probability is at most $`2^{-k}`$ beyond $`P_k`$. Apply the choice at level $`k`$ to the remaining primes in $`[P_k,P_{k+1})`$. The union of the discarded sets has finite reciprocal sum. By Borel–Cantelli the sample violates the rules at only finitely many other primes almost surely.

Add back to the exceptional set the initially deleted primes from [the capacity bound](capacity.md#4-discarding-composite-indices) and the finitely many primes below $`P_1`$. All these conclusions hold in almost every conditional law given the lists $`J_\ell`$. The thresholds can be chosen measurably there by taking least satisfactory integers, using only countably many finite lists and conditional probabilities. This proves the asserted theorem.
