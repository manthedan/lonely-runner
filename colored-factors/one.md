# Cancellation in one factor

[Main results and proof index](README.md)

We use the [hypotheses and notation](README.md#1-presentations) for one restriction, with zero or one offset. No prime condition is needed in this chapter.

## 1. Splitting a horizontal test

Use a compactly supported continuous frame weight in a local chart at a fixed level. A line means a rational line in the full space of **column** coordinates of that chart. At a nonzero primitive representative the original index has the form $`(j,n,k)`$. Finitely many bits on rational multiples of this representative, including restrictions on horizontal integrality, have a joint pattern indicator $`f_N(j)`$ for fixed $`k`$. Any additional original congruences can be kept in the ordinary weight by increasing the level. We may take the support of $`f_N`$ inside the box $`|j_i|\le C L_i`$ for fixed $`C`$ depending on the chart and the representative. The zero column uses deterministic data.

Use [the box decomposition](../ray-colors/colors.md#2-approximation-on-the-box) on this horizontal box with mass $`1/N`$ per index. After extraction we have

```math
f_N=g_N+r_N,\qquad 0\le g_N\le1,\quad |r_N|\le1.
```

Here $`g_N`$ can be approximated in the box $`L^2`$, to any fixed accuracy for all large $`N`$, by a sequence of fixed nilmanifold complexity. Use real functions projected onto $`[0,1]`$ in the approximation argument. For each sequence $`\psi_N`$ of fixed complexity,

```math
\frac1N\sum_j r_N(j)\psi_N(j)=o(1).
\tag{1}
```

As in that argument, the tests include bounded Lipschitz functions on fixed rational nilmanifolds at polynomial coordinates of bounded degree with arbitrary real coefficients. Fixed products, fixed congruence restrictions and restrictions to subboxes are allowed in (1). The residual property survives multiplication by such tests, including evaluations at fixed rational multiples of the index, by polynomial substitution.

The box approximations also apply in $`L^2`$ on the chart with the **actual** time law, including for a rational column read with integral horizontal value. Indeed clear a fixed denominator. At fixed horizontal index and fixed layer, bounded vertical position requires $`|vt+n|\le C'/N`$ with $`v`$ a fixed integral speed for that index. The probability is $`O(1/N)`$ if $`v\ne0`$. If $`v=0`$, absence of bounded relations forces the horizontal index and layer to vanish, then $`n=0`$ for large $`N`$, impossible for a nonzero column. This argument also gives a uniform first moment bound for the total number of nonzero columns in any bounded window, at any fixed integral layer, by summing over $`O(N)`$ indices.

## 2. The cancellation assertion

Consider a product of such a frame weight and bounded horizontal tests at finitely many fixed rational columns, each with fixed layer. At one column insert $`r_N`$ satisfying (1), with integral horizontal value imposed. Suppose every other column in the product is nonproportional to it. Then the integral tends to zero. The other horizontal tests can be arbitrary. The same conclusion holds with complex conjugates, or with additional fixed-complexity marks on the distinguished line by the last observation about (1). We call this cancellation on an isolated line.

We first record the precise earlier results used here.

* In the translated case $`d=r=1`$, the assertions for $`Q=o(N)`$ follow directly from [the affine column calculation](../translated-colors/frames.md#3-an-isolated-residual-on-an-affine-column) and [the linear column calculation](../translated-colors/fiber.md#3-cancellation-on-a-linear-line). Their law is already the actual one after removing the common divisor of the step and offset, a measure-preserving change of time modulo $`N!`$. Along subsequences with $`Q\gg N`$ we are in the critical case below. These alternatives suffice by extraction.
* Otherwise write $`\mathcal H`$ for the prescribed horizontal relations, possibly zero, extended by zero on the offsets. Write $`c=(aB,h^T)`$. At a fixed level $`m`$ compare the law $`\nu_N`$ of $`tc`$ on $`(\mathbb R/m\mathbb Z)^{d+r}`$ with the Haar law $`\sigma_N`$ on the subtorus annihilating $`\mathcal H`$. In the lattice formula we replace $`tc`$ by these phase variables. Under $`\sigma_N`$ we use convergence of ordinary frames with all fixed levels to the Haar law, and cancellation on an isolated line. For $`\mathcal H=0`$ these are [the independent phase law](../ray-colors/frames.md) and [its cancellation lemma](../ray-colors/colors.md#3-cancellation-on-a-line). For $`\mathcal H\ne0`$ use [the subtorus law](../single-kernel/frames.md), [the corresponding cancellation](../single-kernel/colors.md), [the larger range by averaging](../single-kernel/averages.md), and [the two-row extension](../translated-colors/two-rows.md).

Only in the second case is a transfer needed. We give it for unweighted integrals. It uses one translation of the actual phases with a nonvanishing horizontal shear component.

## 3. Finding a translation

Write $`L_i=1`$ for offset coordinates and put

```math
D_0=\operatorname{diag}(NL_i),\qquad
U=(D_0^{-1}\mathcal H)^\perp,\qquad \Pi=\operatorname{proj}_U.
```

As in [smoothing in the subtorus](../single-kernel/transfer.md#2-smoothing-in-the-subtorus), the frequencies $`z\bmod\mathcal H`$ with $`cz=0`$ give vectors $`\Pi D_0^{-1}z`$ separated by at least $`\delta/2`$. Indeed the basis vectors of $`D_0^{-1}\mathcal H`$ have lengths $`O(M_i/N)=o(1)`$.
 If the projected difference were shorter, subtracting a lattice element would give a relation inside the prescribed box, hence the same frequency.

Add $`D_0^{-1}u`$ to $`\nu_N`$ with $`u\in U`$ distributed by a smooth radial probability bump of radius $`R`$ from a fixed bump by rescaling. The smoothed law has density with respect to $`\sigma_N`$ with absolute Fourier coefficients bounded, on the indicated frequencies, by

```math
C_A(1+R|\Pi D_0^{-1}z|/m)^{-A},
```

and zero otherwise. For each fixed $`R>0`$ the density is bounded by a constant $`C(R)`$, by packing with $`A>d+r`$. Also for a sufficiently large **fixed** $`R`$ the sum over nonzero frequencies is below $`1/2`$, uniformly for large $`N`$. Hence the density is everywhere positive.

Choose a purely horizontal vector $`u_*\in U`$ of length $`2R`$. This is possible since the horizontal relation rank is at most $`d-1`$. The point $`D_0^{-1}u_*`$ is in the support of the convolution. By compactness, there is an actual time $`t_N`$ with

```math
t_N c=D_0^{-1}u'\pmod m,\qquad |u'-u_*|\le R.
```

This translation induces a vertical shear on physical columns,

```math
(x,y,k)\mapsto(x,y+\lambda_N x+\xi_N k,k),
  \qquad
\lambda_N=u'_{\mathrm{hor}}\operatorname{diag}(1/L_i)_{i\le d} B^{-1},
  \quad \xi_N=u'_{\mathrm{off}}.
```

Here the components of $`u'`$ in the formula for the shear are rows. The reduced-basis bounds show $`\lambda_N,\xi_N`$ are bounded and $`|\lambda_N|\gg1`$. Pass to limits $`\lambda,\xi`$ with $`\lambda\ne0`$. Reduction modulo $`m`$ affects only the original vertical integer by a multiple of $`m`$ on integral columns, preserving the horizontal colors and the level information. For any fixed original congruence tests on rational columns, including vertical integrality, take $`m`$ divisible enough to enforce those tests before choosing the shear.

## 4. Averaging the shear

Let $`F_N`$ denote the chart integrand of §2, and let $`A_T F_N`$ be its average over translates by $`j t_N c`$, $`1\le j\le T`$. Translation preserves $`\nu_N`$. Adding $`D_0^{-1}u`$ with $`u\in U`$, $`|u|\le\epsilon`$, changes the integrand by at most $`\omega(\epsilon)`$ with $`\omega(\epsilon)\to0`$ uniformly in the phase. Indeed this is left multiplication by a shear of size $`O(\epsilon)`$, preserving the original horizontal index of each column. The continuous frame weight is compactly supported inside its patch and extended by zero. The bound persists for the average with no dependence on $`T`$. Smoothing at radius $`\epsilon`$ and using Cauchy–Schwarz gives

```math
\left|\int F_N\,d\nu_N\right|
  \le \omega(\epsilon)+ C(\epsilon)^{1/2}
\|A_T F_N\|_{L^2(\sigma_N)}.
```

Fix $`T`$ and expand the square of the last norm. For each pair of distinct shifts use the earlier shift as source, by translation invariance of $`\sigma_N`$. For their fixed gap $`l`$ the second chart has been sheared by $`l(\lambda_N,\xi_N)`$. In the common source frame there are only finitely many possible integral changes of frame, by compactness of both chart supports. Separate them, retaining the ordinary level information. Each resulting weight can be taken continuous by using the original compact cutoffs on both patches. The weights converge uniformly after inserting the limiting shear. The original horizontal value at a column on the second chart is read at the corresponding column in the common frame. Hence the integral is $`o(1)`$ by §2 for $`\sigma_N`$ unless the first distinguished line occurs in the second product.

In that event the primitive representative of the line has bounded physical coordinates both before and after the shear, since integral frame changes preserve primitivity and the column lists are fixed. Thus in the first chart its horizontal coordinate and layer satisfy

```math
|\lambda_N x+\xi_N k|\le C/l
```

with $`C`$ independent of $`l`$. Bounding the original product on the whole event avoids a multiplicity loss from the changes of frame. In the limiting Haar law the equality $`\lambda x+\xi k=0`$ has measure zero. For $`k=0`$ the nonzero linear column has an absolutely continuous distribution locally by the $`\mathrm{SL}_{d+1}(\mathbb R)`$ action, and for $`k\ne0`$ use the affine part of the frame. The limiting upper bound therefore tends to zero with $`1/l`$. Cesàro summation, with the diagonal contributing $`O(1/T)`$, gives

```math
\lim_{T\to\infty}\limsup_{N\to\infty}
\|A_T F_N\|_{L^2(\sigma_N)}=0.
```

Letting $`\epsilon\downarrow0`$ proves the assertion.

## 5. Conditional bits

On one factor pass to a joint limit including all ordinary levels, any prescribed countable list of fixed-complexity polynomial nilmanifold marks and all the approximations in §1. Include their readings at every fixed rational column in countably many local charts. Call this information $`\mathcal Z`$. One may include full polynomial coefficient observations at every fixed level by [interpolation on a finite grid](../ray-colors/colors.md#4-reading-coefficient-tests-as-column-colors).

Take a countable family of bits, allowing finite patterns of bits on the same line. Use the extractions and approximations simultaneously, adding them for every such pattern. At any fixed finite family of positions on pairwise distinct lines, the limiting bits are independent conditional on $`\mathcal Z`$, with means the corresponding limits of $`g_N`$, measurable there by the $`L^2`$ approximation.
 Indeed expand each indicator using §1 and apply isolated-line cancellation to every term containing a residual, against products of ordinary and fixed structured tests. On the isolated line extra structured factors are absorbed via (1). A rational reading with integral horizontal value is covered by imposing this at a fixed finer level. Density on compact charts, then exhaustion, gives the conditional identities.

The same assertion holds for positions chosen measurably from the ordinary data, by partitioning into the countably many chart and column choices. In particular one can use the same bits on columns obtained after fixed rational shifts of time. Include readings at rational columns with their original horizontal integrality conventions and enlarge the countable family before extraction. All translated uses of the same horizontal function admit the same $`g_N`$ on its fixed support box. A compact metrizable color can throughout be treated by a countable set of bits and uniform simple approximations of continuous functions. If new indicator coordinates are added in an extraction, the simple approximation identities for continuous functions pass to that extension by their uniform errors.
