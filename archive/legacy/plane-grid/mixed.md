# Two sparse winners with a structural selection

[Main results and proof index](README.md)

[Statements](README.md) · [Reduction](cover.md) · [Sparse cube](cubic.md)

## 1. The mixed test

Work after the one-plane reduction in [§§2–3](cover.md#2-polynomial-normalization). The sparse list $`W`$ elects its least speed at every rational center. In two sparse positions use arbitrary sublists with these same masks, allowing a common dilation of the speeds by a fixed positive integer and keeping the masks on the numerators. In the third position take any selection of positive raw labels in one enlarged structural layer as in that reduction. For a hit at numerator $`n`$ require

```math
N(vt-n)\in I_{i,v}\subseteq[-R,R]
```

at the speed in use, where the intervals may vary arbitrarily with the label and position $`i`$ at fixed $`R`$. At each tested sparse label let $`\omega_v`$ be its winning fraction. Use the single masses

```math
m_i=\frac1N\sum_v\omega_v |I_{i,v}|
```

in each position, putting $`\omega_v=1`$ in the raw position and summing only on the respective sublist.

Use [the mixed scores](../grid-blocks/scores.md#1-lists-and-measures). Thus retain only triples at three different rational centers, give each score in $`[0,1]`$, and use a fixed pointwise cap on the sum through each pair of labels in specified positions. Also restrict to times when the enclosing full sparse winning count and full positive raw box count are at most a fixed cutoff. We claim

```math
\mathbb E\sum S\le m_1m_2m_3+o(1). \tag{8}
```

The proof below requires only the linear-scale pair hypothesis (6) in [the reduction](cover.md#3-the-sparse-list-and-the-presentation-classes) on $`W`$ for localization. Dilation leaves it unchanged, preserves sparsity and multiplies the rows by a fixed integer.

By [the mixed consequence (10)](../grid-blocks/scores.md#4-the-two-consequences), it suffices to prove (8) with the sum restricted to triples where all three reduced pair heights exceed $`N^{1+\delta}`$, for every fixed $`\delta>0`$, on every subrectangle. The right side uses the three single masses on that entire rectangle. For this test two axis positions are impossible. Indeed the ratio of two positive labels on the axis is the ratio of their rational second coordinates, of reduced height at most $`N^{1+o(1)}`$. Split each sublist by axis and shifted rows. Upper bounds using the single masses on the resulting products can be added, since the masses add separately in each position.

If both sparse positions are shifted use [Rational planes, Theorem 2](../rational-planes/README.md#3-mixed-estimate), with the original masks from the full sparse list. This permits axis rows in the raw position. We need only the case of a shifted sparse winner, an axis sparse winner and a shifted raw hit. We prove the bound for this case in §§2–3 even without the extra pair-height cutoff. If the axis list has size $`o(N)`$, the result follows from the fixed cap and the $`O_R(N^{-2})`$ distinct-center pair estimate. Otherwise we can assume it has size $`\gg N`$ after passing to a subsequence, whence $`I=N^{o(1)}`$ and $`J=N^{1+o(1)}`$ by counting its $`O(JD^2)`$ possible rows.

## 2. The auxiliary pair law including the axis

In this case we extend [the one-axis estimate (1)](../axis-pairs/README.md#1-statement) for shifted raw selections by dropping the assumption that every short grid contains $`o(N)`$ labels of the axis list. We use the [auxiliary model](../rational-planes/high.md#1-the-model) directly. On the two sparse sublists and the structural presentation replace the functional $`g(A,B)`$ by

```math
\Omega(L,L+1),\qquad L=\lfloor N^{10}\rfloor,
```

taking $`\Omega`$ divisible by the denominators of the structural matrices and by $`v\operatorname{den}(x_v,y_v)`$ at each sparse label in use. We may also take $`\Omega`$ divisible by the integer $`gB`$. Denote new speeds by $`v^*`$. Keep the original mask at each sparse label with its original numerator, reflecting signs and intervals when passing to absolute values.

Here are the hypotheses for the new pair argument.

* A sum of boundedly many rows has coordinates of size $`O(J)`$ and subpower denominator. If in the new kernel, it must vanish by the kernel generator $`(L+1,-L)`$. Thus the structural presentation still has no relations on fixed enlargements. The sparse labels remain distinct even up to sign and remain sparse since each additive relation before reflection persists in the original labels. Splitting by sign and using the Fourier triangle inequality gives sparsity after reflection.
* Each $`v^*`$ is an integral multiple of $`v`$, so the mask is periodic modulo $`|v^*|`$, has its original mean, and decreases under multiplication of the numerator by a positive integer. Intersect the masks with the internal least-speed election on the absolute starred sparse labels in use. For dependent rows the ratio is unchanged and the signs agree, so the old masks already exclude every loser on such a pair. For independent rows the reduced height is at least $`N^{9-o(1)}`$, since any smaller relation by a fixed power margin would give a nonzero kernel vector smaller than the kernel generator after clearing both denominators. Simultaneous hits at the same center on such a pair have probability $`O_R(N^{-10+o(1)})`$. A loss under the additional election implies such a simultaneous hit at enclosing radius, as the other speed is smaller. Thus even in products of three bounded-window counts this intersection costs $`o(1)`$. It enforces at most one retained label per center in the union.

Apply [the unrestricted conditional pair theorem](../slope-colors/README.md#1-statement) to the two starred sparse lists with these intersected masks. We use only the ordinary data $`Z^*`$ of the starred presentation with principal levels. For time uniform modulo $`N!`$, in any joint limit with converging single masses, the distinct-center ordered sparse pair count $`Y^*`$ satisfies

```math
\mathbb E[Y^*\mid Z^*]=\lim m_1 m_2. \tag{9}
```

The pair counts are uniformly integrable. There is no upper height condition on $`\Omega`$ or the starred observations in this theorem. We have therefore obtained the precise input (4) of [the auxiliary pair calculation](../axis-pairs/README.md#2-the-high-model-and-its-conditional-pair-estimate), including after restrictions of the sparse sublists. No conditional calculation involving two axis positions is required.

## 3. Transfer and conclusion

Use [compact exhaustion and transfer for the two different sparse positions](../axis-pairs/README.md#3-compact-exhaustion-and-transfer). We specify why the remaining steps there apply after this replacement.

1. Each pair in (9) has independent rows. The normalized determinant bound of [the pair cuts (7)](../rational-planes/centered.md#1-splitting-by-denominators) omits only $`o(N^2)`$ pairs. These are exactly the row hypotheses used in [the auxiliary calculation after the pair law](../rational-planes/high.md#3-the-plane-supplied-by-each-sparse-pair). The quotient and basis estimates use the inverse of the two-column matrix after normalizing by $`I,J`$. Its entries are subpower on this cut. On an ordinary compact set the third count is bounded. The uniform integrability just proved allows the sparse truncations, and (9) times the ordinary intensity gives the full-layer product in the limiting law. Thus the calculation there, including the zero-level removal, quadrature and prime comparison on nonzero levels, applies to give its selected product identity (10). In the quadrature one uses the **original** numerator masks as in that proof. Divisor bounds concern only the original polynomial labels. The full layer used in this part may include axis rows.
2. In the arithmetic comparison back to the original plane, put the shifted sparse row and the selected shifted structural row first. Then every pair has a shifted row, and the [centered cuts and zero-level argument](../rational-planes/centered.md#1-splitting-by-denominators) apply. For the compact cutoff keep the two sparse rows as the matrix columns, one shifted and one on the axis. As detailed in the cited transfer, the determinant bound, nonzero level and lifted structural window suffice here. Permuting the three positions does not affect admissibility of the separated row and numerator factors with the joint Lipschitz test. The marginal bounds for removing the mask majorants use either sparse position, and the return to the auxiliary model uses its large pair height. For the initial noncompact omission the original pair is uniformly integrable directly by [the same conditional theorem](../slope-colors/README.md#1-statement) with the original masks.

These are the uses of the auxiliary and original pair estimates in that transfer. In particular we need neither its separate repeated-axis argument nor its unstarred conditional calculation by narrow triples. This proves the remaining rectangle bound and hence (8).

Finally (8) gives exactly the mixed cubic input (5) of [the conditional setup](../mixed-subcover/setup.md#2-counts-and-conditioning) by [the raw-to-winner argument](../grid-blocks/cover.md#1-what-is-needed-at-arbitrary-heights). In brief the fixed cutoffs allow removal of sparse-structural coincidences. Use (8) at those cutoffs, take the limiting law and increase the cutoffs. The full structural box with common interval attains equality by the original conditional pair identity and the ordinary intensity. The upper bounds on a selection and its complement therefore attain equality separately. Endpoint meshes give variable intervals. A fixed structural divisibility test on the numerator is handled by the allowed fixed sparse dilation. Inclusion-exclusion and domination by full boxes now give [the structural winner identity](../step-separation/moments.md#3-structural-winners). This conclusion is unconditional.
