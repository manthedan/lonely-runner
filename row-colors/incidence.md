# A row incidence estimate with parameters

[Main results and proof index](README.md)

Use $`d\ge3`$ with $`D=d+1`$, $`L=N^{1/d}`$ and $`\delta=1/(100d^2)`$ in the range

```math
M\ge N^{1-1/d-\delta},\qquad M=o(N).
```

Call a bounded sequence $`b_N`$ on the integer points of a fixed box at scale $`L`$ in $`k`$ coordinates **weakly zero** here if, for each fixed modulus $`l`$, each residue $`u_0`$ and each fixed continuous test $`g`$ on the scaled box,

```math
L^{-k}\sum_{u\equiv u_0\bmod l} b_N(u)g(u/L)\to0.
```

Uniform weak convergence over parameters means convergence to zero of the supremum of the absolute value over those parameters, for each fixed test.

## 1. A second moment

Let $`0\le r_0\le d-3`$ and write $`R_0`$ for an $`r_0`$ by $`D`$ integer matrix with entries in a fixed box at scale $`L`$. Let $`z_0`$ be a prescribed integer vector of length $`r_0`$ with entries $`O(ML)`$, and let $`a`$ be an integer with the same bound. All may vary with $`N`$. Suppose $`b_{R_0,N}(j)`$ is uniformly bounded, supported on a fixed scaled row box and weakly zero there in $`D`$ coordinates, **uniformly in $`R_0`$**. We claim

```math
\frac1{M^D}\sum_{|W|\le C_0 M}
  \left(\frac M{L^d}\right)^{r_0}
\sum_{R_0 W=z_0}
  \left|\frac M{L^d}
\sum_{jW=a} b_{R_0,N}(j)\right|^2\to0. \tag{1}
```

Use a nonnegative smooth compact weight $`F(W/M)`$ equal to one on the stated box, and expand the square. The signed product $`b_{R_0,N}(j)\overline{b_{R_0,N}(j')}`$ has weight $`\sum_{AW=c} F(W/M)`$. There are now $`q=r_0+2\le d-1`$ rows in the combined matrix $`A=(R_0;j;j')`$, with prescribed right side $`c=(z_0;a;a)`$. The normalizer in the denominator is $`M^{D-q}L^{dq}`$.

### Counting the possible row spaces

Suppose the rank of $`A`$ is $`e`$ with $`1\le e\le q`$. Let $`\Gamma`$ be the saturated integer lattice in the span of the rows. Its covolume is denoted $`\kappa`$, with $`1\le \kappa\ll L^e`$. At any dyadic scale $`K\le\kappa<2K`$ there are $`O_D(K^D)`$ such lattices.

