# From nested floors to selections

[Main results and proof index](README.md)

## 1. An integer computation with triangular dependencies

A generalized polynomial here is a finite expression built from real constants and the coordinates of the input using addition, multiplication and the floor function. Negation is allowed through the constant $`-1`$. We show that every such expression in $`j`$ has the form

```math
P_0(j)+\sum_{i=1}^s P_i(j)n_i,\qquad
n_i=\left\lfloor Q_{i0}(j)+\sum_{a<i}Q_{ia}(j)n_a\right\rfloor, \tag{1}
```

where all coefficients $`P_i,Q_{ia}`$ are ordinary real polynomials. The length and polynomial degrees are bounded in terms of the expression size alone. Several expressions may use the same list by concatenation.

For addition use concatenation and add the output rows. For a floor append one new integer row. For multiplication of two outputs it suffices to express the pair products $`n_i n_j`$ of the concatenated list in the same form. Write $`G_i`$ for the input of the $`i`$-th floor. We have

```math
G_i n_j+G_j n_i-G_i G_j=n_i n_j-\{G_i\}\{G_j\},
```

where the fractional parts lie in $`[0,1)`$. Thus the ceiling of the left side equals $`n_i n_j`$ exactly, also for equal indices and negative values. A ceiling is the negative of a floor of the negative. All pair products in the expansion of the left side have smaller sum of indices. Compute these products in increasing order of that sum, representing each by the negative of a new integer row. This gives (1) including the stated uniform bounds.

Write $`r_i=G_i-n_i`$. Solving the triangular recursion successively expresses every $`n_i`$ and every output in (1) as an ordinary polynomial in $`j`$ and $`r_1,\ldots,r_s`$ with bounded degree. Unbounded integer parts can therefore be handled if the bounded fractional parts are known.

## 2. Recovering the fractional parts

Let $`\mathrm{UT}_{s+1}`$ be the group of upper unitriangular real matrices and let $`\Gamma`$ be its subgroup of integral matrices. Form the polynomial matrix $`g(j)`$ in this group whose upper entries satisfy

```math
g_{s+1-i,s+1}=Q_{i0}(j),\qquad
g_{s+1-i,s+1-a}=-Q_{ia}(j)\quad(a<i).
```

In a right coset modulo $`\Gamma`$ the last column above the diagonal has a unique representative with those entries in $`[0,1)`$. More precisely the last column can change by any integral combination of the earlier columns. Reduce from the bottom up. Each successive integer coefficient is forced, since the next diagonal entry is one. The coefficients are precisely $`-n_i`$ in order $`i=1,\ldots,s`$. Indeed the entry before its final reduction is $`Q_{i0}+\sum_{a<i}Q_{ia}n_a`$. Thus the reduced last column records $`r_1,\ldots,r_s`$ in reverse order.

