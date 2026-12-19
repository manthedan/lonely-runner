# Two transported edges through the same pair

[Main theorem](README.md) · [Transport](transport.md) · [Conclusion](finish.md)

Use the graph of [Transport §3](transport.md#3-the-transport-graph) at radius $`R=2sK`$. We bound the weighted sum of pairs of edges at a common left vertex $`A`$, called wedges. Continue to work at fixed pool and then pass to limits in $`N`$. Constants implicit in $`O`$ or $`\ll`$ can depend on $`a,s,L,M,J`$ and the assumed uniform bound for $`\tau_R/R^{3-\delta}`$. They are independent of the pool and all target cutoffs.

## 1. Reduction to an outer circuit

For the right vertices $`B,C`$ of two edges incident at $`A`$, let $`B\sim C`$ mean that their four centers are different and form a circuit. We need estimate only the wedges with $`B\sim C`$. Indeed, by the [line residual identities](../panel-completion/stars.md#1-residuals-on-the-lines), writing $`q=1/a`$, the lines indexed by pairs of old points have vectors of squared norm $`q-1`$ and off-diagonal inner product one on disjoint coplanar lines and zero otherwise. Here every line has only two points. We can use these identities in the limit or impose positive semidefiniteness of the specified Gram matrix in the tests at the fixed cutoff. The common left line has inner product one with each of its neighbors, hence

```math
\left(\sum_B w_{AB}\right)^2
  \le(q-1)\left((q-1)\sum_B w_{AB}^2+
  \sum_{B\sim C} w_{AB}w_{AC}\right). \tag{11}
```

Two portions of the latter sum cost $`O(\sum_B w_{AB}^2)`$.
* If the union of all six centers has rank three, the centers of $`C`$ are among boundedly many in the closure of $`A,B`$.
* If the edges have the same $`k`$, at most $`L^2`$ right vertices are possible for fixed $`A,k`$. Indeed all the levels and digits for reversing $`k`$ are fixed by $`A`$. Choose one actual inverse time at which the source cutoff holds. Every other right pair from a transport with this $`k`$ also gives distinct centers at that time. The corresponding labels are divisible by $`Q_k`$ and visibility after division by $`k`$ is unchanged among all those branches by [the inverse formula](transport.md#2-undoing-part-of-the-multiplier). Their election can change but the centers all remain visible.
Use $`2u v\le u^2+v^2`$ and symmetry in each case.

## 2. Geometry and the common divisor

Consider the remaining wedges with $`B\sim C`$, having multipliers $`k,l`$ on $`A,B`$ and $`A,C`$. The four centers of $`B,C`$ have rank three. At least one member $`u`$ of $`A`$ is independent over them. The other belongs to the closure of $`B,u`$ by the first circuit, so there are $`O_q(1)`$ choices of its center given $`u,B`$. We must still control the multiplier choices and the **raw** labels in $`A`$.

Put

```math
g=\gcd(k,l),\qquad k=gr,\qquad l=gr',\qquad T=K/g.
```

Then $`r,r'\in[T,2T)`$ and $`T>P_0/2`$, since $`k\ne l`$ and at least one of $`r,r'`$ contains a pool prime.

At each $`p\mid g`$ the two transports use the same minimum level $`e_p`$, since both minima are attained on the same actual labels of $`A`$. The inverse digit modulo $`p`$ in (9) with $`d=g`$ is the same for both, again by $`A`$. Write $`W_g(B,C)`$ for the following base test.

* The four centers are different and form a circuit.
* They admit representatives and designated levels $`e_p`$ at all $`p\mid g`$, with the minimum of the speed valuations in both pairs equal to $`e_p`$, satisfying the two cleanliness tests of [Transport §1](transport.md#1-the-dilation).
* There is a common inverse digit at each of those primes for division by $`g`$ in (9). For every representative above the minimum at a prime, the resulting child numerator is a unit there.

The last test above the minimum is independent of the choice of $`b`$ in its class modulo $`g`$, since $`v_i/Q_g`$ is divisible by the prime there. For all these tests it suffices to use label data and numerator residues modulo the squares of the primes of $`g`$. Every wedge considered here passes by [Transport §2](transport.md#2-undoing-part-of-the-multiplier), using the witnesses from its two edges separately.

Whenever the test passes, $`e_p`$ is fixed by the two centers of $`B`$ as the lesser denominator valuation. For this observation one only needs the cleanliness tests on the witnesses. The digit for (9) modulo $`p`$ has at most two possibilities since one endpoint of $`B`$ has a minimum label, fixing the digit by the center. There are thus at most $`2^{\omega(g)}`$ data choices at $`g`$, irrespective of the number of representatives. These choices can be listed by the finite tests just given, without measuring the full reduced denominators.

## 3. Recovering the two multipliers

For fixed $`B,C,g`$ and each choice at $`g`$, we bound the number of possible $`k`$ by

```math
e^{O(H)} T^{4\epsilon}.
```

This will use only the records of the base centers. Use [the splitting (6)](multipliers.md#3-reconstructing-labels-after-a-short-part-of-a-multiplication) for $`r`$, so $`r=r_-r_+`$ with $`r_-\le(2T)^{\epsilon}`$. Enumerate all such $`r_-`$ from the pool coprime to $`g`$. For each, at the primes of $`r_-`$ enumerate all designated levels and digits for $`d=g r_-`$ in (9), costing at most $`r_-^2`$ possibilities. At the primes of $`g`$, multiply the known digits by $`Q_{r_-}`$ modulo the prime to use $`Q_d`$ in place of $`Q_g`$. Thus the number of trials is $`O(T^{3\epsilon})`$.

Each trial gives at most one pair of raw labels in $`B`$ by the least eligible representative rule of [Transport §2](transport.md#2-undoing-part-of-the-multiplier). The actual labels of the edge are recovered on a trial since the remaining primes in $`r_+`$ lie in the prescribed band. For each such raw pair, let $`D_B'`$ be its target displacement. The remaining conditions include

```math
gr\mid D_B',\qquad
\tau_{\le 2T}(D_B'/(gr))\le e^{\eta H}(2T)^{\epsilon}.
```

These use only fixed divisibility tests and hence only fixed numerator residues and the labels. If there is any admissible $`r_0`$ in the trial, every possible $`r`$ divides $`r_0\cdot |D_B'/(g r_0)|`$. Splitting divisors over the two factors gives at most

```math
2^{M h}e^{\eta H}(2T)^{\epsilon}
```

possibilities since $`\omega(r_0)\le M h`$. This proves the claimed bound.

For each recovered pair of raw labels and $`k`$, the minimum levels and digits for $`k`$ are fixed by those labels and their numerators. We keep only such data with both labels passing the inverse tests and with common digits at $`g`$ as prescribed. Carry out the same enumeration for $`C,l`$. Including the initial choices at $`g`$, the total number of candidate pairs of data is at most $`e^{O(H)}T^{8\epsilon}`$. For any resulting $`k`$ with its inverse data and any proposed left **centers**, the two actual labels of $`A`$ are prescribed, again by the least eligible rule with $`d=k`$.

## 4. The cost of the outer circuit

In the target limiting law at radius $`R`$ we have

```math
\mathbb E\sum_{B,C} W_g(B,C)
  \ll g\,\tau_{\lceil R/g\rceil}\ll_s (R^2/g)T^{1-\delta}. \tag{12}
```

We use only $`g`$ with $`\omega(g)\le Mh`$ and $`T>P_0/2`$. The implied constants are also allowed the dependence specified at the start. Here the first bound is by transport and the second by the assumed bound with exponent $`3-\delta`$, using $`R/g=2sT`$.

Indeed restrict first to a bounded raw count at the target. For each passing tuple choose one set of witnesses in §2. Use (9) for $`d=g`$ and the common digits, with $`b`$ modulo $`gQ_g`$. Among its $`Q_g`$ compatible values retain those giving unit child numerators at the positive minimum levels. At least half remain for large pools, by the union bound as in [Transport §2](transport.md#2-undoing-part-of-the-multiplier). Above each minimum the unit test already holds. Hence on each of these branches, the child has four distinct centers visible at radius $`\lceil R/g\rceil`$, with the minimum denominator valuation in each pair equal to $`e_p`$ at every $`p\mid g`$. Their circuit test on the witnesses is unchanged.

Bound the parent count by summing those branches with weight $`2/Q_g`$ each. Change variables from $`t'`$ to $`t''=(t'+b/Q_g)/g`$ modulo one, of Jacobian $`dt'=g\,dt''`$. Given a child time and an ordered child tuple, its denominators determine the levels, hence $`Q_g`$. There are at most $`Q_g`$ possible preimages counted in the bound. Indeed $`b\bmod Q_g`$ fixes the target time and centers by the forward affine map. For fixed lifts of both times in $`[0,1)`$ the branch modulo $`gQ_g`$ is then unique. No multiplicity for the choice of representatives is needed since one set of witnesses was chosen per target tuple. This gives a cost of at most $`2g`$ per child ordered tuple, allowing an absolute constant for ordering.

To pass this calculation to limits, first omit the branches where the child raw count is larger than a fixed bound or the child representative and rank tests fail at that bound. At a fixed target count cutoff and fixed pool their omitted weighted integral can be made arbitrarily small. Indeed sum over the finitely many designated level lists and use *all* $`b\bmod gQ_g`$ for each. Their average with uniform $`t'`$ is uniform in the child time, so the cost is bounded by a fixed constant times the probability of the child exception, independently of the sizes of the moving levels. Use tightness and [Preliminaries §1](preliminaries.md#1-records). On the retained branches the measured circuit count at the child cutoff converges and is bounded in the limit by $`\tau_{\lceil R/g\rceil}`$. Remove the target cutoff last by monotone convergence. This proves (12), without an assumption of uniform integrability for finite circuit counts.

## 5. The independent sixth point

For each candidate from §3, let $`m=\operatorname{lcm}(k,l)`$. The center $`u`$ of §2 independent over $`B,C`$ must admit a representative passing (1) of [Preliminaries §2](preliminaries.md#2-an-independent-extension-with-congruence-conditions) at all $`p\mid m`$. The threshold is $`e_p`$ and the digit $`j_p`$ is $`b/(Q_k/p^{e_p})\bmod p`$ from the $`k`$ data or the corresponding digit from the $`l`$ data. The common data at $`g`$ ensure agreement on the overlap. These are finite choices fixed before the extension test. Consequently each candidate costs at most

```math
\frac{2R}{(1-a)m}\ll_s 1/T
```

in expected extensions per base tuple, by the weighted estimate (2). The remaining center of $`A`$ has boundedly many choices, and both raw labels are determined once those centers and the candidate are fixed. A factor of two suffices for choosing which endpoint is independent.

More precisely, at the fixed target cutoff bound the wedge count by the sum over all passing base tuples and candidate tests, all qualifying independent centers, and a constant for the bounded choices. These are bounded record tests at that cutoff and converge after extraction. Then drop the target cutoff on this upper bound and apply (2), with base weight given by the candidate tests. Neither an edge density nor a source-time condition has to be used in the base weight.

Each wedge has weight at most $`e^{O(H)}`$. By (12), after division by $`R^2`$ all the wedges of §2 therefore cost at most

```math
e^{O(H)}\sum_{1\le g\le 2K/P_0}
  \frac1g(K/g)^{-\delta+8\epsilon}
  \ll e^{O(H)}P_0^{-\delta+8\epsilon}
```

in upper limit, by comparison with an integral, since $`0<\delta-8\epsilon<1`$. Summing over at most $`\exp(H+o(H))`$ dyadic ranges gives $`o(1)`$ as the pool grows. From (11), §1 and the first part of [Transport (10)](transport.md#3-the-transport-graph), we obtain

```math
\sum_K R^{-2}\mathbb E\sum_A
  \left(\sum_B w_{AB}\right)^2
  \ll E_h+o(1). \tag{13}
```

The error tends to zero in successive upper limit, first in $`N`$, then in $`h`$.
