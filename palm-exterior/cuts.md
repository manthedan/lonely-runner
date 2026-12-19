# Conditional means and cuts

[Theorems](README.md) · [Prime comparison](comparison.md)

## 1. Conditioning by one sparse count

Use the notation of [Theorem 1](README.md#1-the-mixed-moment). Write $`\mathcal Z`$ for the ordinary lattice data of the presentation, including offsets and all fixed principal levels. Take joint limits of the counts and observations in the proof, extracting further for any fixed choices. We use the same letters for counts and their limits. The narrowed counts below occur at **fixed** primes in taking the limit in $`N`$.

Here are the conditional facts we need.

* The squares of each sparse count are uniformly integrable by the [sparse pair theorem](../slope-colors/README.md#1-statement). The full box count for the observed layer, at a fixed bounded interval and with any fixed congruence on its numerator, is observable in $`\mathcal Z`$ in the limit, and its first moments converge. We use the [ordinary window and complement argument](../step-separation/moments.md#2-two-sparse-hits-and-a-structural-selection). In particular the mean for $`m\mid l`$ is the limit of the number of columns times the interval length divided by $`mN`$. We take boxes with null boundaries and omit the zero column.
* Under weighting by $`X`$ the law of $`\mathcal Z`$ **together with interior counts** is multiplied by $`\mu_X`$. Allow any finite collection of restrictions of $`Y`$ keeping the interior election, changing any intervals and taking times $`pt`$ for fixed positive integers $`p`$. This vector is periodic with period $`1/d`$. Translation by $`1/d`$ permutes the centers of the interior list preserving their order of election. There are $`O(NB)`$ boundaries per unit interval for each count. A bounded function of this vector qualifies as the periodic weight in [Relative affine, Theorem 1](../relative-affine/README.md#1-the-projection-result). Product tests and uniform integrability of the weighting count give the assertion. It applies for each restriction of $`X`$, with its own mean. For nonnegative functions of the limiting observations use monotone convergence.
* In particular the conditional means and covariances of interior counts given $`\mathcal Z`$ are unchanged by this weighting whenever its mass is positive. A count at $`pt`$ is a sparse count on the dilated list with the same numerator rules. We use the [two-count theorem](../slope-colors/README.md#1-statement) for these moments, including the common-center term. For a single count with mean $`a`$ the conditional variance is $`a`$.
* For an arbitrary horizontal selection with a common structural interval we have $`\mathbb E[XT]=\mu_X\mu_T`$ in the limiting law by the [one-count assertion for arbitrary colors](../free-colors/README.md#2-a-pair-of-columns-before-adding-the-distinguished-colors). Indeed each individual column can be chosen on a countable system of local charts and paired with an independent one. Sum the nonnegative terms. Divisibility by $`m`$ is visible at level $`m`$. With a cutoff on the full box count the finite expectations converge as well by uniform integrability of $`X`$.

We may use separate elections throughout. At common scaled radius $`\sigma>0`$ the product of the sparse counts has expectation tending to the product of their means by the second fact and uniform integrability. This is $`O(\sigma^2)`$. A center lost to a smaller speed in the other list contributes at least $`\sigma`$ times the length of the losing interval at scaled radius one. Hence the total length lost at radius one tends to zero by sending $`\sigma`$ to zero. The common election gives the same limiting counts at every fixed radius.

## 2. A bounded comparison

Give the structural count one common interval $`J`$ and let $`F`$ be the full box count with that interval, including $`m\mid l`$. Put $`T_L=T1_{\{F\le L\}}`$ for a fixed positive integer $`L`$. We will prove for every fixed positive integer $`K`$

```math
\limsup_N\mathbb E[X\min(Y,K)T_L]\le\mu_X\mu_Y\mu_T. \tag{1}
```

Constants may depend on the presentation, box, $`m`$ and enclosing scaled radius $`A`$ of all three tests. We may prune $`U`$ once, retaining all surviving masks, so that for every fixed $`C>0`$

```math
\#\{(x,w):x\in U,\ w\text{ in the full box},
\ \max(x,|w|)/\gcd(x,|w|)\le CN\}=o(N^2).
\tag{2}
```

Use the [deletion and cross extension](../slope-colors/pairs.md#1-enclosing-count-and-reduction). The absolute speeds in the full box have bounded multiplicity. The deleted $`X`$ mean is negligible, sufficient with both cutoffs. We can ignore common centers of $`X`$ and the box in (1), by [progression coincidence](../progressions/coincidence.md) and uniform integrability of $`X`$. A negative $`w`$ uses the corresponding signed numerator.

## 3. Rectangles decided by one prime

Take primes $`p\equiv1\bmod m`$. Let $`e=e_p`$ be the least $`p`$-adic valuation of the entries of $`s_N`$ and $`h_N`$, putting $`\nu_p(0)=\infty`$. It can vary with $`N`$. For sublists $`U',V'`$ assume for some $`1\le h\le e`$

```math
p^h\mid x\quad(x\in U'),\qquad p^h\nmid y\quad(y\in V').
```

Keep the masks and denote the counts by $`X',Y'`$. Uniformly in these choices we have

```math
\limsup_N\mathbb E[X'Y'T_L]\le
  \mu_{X'}\mu_{Y'}\mu_T+o_{p\to\infty}(1). \tag{3}
```

Indeed truncate $`X'`$ at a fixed large bound, with uniformly small error by uniform integrability of both sparse squares. Average over shifts by $`mu/p^h`$ for $`u\bmod p^h`$. They preserve $`T_L`$ exactly, since every speed in its full layer is divisible by $`p^h`$. The $`X'`$ hits shift by integer numerators. Only the $`p`$-part of the numerator gcd can change. A change requires a numerator divisible by $`p`$ before or after, costing $`O(1/p)`$ in mean. Thus the truncated factor is invariant up to $`o_{p\to\infty}(1)`$ in $`L^2`$ at fixed truncation. Holding it and $`T_L`$ fixed, we can average $`Y'`$ alone. This is the projection onto $`p^h t\bmod1`$ since $`Y'`$ is one-periodic and $`p\nmid m`$. It differs from its mean by $`o_{p\to\infty}(1)`$ in $`L^2`$ by [projection of winning intervals](../projection-cuts/README.md#1-the-projection-theorem), since the distinct denominator reciprocal sum is at most $`1/(p-1)`$. Remove the truncation and bound the limiting $`\mathbb E[X'T_L]`$ by $`\mu_{X'}\mu_T`$ using §1. This proves (3), with fixed $`L`$.

## 4. The remaining rows

Fix $`0<\delta<1/4`$. For each prime put

```math
b_p(x)=\min(\nu_p(x),e_p),\qquad
\mathcal B_p=\{(x,y):\nu_p(y)< b_p(x)\}.
```

Start with $`U\times V`$. If for some sufficiently large fixed prime in use more than $`\delta N^2`$ pairs of $`\mathcal B_p`$ remain in the limit, remove the remaining part of one rectangle as in §3 containing at least $`c\delta^2N^2`$ such pairs, with $`c>0`$ absolute.

To find a cut, sort the two lists by $`b_p(x)`$ and $`\nu_p(y)`$ in increasing order, putting exterior labels first in ties. Divide the sorted list into consecutive groups of at most $`\lfloor\delta N/8\rfloor`$ labels. At most $`\delta N^2/4`$ pairs lie within groups. One of the $`O(1/\delta)`$ group boundaries separates enough remaining bad pairs, with the interior label earlier. The maximum interior valuation before this boundary is strictly less than the minimum exterior level after it by the tie rule. Take the latter level for $`h`$.

There are $`O(\delta^{-2})`$ deletions. The part removed at each step is a disjoint union of boundedly many rectangles at fixed $`\delta`$, by Boolean refinement. We take subsequences for all these sizes, means and the countably many remaining bad fractions. Choose the initial prime threshold so large that the upper errors in (3) sum to at most $`\delta`$. Indeed the number of rectangles is bounded in advance and (3) is uniform. When splitting (1) we can sum the separate upper bounds because for each exterior label truncation of a sum of interior counts is subadditive. On removed pairs we simply use the untruncated $`Y'`$ in (3).

Partition what remains into rows $`U_i\times V_i`$, with disjoint $`U_i`$ and a fixed allowed interior set for each. Write $`r_i=|U_i|/N`$. The remaining pairs in $`\mathcal B_p`$ have upper limiting size at most $`\delta N^2`$ at every prime under consideration. For each nonempty row and each such prime choose $`0\le h_i\le e_p`$ so at most a fraction $`\sqrt\delta`$ of its exterior labels have $`b_p(x)>h_i`$, and at least this fraction have $`b_p(x)\ge h_i`$.

Call the $`y\in V_i`$ with valuation below $`h_i`$ low and the others high. Put $`l_i=\#\{\text{low labels in } V_i\}/N`$. Pairing low labels with the latter exterior fraction gives

```math
\limsup_N\sum_i r_i l_i\le\sqrt\delta,\qquad
  \limsup_N\sum_i r_i\sqrt{l_i}\le\delta^{1/4}. \tag{4}
```

These bounds are independent of the number of rows. The [prime comparison](comparison.md) will exploit both.
