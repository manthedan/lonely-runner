# Conditional moments and the choice of sequence

[Theorem](README.md) · [Outside projection](projection.md) · [Pair estimates](pairs.md)

## 1. Choosing the diagonal

Work first on one of the sequences at fixed $`k`$ in [the preparation](README.md#2-preparing-the-lists). We allow arbitrary restrictions of the lists, followed by division by any common divisor of all the retained speeds. The short list is still in at most $`C_k`$ grids of length $`C_kN`$. The sparse list is still sparse. In this section $`G,W`$ refer to these new lists. Restrict further at will.

Use the least-speed election at each center $`n/v`$, retaining its numerator for the winning speed. Elect within any sublist and allow further restrictions retaining the corresponding masks. A single count uses one interval per speed in the scaled error $`N(vt-n)`$, in a fixed bounded range. For two such counts $`Z_1,Z_2`$ from $`W`$, possibly with different elections, write $`Y`$ for their ordered pairs at distinct centers, comparing centers in the real lift. Use $`M_i=\mathbb E Z_i`$.

Here are two estimates with errors tending to zero uniformly in these choices at fixed bounds.

1. Let $`U`$ be an event given by a fixed Boolean combination of hits of sublists of $`G`$ at times $`t+u`$, with $`N|u|v`$ bounded by a fixed constant on the tested speeds at each time. Then

```math
\mathbb E[1_U Z_i]=\Pr(U) M_i+o(1),\qquad
\mathbb E[1_U Y]=\Pr(U) M_1 M_2+o(1).
\tag{1}
```

2. Use [the outside estimate (3)](projection.md#3-application-to-an-enlarged-grid) on $`W`$ with a polynomial bound on the speeds and modulus, and with a fixed bound on the number of tests of $`G`$ and on the constant in the boundary estimate. Here the displacements for testing $`G`$ are arbitrary. The modulus $`d`$, bound $`B`$, outside labels satisfying [the two alternatives](README.md#2-preparing-the-lists), and inside event may be chosen freely subject to those conditions.

For (1) use [the two sparse counts theorem and Corollary 2](../slope-colors/README.md#1-statement). Its retention requirement holds since multiplying the numerator can only add competitors. To check the observation condition, take subsequences as in [the merger](projection.md#3-application-to-an-enlarged-grid), combining comparable steps and using arbitrary horizontal masks. At a given step $`a`$ a test on $`o(N)`$ speeds costs $`o(1)`$ in probability. All other tests, after extraction, use at least a positive multiple of $`N`$ speeds and thus one at least a positive multiple of $`Na`$. Hence $`N^2 |u|a`$ is bounded. The test is read on the original marked grid by shearing its vertical coordinate by $`N^2ua`$ times the horizontal one. Pass to limits of these coefficients. The window boundaries have Haar measure zero for nonzero lattice points. Compact truncation and bounded approximation therefore apply, using the uniform integrability in the two-count theorem. This proves (1). Uniformity of both estimates follows by contradiction, since arbitrary sequences of the choices are allowed in the proofs.

Now take one example at each $`k`$ with $`N`$ increasing, with $`E(W)/N^3\le1/k`$ before restriction. Require errors at most $`1/k`$ in these two estimates for all the indicated choices with fixed bounds up to $`k`$. One can use integer bounds for the interval ranges, the displacement products in (1), the number of tests, the boundary constant and the polynomial exponent. For a fixed number of elementary tests there are only finitely many Boolean functions of them. The required examples exist by uniformity at each fixed $`k`$. We retain both estimates after the later choices of sublists and division, even though the number of short grids need have no fixed bound on this diagonal.

## 2. Conditioning on a path

Use the [ordered lists and scale](README.md#3-the-loss-scale-and-the-order) after preparation. Elect separately in each $`W_i`$. Take time uniform on the circle, with lifted intervals on the real line, and a fixed mesh size $`J`$. Write

```math
t_m=t+m\tau/J,\qquad e_m=1_{\{G\text{ hits at }t_m\}}
  \qquad(m\in\mathbb Z).
```

Take joint limiting laws by extraction for all fixed mesh sizes and integer indices. The binary process at each mesh is stationary. Every site with $`e_m=0`$ has some sparse hit almost surely by almost coverage. Write $`F=\{e_0=0\}`$. We will use three kinds of sparse counts.

* An ordinary count at a site uses winning intervals covering that site. A common count for two sites uses the **same** winning interval at both.
* A departure in step $`m>0`$ counts an interval present initially and still present at $`m-1`$ but gone at $`m`$.
* An arrival between sites $`j<m`$ counts an interval present at $`m`$ that did not contain $`j`$.

These are all single intervals per label in the scaled error at a suitable endpoint. We may restrict any of them to a sublist, retaining the masks. For each such count the conditional mean given the whole binary path equals its limiting ordinary mean. For two such counts, the conditional mean of the number of pairs at distinct centers equals the product of their limiting means.

Indeed first test finitely many bits of the path. Truncate all speeds at $`N\tau v\le A`$ with $`A`$ fixed. At these speeds every count uses an interval in a fixed bounded error range at the initial time, so (1) applies. For the path itself the truncation error in probability tends to zero as $`A\to\infty`$ by [velocity tightness (3)](README.md#3-the-loss-scale-and-the-order). For the sparse counts the omitted mean tends to zero by the same bound. Their squares are uniformly integrable, since each is bounded by an ordinary winner count at one endpoint. For such a count $`Z`$ use [the two-count theorem](../slope-colors/README.md#1-statement) unconditionally on the diagonal, at that endpoint, with the same election twice, so $`Z^2=Z+(Z)_2`$ and both terms are uniformly integrable. This also controls all products and removes all truncations. One may retain the distinct-center counts as separate variables in the joint extraction. The assertion for the whole binary path follows by the cylinder identities.

In particular, a departure in step $`m`$ paired with an arrival from site $`0`$ to $`m`$, or from $`m`$ to any $`v>m`$, has full conditional product mean. Such intervals cannot have the same center. They would be nested, whereas the departing interval contains the initial time and ends before $`m`$, and the arriving interval contains the later time and starts after the indicated earlier site. This reasoning also applies across the separate elections.

## 3. Unconditional cubic costs

For each $`i`$ let $`X_i(m)`$ count common winners at $`0,m`$ in the preceding notation, and $`X_i=X_i(J)`$. The latter does not depend on $`J`$. In the limiting law,

```math
\mathbb E(X_i)_3\le H_i^3,\qquad
\mathbb E(X_i(0))_3\le (H_i+s_i)^3.
\tag{2}
```

These are the [marginal estimates](../overlap-grids/pairs.md#1-marginal-laws-and-shared-speeds). Use [the centered score bound](../residual-grid/widths.md) at the midpoint with widths $`(1-Nv\tau/2)_+`$ for the first estimate. Divide out the step of the enlarged grid, preserving the internal election, sparsity and [the reduced pair bound (1)](README.md#2-preparing-the-lists). The second estimate is also valid at any one site by stationarity. Only limiting third moments are used. In particular on conditioning on $`F`$ the same upper bounds hold with an additional factor $`1/\pi\le1/p`$.
