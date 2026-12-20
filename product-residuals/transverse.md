# Using the transverse prime test

[Statements](README.md) · [Residual estimates](reduction.md) · [Projecting hits](projection.md)

Keep the notation of [Reduction §4](reduction.md#4-comparable-levels). This chapter works for any fixed number and exponents of positions with $`u\le.001`$, before we choose the intervals.

**Lemma 3.** There is a constant $`\delta_1>0`$ depending only on $`\kappa,\tau`$ such that every failure band (9) has $`a_3\ge\delta_1u`$.

## 1. A diagonal

Suppose there are such failures with ratio $`a_3/u`$ tending to zero. Work along a diagonal of these sequences, writing $`D=N^u`$. All full products have size $`\asymp_D D`$, using the conventions of [Paths](paths.md). We can and do take the diagonal sufficiently late that

```math
A_2,A_3\asymp_D1,\quad
P=N^{3/8} D^{o(1)},\quad Y=N^{11/8}D^{o(1)},
  \quad D\to\infty.
```

In particular, (9) holds up to $`D^{o(1)}`$ factors. We may take every subpower bound in §§1–4 of Reduction as a $`D^{o(1)}`$ factor, including all polynomial-scale divisor counts, and use the estimates there with those losses. At each fixed sequence $`D`$ is a positive power of $`N`$. The number of positions, constants depending just on that sequence, and $`\log N`$ can all be absorbed in $`D^{o(1)}`$ by taking sufficiently large $`N`$ in it. We will apply the projective sieve separately before taking this diagonal in §§4–5.

On the band of $`|R_3|`$ select a set $`E`$ of measure $`\asymp_D P/N`$ with

```math
\sum_{d:\ |B_d|\asymp A_2}|H_d|\gtrsim_D1
\tag{13}
```

throughout. This follows from (9), (7) and the measure bound by omitting the region where the sum is too small. We can arrange the assignment bound

```math
\left| E\cap\bigcup_{(q,U)}\bigcup_{a\bmod q}
\{t:\|t-a/q\|\le U/X\}\right|
  \lesssim N^{-c}(K+\sum qU)/X
\tag{14}
```

for some fixed $`c>0`$, passing to a subset of at least half the measure. Indeed use the [large residual assignment](../prime-multipliers/assignment.md#2-sources-of-the-assignment-condition) at the third scale on this diagonal, since $`D^{o(1)}=N^{o(1)}`$ and $`V_3`$ satisfies dispersion.

Here are details for the deterministic rule (2). On the selected set, outside a part of negligible relative measure, $`|Z_3|<|R_3|/3`$. Otherwise on measure $`\gtrsim P/N`$ there is a central term of size $`\gtrsim1`$ and $`|G_3-Z_3|\gtrsim1`$, at reduced denominators $`q`$ numbering $`\lesssim P`$ by the divisor bound and satisfying

```math
q\lesssim Y_3 P/N,\qquad
\|t-a/q\|\lesssim1/(Y_3P).
```

These follow as for (4) using the label count on multiples of $`q`$. This gives an assignment at the third resolution. It is impossible by [Power Heights, Projection §§2–4](../power-heights/projection.md#2-reduction-to-a-single-band) with the [polynomial range check](../relative-heights/inputs.md#2-available-range).

Indeed in their branch $`U\lesssim1`$ the reduction to (19) uses only the lower bound after deleting the multiples of $`q`$. The remaining argument uses just this restricted test. The same proof works for our complex weights and profiles. Split the two signs of the multiplier support. The completed transforms use fixed derivative bounds, and in the input estimates for divisibility masses and the final count of pairs one can use the absolute bounds on coefficients. All these changes cost at most subpower factors. On what remains of $`E`$ the smaller residual rule gives size $`\gtrsim1`$, as required.

## 2. Simultaneous upper bounds on the second list

We now remove all times with a large individual center for the second list, in any subproduct. At the angle $`bt`$ count hits in $`V_2`$ with width $`\lesssim_D b/P`$, with fixed common subpower enlargements to include all Poisson cutoffs and changes within a bin of length $`O(D/X)`$ for the full product angle. For a sufficiently small fixed $`c'>0`$, outside a set of measure $`\lesssim N^{-c'}P/N`$ in $`E`$, **no** center in any such row carries $`\ge N^{1-c'} b/P`$ hits.

In fact, for each $`b`$ there are at most $`\lesssim P N^{c'}/b`$ possible reduced denominators, by counting multiples. Each satisfies $`q\lesssim Y_2 P N^{c'}/(N b)`$. The corresponding $`t`$ lie within $`\lesssim1/(Y_2P)`$ of fractions with denominator $`bq`$. The total cost in (14) is $`\lesssim K N^{2c'}`$ after summing over $`b`$ using $`\sum 1/b\lesssim1`$. Take $`4c'<c`$. In particular all subtractions in $`B_d`$ are $`O(N^{-c'/2})`$ since any nonnegligible term uses labels with this common center, by Poisson summation as in (4). Thus in (13) we may require the **full** sum

```math
\widetilde B_d=\sum_{b\mid d}\mu(b)G_2(bt;P/b)
```

to have absolute value $`\gtrsim_D1`$ at each contributing $`d`$.

We can also require that every full product angle has at most

```math
\lesssim_D N D/P
\tag{15}
```

hits in these widths, losing less than half the remaining measure. To see this, the [raw estimate](../raw-center-tail/tail.md#1-statement) for a level $`M N d/P`$ after one deletion costs $`\lesssim P/(N d M^3)`$ at every fixed exponent of $`M>1`$ in the original sequence, provided the width cutoff is subpower. Sum over $`d`$ and choose by a diagonal a sufficiently large subpower level to keep half. Take the main diagonal late enough to make this level $`D^{o(1)}`$ as well. The single center estimate above reinstates the deletion.

## 3. The graph

Pigeonhole (13) and (7) into a set of measure $`\gtrsim_D P/N`$ with $`\asymp_D \ell`$ contributing products of comparable $`|H_d|`$ at each point and $`|H_d|\gtrsim_D1/\ell`$. Indeed the chosen dyadic band of $`|H_d|`$, then of its multiplicity, retains the integral in (9) up to the stated factors and (7) gives the measure lower bound. We have $`1\le\ell\lesssim_D D`$. By (8) the angle $`dt`$ satisfies $`J_{P/D}(dt)\gtrsim_D1/\ell`$. Thus it meets one of

```math
\lesssim_D (K/D^2)\ell^2
```

bins in a fixed partition of mesh comparable to $`D/X`$, by (6). Here $`(P/D)^2\ell^2/N`$ saves a power. As usual a bounded coloring of the bins gives spacing for the sample in (6).

There are $`\asymp_D K`$ cells of size comparable to $`1/X`$ meeting our set. The lower bound is by measure. For the upper bound take one point per cell, using a separated color of maximum size $`M`$, and count products landing in the indicated bins. If $`n_y`$ counts rows and product labels landing in bin $`y`$, the projection estimate gives

```math
M^2\ell^2\lesssim_D (K\ell^2/D^2)\sum_y n_y^2
  \lesssim_D (K\ell^2/D^2) M D^2(1+M D/X).
\tag{16}
```

This is the [projection square](../transverse-tags/README.md#3-from-discrete-to-continuous) used in [Transverse Products §3](../transverse-products/levels.md#3-excluding-small-values), with requested losses $`D^{o(1)}`$. It works on the diagonal by the same divisor bounds, or by taking $`N`$ sufficiently large for that projection inequality, uniform over samples, in each original sequence. Thus $`M\lesssim_D K`$ by absorption.

Keep cells containing measure $`\gtrsim_D1/X`$ of our set and take one such point in each, retaining $`\gtrsim_D K`$ points after spacing. By (14) these have the assignment bound of [Lemma 2](paths.md#1-a-graph-lemma), since one can charge the whole measured portion in each assigned cell after enlarging the radii by a bounded factor. That lemma shows $`\ell\lesssim_D1`$.

Some bin now has $`\gtrsim_D D^2`$ contributing incidences. Take its center $`y`$ and write

```math
t=(y+\Delta+j)/d,\quad \Delta=O(D/X),\qquad j\bmod d.
```

For each $`d,j`$ only $`\lesssim_D1`$ points fit by spacing. Retain a family of $`\gtrsim_D D^2`$ distinct branches $`(d,j)`$ each with $`|\widetilde B_d(t)|\gtrsim_D1`$.

## 4. Tests on the digits

For $`v\in V_2`$, take integers $`n`$ with $`|v y-n|\lesssim_D D/P`$. Use sufficiently large widths to accommodate the cutoff below. There is at most one $`n`$ per label, and by (15) these points $`(v,n)`$ number $`\lesssim_D N D/P`$. This follows from any retained branch, enlarging its width to cover the change from $`y+\Delta`$ to $`y`$. These points satisfy (2) of [Projective digits](../product-branches/README.md#1-branches-and-points) as regards the ellipse of containment. Indeed their area parameter is $`\lesssim_D Y D/P\le N^{1.003}`$.

By Poisson summation $`\widetilde B_d(t)`$ is, up to a negligible error,

```math
\frac PN\sum_{v,n}c_{2,v}\,
\widehat\psi_2\big((P/d)(n-v(y+\Delta))\big)
\prod_{p\mid d}\big(1_{\{n+jv=0\bmod p\}}-1/p\big).
\tag{17}
```

Use $`\widehat\psi(\xi)=\int \psi(t)e(-\xi t)\,dt`$. Indeed in the row $`bt=(y+\Delta+j)/(d/b)`$ the numerator $`m`$ corresponds to $`n=(d/b)m-jv`$, with precisely the divisibility conditions for $`p\mid d/b`$. Its prefactor $`P/(bN)`$ gives the expansion in (17).

We can separate the two point coordinates $`(P/D)(n-v y),v/Y`$ from the branch data $`D/d,\Delta X/D`$ in the smooth factor at $`\ell^1`$ cost $`D^{o(1)}`$. Indeed expand in Fourier series in the two point coordinates on a box of side $`D^{o(1)}`$ containing their ranges, with smooth cutoff beyond the ranges and rescaling to a fixed box. The fixed derivatives are $`D^{o(1)}`$ uniformly in the branch data, by the common profile bounds and compact support defining the transform. Thus even the sum of suprema of the coefficients is $`D^{o(1)}`$ by integration by parts.

Summing the individual lower bounds in absolute value and using the expansion, then taking phases of modulus one, yields a real test

```math
F(\sigma)=\sum_{d,j} a_{d,j}
\prod_{p\mid d}\left(1_{\{\sigma_p=\delta_{p,j}\}}-1/p\right),
  \qquad |a_{d,j}|\le1,
```

on independent uniform symbols as in [Projective digits, Moments](../product-branches/moments.md#1-testing-functions). Here $`\delta_{p,j}`$ is the direction $`(1,-j)\bmod p`$, and in the sum we use the retained branches. The test satisfies

```math
\sum_{v,n} |F(v,n)|\gtrsim_D (N/P)D^2.
\tag{18}
```

Indeed one pair of frequencies in the absolutely summable expansion suffices. Take complex phases for the resulting branch sums and then keep the real or imaginary part of the test giving the larger sum in (18). Evaluation uses the primitive direction since every $`v`$ is a unit at the specified primes.

## 5. Moment contradiction

On actual symbols $`|F|\lesssim_D D`$, by summing the product of absolute values over $`j`$ for each $`d`$, at cost at most $`2^k`$. On independent uniform symbols, with $`l`$ as in [Moments §2](../product-branches/moments.md#2-the-choice-of-moment) at product exponent $`u`$, we have the sharper

```math
\big(\mathbb E |F|^{2l}\big)^{1/l}\lesssim_D D.
\tag{19}
```

Indeed replace each $`1/p`$ by $`1/(p+1)`$ plus an error of size $`\le1/p^2`$ and expand. At any dropped position the sum over all primes and digits with this error is $`\lesssim_D1`$. With the remaining positions centered, sum first over digits on each prime tuple. Their coefficient table has sup norm $`\lesssim_D1`$ since there is at most one branch for fixed primes and digits before the summation over the dropped positions. Apply [Moments (9)](../product-branches/moments.md#3-independent-centered-tests) to these tables. The number of prime tuples is $`\lesssim_D D`$, giving (19), also immediate when all positions were dropped.

We may omit the points with content $`\gcd(v,n)>N^{.4}`$ in (18). If their primitive representatives span two dimensions, there are in each dyadic content group $`g`$ at most $`O(N^{1.003}/g^2)`$ primitive representatives when they span the plane in that group, by triangulating the hull in the smaller ellipse. Including multiplicities, such groups together have $`\lesssim_D N^{.603}`$ points. For every group spanning at most a line, (14) and §2 bound the number by $`\lesssim_D N^{1-c'} D/P`$ since one line gives one center. Thus their contribution is negligible in (18).

Keep a dyadic group of content comparable to $`G\le N^{.4}`$ retaining (18). Write $`U`$ for its number of points, so

```math
U\asymp_D N D/P.
```

Use [Moments (6)–(7)](../product-branches/moments.md#1-testing-functions) on $`F^l`$ and convexity for $`|F|`$, with $`l`$ even as there. This gives

```math
\left(U^{-1}\sum_{\text{group}} |F(v,n)|\right)^2
  \lesssim_D D^{.77}(\mathbb E |F|^{2l})^{1/l}.
```

For precision one can set $`\gamma=\log_N G`$ at each instance in the formula for $`l`$. For each original sequence $`l`$ has only finitely many choices, bounded in terms of $`u`$. The argument of (6) uses the actual ellipsoid bound $`N^{1.003}/G^2`$ and prime products at most $`\lesssim N^{(1.003-2\gamma)/2}`$. Its estimate is uniform over those sets, functions and scales. Thus (19) and these losses, including any dependence on $`l`$ and $`k`$, may all be included among the $`D^{o(1)}`$ bounds chosen before the diagonal. The numerical inequality in (7) holds pointwise for $`0\le\gamma\le.4`$.

By (18) the left side is $`\gtrsim_D D^2`$ and by (19) the right side at most $`\lesssim_D D^{1.77}`$. This contradiction proves Lemma 3.
