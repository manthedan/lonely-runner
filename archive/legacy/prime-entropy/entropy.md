# Entropy per lattice site

[Results and proof index](README.md)

We give all entropy facts needed for the argument, including a conditional independence test for factors of possibly infinite entropy.

## 1. Rates

Use a stationary action of $`L=\mathbb Z[S^{-1}]`$ on a standard probability space, and completed invariant sigma fields as factors. Let $`P`$ be a finite or countable partition with finite Shannon entropy. Write $`P_F`$ for its translates at the sites of a finite set $`F`$. Use Følner sets, meaning nonempty finite sets $`F_i`$ with $`|(F_i+t)\triangle F_i|=o(|F_i|)`$ for each fixed $`t\in L`$. One can take the points of $`d_i^{-1}\mathbb Z`$ in $`[-i,i]`$ through a divisibility exhaustion of the denominators.

For any factor $`\mathcal B`$, including the trivial one,

```math
h(P\mid\mathcal B)
  =\lim_i\frac{H(P_{F_i}\mid\mathcal B)}{|F_i|}
  =\inf_F\frac{H(P_F\mid\mathcal B)}{|F|}. \tag{2}
```

Indeed cover $`F_i`$ by all intersections with translates of a fixed shape $`F`$, so each site occurs $`|F|`$ times. The sum of the conditional entropies dominates $`|F|H(P_{F_i}\mid\mathcal B)`$ by using the chain rule in a common order and reducing the conditioning on each piece. The number of intersecting translates is $`|F_i|+o(|F_i|)`$, and each contribution is at most $`H(P_F\mid\mathcal B)`$. This proves (2).

Write $`h(P)`$ for the unconditional rate and $`h(\mathcal A)`$ for the supremum of rates of finite partitions in a factor. Increasing finite-entropy partitions generating $`\mathcal A`$ under translates give rates tending to this supremum. Indeed adding finitely many fixed translates leaves rates unchanged by the Følner property. For a finite partition with $`k`$ values approximated up to error probability $`e`$, the extra cost per site is at most $`H_2(e)+e\log k`$ by coding the error indicator and correct value, where $`H_2`$ is binary entropy. Countable partitions of finite entropy follow by truncation, and finite partitions in a generated factor admit such approximations by finite words. These arguments also prove subadditivity for joins. The join of all zero entropy factors therefore has entropy zero, by finite approximation. It is the Pinsker factor $`\mathcal P`$.

Every transformation preserving the measure and commuting with the action preserves the Pinsker field in the invertible case. This applies also to conjugacy through an automorphism of $`L`$ since this transports Følner sets. For any finite-index subgroup $`L'`$, the entropy of an $`L`$ factor for $`L'`$ is multiplied by the index. Indeed the union of translates of Følner sets of $`L'`$ by a transversal is Følner in $`L`$. The rate for the partition enlarged by its transversal translates gives the identity on taking suprema. Also, the Pinsker factors coincide. A factor of zero $`L'`$ entropy can be joined with its finitely many translates to give an $`L`$ factor of zero entropy.

## 2. Information and replicas

For finite-entropy partitions define their information rate by

```math
I(P;Q)=h(P)+h(Q)-h(P\vee Q).
```

For several partitions use the sum of the rates minus the joint rate. These quantities are nonnegative and nondecreasing upon refinement in any position, first on each finite word by the chain rule and then for rates. For factors use the supremum over finite partitions, computed by joint refinements of generating observations as in §1. For one partition and a factor,

```math
I(P;\mathcal B)
  =h(P)-h(P\mid\mathcal B)
  =\lim_i |F_i|^{-1} I_{\mathrm{Sh}}(P_{F_i};\mathcal B),
\tag{3}
```

where $`I_{\mathrm{Sh}}`$ is ordinary mutual information. One inequality follows on conditioning on all of $`\mathcal B`$ instead of each finite word. For the other, fix $`F`$ and take a finite partition $`Q`$ in $`\mathcal B`$ with $`H(P_F\mid Q)`$ arbitrarily close to $`H(P_F\mid\mathcal B)`$. The covering argument for (2), now conditioning on $`Q_{F_i}`$, gives

