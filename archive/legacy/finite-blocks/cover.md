# Loss of coverage

[Results](README.md) · [The frequency spaces](spaces.md)

## 1. A short displacement for one block

We prove the individual bound in [Theorem 3](README.md#2-a-consequence-for-covers). Work in a typical [ordered component](components.md#1-rates-and-ordering). Use $`w_i=\int\ell\,d\alpha_i`$ for the contribution from coset $`i`$. Fix a finite list of cosets within one block. By the definition of a block we can fix maps

```math
M_i:U_1\to U_i,\qquad M_i v=d_i v,\qquad M_i u_1=d_i u_i
```

with finite idèles $`d_i`$, numbering the list from 1 and using the identity for the first. On finite tensors these maps intertwine the projections,

```math
P_i M_i=M_i P_1.
```

Indeed $`\lambda_i M_i=d_i\lambda_1`$. Thus on hidden spaces there are continuous linear coordinate changes taking $`\iota_1(v)`$ to $`\iota_i(M_i v)`$ by applying the rational matrices in the real and finite coordinates.

Use [the simultaneous position extension](components.md#2-the-lattice-of-one-coset). Fix $`\epsilon>0`$. In each hidden space take a compact set $`A_i`$ such that for the time range $`[-2b,2b]`$ the expected number of actual members outside $`A_i`$ per unit $`F`$ volume is less than $`\epsilon`$. This is possible by (4). Fix relatively compact open neighborhoods $`A'_i`$ of these sets. For each positive integer $`J`$ we can find a nonzero vector $`v\in U_1`$ with

```math
A_i+k\iota_i(M_i v)\subset A'_i
  \quad(0\le k<J) \tag{11}
```

for every $`i`$ in the list, such that $`v`$ occurs as a difference of two actual finite coordinates in the first coset on some realizations in this component.

In fact choose a compact hidden set of positive mass in the first coset for the unit time window by (4). Cover it by finitely many open sets small enough that a difference of two positions in any one set gives (11), using continuity and compactness. Take the finite coordinates in a sufficiently large compact open subgroup of $`F`$. The expected number of actual members in the test exceeds the size of the cover by (4). On some realizations two members are in the same set. Their displacement $`v`$ has the required property by the lattice rule.

Almost surely, every actual nonzero finite displacement, after multiplication by any positive integer clearing its poles, belongs to $`pK`$ for infinitely many primes $`p`$. Indeed this holds for Haar almost every finite displacement by independence of prime coordinates on $`K`$ and divergence of the sum of reciprocal primes, after exhausting the denominators. Use the full pair law and compact exhaustion. The property persists in typical components and their extensions. Thus in the choice above we may also require it for $`v`$.

Choose an integer $`D>0`$ with $`DM_i v\in K`$ for every selected $`i`$. Take a prime $`p>2D`$ with $`Dv\in pK`$ at which every $`d_i`$ is a unit. Then the positive rational

```math
q=\frac{D\lfloor p/D\rfloor}{p}
\in[1/2,1]
```

satisfies $`q M_i v\in K`$ for all $`i`$.

## 2. Counting translated candidates

Almost surely in the component, for every positive rational $`q`$ the configuration after dilation by $`q`$ covers in the ordinary cell. This uses invariance on the original law and countability, so applies to the choice in §1 without any uniform bound on $`D,p`$. To cover zero after dilation, a point must have had its finite coordinate in $`q^{-1}K`$ and its time in $`[-\ell(x)/(2q),\ell(x)/(2q)]\subset[-2b,2b]`$.

For coset $`i`$ the probability that any such member was outside $`A_i`$ is at most $`q\epsilon`$ since $`|q^{-1}K|=q`$. Otherwise a contributing member yields at least $`J`$ distinct candidates of the lattice translate in

```math
q^{-1}K\times A'_i.
```

Indeed add the lattice vectors associated with $`k M_i v`$ for $`0\le k<J`$, using (11). The expected number of candidates, counting the entire lattice translate within the region, is $`q |A'_i|`$ by Haar measure. Thus the probability of a contribution is at most $`\epsilon+|A'_i|/J`$.

By (2) the expected number of contributions from the complement of the finite list is exactly $`m-\sum_i w_i`$, since the factor $`q`$ from finite volume cancels $`1/q`$ from time. By coverage,

```math
1\le m-\sum_i w_i+
  \sum_i\big(\epsilon+|A'_i|/J\big).
```

First send $`J`$ to infinity, then $`\epsilon`$ to zero. Exhausting by finite lists proves the asserted bound on the block.

## 3. All blocks

Condition on the list of component rate measures for the blocks together with the component rate measure for the residual process $`Z`$. Index the blocks by the least index of a constituent coset. The product factorial laws of each list persist by [Components §1](components.md#1-rates-and-ordering). The conditional first moment assertions in [Theorem 2](README.md#1-stationary-process) hold after giving these rates in place of the entire component. For example, any one block has its specified first intensity even after all other blocks are also observed. The total block contribution is at most two and each individual one is at most one by §2.

These are exactly the hypotheses of [the numerical gap argument](../prime-decoding/gaps.md#2-keeping-a-gap-when-adding-a-block). For clarity, each block of weight $`w`$ can be added to a sublist of blocks with loss of at most the factor $`1-w`$ in the lower bound for a miss, by its conditional first moment. A single block has miss probability at least $`1/8`$ by the two-time calculation there. If two blocks each have weight above $`31/32`$, their joint miss probability is at least $`1/1024`$ by the same calculation, at times separated so that the sum of the two means of left-only contributions is $`1/16`$. Adding the small blocks gives [the bound](../prime-decoding/gaps.md#3-two-large-blocks-suffice) $`15/16384`$ in every case, almost surely given the rates.

Lastly, observing all of $`Y`$ also preserves the residual first intensity. On the event of a miss by $`Y`$ the conditional expected contribution of $`Z`$ is therefore at least one. In particular $`Y`$ has total weight at most one and thus miss probability at least $`1/8`$ by the two-time calculation on $`Y`$ itself. Use [the sixteen-time calculation](../mark-queries/application.md#2-consequence-for-a-cover) on these two lists. Its hypotheses consist of the separate product pair formulas, the constant first intensity of $`Z`$ given $`Y`$, the cover and the positive miss probability just established. This gives $`\int\ell\,d\alpha_Z\ge1+1/2048`$. The conclusion holds without the ordering as the rates of $`Y,Z`$ are intrinsic and do not depend on it. This proves (1).
