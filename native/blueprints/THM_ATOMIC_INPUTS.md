# THM_ATOMIC_INPUTS

[THM_ATOMIC_INPUTS](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_CHART_POSTERIOR, OBJ_CHART_INPUTS].** Let $`C`$ be a full marked chart of [Chart Joinings](LEM_CHART_JOININGS.md), with sign class $`\bar A`$. Take any joint law with observations $`B,Y_1,Y_2,\ldots`$ invariant under all the common clocks there, on standard Borel spaces. Allow any positive finite number of inputs as well. Let $`\nu`$ be the law of $`(B,Y_1,Y_2,\ldots)`$ and $`\pi`$ the reference law obtained by keeping $`B`$ and sampling all $`Y_i`$ independently given $`B`$, each with its own original conditional law.

   **Theorem.** On the absolutely continuous part of $`\nu`$ relative to $`\pi`$, the atoms of the conditional sign-class law given all observations belong to the union of the atom lists given $`(B,Y_i)`$ separately. Off this union the conditional **marked** law, when normalized if nonzero, is the original law. In particular conditional independence given $`B`$ suffices. For arbitrary dependence the probability of an actual new atom is at most the singular mass of $`\nu`$ relative to $`\pi`$.

   This is a chart analogue of [Independent Inputs](../../archive/legacy/independent-inputs/README.md#1-location-theorem). The proof uses the joint independence of any number of distinct sign classes. It does not require a variance bound on an output point process.

2. **Step 2 [uses 1, THM_ADELIC_POSTERIOR].** Restrict the joint law to the absolutely continuous region and to $`\bar A`$ off the union of the separate lists. These are invariant events up to null sets since the clocks are countable and all conditional laws are equivariant. If this restriction has positive probability, normalize it. The marginal of $`C`$ remains its original law by ergodicity and absolute continuity. Under this new law the conditional sign class given any one $`(B,Y_i)`$ is atomless by domination before normalization.

   We will prove that under this law $`C`$ is independent of every finite initial segment together with $`B`$. This suffices by measurable approximation. Indeed it makes the conditional law on the restriction the original marked law, with atomless sign class. It also suffices to prove atomlessness given each such segment, by [Adelic Posterior](THM_ADELIC_POSTERIOR.md) Step 1.

3. **Step 3 [uses 2].** Suppose otherwise and take a shortest segment producing atoms on a set of positive probability. Its length $`r`$ is at least two. Put $`Y=(Y_1,\ldots,Y_{r-1})`$, $`Z=Y_r`$. Both separate observations with $`B`$ have diffuse conditional sign classes. The law of $`(B,Y,Z)`$ under the restriction has density $`f`$ relative to the corresponding projection of $`\pi`$, a reference in which $`Y,Z`$ are conditionally independent. This invariant density need not be bounded.

   Given $`(B,Y,Z)`$, write $`P`$ for the sign-class law under the restriction. For some fixed integer $`l\ge1`$ the event that there is an atom of mass at least $`1/l`$ has positive probability. There are at most $`l`$ such atoms. Under the reference $`\pi`$, mark a cell present with probability $`\min(1,f)`$ if this list is nonempty, zero otherwise. In a present cell sample from the restricted conditional chart law further conditioned on having sign class on this list. Use arbitrary dummy lists on null fibers. The resulting subprobability on the data and a chart in a present cell has positive mass $`\lambda`$ and is dominated by $`l`$ times the restricted joint law. The rule is equivariant in distribution.

4. **Step 4 [uses 3, LEM_CHART_JOININGS].** Under the reference, draw $`B`$ once. Given $`B`$, take $`n`$ independent copies of $`Y`$ and $`n`$ independent copies of $`Z`$, independently of each other. In the $`n^2`$ cells use Step 3 with fresh independent randomization. Almost surely no two present charts have the same sign class. Indeed two cells in the same row are independent given $`B`$ and its row value, with atomless class on presence by the domination and Step 3. Use columns for a shared column, and only $`B`$ when neither index agrees.

   Conditional on the full binary mask of present cells, their marked charts are independent with their original law. Conditioning on the mask preserves invariance. Every present marginal is absolutely continuous with respect to the original law, hence the same by ergodicity. Now apply [Chart Joinings](LEM_CHART_JOININGS.md) Step 2 to this tuple.

5. **Step 5 [uses 4].** Partition the sign space into $`q=16l`$ equal-probability Borel pieces. In each cell the list in Step 3 determines a list of at most $`l`$ possible piece indices. Approximate this as a finite-valued measurable function under the reference marginal on $`(B,Y,Z)`$ with error at most $`\lambda/16`$ by a finite table on partitions of $`B,Y,Z`$, each of size at most $`a`$ independent of $`n`$. Such tables suffice by finite rectangle approximation. Require the output always to have size at most $`l`$.

   Let $`M`$ be the number of present cells and $`E`$ the number there whose actual piece indices the table misses. We have $`\mathbb E M=\lambda n^2`$ and $`\mathbb E E\le\lambda n^2/16`$. Thus $`\mathbb E(M-2E)\ge7\lambda n^2/8`$. With probability bounded below independently of $`n`$ we have $`M\ge\lambda n^2/2`$ and $`E\le M/2`$, by considering $`M-2E\ge\lambda n^2/2`$.

6. **Step 6 [uses 4,5].** Given a mask with $`M`$ present cells their actual piece indices are independent uniform. There are at most $`a^{2n+1}`$ choices of table inputs for the whole square. Even allowing every choice after seeing all indices, the probability of success on at least half the present cells is at most

```math
a^{2n+1}\,2^M(l/q)^{M/2}=a^{2n+1}2^{-M}
```

by enumerating successful subsets. This tends uniformly to zero for $`M\ge\lambda n^2/2`$, a contradiction proving Step 2 and the theorem.

7. **Step 7 [uses 1, THM_ADELIC_POSTERIOR].** For instance let gap observations in [Adelic Posterior](THM_ADELIC_POSTERIOR.md) Step 5 be measurable functions of the joint observations here. This includes the union rule on sublists. If the marked chart is separately independent of every $`(B,Y_i)`$ then the joint observation law has singular mass at least the limiting complement miss $`\gamma`$ relative to $`\pi`$. Indeed on the absolutely continuous region the conditional chart has its original law, with positive miss probability, so a complement miss must lie in the singular region. This criterion makes no independence assertion for arbitrary sublists.
