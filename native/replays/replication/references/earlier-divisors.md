# A divisor cover characterizes how much of an exterior interval survives

*Atlas12, 30 December 2026.* This is the corrected H1–6 from the preceding sprint. Original SHA-256 before Markdown conversion and removal of dossier-only references and the historical test log H7 is `5b5d06dabd6d0217fa2e3f36222941e87488234a4e7af33c141109dd364bffbc`. For the interval calculation used here, see the [independent reconstruction](../r1/audit/blueprint.md) sections 11–13 and its [exact checks](../r1/audit/results.txt).

**H1. Common divisors.** There is a link with [Park and Pham, *A proof of the Kahn–Kalai conjecture*, v1, p. 1, (1)–(3) and Theorem 1.1](https://arxiv.org/pdf/2203.17207v1#page=1). Their definition covers an increasing family by subsets paid for with their inclusion probabilities. Their threshold theorem concerns a common Bernoulli parameter and depends logarithmically on the maximal minimal-set size. Here prime probabilities are unequal and powers of a prime are nested. I borrow the definition in the squarefree case. The following bounds use elementary arguments, with no appeal to that threshold theorem and no claim of priority for the probability argument.

**H2. Actual lists.** N tends to infinity, $`1\le m=o(\sqrt{N/\log N})`$, Q is odd, $`M=N-m-1`$, $`W=([1,M]\setminus\{2\})\cup\{N-1\}`$. In addition to $`QW`$ take m distinct positive speeds $`Qa_i/b_i`$, $`1<b_i\mid Q,\ (a_i,b_i)=1`$. Numerators are unrestricted. These are $`N-1`$ distinct integer speeds. For $`1/4<z<1/2`$ keep the following denominators, ignoring duplicates,

```math
\mathcal B_z=\{b_i:\ b_i<N/8,\ a_i<N/2,\ a_i\ \text{even},\ a_i z\le b_i\}.
```

Define $`K_z`$ as the minimum of $`\sum_{h\in C}1/h`$ over sets of integers $`h>1`$ such that each $`b\in\mathcal B_z`$ is divisible by at least one member of C. The empty family costs zero. Let $`P_z`$ be the probability that **none** of the denominators in this family divides a uniform integer modulo Q.

**H3. Reduction at the unchanged radius.** For the resulting V we have

```math
p_N(V)/p_N(W)=4\int_{1/4}^{1/2}P_z\,dz+o(1).
```

Here $`p_N`$ denotes strictly clear length. Write $`x=Qt=1/2\pm z/N,\ 0\le z\le1/2`$. The least even speed 4 requires $`z>1/4`$. When N is even, the largest odd speed $`N-1`$ requires $`z<(N-2)/(2(N-1))`$ as in the earlier boundary calculation. For odd N every odd speed is at most $`N-2`$, so the central intervals extend to $`1/2`$ up to endpoints, adding $`1/[N(N-1)]`$ in total length. In both cases use these two central intervals. They have total length asymptotic to $`1/(2N)`$. Outside the central intervals all strict solutions also clear 2, up to null endpoints. This remaining part costs $`O((m+1)^2\log N/N^2)=o(1/N)`$ by summing the Farey bound in [the interval proof](../r1/audit/blueprint.md) over $`M<u+v<N`$. Extending the main intervals to $`z<1/2`$ costs $`O(1/N^2)`$.

At a fixed x write $`t=(k+x)/Q`$ with uniform k modulo Q. For a row $`a,b`$ the mesh bound is $`2/N+1/b`$, enough for $`b\ge N/8`$. Otherwise failure requires $`\|ax\|\le b/N`$ and costs at most $`1/b`$, since at most one integer is in range and a is a unit modulo b. For $`a\ge N/2`$, varying z in each of the two intervals sweeps a length at least $`1/8`$ in ax. The proportion within $`b/N`$ of an integer is $`O(b/N)`$ by counting periods. These rows therefore cost $`O(m/N)`$ after averaging. For $`a<N/2`$, odd a has $`\|ax\|\ge1/4`$, while even a has nearest integer $`a/2`$. A hit is now equivalent to both $`az\le b`$ and $`b\mid 2k+1`$, since b is odd. The map $`k\mapsto 2k+1`$ is uniform. This proves the formula, including both orientations. Single boundary points have no effect on length.

**H4. Bounded divisor count.** Suppose $`\tau(b)\le B`$ for the kept rows, B fixed. Then

```math
e^{-2K_z}\le P_z\le \min(1,B^2/K_z),
```

with upper bound one at zero cost. Consequently the relative strict length has positive lower limit **if and only if** $`K_z=O(1)`$ at some fixed interior z. It tends to zero **if and only if** $`K_z\to\infty`$ at every fixed interior z. For this last statement take subsequences if a cost fails to diverge. Both equivalences follow from monotonic increase of $`P_z`$, bounded by one. For instance a lower bound on its integral forces a positive lower bound on its value a sufficiently small fixed distance before the right endpoint.

For the lower bound, avoiding every h in a minimizing cover suffices, and we may take $`h\mid Q`$. These are decreasing events in independent prime valuations truncated at the powers in Q. Two decreasing functions on a chain have nonnegative covariance by taking two independent copies and multiplying their differences. Iterated conditioning proves the same on a product, and induction gives a joint probability at least $`\prod_h(1-1/h)\ge e^{-2K_z}`$. This part needs no divisor bound.

**H5. The converse by a weighted second moment.** Assign each divisor $`h>1`$ of a kept row capacity $`1/h`$. Traverse the rows in any order. Give row b the smallest remaining capacity $`w_b`$ among its nontrivial divisors, subtracting this weight from each of those capacities. Zero weights are permitted. At least one divisor of each row is now saturated. Their union gives a cover of cost at most $`B\mu`$, where $`\mu=\sum_b w_b`$. For the uniform integer X put $`Y=\sum_b b w_b\,1_{b\mid X}`$. Its expectation is $`\mu`$ and

```math
\operatorname{Var}(Y)=\sum_{b,c}w_bw_c((b,c)-1)
  =\sum_{h>1}\varphi(h)\Big(\sum_{h\mid b}w_b\Big)^2
  \le\sum_b w_b\sum_{1<h\mid b}\varphi(h)/h\le B\mu.
```

Use the capacities in the inequality. For a nonempty family $`\mu>0`$. The event counted by $`P_z`$ forces $`Y=0`$, so its probability is at most $`B/\mu`$. This proves H4.

**H6. Growing complexity defeats the converse.** Take r disjoint batches of odd primes, each with reciprocal sum in $`[s,s+1]`$, $`s=(\log r)/8`$, by divergence. Take Q their product. For each choice of one prime in each batch insert denominator b equal to their product with numerator two. After fixing all m choices choose even N arbitrarily large, say $`N>(rQ)^4`$. Every row is kept at every z. The list is primitive since the gcd divides Q and each prime of Q is missing from some inserted speed. The complexity $`2^r`$ can grow more slowly than any prescribed divergent bound by choosing N sufficiently large.

A random X has some row dividing it precisely if it is divisible by at least one prime in each batch. The batches are independent. The probability of missing a given batch is at least $`e^{-2(s+1)}`$, so the chance to hit them all tends to zero. Thus the relative strict length tends to one. But every cover costs at least s. Choose a random row by selecting each prime p in its batch with probability proportional to $`1/p`$, independently between batches. Each nonempty divisor h of a row is then selected as a divisor with probability at most $`1/(hs)`$ once $`s\ge1`$. A union bound forces $`K_z\ge s\to\infty`$. This is a genuine list obstruction to removing the complexity restriction.
