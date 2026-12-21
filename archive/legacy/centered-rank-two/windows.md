# Smooth structural windows and a dense selection

[Main results and proof index](README.md)

Throughout, horizontal dimension is fixed. Use one reduced basis and a fixed offset layer as in [lattice presentations](../progressions/bases.md#1-presentations). Equivalently write

```math
v(j)=v_0+\sum_{i=1}^d b_i j_i,\qquad |j_i|\le C L_i,\qquad
\prod_i L_i\asymp N,\quad L_i\to\infty,
```

with an integer row $`(v_0,b_1,\dots,b_d)`$ and a fixed $`C`$. We assume that $`b\cdot j=0`$ has no nonzero solution in any fixed dilation of these boxes for large $`N`$. Hence all labels in one such box are distinct eventually. We may split into positive and negative labels and change signs when needed. We always work along subsequences where the exponents $`[\log L_i/\log N]`$ have limits, calling a coordinate long when this limit is positive and short otherwise. There is at least one long coordinate. A slice fixes every short coordinate exactly, giving $`N^{o(1)}`$ slices in total.

## 1. Passing a gap to whole slices

Let $`S`$ be a selection in the window with no centered symmetric integer progression of rank at most two and volume $`\le N^{1+\kappa}`$ containing $`N^{1-\kappa}`$ of its labels. Call a slice occupied if it contains at least $`N^{1-\kappa/2}`$ selected labels. Thus unoccupied slices together contain $`o(N)`$ selected labels.

**Lemma.** For some $`\kappa'>0`$ the whole union of occupied slices has the same exclusion with exponent $`\kappa'`$ in place of $`\kappa`$. Here all indices in the slices are allowed, in any fixed enlargement of the long side lengths. One can also take their absolute label values, omitting zero.

We give details to retain the center. Suppose for arbitrarily small fixed $`\delta>0`$ a centered symmetric progression $`G`$ of rank $`\le2`$ and volume $`\le N^{1+\delta}`$ contains at least $`N^{1-\delta}`$ labels in this union along a subsequence. Since $`G=-G`$ this covers absolute values as well. Some occupied slice has at least $`N^{1-\delta-o(1)}`$ such indices.

For each long $`i`$ fix a fiber through at least $`L_i N^{-\delta-o(1)}`$ of these indices by bounding the number of fibers by $`O(N/L_i)`$. Choose $`\delta`$ smaller than every positive length exponent. By the [filling lemma](../paired-peaks/README.md#5-comparable-steps-and-near-rational-centers) there is $`q_i\le N^{\delta+o(1)}`$ such that $`q_i k b_i`$ is in $`G`$ with its coefficient bounds multiplied by $`N^{\delta+o(1)}`$, for every $`|k|\le 2C L_i`$. Here increase $`C`$ to cover the fixed enlargement. Indeed shift the fiber to positive indices in a correspondingly long containing interval, and write each $`q_i k`$ as a sum of at most $`N^{\delta+o(1)}`$ differences. Let $`q=\prod q_i\le N^{d\delta+o(1)}`$. Starting from one member in $`G`$ and using all long directions, every label of the original occupied slice has $`qv(j)`$ in the progression with the same steps and bounds multiplied by $`N^{d\delta+o(1)}`$.

For clarity, dividing an integer progression by $`q`$ and keeping only integral values gives a subset of a centered integer progression of the same rank and at most a constant multiple of its volume in rank at most two. Discard zero bounds and write the remaining steps as $`u_i`$ and bounds as $`M_i\ge1`$. Use the lattice

```math
\left\{(n_i/M_i)_i:\ n_i\in\mathbb Z,\quad \sum_i u_i n_i=0\bmod q\right\}.
```

It has a reduced basis with lengths $`\lambda_j`$ and bounded inverse for the unit-column matrix. This follows in rank two by taking a shortest vector, completing it to a basis and reducing the other vector along the shortest one. The angle sine is then at least $`\sqrt3/2`$. The box coefficients in the basis are $`O(1/\lambda_j)`$.
The determinant bound $`\prod_j\lambda_j\ge1/\prod_i M_i`$ handles the case in which all lengths are at most one. Otherwise use $`\min_j\lambda_j\ge1/\max_i M_i`$. Mapping each vector to $`\sum_i u_i n_i/q\in\mathbb Z`$ proves the stated volume bound in all cases.

Consequently the whole occupied slice is in a centered progression of volume at most $`N^{1+(2d+1)\delta+o(1)}`$. For $`\delta`$ small enough this contradicts the exclusion on $`S`$, by the definition of occupied. This proves the lemma.

## 2. Smooth estimates on the other slices

A smooth weight on a slice is a compactly supported smooth function of the long coordinates $`j_i/L_i`$ in a fixed box with every fixed derivative bounded by $`N^{o(1)}`$. Fix a positive integer $`D`$, and another positive integer $`D_1\mid D`$. Write

```math
F(t)=\frac1N\sum_{\substack{j\text{ in the slice}\\ D\mid v(j)}}
f(j)e(v(j)t/D_1).
```

In applying this statement we keep one sign of $`v`$ with absolute value separated from zero on the support and use the positive labels, changing signs if necessary. Define $`m`$ as the number of allowed indices within the support box divided by $`N`$, including the divisibility condition. Then

```math
\int_{\mathbb R/\mathbb Z} |F|^{1/2}
  \le N^{-1+o(1)}m^{-1/2} \tag{1}
```

for $`m>0`$, uniformly in both divisors.

To prove this, use long coordinates scaled by $`1/L_i`$. The possible indices form a coset of a full-rank lattice in this space. If the support is nonempty, use one point of it as origin. Take a basis of the lattice with lengths $`\lambda_i`$ whose unit-column matrix has bounded inverse. In any fixed dimension this follows inductively by starting with a shortest vector, reducing a basis in the orthogonal quotient, and lifting it with components along the shortest vector of at most half its length.
The projected lengths are at least $`\sqrt3/2`$ times the shortest length, or the lifted vectors would contradict minimality. This gives the required bound on the matrix inverse by block inversion.

Fixing the coefficients of basis vectors with $`\lambda_i>1`$ costs $`O(1)`$ choices. Write $`T_i=1/\lambda_i\ge1`$ on the others, $`T_*=\prod T_i`$. We have $`N m\ll T_*`$ by the box bound on the coefficients. The remaining basis coefficients $`n_i`$ range over $`|n_i|\ll T_i`$, with smooth weight in $`n_i/T_i`$ having the same bounds up to constants. Each has integral frequency step $`u_i`$ from $`v(j)/D_1`$. On every box $`|n_i|\le C' T_i`$ with $`C'`$ fixed, all the values $`\sum_i n_i u_i`$ are distinct for large $`N`$ since their differences have bounded original scaled coordinates. Repeated summation by parts in each variable gives

```math
|F(t)|\le \frac{T_*}N N^{o(1)}
\prod_i(1+T_i\|u_i t\|)^{-6}.
```

Indeed each difference in coordinate $`n_i`$ saves $`O(T_i^{-1})`$ on the smooth factor and costs $`O(1/\|u_i t\|)`$ after summation, and differences in any subset of the coordinates may be used simultaneously.

For any $`M_i\ge1`$ the set $`\|u_i t\|\le M_i/T_i`$ for all $`i`$ has measure

```math
\ll \prod_i \min(1,M_i/T_i).
```

Use the exponential sum with $`0\le n_i\le c T_i/M_i`$ and small fixed $`c`$. On the indicated set its modulus is at least half the number of terms, and its integrated square equals the number of terms by distinctness. Summing dyadic choices of the $`M_i`$ proves

```math
\int |F|^{1/2}\ll N^{o(1)}(N T_*)^{-1/2},
```

as required for (1). This works also when every basis coefficient has been fixed.
