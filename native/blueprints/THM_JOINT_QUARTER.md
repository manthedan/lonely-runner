# Concentration after joint deletion

[THM_JOINT_QUARTER](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_VOID_CUT]. Theorem.** There is an absolute $`\eta>0`$ such that for every fixed $`k,C\ge1`$ there are $`D,L<\infty`$ and $`\xi>0`$ as follows. Suppose $`N`$ is sufficiently large and $`V`$ consists of at most $`N`$ distinct positive integers with

```math
p_N(V)<\xi,\qquad \sup_{g\ge1}|V\cap g[DN]|<\xi N.
```

There is one union $`U`$ of at most $`L`$ dyadic bins $`[2^j,2^{j+1})`$ such that

```math
M_V((V\cap U)\setminus(A\cup H))\ge 3/2+\eta,\qquad
M_V((V\cap [B/D,DB])\setminus(A\cup H))\ge 1+\eta. \tag{1}
```

Here $`M_V`$ always uses the original election as in [Scale Cut](THM_AFFINE_SCALE_CUT.md). Both bounds hold simultaneously for **every** ordinary median $`B`$ of $`V`$, every union $`A`$ of at most $`k`$ arbitrary translated progressions of lengths at most $`CN`$, and every $`H\subset V`$ with at most $`\xi N`$ labels per dyadic bin. There is no bound on speeds. In particular if $`|(A\cup H)\cap V|\ge(1/4-\eta/4)N`$ and $`p_N(V)<\xi`$, some $`g[DN]`$ contains at least $`\xi N`$ speeds.

**Step 2 [uses THM_AFFINE_MEDIAN].** Consider a sequence of almost covers with no positive proportion on any centered grid of length $`O(N)`$. Extract $`V=G\sqcup W`$ by [Affine Quarter Step 2](THM_AFFINE_QUARTER.md). At the weighted median $`B_0`$ of $`W`$ use [Affine Median Steps 1–5](THM_AFFINE_MEDIAN.md), including the upper restriction at $`J_N B_0`$. The restricted list still almost covers and has unchanged winners on every retained label. The $`W`$ mass on the scale $`v/B_0\in(0,\infty)`$ is $`\mu\ge1+c_0`$ in the weak limit for an absolute $`c_0>0`$. There is no positive raw mass escaping upwards.

**Step 3 [uses THM_JOINT_REMOVAL].** In the restricted $`W`$ separate the tight scales from the diffuse list as in [Joint Removal](THM_JOINT_REMOVAL.md). Call the union of the tight scales $`Y`$. The top scale, comparable with $`B_0`$, has mass $`\mu`$ and all other scales are slower, of combined limiting mass $`s\le2-\mu`$. Indeed all raw mass on compact subintervals of $`(0,\infty)`$ belongs to the top class up to $`o(N)`$ labels. Use $`B_0`$ for its scale. Take the covering law of Joint Removal on $`Y`$. Counts of packets meeting the ordinary gate have means $`\mu`$ on the top class and $`s`$ on the rest, by separation and the original winning-mass identity there. The losses from competing labels are nonnegative, so vanishing of the total loss suffices on every part.

**Step 4 [uses 3].** Read the top class as a stationary process of intervals. At the common center $`-z/x`$ of a packet, $`x=\lim v/B_0`$, take the longest interval of length $`2/x`$ among its letters with integral finite coordinate, omitting empty packets. This rule is well defined locally: on bounded center windows only finitely many such letters have length above any positive threshold, since then $`x`$ and $`|z|`$ are bounded. The process has mean covered length with multiplicity $`\mu`$ per unit time by the gate identity, and product second factorial measure by the packet law. In particular distinct centers do not coincide.

**Step 5 [uses 4].** Let $`J`$ indicate that every slower scale misses the ordinary gate. It is invariant under top translation and $`a=\Pr(J=1)\ge1-s>0`$. Given $`J=1`$ the top process covers zero almost surely with the same intensity as before. Indeed average any bounded score on a compact rectangle of centers and lengths bounded away from zero over a time interval of length $`T`$. Its variance is $`O(1/T)`$ by the product second factorial measure: only the diagonal term remains and its integrand vanishes for displacements larger than the rectangle width. Pair with $`J`$ and let $`T`$ tend to infinity. Exhaustion gives the claim.

**Step 6 [uses THM_VARIABLE_PALM].** Given $`J=1`$ the pair upper bound is product divided by $`a`$. Apply the stationary clipping argument in [Affine Median Step 11](THM_AFFINE_MEDIAN.md), with clipped mass $`a`$. Hence

```math
1\le \mu-a/2,\qquad \mu+s\ge 3/2+s/2.
```

In fact $`\mu+s\ge3/2+c_1`$ for an absolute $`c_1>0`$. Otherwise along a sequence of these laws $`s\to0`$, $`a\to1`$ and $`\mu\to3/2`$. The **unconditional** top processes have product pairs and vanishing miss probability, excluded by [Variable Palm Step 1](THM_VARIABLE_PALM.md).

**Step 7 [uses 2–6].** Take $`0<3\eta<\min(c_0,c_1)`$. If (1) fails, take $`D,L\to\infty`$, $`\xi\downarrow0`$ and $`N\to\infty`$ along failures. Apply the preceding extraction. A bounded number of dyadic bins, allowed to move with $`N`$, capture at least $`3/2+2\eta`$ of the original winning mass on $`Y`$, by its tight raw tail and tightness within each class. Include also bins containing a fixed ratio window about $`B_0`$ capturing at least $`1+2\eta`$ on the top class. This window contains more than half of $`N`$ labels since individual weights are at most $`2/N`$, hence contains every ordinary median. Squaring its ratio suffices about any such median. Within the chosen bins $`H`$ costs $`o(N)`$ labels uniformly and $`A`$ costs $`o(N)`$ on $`Y`$ by sparsity of $`W`$. This contradicts failure. The last assertion of Step 1 now follows by the same individual weight bound.
