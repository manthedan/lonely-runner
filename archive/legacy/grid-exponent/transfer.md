# From excess over a product to one elected list

[Main results and proof index](README.md)

## 1. Transfer statement

Fix $`b\ge1`$, $`C,R>0`$ and $`N\to\infty`$. Use three lists $`V_i`$ of $`O(N)`$ distinct positive integer speeds at most $`N^C`$, allowing overlaps. A score $`S_t(x,y,z)\in[0,1]`$ on an ordered label triple can be positive only at three hits $`|vt-n|\le R/N`$ with distinct rational centers. The scores may depend on the whole experiment at uniform time $`t`$ modulo one. Put

```math
\mu(x,y,z)=\mathbb E S_t(x,y,z),\qquad
D(x,y,z)=\frac{\max(x,y,z)}{\gcd(x,y,z)}.
```

Assume the sum of the scores at a time is uniformly integrable and each pair projection of $`\mu`$ has atoms $`O(N^{-2})`$.

For instance both conditions hold under a fixed pointwise bound on the sum of scores through any two labels in specified positions if at most one label at each center can participate in each position. The pair estimate follows from the [distinct-center bound](../divisibility-panels/rank.md#1-sampling-divisors). For uniform integrability, the total is at most the pair cap times the square of the number of distinct centers in the union at radius $`R/N`$. Apply the [uniform tail theorem](../distinct-tails/README.md).

Use a nonnegative measure $`\pi`$ on the product, of bounded mass, and integers $`M_N`$ satisfying $`(\log\log N)\log M_N=o(\log N)`$. Write $`G^-=G/\gcd(G,M_N)`$. Assume for every rectangle $`A`$, uniformly in its choice,

```math
\begin{aligned}
  \mu(A)&\le\pi(A)+o(1) &&\text{on private rectangles},\\
  \mu(A\cap\{D>L_N\})&\le\pi(A)+o(1)&&\text{for }L_N=N^{b+o(1)}.
\end{aligned} \tag{4}
```

The second line needs only one choice of $`L_N`$. A rectangle is private if contained, up to permuting the roles, in

```math
\{G^-\nmid x,\ G\mid y,\ G\mid z\}
  \quad\text{for some integer }1\le G\le N^{2C}.
```

**Proposition.** If $`\mu`$ exceeds $`\pi`$ in total mass by a fixed positive amount, then on a subsequence each list contains $`\gg N`$ elements on a grid of length $`N^{b+o(1)}`$. In fact a product of the three grids has $`\mu`$-mass bounded below.

## 2. Localization

Suppose the excess is at least $`\epsilon>0`$. For a fixed $`J`$ remove private events of the displayed form in turn as long as each carries at least $`1/J`$ of the remaining $`\mu`$-mass. There are $`O(J)`$ steps, and the removed portions and remainder are each disjoint unions of boundedly many rectangles at fixed $`J`$. Charge each removed portion by the first line of (4) and the mass at $`D>L_N`$ still left by the second. Since the reference mass is used only once, at least $`\epsilon/2`$ of $`\mu`$ remains with $`D\le L_N`$ for large $`N`$ at fixed $`J`$. Let $`J\to\infty`$ sufficiently slowly.

On this residual mass every private event has mass $`o(1)`$ uniformly. The pair cap persists. The proof of [grid extraction](../shared-grids/README.md#1-the-hypotheses) works on laws supported by $`D\le L_N`$ even without the speed test in (2) there. In fact that test is used only to infer [inequality (8)](../shared-grids/factors.md#1-size-and-approximation), now immediate with $`F=\gcd(x,y,z)`$. The pair-height bound (1) there follows from $`H(x,y)\le D`$.

It remains to verify that we can use the winner hypothesis on a positive fraction of this mass, including when each list has elected its own winners.

## 3. A common election obtained by thinning

Let $`A_t`$ be the number of **raw** hits at the enclosing radius $`R/N`$ on the union of the three lists, counting each speed just once. We have $`\mathbb E A_t=O(1)`$. By uniform integrability of the total score, restricting to $`A_t\le L`$ for a sufficiently large fixed integer $`L`$ loses at most $`\epsilon/4`$ of the mass. Use here the scores on the residual label set from §2.

Independently keep each speed in the union with probability $`1/2`$, using the same bit for all its occurrences. Restrict the scores further to those whose three labels survive and win in this thinned union. At a scored triple the three speeds are distinct for large $`N`$ because a speed has at most one numerator in the enclosing window. Each competitor that could prevent a win is a smaller speed at that same center. It also has a raw hit in the enclosing window. None can be one of the three designated labels, by distinctness of centers and uniqueness of its active numerator.

Thus keeping these three and deleting every other active speed suffices. Given the original time, the probability of doing so is $`2^{-A_t}\ge2^{-L}`$. After averaging over time we may choose one deterministic thinning with remaining mass at least $`2^{-L}\epsilon/4`$. On restricting each list to surviving labels and normalizing, all the pair and private-event bounds persist. The sum of the remaining scores at a time is bounded by $`L^3`$. Consequently these laws satisfy the [winner domination (3)](../shared-grids/README.md#1-the-hypotheses) on the thinned union. The extraction theorem gives the proposition. There is no comparison of new single means with the reference measure $`\pi`$ at this step.
