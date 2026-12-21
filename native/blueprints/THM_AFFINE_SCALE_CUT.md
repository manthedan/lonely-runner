# Two independent budgets at a speed cut

[THM_AFFINE_SCALE_CUT](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [OBJ_AFFINE_CUT].** Let $`V=G\sqcup W`$ have at most $`N`$ distinct positive integer speeds, $`N\to\infty`$. Write $`F`$ for the indicator that $`G`$ misses at radius $`1/N`$. Suppose $`G`$ is tight on translated progressions, meaning that for each $`\epsilon>0`$ all but $`\epsilon N`$ of its speeds are in the union of a bounded number of arithmetic progressions of lengths $`O_\epsilon(N)`$. Assume

```math
\sup_{h\in\mathbb Z,g\in\mathbb N}|W\cap(h+g[CN])|=o_C(N)\quad(C>0\ \text{fixed}).
```

Use time uniform modulo $`N!`$. Keep just the smallest speed at each center in the full list. For $`v\in W`$ put $`\ell_v=2/(Nv)`$, $`m_v=\ell_v|E_v|`$ with $`E_v`$ the retained numerators modulo $`v`$, and $`M(U)=\sum_{v\in U}m_v`$.

**Step 2 [1].** Suppose $`V`$ almost covers. Split $`W=S\sqcup D\sqcup X`$ at speeds $`\le B`$, $`(B,RB]`$, $`>RB`$, with $`R\to\infty`$ and $`|D|=o(N)`$. Put $`H=1_{\{S\text{ misses}\}}`$. Then

```math
(1-M(X))\int HF\le o(1).
\tag{1}
```

If $`\liminf\int HF\ge p>0`$, then $`\liminf M(X)\ge1+\delta(p)`$ for some absolute function $`\delta(p)>0`$. This includes $`S=D=\varnothing`$, with $`RB`$ below every speed. In particular if $`\limsup M(X)<1`$ and $`\limsup 2|G|/N<1`$, an almost cover remains on restricting the **whole** list to speeds $`\le B`$ provided also $`|G\cap(B,RB]|=o(N)`$.

**Step 3 [THM_AFFINE_PAIRS, INPUT_AFFINE_AVERAGES].** Use the [colored observations](THM_AFFINE_PAIRS.md) and call bounded tests approximable as in [Averaged Shifts](../../archive/legacy/averaged-shifts/maximal.md#1-a-maximal-version). This includes $`F`$. Indeed take finitely many progressions at fixed tolerance and use the [reduction to independent offsets](../../archive/legacy/averaged-shifts/application.md#3-given-translated-arithmetic-progressions). Mark the selected indices, including rational layers at the requisite levels. Hit boundaries have zero limiting probability by Haar measure, omitting the zero column. The discarded list costs at most twice its relative size. Use consistent extensions on each fixed prefix, extracting for all bounded relations. Equivalently approximate first at a fixed tolerance and pass to that finite system for the entire argument.

**Step 4 [3].** For $`v\in X`$ take any deterministic interval $`I_v\subset[-1,1]`$ and let $`X_v(t)`$ count retained centers with $`(t-c)/\ell_v\in I_v`$. Let $`P`$ be a uniformly bounded approximable test on the one-dimensional presentations of Step 3. Then

```math
\int HP\sum_{v\in X}(X_v-m_v |I_v|)=o(1).
\tag{2}
```

We prove this even for any bounded $`H`$ stable in $`L^1`$ under each displacement $`o(1/(NB))`$. The required $`H`$ has at most $`2NB`$ boundary points per unit time.

**Step 5 [4].** Fix $`T>2`$. In the summand average the product of $`P`$ and the centered count over shifts $`\ell_v y`$, $`-T\le y\le T`$. This replacement costs $`o(1)`$. Indeed the supremum over these lengths of the centered mean absolute increment of $`H`$ tends to zero in $`L^2`$. First smooth $`H`$ on length $`1/(NB\sqrt R)`$, changing it by $`o_{L^2}(1)`$ by stability and boundedness. The smoothed increments are $`O(T/\sqrt R)`$ and the error is bounded by the error at the original point plus its centered maximal function. Use the $`L^2`$ maximal inequality, also on the long circle. After changing variables charge this supremum against the sum of the original counts and their means, bounded in $`L^2`$ by [Cluster Pairs](../../archive/legacy/cluster-pairs/README.md#1-the-theorems).

**Step 6 [5].** Write

```math
Q_v(t,z)=\frac1{2T}\int_{-T}^T 1_{I_v}(z+y)P(t+\ell_v y)\,dy.
```

The new sum paired with $`H`$ is exactly

```math
\sum_{v\in X}\left(\sum_{c} Q_v(t,(t-c)/\ell_v)-m_v\int Q_v(t,z)\,dz\right),
\tag{3}
```

where $`c`$ runs over the retained lifts of $`v`$. For $`|P|\le1`$ these kernels vanish outside $`|z|\le T+1`$, are bounded by $`1/T`$ and are $`1/T`$-Lipschitz in $`z`$.

**Step 7 [3,6].** Approximate (3) by finitely many deterministic label classes and intervals of $`z`$ with bounded approximable coefficients. Freeze $`z`$ and the endpoints of $`I_v`$ on a fixed fine mesh. Each resulting integral uses at most two one-sided averages with lengths a constant times $`\ell_v`$ and fixed bounded coefficients. Apply the simultaneous version of Averaged Shifts to all lengths and refine the classes. Clip coefficients to $`[-1/T,1/T]`$. The supremum error over $`v,z`$ tends to zero in $`L^2`$ in the successive approximation limits. The error in (3) also tends to zero in $`L^2`$, since that supremum is bounded and the enclosing counts have uniformly integrable squares at fixed $`T`$.

**Step 8 [7, THM_AFFINE_PAIRS].** Center the approximations by the same rule as (3). On expanding the square, all distinct-center terms cancel against the centering terms up to $`o(1)`$ by [Affine Pairs, (2)](THM_AFFINE_PAIRS.md), using products of the bounded approximable coefficients. The same-center term costs at most $`2(T+1)M(X)/T^2+o(1)`$ by the first moment. Pass through the approximations and send $`T\to\infty`$ to get (2). In particular take $`P=F`$ with full hits. On $`HF=1`$ the remaining winners cover except for $`o(1)`$ probability, giving (1).

**Step 9 [8, THM_RETAINED_SIZE].** Write $`Z_u`$ for the number of single winning intervals in $`X`$ containing both $`t,t+u`$ in the same lift and put

```math
s(u)=\sum_{v\in X}m_v\min(u/\ell_v,1),\quad E=HF,\qquad u\ge0.
```

At any $`h=O(1/(NRB))`$, $`h>0`$, we have

```math
\mathbb E_{u\in[h,2h]}\int E(t)E(t+u)(Z_u-M(X)+s(u))\,dt=o(1).
```

First replace $`H(t+u)`$ by $`H(t)`$ by stability and the second moment. Partition $`[h,2h]`$ into $`J`$ equal intervals and freeze $`Z_u,s(u)`$ at the left ends. Monotonicity and $`\int Z_u=M(X)-s(u)`$ give total error $`O(1/J)`$. Now (2) applies with $`P`$ equal to $`F`$ times the shift average of $`F`$ on the bin. Send $`J\to\infty`$.

**Step 10 [9].** Follow [the two-time comparison](../../archive/legacy/grid-remainder/comparison.md#2-two-times). If $`M(X)\le1+\delta`$ along a subsequence, take $`s(h)=2\delta`$ with $`h\le2/(NRB)`$, possible by (1) for small fixed $`\delta`$. For fixed $`1\le j<J`$ apply Step 9 at $`jh`$. Both endpoints in $`E`$ must be covered up to $`o(1)`$. Unless the same interval covers both, at least two intervals change membership. The [retained change estimate](../../archive/legacy/uniform-turnover/product.md) applies to the original winner masks, which are nonincreasing under divisibility of the numerator gcd. With $`\gamma=1/10000`$ it gives

```math
(s(jh)-\delta)\mathbb E_{u\in[h,2h]}\int E(t)E(t+ju)\,dt
  \ll s(jh)^{1+\gamma}+o(1).
```

Since $`2\delta\le s(jh)\le2J\delta`$, taking $`J>2/p`$ then sufficiently small $`\delta`$ contradicts the sum over pairs among $`E(t+iu)`$, $`0\le i<J`$. Indeed their sum $`D'`$ satisfies $`\mathbb E D'(D'-1)\ge2(J\int E-1)`$.

**Step 11 [8].** In the last assertion of Step 2, (1) first removes $`D,X`$. The speeds of $`G`$ in the middle band can also be dropped. The remaining speeds above $`RB`$ alone have raw mass bounded away from one. The [speed cutoff proof](../../archive/legacy/fixed-height/scales.md) now applies directly to this separated split. Its enlarged fast count bounds coverage of the slow miss set by the fast mass times the measure of that set plus $`o(1)`$. Hence the slow list almost covers.
