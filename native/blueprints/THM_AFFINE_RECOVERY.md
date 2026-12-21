# THM_AFFINE_RECOVERY

[THM_AFFINE_RECOVERY](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_AFFINE_PROBES, THM_AFFINE_MEDIAN].** Take the split $`V=G\sqcup W`$ of [Affine Median](THM_AFFINE_MEDIAN.md) Step 1. In particular $`V`$ almost covers, $`|V|\le N`$, every centered grid of length $`O(N)`$ has $`o(N)`$ labels, $`G`$ is tight on translates of such grids and $`W`$ is sparse on all their translates. Suppose $`W`$ alone has limiting miss $`\gamma>0`$. Write $`D=1`$ for this miss in the limit. Use countably many centered direction steps $`g_i=g_{i,N}`$ from approximations to $`G`$ specified below and put $`B_i=g_i N`$.

   **Theorem.** After further extraction, for any fixed positive integer $`d`$, and almost every $`0<\theta<1/d`$, take $`d`$ deterministic disjoint sublists of $`W`$ of size $`\theta|W|+o(N)`$ each. They can be chosen with the following properties.
   * For each direction $`i`$ use only labels outside a lower cutoff $`v<a_{i,N}B_i`$, with $`a_{i,N}\to0`$ sufficiently slowly. Observe each sublist separately via its ordinary binary misses at the clocks of Step 2. In the limit, each observer gives the **same** posterior of the frame sign class in direction $`i`$ at any fixed clock.
   * On $`D=1`$, for **some** direction and clock the actual class is an atom of that common posterior. In particular the joint law of any two observers on the whole array of directions has singular mass at least $`\gamma`$ relative to product.
   * For at least one fixed direction the actual class at the original time is recovered as an atom with positive probability. In this direction one cutoff per observer suffices, and the common spectral obstruction of [Posterior Spectrum](THM_POSTERIOR_SPECTRUM.md) (1)–(2) holds with experiment-dependent constants and the clocks here.

   The direction or clock in the second assertion may depend on the sample. We do not infer that all the translated progressions are recovered, or that such recovery is impossible.

2. **Step 2 [uses 1].** For tolerances $`\epsilon=1/k`$, $`k\ge1`$, take the finite approximating families in Affine Median Steps 2–3. Within each family use the gcd step for each group of progressions of fixed rational step ratios after extraction. Enumerate the resulting steps over all families as the $`g_i`$, allowing repetitions across families. The distinct steps within a family have escaping reduced ratios. Extract all limiting real ratios in $`[0,\infty]`$. The clock group consists of finite formal expressions

```math
u(t)=q t+\sum_j\left(\frac{b_j}{g_j}
  +\frac{s_j+\tau_j r_j}{g_j N^2}\right), \tag{1}
```

with $`q>0`$, all coefficients rational and $`\tau_j\in[1,2]`$ to be chosen irrational. Composition uses the formal coefficients. The action on data indexed by all clocks is right composition. Use time uniform modulo $`N!`$ and countable extraction of joint laws. Every fixed tuple has an eventual common integral period independent of $`N`$, so its law is invariant in the limit.

   For direction $`i`$ the frame at the identity has the usual Haar law of [Chart Joinings](LEM_CHART_JOININGS.md) Step 1. Take also frames at every clock. Only their own subgroup using index $`i`$ must act by the formula there. For other indices retain the whole translated array without prescribing a map on one frame. All relations used below hold on the joint limit. Let $`Y`$ be the array of $`W`$ misses at (1).

3. **Step 3 [uses 2, THM_AFFINE_MEDIAN].** For the family at tolerance $`\epsilon`$ there is a positive-probability patch $`P`$ of the ordinary real lattices of this family at the identity such that

```math
\Pr(D=1,\ P)\le 5\epsilon\,\Pr(P). \tag{2}
```

Indeed Affine Median Steps 2–3 give conditional probability at most $`\epsilon`$ for a hit by the selected progressions, and at most $`4\epsilon`$ for the omitted members of $`G`$ using centered sparsity. The patch boundaries are null. Since $`V`$ almost covers, (2) follows. Also the ordinary lattices in each such family have the product law there.

4. **Step 4 [uses 2].** Let $`E`$ be the event that **no** actual sign class at any direction and clock is an atom of its conditional law given $`Y`$. This is invariant under (1), since all translates are tested. Suppose it has positive mass and condition on $`E`$. Draw two copies of the entire frame array independently given $`Y`$ under this restriction. Their coupling is invariant. The single-frame marginals on $`E`$ are the original ones by absolute continuity and real-shear ergodicity at the corresponding direction, first at the identity and then by clock invariance.

   Given $`Y`$ in the restricted law, each sign class is diffuse by domination. Each ordinary real lattice at the identity is also diffuse conditionally. Indeed we can apply [Adelic Posterior](THM_ADELIC_POSTERIOR.md) Step 1 in its own clock subgroup to get the original law, using the unmarked chart.