```math
h(P\vee Q)-h(Q)\le H(P_F\mid Q)/|F|.
```

Here use $`Q`$ at the translate origin whenever it belongs to $`F_i`$, and bound the $`o(|F_i|)`$ boundary contributions by $`H(P_F)`$. This proves (3). In particular joining any zero entropy factor to $`\mathcal B`$ does not change the information rate. Indeed finite partitions from that factor leave each of the two joint rates unchanged, and finite approximations suffice.

**Lemma 1.** If $`I(\mathcal A;\mathcal B)=0`$ then $`\mathbb E[f\mid\mathcal B]`$ belongs to the Pinsker factor for every bounded $`\mathcal A`$-measurable $`f`$.

It suffices to use $`f`$ an indicator. Write $`W=\mathbb E[f\mid\mathcal B]`$. Each site has its translate of $`W`$. Conditionally on $`\mathcal B`$ sample $`k`$ independent copies of the whole indicator process. For $`U_i`$ the vector of these $`k`$ samples on $`F_i`$, we have

```math
I_{\mathrm{Sh}}(U_i;\mathcal B)
  \le k I_{\mathrm{Sh}}(f_{F_i};\mathcal B)
  =o_k(|F_i|).
```

This uses conditional independence and ordinary subadditivity, then (3). Partition $`W`$ into $`a`$ intervals with internal endpoints of probability zero. The resulting partition $`V`$ is read from sample averages with site error $`e_k\to0`$. Since $`V_{F_i}`$ belongs to $`\mathcal B`$,

```math
H(V_{F_i})\le I_{\mathrm{Sh}}(U_i;\mathcal B)
  +|F_i|(H_2(e_k)+e_k\log a).
```

First take the rate and then $`k\to\infty`$. This gives $`h(V)=0`$ and all such partitions generate $`W`$.

In particular a finite collection of factors with zero total information rate is conditionally independent given $`\mathcal P`$. Apply the lemma to each factor against the join of all the others and $`\mathcal P`$. Their information rate is zero by the chain rule and (3). Each conditional expectation thus agrees with the expectation given just $`\mathcal P`$, as required.

## 3. Inclusion in the tail

For the canonical process on $`G`$, every event $`A\in\mathcal P`$ is measurable outside any fixed window $`D_0`$ with compact closure. Suppose its indicator has positive conditional entropy $`b`$ given the exterior. Approximate it by an indicator $`B`$ on a larger bounded window $`D_1\supset D_0`$ with $`2H_2(\Pr(A\triangle B))<b`$. The conditional entropy of $`B`$ given the exterior of $`D_0`$ is then greater than $`b/2`$. For each $`F_i`$ choose a fixed positive fraction of its sites with disjoint translates of $`D_1`$. Greedy selection suffices, since $`L\cap(D_1-D_1)`$ is finite. On these sites the chain rule gives entropy of the $`B`$ observations at least $`b/2`$ per selected site. Replacing them by the translates of $`A`$ loses at most $`H_2(\Pr(A\triangle B))`$ per selected site. This contradicts $`h(A)=0`$. In particular

```math
\mathcal P\subseteq\mathcal T.
```

## 4. Projection of the Pinsker field

Write $`\mathcal P(Y)`$ for the Pinsker factor of a factor process $`Y`$. For an integrable $`Y`$ observation $`f`$ one has

```math
\mathbb E[f\mid\mathcal P]
  =\mathbb E[f\mid\mathcal P(Y)].
```

Indeed for every bounded observation of $`\mathcal P`$ its conditional expectation on $`Y`$ belongs to $`\mathcal P(Y)`$ by Lemma 1. The lemma puts the projection in $`\mathcal P`$ and it is measurable in $`Y`$, so the factor it generates has zero entropy there. This proves the identity by duality. The same argument applies for a map intertwining a finite-index subgroup on the original process with the full lattice on $`Y`$, using the finite-index assertion in §1.
