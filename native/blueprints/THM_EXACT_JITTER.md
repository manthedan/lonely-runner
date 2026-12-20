# THM_EXACT_JITTER

[THM_EXACT_JITTER](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [OBJ_FACTORIAL_CLUSTER, THM_ADJACENT_JITTER].** There is a stationary simple locally finite point process on $`\mathbb R`$ with every gap strictly below one, intensity

```math
\mu=\frac{945435}{477184}<2,
```

and ordered factorial measure exactly $`\mu^2 dx\,dy`$. This strengthens the strict upper construction to constant pair density, with no assertion of realization by speeds.

**Step 2 [1].** Start with the intensity-one process $`X`$ of [Adjacent Jitter](THM_ADJACENT_JITTER.md) Steps 2–5 before compression. Recall it places one point per shifted unit cell. Uniform jitters are independent in pairs at lags $`\ge2`$, and the adjacent jitter density on eighth-bin pair $`(i,k)`$ is $`1+A_i B_k`$ for

```math
A=(1,1,1,0,0,-1,-1,-1),\qquad B=(1,0,-1,1,-1,0,1,-1).
```

In particular gaps are $`<15/8`$ almost surely. Write the even separation density as $`1-h(r)`$. With $`\Delta(t)=(1-|t|)_+`$ we have

```math
h(r)=\frac18\sum_{j=-16}^{16}q_{|j|}\Delta(8r-j),\qquad
(q_j)_{j=0}^{16}=(8,8,7,5,4,2,1,0,0,0,0,0,0,0,0,1,0).
```

Indeed at $`r=j/8`$, $`0\le j\le16`$, eight times the pair density is the sum of $`1+A_i B_k`$ over $`k-i=j-8`$ plus $`(j-8)_+`$ from larger lags. Use the continuous extension at zero. Interpolation is linear between knots, and beyond two the density is one.

**Step 3 [2].** A cluster of type $`w=(w_i)`$ places $`w_i`$ independent points in $`[i/8,(i+1)/8)`$ with uniform distribution, relative to its parent. Indices start at zero, entries outside the vector are zero. Write $`n(w)=\sum w_i`$ and

```math
C_j(w)=\sum_i w_iw_{i+j}-1_{j=0}n(w).
```

The $`C_j`$ count ordered distinct-point pairs with signed bin difference $`j`$. Their mean displacement density is $`8 C_j(w)\Delta(8r-j)`$ by convolution of the two uniform intervals.

**Step 4 [3, exact oracle].** Use the following weights and vectors, with $`0^{14}`$ denoting fourteen consecutive zero entries.

```math
\begin{array}{r|l}
  c&w\\\hline
  1236&(1,1,2,2,2,1,1)\\
  360 &(2,1,3,3,3,1,2)\\
  951 &(2,2,4,4,4,2,2)\\
  1530&(2,4,4,3,4,4,2)\\
  3960&(3,2,4,3,4,2,3)\\
  1800&(3,3,4,3,4,3,3)\\
  2160&(3,4,4,2,4,4,3)\\
  9320&(3,0^{14},3)
\end{array}
```

The oracle checks Step 2 and, for $`D=83880`$, all seventeen equalities

```math
\sum c C_j(w)=D q_j,\qquad 0\le j\le16.
```

Negative lags follow by symmetry. Larger lags have zero counts.

**Step 5 [3,4].** Independently of $`X`$, for each row use an independent homogeneous Poisson process of parents of intensity $`c/(64D)`$ with independent clusters of the indicated type. Retain children only. Their superposition $`Y`$ is stationary with intensity

```math
\eta=\frac{\sum c n(w)}{64D}=\frac{3381}{59648}.
```

For distinct parents the ordered pair density of children is $`\eta^2`$. This follows by integrating the independent displacements against the product intensity of distinct Poisson parents. For one parent integrate its location over the real line, giving Lebesgue measure in the first child location. The resulting contribution at separation $`r`$ is

```math
\sum_{c,w}\frac{c}{64D}\sum_{j=-16}^{16}8 C_j(w)\Delta(8r-j)=h(r).
```

**Step 6 [2,5].** All clusters are bounded and finite. Their continuous independent offsets exclude coincidences within and between clusters and with $`X`$. The ordered factorial density of $`X+Y`$ is

```math
1-h(r)+2\eta+\eta^2+h(r)=(1+\eta)^2.
```

Scaling locations by $`8/15`$ gives Step 1 since $`\eta<1/15`$, and adding points does not increase any gap. This repair has strictly positive cost. [A different construction](THM_CP_GAPS.md) gives a smaller infimum bound.