This is a mark of [the allowed kind](reduction.md#1-setup). The strictly upper matrix units ordered by increasing distance from the diagonal give a rational Mal'cev basis. Each bracket goes into a later diagonal, and the ordered product of the elementary matrices has entries equal to their parameters plus integer polynomials in parameters on earlier diagonals. Solving for these parameters is integral polynomial as well. Thus the ordered coordinates of the matrix mark are polynomial with bounded degree and the basis has the required lattice property.

## 3. Local limits including discontinuities

Consider the bounded windows of [Polynomial tests, application §1](../polynomial-marks/application.md#1-joint-observations-of-hits). At fixed layer $`k`$ allow arbitrary Boolean combinations of boundedly many strict or weak inequalities in generalized polynomials of bounded expression size on the original indices $`(j,k)`$. Coefficients may vary without bound. Use the triangular form and matrix mark above, making a separate copy for each of the finitely many layers if needed. Pass to the subsequences in the reduction and use a sufficiently divisible level $`m`$ of the coefficient observations.

It is important here that the selection be decided for the **actual** marks at each $`N`$, including at any discontinuities. We give the details. Restrict first to a finite collection of relatively compact local frame charts whose union has arbitrarily high limiting probability and whose boundaries are Haar null. Only finitely many frame columns may enter a fixed bounded window there, since the frame maps have bounded inverses. Work on one chart and with one of these columns $`v=Mq`$ at a time. The residue class used in [the exact recovery formula](coefficients.md#2-the-observation) is fixed for this column. The actual matrix coset is

```math
e_N(x)u(v)c_\rho\Gamma,\qquad x=Bj.
```

In ordinary matrix entries and coefficient logarithm coordinates the representative $`e_N(x)u(v)c_\rho`$ has polynomial entries of uniformly bounded degree. They stay bounded on this chart because the physical coefficients converge, the chart representatives stay bounded, and the matrix exponential is a finite polynomial. Thus the reduction of the last column on the chart has only finitely many branches, uniformly in $`N`$. Indeed the first integer adjustment is bounded, and each later adjustment uses only bounded entries and the earlier bounded integers. Each branch is determined by ordinary polynomial inequalities, including their endpoint conventions. On each branch all $`r_i`$ are ordinary polynomials in the chart data.

In (1) substitute these fractional parts using §1 and $`j=B^{-1}x`$. The remaining comparisons are polynomial in the same chart data, with bounded degrees and possibly unbounded coefficients. This includes speed cuts, the window and the tests of the vertical error at either observation time. To use free real variables, choose ordinary frame charts on which one cofactor of the linear determinant is separated from zero and of fixed sign. Solve the determinant-one equation for its entry and clear denominators, respecting signs. Use the other matrix entries, the offsets and the scaled coefficient logarithms as local coordinates. Haar measure has a smooth positive density in these coordinates.

After a subsequence each resulting polynomial is either identically zero at every stage or becomes a convergent sequence of polynomials with a nonzero limit on division by its largest absolute coefficient. The zero case is decided by the comparison symbol. In the other case the zero set of the limiting polynomial has Lebesgue measure zero. This argument applies after taking **all** the finitely many reduction branches, before deciding which occurs. Hence every selection converges in the local charts off a set of limiting measure zero. It also works along any convergent sequence of chart points outside the limiting exceptional set in the sense that the limit point avoids that set. Taking countably many charts followed by a diagonal subsequence, or first working on a compact set of arbitrarily large probability, gives the claimed joint limit for the selections. Large values of the sparse count on exceptional sets are harmless by the uniform bound $`\mathbb E A^2\le6`$.

The same argument handles intervals in ordered Mal'cev coordinates reduced on any of the rational nilmanifolds in [the setup](reduction.md#1-setup). Indeed reduction on the right into the unit cube proceeds in order of the basis tails, by integer adjustments that are bounded on the chart. This also allows polynomial inequalities combining the reduced coordinates of several such marks.

## 4. Applying the sparse first moment

For any finite selection in §3 let $`J_N(t)`$ be the indicator of no hit among the selected speeds at time $`t`$, or the joint absence indicator at times $`t,t+u h_N`$ for fixed $`u\in[0,1]`$, where $`h_N\ge0`$. At the second time restrict to tested speeds satisfying $`Nv h_N\le C`$ for fixed $`C`$, so every hit is visible in a bounded window of the first observation. The tests at the two times use $`|z|\le1`$ and $`|z+uNv h_N|\le1`$ respectively, with $`z=N(vt+n)`$. At each fixed layer both are polynomial inequalities in the chart variables. Use [the first moment identity for the entire coefficient observation](prime.md#4-completing-the-first-moment-argument), since a degenerating inequality can depend on more than the limiting nilmanifold mark alone. Together with the preceding convergence it gives

```math
\mathbb E[A(t)J_N(t)]
  =M_W\mathbb E J_N+o(1). \tag{2}
```

The same holds with the new mean for the count of winning intervals of $`W`$ containing both times, when $`h_N\le2/N`$. Indeed for the same interval to contain both observations its first normalized error must belong to $`[-1,1-uNv h_N]`$, interpreted as empty if necessary. Use the clipped first moment at the end of [the proof](prime.md#4-completing-the-first-moment-argument).

As in [the application for polynomial phases](../polynomial-marks/application.md#clipping-the-winning-intervals), changing the selection on at most $`\eta N`$ speeds costs at most $`4\eta`$ in probability for the two tests and $`O(\sqrt\eta)`$ in (2) by Cauchy–Schwarz. The same approximation discards a tail satisfying the tightness condition (2) there. This proves the full joint-observation estimate used in that application, with the new selection rules.

All other hypotheses used from [its §2 onward](../polynomial-marks/application.md#2-a-first-inequality-and-a-cutoff) are unchanged. In particular $`S`$ is approximable by subsets of boundedly many bounded-rank progressions of volume $`O(N)`$, by the same lattice window bound. Thus the event avoiding $`S`$ has positive lower limiting probability under the no-grid hypothesis, by [Progressions, Theorem 1](../progressions/README.md). That argument uses no restriction on how points are selected within those progressions. The cutoff and two-time estimates use the selections through (2), its clipped form and the permitted linear cuts, all proved above. The same numerical conclusion therefore holds.
