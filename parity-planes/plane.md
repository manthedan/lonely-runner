# A gap below the planar subgroup threshold

[Main results and proof index](README.md)

**Theorem D.** There exist $`\epsilon>0`$ and $`p_0`$ such that a zero-sum-free tuple of length $`4p-2`$ in $`\mathbb F_p^3\oplus C_2`$ for a prime $`p>p_0`$ has fewer than $`(3-\epsilon)p`$ projections in every plane through zero. No assumption on the density of marks is needed.

The [mixed-order flag lemma with an elementary quotient](tools.md#2-cancellation-along-mixed-rows) will be used with orders $`p,2p`$ in the plane times $`C_2`$ and a single extra quotient coordinate.

**Proof.** Assume there are such planes with $`3p+o(p)`$ terms along a sequence. Their sizes are at most $`3p-3`$ by [the elementary length test](tools.md#1-length-lines-and-planes). Every nonempty projected zero in the plane is minimal and has length in $`[p+1,2p-1]`$. Thus the entire list on this plane, augmented by a one in the last coordinate, is zero-sum-free in $`\mathbb F_p^3`$, regardless of its mark. Ordinary flag stability of Gao, Geroldinger, Wang and Zeng gives three rows of $`p+o(p)`$ indexed positions. Choose an actual term in each row for the ordered basis. The last coordinate makes every sum of earlier coefficients zero, so the first two projected rows are constant, say $`A,B`$, and independent by the line bound. The third consists of

```math
-a_iA-b_i B,\qquad a_i+b_i=\sigma-1
```

for a nonzero scalar $`\sigma`$. Indeed only a multiple of the difference of the first two augmented vectors can be added to the third, and independence from their span gives $`\sigma\ne0`$.

We show that a single projection occurs $`p-o(p)`$ times in the third row. Otherwise its largest multiplicity stays below $`(1-\delta)p`$ for some $`\delta>0`$ on a subsequence. If $`\sigma=1`$ it lies on a line through zero, so truncation to $`p-o(p)`$ positions of size below $`p`$ gives a zero-sum-free list on that line. This forces concentration by [cyclic concentration](tools.md#3-cyclic-concentration). Take $`\sigma\ne1`$. Use the [phase model](phases.md) on $`(1,\sigma,a_i,b_i)`$ with phases $`k,s,x,y`$. The two constant stocks correct any third-row selection with interior correction counts. Since the result has length in $`[p+1,2p-1]`$ and its residue is $`\sigma`$ times the selected count, we obtain

```math
\{x\}+\{y\}+k=1+\{s\}
```

off all cuts. If $`s`$ has a free part, the gradient of $`x`$ or $`y`$ must be proportional to it to compensate an interior cut. Then the corresponding coefficient is constant on all occupied types, implying concentration by the fixed sum. Hence $`\sigma`$ is rational. If $`x`$ has a free part then $`y`$ rotates oppositely and the two fractional parts can have constant sum under this variation only if their arguments sum to zero modulo one. This forces $`\sigma=1`$.

Thus all labels are rational on the types. Both $`x,y`$ are variable and their gradients cannot be proportional as their sum is a nonzero multiple of $`k`$. Hence neither has an interior cut. By the grid bound in Section 2 of the phase tools, each has a zero coefficient and its other coefficients have a common sign. That sign must be positive. A pure selection from a type with zero coefficient at a small positive count fraction and count divisible by all denominators has correction count exactly zero on that coordinate, while the other correction and the length phase are interior. Approaching that selection with positive fractions on the other types and zero count residues would give a different limiting length if the sign were negative. But now letting all count fractions decrease to zero with zero residues makes the left side tend to zero, impossible. This proves concentration.

We have three projected stocks of size $`p-o(p)`$ spanning a plane. They are pairwise independent. By varying their unique projected relation, the mark argument in Section 2 of the [four-stock theorem](four.md) forces two homogeneous odd stocks with opposite relation coefficients and one homogeneous even stock. This argument needs only the support of the relation, here exactly three positions. The even projection and either odd projection give an order-$`p`$, order-$`2p`$ mixed flag of deficit $`o(p)`$ in the plane times $`C_2`$. Apply the flag extension with elementary quotient of rank one. This is a contradiction.
