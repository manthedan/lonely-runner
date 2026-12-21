# [LEM_SIEVE_HULL](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [sieve distance]. Use Haar probability $`m`$ on $`\widehat{\mathbb Z}`$. Let $`P_r=\{s:(r,s)=1\}`$ and $`\rho(r)=m(P_r)=\prod_{p\mid r}(1-1/p)>0`$ almost surely by the finite expected reciprocal sum. For a set $`A`$ of positive measure, take all probabilities $`\nu\ll m`$ on $`A`$ and define

```math
G_\nu(s)=\int\frac{1_{P_r}(s)}{\rho(r)}\,d\nu(r),\qquad
d(A)=\inf_\nu\|G_\nu-1\|_1.
```

Each sampled law in the integral is invariant under $`s\mapsto\pm s+jr`$ for every integer $`j`$. Its density is increasing in the availability bits $`u_p(s)=1_{p\nmid s}`$. We give a criterion for a strictly positive distance and its sharp qualitative meaning for large-prime restrictions.

Step 2 [refinement]. Conditioning $`\nu`$ on an event of probability $`\alpha>0`$ gives $`\nu'`$ satisfying

```math
\alpha\|G_{\nu'}-1\|_1\le\|G_\nu-1\|_1,\qquad
\nu(p\mid r)\le p\|G_\nu-1\|_1/2. \tag{1}
```

Indeed all the sampled laws dominate Haar on increasing events, by forcing the indicated independent bits to one. Apply this to the increasing set $`\{G_{\nu'}>1\}`$, using the positive part identity for variation. Then test the single bit $`u_p`$. Consequently arbitrarily small error permits restriction to one prescribed-precision unit cylinder, choosing its residue: at modulus $`M`$, first take the error so small that unit classes together have probability over $`1/2`$, then retain one class of probability at least $`1/(2M)`$.

Step 3 [dual]. For $`d(A)>\lambda>0`$, there exists a single measurable function $`0\le b\le1`$ of the availability bits, increasing in each of them, such that

```math
\mathbb E[b(s)\mid s\in P_r]\ge \mathbb E b+\lambda/2 \tag{2}
```

for a.e. $`r\in A`$. Conversely (2) implies $`d(A)\ge\lambda`$. Separate the convex set of densities from the open $`L^1`$ ball of radius $`\lambda`$ about one by a functional of norm one. Shift and divide by two. Testing every $`\nu`$ gives the inequality for a.e. $`r`$. Condition first on the availability bits, which preserves all those integrals. The converse follows by testing $`2b-1`$.

Step 4 [monotonicity]. For each bit $`u_p`$ in turn, if its two function values at $`0,1`$ are decreasing replace them by their Haar average. This keeps the global mean and can only increase every average conditioned on $`P_r`$: that bit is either unchanged in law or forced to one. The operation preserves order in previously treated bits since its two output values are coordinatewise increasing functions of the two inputs. Take a weak-star limit in the bounded functions of the bits along a subsequence. Each functional in (2) is continuous there whenever $`\rho(r)>0`$. The limit has an increasing version by taking the limsup of its finite-bit conditional means, which preserve the coordinate inequalities and converge a.e. by martingale convergence.

Step 5 [one common rare event]. For $`P\to\infty`$ put $`b_P=\mathbb E[b\mid (u_p)_{p>P}]`$. Then $`b_P`$ tends to $`\mathbb E b`$ in $`L^1`$ by cylinder approximation. The increasing event

```math
B_P=\{b_P\ge\mathbb E b+\lambda/4\}
```

therefore has vanishing probability. Every $`r`$ of (2) avoiding all primes through $`P`$ has $`m(B_P\mid P_r)\ge\lambda/4`$, since its conditioning leaves low bits unchanged and independent of the others. In particular $`\rho(r)\le 4m(B_P)/\lambda`$ on this part of $`A`$, up to null sets.

Step 6 [rate]. For every fixed $`H>0`$ and all sufficiently large $`P`$,

```math
m\{r\in A:p\nmid r\ (p\le P)\}\le \exp(-P^H).
```

Indeed with $`Y=P^{H+1}`$ the prime product from $`P`$ to $`Y`$ tends to $`1/(H+1)`$ by [Mertens](../../archive/legacy/primitive-matching/matching-stability.md#6-the-elementary-product-estimate). Thus Step 5 requires $`\sum_{p>Y,\ p\mid r}1/p\ge1/2`$ eventually. Its exponential moment at $`Y`$ is at most $`\exp(2Y\sum_{n>Y}n^{-2})=O(1)`$, proving the claim.

Step 7 [barrier to finite-prime localization]. This mechanism by itself cannot force all of $`A`$ into a finite union of prime divisibility classes. There are $`A`$ with $`d(A)>0`$ such that for a.e. $`s`$ and every $`P`$, the set of $`r\in A`$ avoiding all primes through $`P`$ and coprime to $`s`$ has positive measure. To see this take disjoint successive finite prime blocks $`I_j`$ with $`\lambda_j=\sum_{p\in I_j}1/p\ge 2^{j+8}`$ for $`j\ge1`$. Let $`A`$ be the union of the conditions $`\sum_{p\in I_j,p\mid r}1/p\ge3\lambda_j/4`$. For a.e. $`s`$ its prime reciprocal sum is finite, so in a sufficiently late block one may insist on $`r`$ divisible by every prime there not dividing $`s`$ while retaining all the required avoidances, at positive probability. Yet the event that some block has at most $`\lambda_j/2`$ prime divisors of $`s`$ has probability at most $`\sum_j4/\lambda_j`$ by Chebyshev, and conditional probability at least $`1/2`$ for each $`P_r`$ from $`A`$ with $`\rho(r)>0`$, by Markov on a witnessing block. Its indicator gives (2).

Step 8 [second moment, checks]. By Tonelli, allowing infinity,

```math
\|G_\nu-1\|_2^2
  =\iint\left(\frac1{\rho((r,r'))}-1\right)d\nu(r)d\nu(r')
  =\sum_{d>1\ \mathrm{squarefree}} \frac{\nu(d\mid r)^2}{\varphi(d)}.
```

In the middle expression use primes dividing both arguments. This follows by integrating the product of the two densities, then expanding over those common primes. The common_masks oracle checks 4,000 conditional comparisons, 175 sublaw bounds and 1,600 pair terms, including 995 two-value replacements.
