# Localizing the part left by the large-pair bound

[Statements](README.md) · [A law with one small pair](law.md) · [Marked scores](scores.md)

## 1. Blocks

Take a list $`V\subset[1,N^C]`$ of $`O(N)`$ distinct integers, for fixed $`C`$. We call $`g[N^{1+o(1)}]`$ a short grid in this article. This refers to a sequence of grids. We may always enlarge the length to at least $`N`$. We can pass to a subsequence with disjoint blocks $`B_1,B_2,\ldots`$ in the list, possibly finitely many or none, such that

* each fixed block has a positive limiting size in units of $`N`$ and lies in a short grid,
* on every further subsequence, any short grid $`A`$ meeting a fixed $`B_i`$ in $`\gg N`$ elements has $`|(V\cap A)\setminus B_i|=o(N)`$,
* on the residual list after the first $`J`$ blocks the largest possible limiting size in a short grid, even over further subsequences, goes to zero as $`J`$ tends to infinity.

For the last condition use the whole family if $`J`$ exceeds its size. To see these claims, select a short grid on a subsequence attaining the supremum of the limiting sizes on the current remainder, taking the intersection as the next block. If the supremum is zero, stop. It is attained by diagonal choice, using losses at most $`1/j`$ in the exponent and errors tending to zero in the proportions. Continue on nested subsequences and diagonalize, arranging convergence for each fixed block. The successive suprema are summable.

Two short grids with steps $`a,b`$ that meet in $`\gg N`$ elements have $`H(a,b)=N^{o(1)}`$ by counting multiples of their lcm. Their union lies on a short grid of step $`\gcd(a,b)`$. Thus a grid meeting $`B_i`$ in $`\gg N`$ elements cannot contain a positive proportion from the remaining list after $`B_i`$, by maximality at its selection. It cannot contain a positive proportion from any earlier block either, applying the same observation at that earlier stage. This proves the second property, including after the diagonal extraction.

## 2. Three tests on rectangles

Let the three role lists be subsets of $`V`$, allowing overlap. Put finite nonnegative measures $`\mu,\pi`$ on their product with bounded total masses. Suppose every pair projection of $`\mu`$ has atoms $`O(N^{-2})`$. For a rectangle $`A`$ impose three upper bounds, uniform over the indicated rectangles. The positions may be permuted.

1. If $`A`$ is contained in $`\{G^-\nmid X_1,\ G\mid X_2,\ G\mid X_3\}`$ for some $`G\le N^{2C}`$, assume $`\mu(A)\le\pi(A)+o(1)`$. Use $`G^-`$ and the hypothesis on $`M_N`$ of [the law lemma](law.md#1-statement).
2. For fixed $`\delta>0`$, if $`A`$ is contained in $`\{X_1>N^\delta B,\ X_2,X_3\le B\}`$ for some $`B>0`$, assume $`\mu(A)\le\pi(A)+o_\delta(1)`$.
3. For fixed $`\delta>0`$, on **every** rectangle assume

```math
\mu\big(A\cap\{\min_{i<j} H(X_i,X_j)>N^{1+\delta}\}\big)
  \le\pi(A)+o_\delta(1).
\tag{4}
```

Here $`X_i`$ denotes just a label coordinate. Let $`R_J`$ be the complement in the product of $`\bigcup_{i\le J}B_i^3`$. We claim

```math
\limsup_{J\to\infty}\limsup_{N\to\infty}
\big(\mu(R_J)-\pi(R_J)\big)\le0.
\tag{5}
```

When the blocks were extracted on a larger union list than the role lists one uses the same $`R_J`$, intersecting with the relevant lists throughout.

## 3. Proof of the localization

If (5) fails there is $`\epsilon>0`$ and an increasing sequence of $`J`$ with upper limit at least $`2\epsilon`$. For a fixed such $`J`$ take arbitrarily large indices with excess at least $`\epsilon`$. Start with $`R_J`$. Whenever a set of type 1 or type 2, the latter at $`\delta=1/J`$, contains at least $`1/J`$ of the remaining $`\mu`$-mass, remove its intersection with the current region. There are $`O(J)`$ removals. All pieces and the final remainder are disjoint unions of boundedly many rectangles for fixed $`J`$, by partitioning each role by all its membership tests. The removed rectangles cost at most their $`\pi`$-mass plus $`o_J(1)`$ in total. On the final region bound the part with all pair heights above $`N^{1+1/J}`$ by (4) at $`\delta=1/J`$. Consequently at least $`\epsilon/2`$ of $`\mu`$ remains in that region with some pair of height at most $`N^{1+1/J}`$, for all sufficiently large chosen indices.

Select one such index for each successive $`J`$, tending to infinity. Restrict to this remaining small-pair mass and normalize. Its pair atoms are $`O_\epsilon(N^{-2})`$. By the stopping rule every event in the two tests of [the law lemma](law.md#1-statement) has probability at most $`2/(\epsilon J)`$ eventually, since any fixed $`\delta>0`$ exceeds $`1/J`$ eventually. That lemma gives a short grid $`A`$ containing the three coordinates together with probability bounded below on this sequence.

By the marginal atom bounds $`|A\cap V|\gg N`$. The third block property and passage to a further subsequence therefore give a fixed $`i`$ with $`|A\cap B_i|\gg N`$. By the second property the chance of any one of the three coordinates lying in $`A\setminus B_i`$ tends to zero. This contradicts support in $`R_J`$ with $`J\ge i`$, proving (5).
