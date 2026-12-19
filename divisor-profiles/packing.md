# Families of divisibility tests

[Statements](README.md) · [Elimination proof](elimination.md)

## 1. Extracting a law

Suppose we have an almost cover with families of tests of unbounded size. Pass to a subsequence along which the sizes tend to infinity and assume the maximum $`w(D)`$ tends to zero. In the application we will have a common lower bound on every pairwise disagreement divided by $`|V|`$.

View a test as a binary row $`x_D=(1_{\{D\mid v\}})_{v\in V}`$. Use inner product $`N^{-1}\sum_v x(v)y(v)`$. By finite Ramsey and a diagonal choice we may restrict to $`k=k_N\to\infty`$ tests for which all off-diagonal inner products agree up to $`o(1)`$. Indeed for each fixed desired size $`j`$ color each pair by the bin of length $`1/j`$ containing its inner product, with the endpoint one in the last bin. Choose $`j`$ tending to infinity sufficiently slowly.

Use the uniform law on the restricted family, with mean row $`a`$ and centered rows $`z_D=x_D-a`$. All off-diagonal inner products of centered rows are $`o(1)`$ since the bounded diagonal entries contribute only $`O(1/k)`$ to each row average. For independent draws $`D,D'`$, expanding the square gives

```math
\frac1{N^2}\sum_{v,u}
\big(d(\{v,u\})-a_v a_u\big)^2
  =\mathbb E\langle z_D,z_{D'}\rangle^2=o(1).
```

Thus (2) holds by Cauchy–Schwarz. Pass to limits as in Theorem 2, and let $`l=\nu([0,1])=\lim |V|/N`$. Almost coverage gives $`l\ge1/2`$ by the union bound. The mean disagreement divided by $`|V|`$ tends to

```math
l^{-1}\int 2a(1-a)\,d\nu(a).
\tag{10}
```

Conditioning on drawing different rows has no effect on this limit.

## 2. Bounding the disagreement

In the first case of Theorem 2 the mass $`\nu(\{0\})`$ is greater than $`1/2`$. In the second case $`\nu(\{1\})\ge .51`$ by the common-start bound applied to tracking sublists that almost cover, shrinking sufficiently slowly. In either case at least half the normalized population contributes zero, so (10) is at most $`1/4`$.

In the remaining case $`b\le1/3`$ and $`\nu(\{b\})\ge m_b/2>(1+c)/(2(1-b))`$. Since $`l\le1`$, (10) is bounded by

```math
\frac12-\frac{(1+c)(1-2b)^2}{4(1-b)}
  \le \frac{11}{24}-\frac c{24}.
```

The last expression uses that $`(1-2b)^2/(1-b)`$ decreases up to $`1/2`$. If Theorem 1 were false, choose violations with $`N\ge j`$, $`\eta=1/j`$ and $`L=j`$ for arbitrarily large $`j`$. The extracted family has every pairwise disagreement fraction exceeding $`11/24-o(1)`$, contradicting these bounds.

## 3. Minimal sublists and a common prime

Call an almost cover **minimal** if on every subsequence any almost-covering sublist loses only $`o(N)`$ labels. Given an almost cover, a minimal almost-covering sublist exists on some subsequence. Indeed take the infimum of limiting normalized sizes of almost-covering sublists along subsequences. Choose a diagonal sequence of increasing indices attaining that infimum in the limit, with misses tending to zero. Any further loss of a fixed positive normalized size along a subsequence would contradict its definition.

On a minimal almost cover, in the second case of Theorem 2 the limiting population is supported at one. In the third case it is supported on $`\{1,b\}`$. Indeed shrinking neighborhoods sufficiently slowly gives an almost-covering sublist and the omitted population must be negligible. In particular (10) is at most $`4/9`$ in every case. For each given minimal almost cover and each $`\epsilon>0`$ there is a fixed $`L`$, possibly depending on the sequence, such that among $`L`$ tests with $`\max w(D)=o(1)`$ two eventually have disagreement at most $`(4/9+\epsilon)|V|`$. Otherwise choose increasing indices of this sequence admitting arbitrarily large separated families with maximum $`w(D)`$ tending to zero and repeat the extraction in Section 1.

There is also rigidity across laws on the **same** lists. Take two laws satisfying (2) on a minimal almost cover, in the third case on a common subsequence. Their frequencies are within $`o(1)`$ of $`1,b`$ and $`1,b'`$, respectively, in normalized mean absolute distance to the indicated two-point sets. Assign each label to the nearer value with any tie rule, calling the sets assigned to $`b,b'`$ the two active sets. Each has more than $`(1+c)N/2`$ labels eventually, by the strict mass bound. Thus their intersection has positive limiting lower density.

Take the lcm of independent draws from the laws. Its frequencies are the products and it satisfies (2), since the pair probabilities also multiply and all probabilities are in $`[0,1]`$. Pass to any further convergent subsequence for the combined data. This law has no atom at zero and has positive population at $`bb'<1`$. Minimality therefore forces the population to be supported on $`\{1,bb'\}`$. The active sets must differ by $`o(N)`$ labels, since their difference has product frequency close to $`b`$ or $`b'`$. Also $`1/(bb')`$ is a prime power. In particular $`1/b`$ and $`1/b'`$ are powers of the same prime. This comparison is along simultaneous subsequences, with no assertion that parameters chosen on disjoint subsequences agree.