Here is an elementary count for this assertion. Take a basis with lengths comparable to its successive minima in increasing order, as in [the lattice estimates](tail.md#1-weighted-lattice-tails). The comparable lower bounds and the fact that each orthogonalized length is comparable to the corresponding minimum follow from the upper length bounds and the product formula for the covolume. Reduce each vector along the previous ones in reverse order, keeping its components along the previous orthogonalized directions bounded by half their lengths. This does not increase the length bounds except by fixed factors. Write $`U_i`$ for the dyadic scales of the minima. With earlier vectors fixed the $`i`$th vector has

```math
O\left(U_i^{D-i+1}\prod_{j<i}U_j\right)
```

choices, by thickening the indicated rotated box by unit cubes. The product of these bounds is

```math
O\left(K^D\prod_{j<i} U_j/U_i\right).
```

The dyadic ratios $`U_i/U_{i+1}\le1`$ give convergent geometric sums. Once these ratios and $`K`$ are fixed there are only boundedly many choices for $`U_1`$ since $`\prod U_i\asymp K`$. This proves the assertion.

Each contributing plane has $`e`$ independent vectors in the original box, so there are $`O(L^e/K)`$ lattice points there. The number of choices for $`A`$ at this scale is consequently

```math
O(L^{eq} K^{D-q}). \tag{2}
```

The integral kernel has covolume $`\kappa`$ since its primitive exterior vector is the Hodge dual up to sign of that of the saturated row lattice. Indeed both are primitive integral vectors spanning the same rational line, and this duality preserves length. Its covering radius is $`O(K)`$, which is $`o(M)`$ unless $`e=q=d-1`$.

In the exceptional dimension $`e=q=d-1`$ take $`U_*=N^{2\delta}`$ and discard matrices having a nonzero integer kernel vector of length at most $`U_*`$. The others have covering radius $`O(K/U_*)=o(M)`$ in rank two. At most $`O(U_*^D L^{(D-1)q})`$ matrices have that short vector, by imposing one nontrivial equation on each row. For $`\kappa>M`$ their weight per matrix is $`O(M)`$ by the elementary rank-two count, so their normalized cost there is $`O(U_*^D/M)=o(1)`$.

Except for these discarded contributions, the $`W`$ count is $`O(M^{D-e}/K)`$, including the rank-two case $`\kappa\le M`$. By (2) the resulting normalized cost per dyadic scale is

```math
O\left((M/N)^{q-e}(K/L^e)^{D-q-1}\right). \tag{3}
```

The exponent $`D-q-1`$ is positive. Thus the aggregate cost of the ranks $`e<q`$ vanishes, including rank zero directly. At rank $`q`$ the cost from $`\kappa\le\rho L^q`$ tends to zero with $`\rho`$. The remaining short-vector exceptions when $`q=d-1`$, $`\rho L^q<\kappa\le M`$, contribute $`O_\rho(U_*^D/L^q)=o(1)`$ by their count and weight.

### The continuous limit

At full rank write $`g`$ for the row index in the saturation. Insert a continuous cutoff away from zero for the scaled $`q`$-dimensional volume of the rows, and restrict $`g\le G`$ at fixed large $`G`$. The cost tends to zero with the lower volume cutoff and with $`1/G`$ by (3), since the row volume is $`g\kappa`$ and is $`O(L^q)`$. Put $`l=\lceil G\rceil!`$. Then

```math
\mu_l(A)=l^{q-D}\#\{W\bmod l:A W=c\bmod l\}
```

is $`g`$ times the indicator of integral compatibility when $`g\le G`$, and at most $`g`$ at every full rank matrix. Smith coordinates prove both assertions. At each remaining matrix we have

```math
\sum_{AW=c} F(W/M)=
  \frac{M^{D-q}}{L^q}\left[
  \mu_l(A)\int F(w)\,
\delta\left((A/L)w-\frac{c}{ML}\right)\,dw+o(1)\right].
```

This is an affine lattice Riemann sum of mesh $`o(1)`$ in scaled units, using the kernel covering radius bound. The delta supplies $`L^q/(g\kappa)`$ and the multiplier supplies $`g`$ on nonempty classes. The error is uniform for each fixed lower cutoff on the scaled row volume and each fixed $`G`$, since then $`L^q/\kappa`$ is bounded. Equivalently one can tile the affine subspace by fundamental regions of diameter $`o(M)`$ before rescaling.

Reinstate the omitted matrices in the main term with the same continuous cutoff. The product of the arithmetic and integral factors is $`O(L^q/\kappa)`$ uniformly in $`l`$. Thus (3) and the short-vector estimates bound the reinstatement costs as before. The scaled volume cutoff removes lower ranks. The losses in upper limit tend to zero as $`G`$ grows and the volume cutoff shrinks.

The resulting outer normalized sum has factor $`L^{-Dq}`$. Freeze $`R_0`$ and sum in $`j,j'`$ at each fixed pair of residues. The scaled integral after cutoff has a uniform modulus on the compact row box, independently of $`R_0`$ and of the scaled target. Uniform weak convergence in the two last rows therefore gives vanishing, by approximating the continuous kernel uniformly by finite sums of products, also using the scaled parameters as arguments. The count of $`R_0`$ cancels the remaining normalization. This proves (1).

## 2. Two row blocks

Use the notation of [the one-row comparison](row.md). Now $`R_0`$ is a fixed subset of at most $`d-3`$ rows of $`R`$ and $`K_0`$ the corresponding rows of $`K`$. We claim agreement with the independent phase law for any bounded multiplier

```math
a_N(R,K)\,b_{R_0,K_0,N}(j,h). \tag{4}
```

Neither part needs regularity, even as a function of the common rows.

First take the second factor weakly zero in $`(j,h)`$ uniformly in $`R_0,K_0`$, observing all fixed congruences as in §1. The independent integral vanishes by the fixed-prime sieve, splitting the row residues and uniformly approximating compact continuous weights by sums of products. The other rows have bounded normalized mass.

In the auxiliary calculation restrict to regular primitive $`W`$ and impose only the fixed-prime tests, as in [the lattice estimates](tail.md). Split into finitely many compatible classes for $`W,J,H`$ modulo the common sieve and level modulus $`l`$. Approximate the weight $`\Psi_f`$ uniformly on compacta by sums of products separating $`(j/L,h/L)`$ from $`(R/L,K/L,W/M)`$. One may first extract limits of the bounded matrices $`LB`$ with bounded inverse. All approximation errors for regular $`W`$ cost at most a constant times their suprema by the affine lattice bound, for fixed regularity parameters. For each separated row factor $`g`$ and fixed residue class $`(j,h)\equiv(j_0,h_0)\bmod l`$, put

```math
\widetilde b_{R_0,K_0,N}(j)=L^{-r}\mathbf1_{j\equiv j_0\bmod l}
\sum_{h\equiv h_0\bmod l} b_{R_0,K_0,N}(j,h)g(j/L,h/L).
```

This is bounded and weakly zero in $`D`$ entries uniformly in $`R_0,K_0`$, by using the defining test in $`D+r`$ entries and combining the fixed congruences.

At fixed regular $`W`$ each other row including offsets has $`O(NL^r/M)`$ choices. Use the [exact frame prefactor](tail.md). After taking absolute values and counting the rows outside $`R_0`$ and the one omitted row, we bound the result by a fixed multiple of

```math
\frac1{M^D}\sum_{W\ {\mathrm{regular}}}
  \left(\frac M{L^d}\right)^{r_0}
\sum_{R_0 W=z_0}\
  \frac1{L^{r r_0}}\sum_{K_0}
  \left|\frac M{L^d}\sum_{jW=z_d}
\widetilde b_{R_0,K_0,N}(j)\right|.
```

Here $`r`$ is the offset count, all row boxes are fixed in scaled coordinates, and each term is restricted to the fixed congruence classes where required. The displayed outer weights have bounded total mass by regularity of $`W`$. Apply Cauchy–Schwarz and then enlarge the second moment to all $`W`$. The result vanishes by (1), uniformly in $`K_0`$ by choosing a worst parameter if needed. All other estimates concern absolute bounds and the unmarked laws.

For arbitrary $`b`$ the argument can be completed without taking any conditional limits. In a fixed scaled box partition the variables of $`(j,h)`$ into small rectangular cells at mesh $`1/n`$ and into residues modulo $`n!`$. Replace $`b`$ separately for every $`R_0,K_0`$ by its arithmetic mean on each cell and residue. At fixed $`n`$ the result is a bounded sum of functions of $`R_0,K_0`$ times cell and residue indicators on $`(j,h)`$. The comparison for each such term follows from [the one-row comparison](row.md), by refining the principal level and approximating real cells by continuous cutoffs. Cell boundaries are null in the ordinary Haar law since the scaled coordinates of nontrivial columns have continuous distributions. One may pass to a further subsequence for convergence of $`LB`$ and its inverse. Thus the comparisons at each fixed $`n`$ are uniform even when the means depend on the common rows.

Choose $`n=n(N)`$ increasing sufficiently slowly that the comparison error for these averaged functions still tends to zero. The remainders are weakly zero uniformly in the parameters. Indeed each fixed test modulus divides $`n!`$ eventually and the error is bounded by a constant times the modulus of continuity of the real test on the cells, by the exact zero means there. This settles (4).
