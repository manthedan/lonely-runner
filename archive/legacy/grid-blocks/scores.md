# Two cubic estimates from the large-pair test

[Statements](README.md) · [Localization](local.md) · [Starting grids](steps.md)

## 1. Lists and measures

Use polynomially bounded labels throughout, with any fixed upper exponent $`C`$ sufficiently large for all lists in use. A sparse list $`W`$ of at most $`N`$ distinct positive integers has additive energy $`o(N^3)`$, counting ordered solutions to $`x+y=z+w`$. We assume

```math
\#\{(v,w)\in W^2:H(v,w)\le JN\}=o_J(N^2)
  \qquad(J>0\text{ fixed}).
\tag{6}
```

Here $`H(v,w)=\max(v,w)/\gcd(v,w)`$. Use the internal election of $`W`$, retaining the least speed at each rational center. Restriction of a role to some labels preserves this election. A speed $`v`$ contributes a hit at an integer numerator $`n`$ if

```math
N(vt-n)\in I_v,
```

where $`t`$ is uniform modulo one and the intervals are within a fixed $`[-R,R]`$. For sparse roles the hit must also win. A raw role uses every numerator. We use two kinds of test.

* **Sparse.** Use three copies of $`W`$, with $`I_v=[-1,1]`$.
* **Mixed.** Use two copies of $`W`$, allowing a common dilation by any fixed positive integer, and one raw role from a fixed enlarged box of a single layer of a higher-dimensional presentation as in [the mixed argument](../step-separation/moments.md#2-two-sparse-hits-and-a-structural-selection). Use arbitrary intervals, varying with role and label. The dilation gives the same election rule on the dilated list, since the speeds share the dilation and the numerator tests are unchanged.

In the mixed test we allow any selection of the positive labels in the raw box. We recall its properties. Its labels are $`v_0+\sum b_i j_i`$ on an integer box $`|j_i|\le L_i`$ in fixed dimension, with $`\prod L_i\asymp N`$, $`\min L_i\to\infty`$ and no nonzero relation on fixed enlargements as in [the mixed bound (4)](../relative-grid/README.md#2-bounds-under-a-pair-hypothesis). It comes with the ordinary and structured observations of [the substitution lemma](../free-colors/README.md#1-substitution-lemma). We will use its first moment with one additional line. All positive labels in the box are distinct for large $`N`$.

Use nonnegative scores on ordered triples of hits, at most one per triple, zero unless the three centers are distinct, with a fixed pointwise cap through every pair of labels in specified positions. Retain scores only at times when the full sparse winning count and, if used, the full positive raw box count, at enclosing radius $`R/N`$, are at most a fixed integer $`K`$. Apply the sparse cutoff to the actual speeds, including the dilation if present. Thus the total score is bounded. The score may use all other data at that time.

Let $`\mu`$ denote the expected scores as a measure on triples of labels. Let $`\pi`$ be the product of the single hit means, with the indicated election but without cutoffs. For each position its single mass is bounded, and every pair projection of $`\mu`$ has atoms $`O_{R,K}(N^{-2})`$ by the cap and the [distinct-center pair estimate](../divisibility-panels/rank.md#1-sampling-divisors). The enclosing symmetric intervals suffice for that estimate.

Our **large-pair test** is (4) of [the localization](local.md#2-three-tests-on-rectangles), for each fixed $`\delta>0`$, including all subrectangles and with $`\mu,\pi`$ just defined. We first prove that the other two tests there hold without additional assumptions.

## 2. One outside position

Write $`A_1,A_2,A_3`$ for the sets of labels in a rectangle, with the outside position placed first. Denote the three single masses there by $`m_1,m_2,m_3`$. In the first position use the original winning count restricted to $`A_1`$ if sparse. If raw, keep in $`A_1`$ only the first $`K`$ speeds incident to each center, in increasing speed order. Every contributing raw hit survives this restriction, because each smaller speed there also hits the enclosing interval. In either case the outside count $`Z`$ has gcd-dependent marks of total weight at most $`K`$ at any center, $`\mathbb E Z\le m_1`$ and $`\|Z\|_2=O_{R,K}(1)`$ by [the variance bound](../projection-cuts/scales.md).

Inside, count ordered pairs from $`A_2,A_3`$ at distinct centers with the prescribed tests and original sparse masks, clipping the pair count at $`K^2`$. Call the result $`F`$. The scores are bounded in sum by $`Z F`$. Also

```math
\mathbb E F\le m_2m_3+o(1).
\tag{7}
```

For two sparse roles remove the clipping and use the [marked pair formula (6)](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) with (6) here. Its total absolute error over distinct labels is $`o(1)`$ as in [the inside-pair calculation](../step-separation/products.md#3-summing-the-inside-pairs). For one sparse and one raw role use the last paragraph of that calculation. In detail, upper bound $`F`$ by the product of the separate single counts each clipped at $`K^2`$. In a joint limiting law the unclipped product has expectation given by the two limiting means multiplied. Indeed sum the individual raw column tests, each requiring just one additional line in the conditional first moment, first on compact charts and then by nonnegative exhaustion. The raw count has its limiting mean by the full-window bound there. The clipped product is bounded, which proves (7). This argument also gives

```math
\mathbb E\big[X_{\mathrm{sp}}\min(K^2,X_{\mathrm{raw}})\big]
  \le m_{\mathrm{sp}}m_{\mathrm{raw}}+o(1)
\tag{8}
```

for the indicated single counts since the sparse count is uniformly integrable. We may include any deterministic bounded nonnegative label weights in the sparse single by splitting into level sets and using the uniform estimate on sublists. Uniformity in these arguments follows by working on any sequence of choices and passing to further joint limits.

For the fast test of [Localization §2](local.md#2-three-tests-on-rectangles), $`F`$ has $`O(NB)`$ boundary points since the inside speeds are at most $`B`$. The outside speeds exceed $`N^\delta B`$. By [the fast-speed calculation](../step-separation/products.md#2-treating-one-role-separately) at ratio $`N^\delta`$, $`\mathbb E Z F=\mathbb E Z\,\mathbb E F+o(1)`$. This proves the test.

For the divisibility test take the same $`D_N`$, $`M_N=D_N^2`$ and $`G_0=G/\gcd(G,D_N)`$ as in [the estimate on divisibility rectangles](../high-steps/covering.md#3-rectangles-defined-by-divisibility). The inner sparse masks may use $`\gcd(n,v/G_0)`$ instead of $`\gcd(n,v)`$ with probability of any change $`o(1)`$ by that calculation. The raw hits already translate correctly. The resulting clipped statistic is measurable in $`G_0 t`$ modulo one, so [the simultaneous projection](../projected-hits/cuts.md) gives $`\mathbb E Z F=\mathbb E Z\,\mathbb E F+o(1)`$, using Cauchy–Schwarz to undo the modification. One may split any list of size $`O(N)`$ into boundedly many lists for projection and divide all weights by $`K`$ first. This proves the first test.

## 3. An internal block

Take the blocks of [Localization §1](local.md#1-blocks) on the union of the full sparse list at its actual speeds and, when present, the full positive raw box. One block $`B`$ of fixed index lies in $`g[L]`$ with $`L=N^{1+o(1)}`$. For sparse speeds there the election restricted to $`B`$ has single masses differing by $`o(1)`$ in total from the full election restricted to $`B`$.

Indeed a label $`v\in B`$ loses an internal winning center $`n/v`$ only to some smaller label $`w\notin B`$ on the sparse list. Put $`d=g/\gcd(g,w)`$. We must have $`d\mid n`$ since $`g\mid v`$ and $`v\mid nw`$. If $`d\nmid D_N`$ then some prime $`p\mid g`$ above or at the cutoff $`P`$ of [the projection proof](../projected-hits/cuts.md) divides $`n`$, or one of its excluded small-prime powers $`p^{1+\lfloor4\log\log N/\log p\rfloor}`$ divides both $`g`$ and $`n`$. Uniformly the fraction of these numerators is $`o(1)`$ by that proof, as $`g`$ is polynomially bounded. If $`d\mid D_N`$, all such smaller labels are in

```math
\frac{g}{\gcd(g,D_N)}[D_N L].
```

This short grid contains $`B`$, so it supplies only $`o(N)`$ labels outside $`B`$. At enclosing symmetric radius an internal winning interval lost to such a label is contained in its interval at the same center. Since the internal winners have one owner per center, the sum of lost lengths at those centers is $`o(1)`$ by the raw first moment of the outside labels. This proves the single-mass comparison.

In the mixed test, if the block has only $`o(N)`$ raw labels its internal triples cost $`o(1)`$ by the pair cap. Otherwise work on a subsequence with $`\gg N`$ of them. In each index direction of the full raw box there is a fiber with $`\gg L_i`$ selected labels of this block. Two indices have a nonzero bounded difference, and two have difference $`\gg L_i`$. Thus for some bounded positive integer $`d_i`$ we have

```math
g\mid d_i b_i,\qquad |b_i|L_i\ll gL.
```

Put $`g'=g/\gcd(g,\prod d_i)`$. Every coefficient is divisible by $`g'`$, as is $`v_0`$ by one selected value. Also $`|v_0|\ll gL`$. After division by $`g'`$, all the scaled coefficients are bounded by $`N^{1+o(1)}`$ and the absence of relations is unchanged. The sparse labels in the block divide by the same $`g'`$ and have the same height bound. Their energy and pair condition persist.

Use the sparse election within the block, which enlarges the allowed masks. After common division all required hits are read at $`g't`$ modulo one. Average the scores over the lifts if they use information external to this test. Pair caps survive averaging, and equality of centers is unchanged for hits on the same real lift. Therefore [the local mixed bound (4)](../relative-grid/README.md#2-bounds-under-a-pair-hypothesis) applies with the entire divided presentation and any raw selection within the block. By the election comparison this gives

```math
\mu(B^3)\le\pi(B^3)+o(1).
\tag{9}
```

## 4. The two consequences

Suppose the large-pair test holds. In the mixed setting sum (9) on the first $`J`$ blocks and use (5) of [Localization](local.md#2-three-tests-on-rectangles) on the remainder, taking the upper limit in $`N`$ first. We obtain

```math
\mu(\text{all})\le\pi(\text{all})+o(1).
\tag{10}
```

For the sparse setting we need only one form of the scores. Let $`X`$ count the full winners at radius $`1/N`$ and put

```math
\begin{aligned}
  m&=\mathbb E X,\quad w=2|W|/N,\qquad
    B(x,y)=y^3-6(x-1)_+(y-x),\\
  F_k(x)&=x(x-1)\min(k,(x-2)_+),\qquad k\ge8.
\end{aligned}
```

Give each ordered triple of distinct winners at $`3\le X\le K`$ the score $`\min(1,k/(X-2))`$. The total is $`1_{\{X\le K\}}F_k(X)`$. Use $`R=1`$. At a block $`B_i`$ write $`m_i`$ for the mean of the internal winners there, $`w_i=2|B_i|/N`$. By the election comparison the contribution of $`\pi`$ there is $`m_i^3+o(1)`$. The contribution of $`\mu`$ is at most $`B(m_i,w_i)+o(1)`$. Indeed the internal scores are bounded in sum by $`F_k`$ applied to the internal winner count. Divide by the grid step and use [the local sparse bound (3)](../relative-grid/README.md#2-bounds-under-a-pair-hypothesis) with unchanged energy and height ratios.

As in [the calculation for separated steps](../step-separation/moments.md#1-three-sparse-hits), $`B(x,x+r)-x^3`$ is superadditive and nondecreasing in the nonnegative pair $`(x,r)`$. The first $`J`$ pairs $`(m_i,w_i-m_i)`$ sum coordinatewise to at most $`(m,w-m)+o_J(1)`$ by the election comparison and the nonnegative mass loss on the complement. Thus their excesses total at most $`B(m,w)-m^3+o_J(1)`$. Apply (5) of [Localization](local.md#2-three-tests-on-rectangles) and let $`J`$ tend to infinity. Since $`\pi`$ has total mass $`m^3`$, we have

```math
\mathbb E[1_{\{X\le K\}}F_k(X)]\le B(m,w)+o(1).
```

In any limiting law with $`m,w`$ converging, write the same symbols for the limit parameters and $`X`$ for the limiting count. The truncated test is bounded on integer counts. Increasing first $`K`$ and then $`k`$ gives

```math
\mathbb E[X(X-1)(X-2)]\le B(m,w).
\tag{11}
```

All uses of the block extraction can start on any subsequence. This justifies the upper limits without any prior choice of block data.
