# Putting the cubic estimates together

[Statement](README.md) · [Cross products](products.md) · [Conclusion](conclusion.md)

We supply (5) and (6) of [the mixed covering argument](../mixed-subcover/setup.md#2-counts-and-conditioning), with its conventions for passing to limiting laws. The [other conditional inputs](../free-colors/README.md) do not require these estimates.

## 1. Three sparse hits

Let $`X`$ count the internal winners of the sparse list $`W`$ from [the decomposition](groups.md) at radius $`1/N`$. Pass to limits $`m=\lim \mathbb E X`$ and $`w=\lim 2|W|/N`$. Write $`X_i`$ for the winner count within group $`W_i=W\cap V_i`$, and put $`m_{i,N}=\mathbb E X_i`$, $`w_{i,N}=2|W_i|/N`$. The [election estimate](groups.md#1-cleaning-the-indices) gives $`\sum_i m_{i,N}\to m`$. Define

```math
F_k(x)=(x)_2\min(k,(x-2)_+),\quad
B(m,w)=w^3-6(m-1)_+(w-m),\quad (x)_j=x(x-1)\cdots(x-j+1).
```

Use a fixed integer $`k\ge8`$. Score each ordered triple at $`X\ge3`$ by $`\min(1,k/(X-2))`$. This sums to $`F_k(X)`$ with cap $`k`$ through each pair. Impose $`X\le K`$. The cost of this last restriction goes to zero as $`K\to\infty`$ after the upper limit in $`N`$, by [uniform integrability of squares](../cluster-pairs/README.md#1-the-theorems). The cross-group part has the [upper bound (7)](products.md#1-tests-and-cutoffs) at every fixed $`K`$. Its product sum is

```math
\Big(\sum_i m_{i,N}\Big)^3-\sum_i m_{i,N}^3.
```

At a single index $`i`$, scores on three survivors are bounded in total by $`F_k(X_i)`$. Indeed the number of surviving hits there is at most both $`X`$ and $`X_i`$, and $`F_k`$ is nondecreasing. Divide out $`a_i`$. The election and count law on the group are unchanged. Its sparse sublist has energy $`o(N^3)`$ and satisfies the reduced pair condition, by inheritance and [equation (6)](groups.md#3-presentations). The normalized height is $`N^{1+o(1)}`$. Thus [the single-grid bound (3)](../relative-grid/README.md#2-bounds-under-a-pair-hypothesis) gives

```math
\mathbb E F_k(X_i)\le B(m_{i,N},w_{i,N})+o(1)
```

at every fixed position after ordering by group sizes. To sum, retain only the largest $`J`$ groups first. The remaining internal terms cost $`O(k/J)`$ by the cap and the $`4/N^2`$ distinct-center probability per ordered pair, since the remaining group sizes are at most $`N/J`$.

As in [the descent calculation](../relative-grid/descent.md#2-splitting-off-a-small-outside-portion),

```math
B(x,x+r)-x^3
  =3(x^2-2(x-1)_+)r+3xr^2+r^3
```

is superadditive on nonnegative pairs $`(x,r)`$. Indeed its coefficients as a polynomial in $`r`$ are nonnegative and nondecreasing in $`x`$. Apply this to $`x=m_{i,N}`$, $`r=w_{i,N}-m_{i,N}`$. The sum of the extra charges over the first $`J`$ indices is bounded in the limit by $`B(m,w)-m^3`$. Let $`J`$ and $`K`$ tend to infinity. This proves $`\limsup \mathbb E F_k(X)\le B(m,w)`$. Passing to a limiting count law and then increasing $`k`$ gives

```math
\mathbb E(X)_3\le B(m,w).
\tag{9}
```

## 2. Two sparse hits and a structural selection

Use two sparse winner counts in arbitrary bounded scaled error intervals $`I_v,J_v`$, with limiting means $`m_I,m_J`$. Write $`Y`$ for their ordered product on distinct centers. Take any fixed enlarged layer and box of a higher-dimensional presentation, using a bounded index box as in [the mixed estimate on one grid](../relative-grid/README.md#2-bounds-under-a-pair-hypothesis). All its positive labels divide by the same assigned step $`a_j`$. After that division the bound on coefficients and the hypotheses of that estimate hold by [our construction of the presentations](groups.md#3-presentations). Take an arbitrary selection of the positive labels and write $`T`$ for its raw hit count with any bounded scaled error intervals. Use joint limits with converging single means.

We first show

```math
\mathbb E[Y T]\le m_I m_J\,\mathbb E T
\tag{10}
```

in the limiting law. The third-role mean passes to the limit by [the full structural window bound](../centered-rank-two/conditioning.md#3-two-sparse-hits-and-a-structural-selection). At finite size cut both the sparse and full structural counts at a common enclosing radius as in [the cross-product bound](products.md#1-tests-and-cutoffs). The resulting product is bounded for fixed cutoff $`K`$. A common center of a sparse label and a structural hit has probability $`o(1)`$ by [the progression coincidence estimate](../progressions/coincidence.md). Its argument permits fixed enclosing radii by changing interval lengths by a bounded factor. We can therefore require three distinct centers. Use unit scores on the tested triples with the cutoff, so the cap at each pair is at most $`K`$.

Apply (7) to all cross-group products. There is only one possible remaining product, with both sparse positions also in group $`j`$. Its sparse masks are bounded by the internal winner masks in that group. Divide out $`a_j`$. If the score still depends on other groups, average it over the uniform lifts to the old time. Every required hit and internal winner condition is measurable after division, and every pair cap is preserved under averaging. Thus [the mixed estimate (4)](../relative-grid/README.md#2-bounds-under-a-pair-hypothesis) bounds this product by its three single means plus $`o(1)`$. We use the original full structural box here, allowing any selection from it. There is no requirement of a reduced-pair estimate inside that box.

Summing, the sparse single means across the groups tend to $`m_I,m_J`$ by the election estimate. Passing to the joint limit with the cutoff, then removing it by monotone convergence, proves (10). The cutoffs are on integer counts, so can be taken at continuity thresholds between integers.

For the full box with a common error interval, equality holds in (10) by the [conditional pair law](../free-colors/README.md#1-substitution-lemma), since the full count is an ordinary observation in the limit. Use boxes with null boundaries and the full-window integrability as in the cited structural window argument. Apply (10) separately to a selection and its complement in this box. As their two counts sum to the full count, both inequalities must be equalities. The same conclusion for varying intervals follows by inner and outer rounding to a fixed mesh, summing on the finitely many choices and then shrinking the mesh. The single means of the two approximations differ by $`O(\text{mesh})`$. This also allows bounded deterministic horizontal weights by step approximation.

The identity holds with a fixed divisibility test $`b\mid n`$ on the structural numerator. Use the new time $`t'=t/b`$, multiplying the sparse speeds by $`b`$ and dividing the structural interval by $`b`$. Time is uniform modulo $`N!`$ in the comparison, so $`t'`$ is uniform modulo one for the transformed counts. The sparse masks and interval tests at the corresponding hits are unchanged. The two sparse roles in group $`j`$ still both divide by $`a_j`$ and remain of height $`N^{1+o(1)}`$ after division. All the cross-group estimates allowed this fixed dilation. The full-box equality uses the same pair law for the dilated sparse list.

## 3. Structural winners

Apply [the passage from raw tests to line winners](../centered-rank-two/conditioning.md#4-selected-line-winners) within each fixed merged class. We recall why the tests just proved suffice. On the line of a candidate, exclude first finitely many smaller rational multiples. A competitor at ratio $`a/b<1`$ in lowest terms requires the horizontal selection at that multiple and $`b\mid n`$ on the candidate. Expand the exclusions by inclusion-exclusion, using lcms for simultaneous conditions. Hits at the same center on independent columns disappear in the limiting law by [the structural election argument](../pair-sparse/products.md#2-reading-products-on-columns). The finite approximations are bounded by the full raw counts on enlarged windows, and the product with $`Y`$ is integrable by the full-box equality. Dominated convergence therefore gives for the structural winner counts $`T_f`$ of [the mixed covering argument](../mixed-subcover/setup.md#2-counts-and-conditioning)

```math
\mathbb E[Y T_f]=m_I m_J\,\mathbb E T_f.
\tag{11}
```

Here one may also use the bounded line tests of the cited passage. The unweighted structural winner with its tested intervals already supplies the required mixed third products. As there, this rule is unconditional.
