# A narrow witness on the phase torus

[Main results and proof index](README.md)

Use [the lifted rows](lift.md) $`X_v=L y_v`$ and $`H_j=L\pi j`$. In this chapter $`\tau`$ is uniform on $`\mathbb T^r`$ and $`p\ge1`$, $`R\ge1`$ are fixed. Write $`A_p`$ for the number of winning labels satisfying $`\|X_v\cdot\tau\|_{\mathbb T}\le1/(pN)`$, with the original numerator masks. We show that

```math
\limsup_N\mathbb E\left[(A_p)_2
  1_{\{\exists j:\ 0<\|Bj\|\le R,\
\|H_j\cdot\tau\|_{\mathbb T}\le R/(pN)\}}\right]
  \ll_{R,d}p^{-3}. \tag{1}
```

Here $`(A_p)_2=A_p(A_p-1)`$.

## 1. Removing large counts

We give a useful extension of [uniform integrability for distinct returns](../cluster-pairs/README.md#1-the-theorems). For any list of at most $`N`$ nonzero integral vectors with disjoint retained centers on each line, the squares of the retained counts at bounded radius are uniformly integrable on the torus. We mean that for vector $`kP`$ with $`P`$ primitive, a fixed subset of $`m\bmod k`$ may be retained. Use a common orientation on a line, reversing the numerator if needed.

Indeed at fixed $`N`$ approximate the torus variable by
$`(1,T,T^2,\ldots,T^{r-1})t`$ with $`t`$ uniform on the circle, $`T`$ integral tending to infinity. The torus law is obtained in the limit by testing characters. At fixed list size and radius the count and its truncated square have null discontinuity sets, so expectations pass to this limit. Take absolute values of the projected speeds, reversing numerator signs as needed. Within a line all contents are multiplied by the same integer, and multiplying centers by this integer shows that disjointness is preserved. Rows of equal absolute value on that line can be merged with disjoint masks.

For any two rows in different directions the reduced height of the projected speed ratio tends to infinity. Otherwise some fixed nonzero integral linear combination vanishes at infinitely many values of $`T`$, forcing proportionality by polynomial identity. The overlap at equal centers for this pair thus has measure tending to zero, since there are at most the gcd of the speeds many common centers and the length of each intersection is at most the fixed doubled radius divided by $`N`$ times the larger speed. Retain only one widest active interval at every center. This changes the count with probability tending to zero for each fixed $`N`$, at which all counts are bounded by $`N`$. The uniform integrability theorem now applies, proving the extension.

In the present application, $`X_v/v`$ is integral and constant among all sparse rows on the same line, as [shown in the lift](lift.md#2-matching-pair-tests). Their common primitive phase, multiplied by the content of $`X_v/v`$, gives a scalar time for this line. The masks are the original winners at that scalar time, hence disjoint at each center on the primitive phase. Thus it suffices to prove (1) with a cutoff $`A_p\le K`$, with right hand side independent of this fixed cutoff, before taking $`K\to\infty`$.

## 2. Sparse and structural rows on the same line

Write $`\mathcal J=\{j:0<\|Bj\|\le R\}`$. For large $`N`$, all $`bj`$ for $`j\in\mathcal J`$ are distinct and nonzero by absence of bounded relations. The same therefore holds for $`H_j`$. The list has $`O_{R,d}(N)`$ entries and the scalar speeds $`bj`$ lie in a bounded union of generalized progressions of rank at most $`d`$ and total volume $`O_{R,d}(N)`$ by [the scaled window bound](../progressions/coincidence.md#4-the-two-possibilities-on-later-ranges).

On every line through zero the number of structural rows $`H_j`$ is $`o_R(N)`$ uniformly. Indeed the preimage of a line under $`\pi`$ is a proper subspace because $`r\ge2`$. The fundamental parallelepipeds $`Bj+B[0,1)^d`$ for those $`j`$ have volume $`1/N`$, disjoint interiors and lie within $`O_d(\|B\|)`$ of the image subspace, in a bounded region. Since $`\|B\|\to0`$ their total volume is $`o_R(1)`$.

For each fixed label $`v`$, all structural rows $`H_j`$ collinear with $`X_v`$ have the form

```math
H_j=(bj)\, X_v/v.
```

This follows on applying the functional $`\bar b/L`$. Thus the joint test of the masked hit at $`v`$ and the union of the structural hits for such $`j`$ is exactly a scalar test at the uniform time $`(X_v/v)\cdot\tau`$. Its probability, summed over $`v`$, is $`o(1)`$ for fixed $`p,R`$. Indeed for different centers each $`(v,j)`$ costs $`O_R(1/(pN)^2)`$ by the scalar displacement bound and only $`o_R(N^2)`$ such pairs are used. For equal centers bound the scalar union by including every structural index. The coincidence part of [the sparse coincidence lemma](../progressions/coincidence.md) is $`o(1)`$ for the sum with the original masks.

With cutoff $`A_p\le K`$ this disposes of all pairs where a witnessing row is collinear with at least one pair member, at cost $`o(1)`$, by bounding the choice of the other label by $`K`$. If the two sparse labels are collinear with each other and the witnessing row is on a different line, the scalar pair test is independent of the structural hit by linear independence of the two torus directions. The pair requires distinct centers and has probability at most $`4/(pN)^2`$. The structural hit has probability $`2R/(pN)`$. Summing over the $`O_{R,d}(N^3)`$ possible triples costs $`O_{R,d}(p^{-3})`$.

## 3. Three distinct lines

Only triples on three distinct lines remain. For each ordered pair at a given time choose a single witnessing row if one exists. Use its indicator together with the cutoff and the two winning hits as a score. For any two fixed positions and labels at a fixed time the sum over completions is bounded by $`\max(1,K)`$, since the row is chosen once per pair and there are at most $`K`$ contributing winners. The score is measurable using a fixed ordering of the rows.

Apply [the capped triple bound](../angle-relations/README.md#1-the-criterion) with unweighted upper tests, splitting the structural rows into boundedly many lists of size at most $`N`$. The $`X_v`$ have additive energy $`o(N^3)`$, since every two-sum equality among them projects under $`\bar b/L`$ to one among the original speeds. The total charge therefore has upper limit bounded by

```math
\limsup_N |W|^2|\mathcal J|
  \left(\frac2{pN}\right)^2\frac{2R}{pN}
  \ll_{R,d}p^{-3}.
```

The bound is independent of $`K`$. Using §1 now proves (1).
