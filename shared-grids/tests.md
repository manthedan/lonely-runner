# Compactness of joint divisibility tests

[Main results and proof index](README.md)

Use the assumptions of Theorem 1. Write $`w_q=\log_N p`$ for $`q=p^a\le N^C`$ with $`p`$ prime and $`a\ge1`$, so $`\sum_{q\mid x}w_q=\log_N x`$ for any label. Put

```math
T_q=1_{\{q\mid X_1,\ q\mid X_2,\ q\mid X_3\}}.
```

We show that after dropping powers of total weight $`o(1)`$ we have the following properties.

* The probability of **exactly two** divisibilities tends uniformly to zero on the remaining powers.
* For every $`\epsilon>0`$, the family of remaining tests $`T_q`$ admits an $`\epsilon`$-net of bounded size in $`L^1`$ of the triple law. The same holds for every subfamily with centers chosen from that subfamily.

The second assertion means a bound independent of $`N`$ along the sequence, for fixed $`\epsilon`$. In proving it we may argue against unbounded families with all pairwise distances greater than $`\epsilon`$, by maximal separated sets.

## 1. Dropping powers

For a label $`x`$ the weight of all $`q`$ with $`q^-\mid x`$ and $`q\nmid x`$ is at most $`\log_N M_N`$. At each prime there are at most $`\nu_p(M_N)`$ such powers. By (2) we may drop powers of total weight $`o(1)`$ so that the first assertion holds. Indeed the three probabilities of a softened failure with two successes are uniformly $`o(1)`$ already. The sum over roles of the probabilities of changing a test by softening is $`o(1)`$ in weighted sum, so we discard powers on which it exceeds a sufficiently slowly vanishing threshold.

Call any retained powers good. In particular each pair success indicator differs from $`T_q`$ by $`o(1)`$ in $`L^1`$, uniformly on good powers.

## 2. Winner laws

Suppose we have unbounded separated families of good powers. For each fixed prime the tests on its powers are nested. At most $`1+1/\epsilon`$ of them can occur in any such family by summing successive distances. Thus we may pass to a subsequence retaining growing families in which even the smallest underlying prime tends to infinity.

Use the [Ramsey extraction](../divisor-profiles/packing.md#1-extracting-a-law) on the population $`V`$ in (3), selecting $`k\to\infty`$ tests with all off-diagonal inner products equal up to $`o(1)`$, using counting measure divided by $`N`$. The extraction itself uses only boundedness of these inner products. Draw $`D`$ uniformly from the selected powers, independently of the triple. Put

```math
d(S)=\Pr(D\mid v\text{ for all }v\in S),\qquad a_v=d(\{v\}).
```

As in that calculation, centering the rows at their average and expanding the square gives

```math
\sum_{v,u\in V}|d(\{v,u\})-a_v a_u|=o(N^2).
```

So the corresponding error on each pair of random labels tends to zero in $`L^1`$ by the pair bound.

We also have

```math
d(\{X_1,X_2,X_3\})-a_{X_1}a_{X_2}a_{X_3}
  \longrightarrow0
  \quad\text{in probability}. \tag{6}
```

Here we use (3). To check the assertion, first work with the actual time experiment. The sampled integers satisfy $`\sup_D\sum_{p\mid D}1/p=o(1)`$, with the sum over primes. For applying results formulated for at most $`N`$ labels, take $`N'=\lceil KN\rceil`$ and any sufficiently large fixed radius in units $`1/N'`$. The resulting window contains the required one, with unchanged election at each center.

In any [limiting record](../divisor-profiles/marks.md) of winners in the larger window, the interior frequencies in $`(0,1)`$ give a [simple matroid split by frequency](../divisor-profiles/absence.md#1-a-direct-sum-over-frequencies). A dependent triple would have three equal frequencies at an atom. In fact the pair intensities on interior frequencies are products. There are almost surely no such triples, by [exclusion at all frequencies](../panel-completion/README.md#4-varying-divisibility-probabilities). Thus the limiting value of $`d`$ on any three winners at distinct centers is the product of their frequencies. Frequencies zero and one cause no exception since the corresponding events are null or certain and pair values are products. The record has tight cardinality by the first moment. On each fixed cardinality stratum the largest absolute triple error is a continuous function of the recorded data, taking zero if there is no triple. It follows by subsequences that the chance of any fixed positive error tends to zero. Now (3) gives (6).

For the random triple the probability over $`D`$ that just positions $`i,j`$ succeed equals

```math
d(\{X_i,X_j\})-d(\{X_1,X_2,X_3\}).
```

It has expectation $`o(1)`$ by goodness. Therefore every subsequential limit of the three frequencies $`(a_{X_i})`$ has $`a_i a_j(1-a_k)=0`$ for each permutation almost surely. Either at most one frequency is positive or all three are one. In particular $`d(\{X_1,X_2,X_3\})`$ approaches the set $`\{0,1\}`$ in probability. For independent draws $`D,D'`$ the mean $`L^1`$ distance between $`T_D`$ and $`T_{D'}`$ is $`\mathbb E[2d(1-d)]`$ for this triple value $`d`$. This tends to zero, contradicting the separation of distinct tests in a family of size $`k\to\infty`$.

## 3. The box

Relabel the roles temporarily so the box is in the third. Let $`B_0=\gcd(v_0,c_1,\ldots,c_r)>0`$, using the fact that some positive labels occur. On powers $`q\mid B_0`$ we have $`q\mid X_3`$. For $`q=p^a\nmid B_0`$ put $`e=\nu_p(B_0)`$. Divide the entire form by $`p^e`$. Either a coefficient of some index is a unit modulo $`p`$, or all those coefficients are multiples of $`p`$ and the constant is a unit, making divisibility impossible. In the first case slicing in that index and using the $`O(1/N)`$ marginal bound gives

```math
\Pr(q\mid X_3)\ll p^{-(a-e)}+1/\min L_\ell.
```

At any fixed upper bound on $`p^{a-e}`$ the exceptional powers have total weight $`o(1)`$, since there are boundedly many primes and boundedly many powers per prime, even for varying $`e`$. Taking the bound to infinity sufficiently slowly and dropping these powers, we have uniformly on the remaining good powers

```math
1_{\{q\mid X_3\}}=1_{\{q\mid B_0\}}+o_{L^1}(1).
```

It follows that for $`i=1,2`$ the function $`1_{\{q\mid B_0\}}1_{\{q\mid X_i\}}`$ of the single label approximates $`T_q`$ with $`o(1)`$ mean absolute error uniformly. The only additional error is a case of exactly two successes. This also shows that two independent draws of a triple conditional on $`X_1`$ have $`T_q`$ values disagreeing with probability $`o(1)`$ uniformly.

For completeness, suppose there were unbounded separated families here. Pass to limits of countably many tests by taking growing initial segments of those families. Record the two binary vectors of single-label functions just constructed, padding with zeros. Their joint law is bounded by $`K`$ times the product of the corresponding images of counting measures divided by $`N`$, by the pair bound. Take all limits on the compact binary sequence space, retaining this domination by testing continuous functions. The two vectors agree almost surely in the limit. A product of finite measures gives diagonal mass only on common atoms, by integrating the masses of singleton sections. Hence the common vector has countable support. On such a law, any family of binary functions is totally bounded in $`L^1`$, by keeping finitely many atoms of nearly full probability. This contradicts the separation of every two fixed coordinates by at least $`\epsilon`$ in the limit.

Thus both claims hold also in this case. We retain the additional conclusion about conditional draws given either of the two roles other than the box.
