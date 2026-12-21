# Passing to one grid

[Theorems](README.md) · [The mixed moment](batches.md)

## 1. Reduction

We prove [Theorem 2](README.md#2-application-to-almost-covers). Reduce to a fixed polynomial height by [the sublist theorem](../fixed-height/README.md). Dividing a sublist by a common factor $`b`$ preserves avoidance. A grid of step $`a`$ becomes a subset of a grid of step $`a/\gcd(a,b)`$ of at most the same length. The condition of having no positive-proportion sparse sublist on the remaining labels is inherited since multiplication by $`b`$ preserves additive energy. Any final grid scales back with unchanged length.

Use the [prefix and presentation reduction](../grid-blocks/cover.md#1-what-is-needed-at-arbitrary-heights) with this polynomial bound. Write $`W`$ for the sparse list and $`G,P`$ for the one-dimensional and higher-dimensional classes. In particular, after pruning,

```math
\#\{(v,w)\in W^2:\max(v,w)/\gcd(v,w)\le CN\}=o_C(N^2)
  \quad(C>0\text{ fixed}).
\tag{1}
```

The sparse list has only $`o(N)`$ labels off the two grids, by the hypothesis. We may drop them. All such deletions preserve almost coverage by the union bound and preserve the prefix minimality property as in the cited reduction. Use fresh elections after pruning.

We use the [criterion for shortened intervals](../raw-common/README.md#1-criterion). Its sparse cubic input is exactly [the estimate on one or two grids](../affine-gaps/transfer.md#2-one-or-two-grids), through equation (2) there. This estimate only involves $`W`$ and (1). The rest of the list plays no role in its proof. We verify the other input, for which we allow $`W`$ to lie on **any fixed finite number** of grids of length $`N^{4/3+o(1)}`$.

## 2. The mixed test

As in [the raw-to-winner argument](../step-separation/moments.md#2-two-sparse-hits-and-a-structural-selection), take two interval counts with the same election in $`W`$, using arbitrary sublists and intervals of bounded scaled errors. Take a raw count $`T`$ on any selection of positive speeds in one fixed higher-dimensional box, including the fixed enlargements needed for the structural election. It is enough to prove in the joint limiting law

```math
\mathbb E[D T]\le\mu_1\mu_2\mu_T, \tag{2}
```

where $`D`$ counts ordered pairs of the sparse hits at distinct centers, and the means refer to the three single counts. We allow a common fixed positive integer dilation of the sparse speeds. Indeed, a structural test $`m\mid l`$ reduces to this by changing time to $`t/m`$, dividing the structural interval by $`m`$ and multiplying the sparse speeds by $`m`$. Their numerator masks are unchanged under this correspondence. Time uniform modulo $`N!`$ gives uniform time modulo one after the change. The dilated speeds obey the same hypotheses, with the steps multiplied by $`m`$.

We use [nested enlargements](../gap-grids/README.md#2-preparing-the-lists). For each nonempty grid of step $`a`$ and length $`L`$ form the sets

```math
C_j=\{v>0:d_j\mid v,\ v\le B_j\},\qquad
d_j=a/\gcd(a,D_N^{2j}),\qquad
B_j=aL(\log N)^j,
```

where $`D_N`$ is from the [simultaneous projection corollary](../projected-hits/cuts.md). Take $`0\le j\le J_N`$ with $`J_N\to\infty`$ sufficiently slowly to retain $`B_j/d_j\le N^{4/3+o(1)}`$.
For each grid choose $`j<J_N`$ with $`o(N)`$ labels in $`C_{j+1}\setminus C_j`$, counting both $`W`$ and the positive speeds of the tested full box. This is possible since their total size is $`O(N)`$. Omit all these differences. Such omissions do not change the limiting counts or single means even when re-electing within the sparse list. Each new sparse winner hitting in the enclosing centered interval has a removed smaller label hitting at the same center.

For each chosen enlargement write $`C=C_j`$, $`d=d_j`$, $`B=B_j`$. Every remaining label outside satisfies

```math
v>B\log N\qquad\text{or}\qquad d/\gcd(d,D_N^2)\nmid v.
\tag{3}
```

These are exterior labels as in [Theorem 1](README.md#1-the-mixed-moment), since the second test implies that $`d/\gcd(d,v)`$ divides $`d`$ but fails to divide $`D_N`$. If any such divisor divides the random residue in condition (1) of Theorem 1, so does a prime power dividing $`d`$ but absent from $`D_N`$. Use just the first absent power at each prime. Their reciprocal sum tends to zero by the [two prime ranges of the projection corollary](../projected-hits/cuts.md), since every nonempty step is of polynomial size.

Assign each sparse label to one of its enlarged grids. For each ordered choice of assigned families let $`C`$ be the enlargement of the **first** family. Split the second family into labels inside and outside $`C`$. For the outside part apply Theorem 1 with $`V=W\cap C`$ and $`U=W\setminus C`$, selecting the requested two sublists. The common election on $`W`$ has no repeated centers in this product. We get the product of the three single means.

## 3. Two sparse hits inside

The sparse positions now both lie in $`C`$. In the limiting law we can use the internal election of $`W\cap C`$ for them, by the [shrinking-radius argument](cuts.md#1-conditioning-by-one-sparse-count). In estimates at finite size this only enlarges the counts. Truncate to the event that both the enclosing centered sparse winner count and the enclosing full raw box count are at most a fixed integer $`K`$. The enclosing sparse count can use the internal election. The truncated tests pass to joint limits of the counts. We may discard common sparse and structural centers by [progression coincidence](../progressions/coincidence.md). In particular the units of mass on the remaining ordered triples have a cap $`K`$ through each fixed pair at a time.

Split the structural selection into the exterior and interior of $`C`$. For the exterior retain only the first $`K`$ speeds at each center, among that exterior selection, before applying the interval test. This keeps all its hits under the cutoff, since an earlier speed at that center also hits the enclosing centered interval. The retention depends only on the numerator gcd with the speed, and the total weight per center is at most $`K`$. Drop the other cutoffs and bound the sparse factor by the number of distinct-center pairs using the internal election, truncated at $`K^2`$. This bounded function is periodic with period $`1/d`$ and has $`O(NB)`$ boundaries per unit interval. Its upper limiting mean is at most the product of the two sparse means by the [pair law](../slope-colors/README.md#1-statement).

The retained exterior count factors against this function up to $`o(1)`$. Split by (3). For the divisibility alternative use [the projection theorem](../projection-cuts/README.md#1-the-projection-theorem) with the prime-power union bound of §2 and divide weights by $`K`$. One can split $`O(N)`$ labels into boundedly many lists of size at most $`N`$. For the speed alternative use [the smoothing argument for faster speeds](../relative-grid/outer.md#2-faster-speeds) with smoothing radius $`1/(NB\sqrt{\log N})`$. The boundary neighborhoods have total measure $`O(1/\sqrt{\log N})`$ and the total smoothed weight per center is $`O(K/\sqrt{\log N})`$. The second moment before smoothing is bounded by the center cap and the distinct-center mesh estimate. Thus the exterior contribution has the required upper bound using its raw mean.

If the interior structural selection is $`o(N)`$ its truncated contribution vanishes. Otherwise pass to a subsequence with at least $`cN`$ interior columns for some $`c>0`$. The layer has speed

```math
w=w_0+\sum_{j=1}^r b_j i_j,\qquad |i_j|\le L_j,
  \qquad \prod_j L_j\asymp N,\quad \min_j L_j\to\infty,
```

with the [absence of relations on fixed enlargements](../mixed-subcover/setup.md#1-lists-and-presentations). For each coordinate there is a fiber with $`\gg L_j`$ interior labels. Two of their indices differ by $`q_j`$ with $`1\le q_j=O(1)`$, and two differ by $`\gg L_j`$. Hence $`d\mid q_j b_j`$ and $`|b_j| L_j\ll B`$. Set

```math
d'=d/\gcd(d,\prod_j q_j).
```

Then $`d'`$ divides every $`b_j`$ and also $`w_0`$ by any one interior label. Also $`|w_0|\ll B`$. Divide the whole box and $`W\cap C`$ by $`d'`$. Now their scaled coefficients and speeds are $`O(B/d)=N^{4/3+o(1)}`$ or smaller. The pair condition (1), sparsity and the internal election are preserved. Apply [the mixed estimate (4)](../relative-grid/README.md#2-bounds-under-a-pair-hypothesis) with the scores above, averaging over the time lifts after division if necessary. The hit and election tests are measurable in the divided coordinates and the caps survive averaging. In a simultaneous hit the distances between centers are $`O(1/(Nd'))`$, so distinct centers remain distinct under this time multiplication, even modulo one. This gives the requested product bound for the interior part also.

Sum over the finite partition, then send $`K`$ to infinity in the limiting law. The ordered sparse pair means add as products of the two original single means, since all changes of election cost $`o(1)`$. We have proved (2).

## 4. Conclusion

For a full box and common structural interval we have equality in (2) by the [conditional sparse pair identity](../free-colors/README.md#1-substitution-lemma). Complementation and mesh approximation give equality for every selection and interval assignment, including the numerator conditions of §2 by the same change of time. This gives the raw input for the [structural winner calculation](../step-separation/moments.md#3-structural-winners), including each fixed merger. Its finite inclusion-exclusion and exhaustion now give the mixed input of the [shortened interval criterion](../raw-common/README.md#1-criterion). With two grids §1 gives its remaining input, proving (3) of [Theorem 2](README.md#2-application-to-almost-covers).

With more grids the same argument proves the mixed identity. For the pure sparse cubic, a triple assigned to three distinct families need not have two positions on the same grid. The proof gives no general bound on that contribution.