5. **Step 5 [uses 4].** Fix one finite family of Step 3. We claim that all its identity lattices, in **both** copies together, are independent. Split the indices into blocks of comparable $`g_i`$ and order the blocks by increasing size of these steps. Fix a block with representative $`g_*`$ and put $`\lambda_i=\lim g_i/g_*`$ in that block. Normalize each of its real lattices on the left by

```math
D_i=\operatorname{diag}(\sqrt{\lambda_i},
1/\sqrt{\lambda_i}).
```

The shift $`u(t)=t+s/(g_*N^2)`$ acts on the normalized block by the common lower shear $`y\mapsto y+s x`$. Indeed in direction $`i`$ before normalization its shear parameter tends to $`\lambda_i s`$, and on all slower blocks it tends to zero. In particular this statement holds without any transformations of faster coordinates being specified, by projecting the invariant joining. Common rational dilation acts as usual on the block since $`D_i`$ commutes with real axis scalings. As in Chart Joinings Step 1, up to rational reindexing the real transformation under $`q`$ is $`\operatorname{diag}(1,q)`$.

6. **Step 6 [uses 3–5, LEM_CHART_JOININGS].** Within that normalized block, two different lattices from one copy cannot be commensurable up to scale by the original product law and absolute continuity on $`E`$. Between copies this follows from conditional independence and Step 4. For any fixed unimodular lattice the lattices commensurable up to scale form a countable set by rational basis changes and covolume normalization.

   Thus the argument of Chart Joinings Step 4 applies. The rational dilation rules out linkage after a nonzero real shear, and common real-shear invariance gives the product law within the block. The input in [Slope Removal, Frames §§2–3](../../archive/legacy/slope-removal/frames.md#2-when-two-lattices-can-be-linked) only requires the commensurability rule for dilation used in Step 5. Rational shears give full real-shear invariance by continuity. The product law obtained is ergodic for this common shear. Consequently the block is independent of the joint slower blocks. Indeed restriction to any event there preserves shear invariance, hence preserves the block law by absolute continuity. Induct on the number of blocks to prove Step 5.

7. **Step 7 [uses 3,6].** By conditional independence in constructing the two copies and ordinary independence in Step 5, the conditional probability of $`P`$ given $`Y`$ under the restriction is the constant $`\Pr(P)`$, using the second moment. It follows that

```math
\Pr(D=1,E)\Pr(P)=\Pr(D=1,E,P)\le5\epsilon\Pr(P).
```

Using all the tolerances gives $`\Pr(D=1,E)=0`$. In particular, on $`D=1`$ some actual sign class at some clock is an atom given $`Y`$. This use of all clocks in $`E`$ avoids assuming invariance of a single-time atom test under other directions' shifts.

8. **Step 8 [uses 2, THM_SPARSE_POSTERIOR].** For each $`i`$ remove slow labels from $`W`$ by the cutoff of Sparse Posterior Step 2 with $`x_v=v/B_i`$. Denote the miss arrays at all clocks of the remaining and removed lists by $`Y_i^+`$ and $`Y_i^-`$, respectively. Include these in the joint extraction. Their conjunction gives $`Y`$. The array $`Y_i^-`$ is invariant pointwise almost surely under the real-shear subgroup of direction $`i`$, since each fixed probe at slope $`q`$ changes its slow miss with probability at most $`2q|s|a_{i,N}`$ under the shear by $`s`$.

   We claim that any actual sign-class atom given $`Y`$ at the identity in direction $`i`$ is also an actual atom given $`Y_i^+`$. Work on the event $`H`$ that the actual sign class is off the atoms given $`Y_i^+`$. It is invariant under the direction's own clock subgroup. On restriction to $`H`$, if nonnull, the posterior given $`Y_i^+`$ is diffuse and the frame is thus independent of $`Y_i^+`$ by Adelic Posterior Step 1. The marginal remains Haar as above.

9. **Step 9 [uses 8, LEM_CHART_JOININGS].** This independence persists on adjoining $`Y_i^-`$ to the observation under the restriction. Indeed any bounded function of $`Y_i^-`$ has conditional expectation given the frame and $`Y_i^+`$ invariant under simultaneous real shears. On this product it therefore depends only on $`Y_i^+`$. To see this, the shear action on the frame has ergodic product square by [Sparse Posterior](THM_SPARSE_POSTERIOR.md) Step 5. For an invariant function centered in the frame, integrate its product with its conjugate on a second frame over the common $`Y_i^+`$ variable. This gives an invariant kernel on the frame square, constant and centered, hence zero. Testing against functions on the two frames gives that the original centered function vanishes. Thus the sign class is independent also of $`Y`$ on $`H`$ and avoids the countable original atom list given $`Y`$. This proves Step 8. Applying clock translates gives the same conclusion simultaneously at every clock.

10. **Step 10 [uses 2,8, THM_SPARSE_POSTERIOR].** We justify the block estimate (1) in [Posterior Copies](THM_POSTERIOR_COPIES.md) for each $`Y_i^+`$ on this larger set of clocks. Make the slow cutoffs and separate labels escaping to $`x_v=\infty`$ from the part tight in $`(0,\infty)`$ **before** choosing the $`\tau_j`$. For clocks $`u_1,u_2`$ take positive integers $`l_1 q_1=l_2 q_2`$ with $`(l_1,l_2)=1`$. Two hits of a given label require

```math
\|v C_N+(x_v/N)D\tau_i\|\le(l_1+l_2)/N, \tag{3}
```

where $`D=l_1 r_{1,i}-l_2 r_{2,i}`$ is fixed rational and $`C_N`$ uses all the remaining constants after subtraction, independent of $`\tau_i`$. For $`D\ne0`$, conditional on the other parameters, the measure of $`\tau_i`$ in $`[1,2]`$ satisfying (3) is $`O(1/N+1/x_v)`$. The first hit costs $`2/N`$. As in Sparse Posterior Step 3, a summable diagonal and product Lebesgue measure give simultaneous negligible overlap on escaping labels for all such clock pairs at all directions. Fix a good tuple of irrational parameters now.

11. **Step 11 [uses 10].** Within a finite block $`J`$, take its translates by $`hL\tau_i/(g_iN^2)`$ on the right, $`h\in\mathbb Z`$. Comparing clocks from blocks $`h,k`$ changes $`D`$ by $`l_1 q_1(h-k)L`$, leaving $`C_N`$ unchanged. For tight labels restrict to $`a\le x_v\le A`$ at arbitrarily small cost. As in Sparse Posterior Step 4, extract the empirical laws of $`N\|v C_N\|`$ on $`[0,\infty]`$, and delete the high but finite range up to a sufficiently slowly increasing cutoff at arbitrarily small additional cost. For sufficiently large $`L`$ the bounded range violates (3) for every fixed $`h\ne k`$ eventually, since the new absolute coefficient of $`\tau_i`$ is uniformly large. The range above the growing cutoff also violates it for each fixed pair. This proves the required estimate simultaneously by countable extraction. Only the estimate uses these deletions.

12. **Step 12 [uses 7,9,11, THM_POSTERIOR_COPIES].** Give the labels of $`W`$ independent colors as in Posterior Copies Step 3, using the **same** assignment in every direction. Include all the uncolored counts of the separated lists at all clocks in the extraction, as well as all the chart records. For direction $`i`$ apply Posterior Copies Steps 3–7 to the colored observations of its remaining labels, taking the invariant sigma field there for the direction's own clock subgroup. This is sufficient throughout. The posterior of the frame at the identity is equivariant for this subgroup, zero entropy holds under its shear by $`\tau_i`$, and the observation at all clocks is carried by right composition. In applying Step 4 there use only the uncolored data and this direction's colored observations. The single-direction proof gives, for almost every rate, a common posterior and preservation of the actual atom event from the uncolored array $`Y_i^+`$. Transport this conclusion to each translated clock by invariance of the joint experiment. Intersect the countably many full-measure rate sets.

   Steps 7–9 now give the first two assertions at the level of the limiting experiment. In the product of two observer marginals, the probability that their computed posteriors share an atom at a common direction and clock is zero by countability and the atomless prior at each clock.

13. **Step 13 [uses 12, THM_POSTERIOR_COPIES].** Joint deterministic realization follows by Posterior Copies Step 9, testing finite groups of all the directions simultaneously. The sensitivity bound still uses only the number of clocks tested, since one label can change nothing unless hit. Finally, by countability and $`\gamma>0`$ some fixed direction and fixed clock have positive probability of actual atom recovery. By clock invariance this holds also at the identity in that direction. Apply Posterior Copies Step 10 there, using finite binary cylinder scores with the allowed clocks (1). They all have a common fixed integral period for the Fourier comparison.
