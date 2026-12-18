# Equivariant covariance on a marked incidence

[Main results and proof index](README.md)

## 1. The conditional Gram matrix

First use [the exact bounded-group hypothesis](../dilation-groups/groups.md#1-statement). Fix the two sparse interval families in the desired assertion. Include their intersections, and simultaneous rescalings by $`e^{-n}`$ for all nonnegative integers $`n`$. Keep a common joint extraction with the marked observations of [the incidence calculation](incidence.md). We prove (2) on this incidence.

For a family $`I`$, let $`f^I`$ be [its radial vector](../dilation-groups/groups.md#3-realizing-the-covariance-by-radial-functions), using the same limiting measure of group parameters throughout. Denote by $`X_I`$ the original winning count. At fixed positive rationals $`q`$ and integers $`r_0`$, the centered counts

```math
X_I(q(t-r_0))-m_I
```

for a common $`r_0`$ have conditional Gram matrix given all ordinary observations exactly equal to that of $`U_q f^I`$, with conditional means zero. In fact for any finite tuple of rationals clear their denominators by a common $`D`$, put $`t_0=(t-r_0)/D`$, and use [the integer-dilate Gram calculation](../dilation-groups/groups.md#2-the-cross-moment-at-two-dilations) at $`t_0`$. It uses the same group parameter law. That time is uniform over an interval of length $`N!/D`$, eventually a multiple of every fixed period used there. The full observations at $`t=D t_0+r_0`$ are determined by those at $`t_0`$, by the same rational module changes as in [the incidence calculation](incidence.md#2-the-action). The common multiplier $`D`$ disappears from inner products by unitarity. This proves the assertion.

The same conditional statement holds on ordinary incidence, since the marker is chosen from the ordinary data. Thus $`r_0`$ can represent $`\tau`$ to any prescribed fixed denominators by a partition according to ordinary data. The result holds almost surely for all the countably many tests together. On almost every fixed tuple of the invariant parameters of [Incidence §3](incidence.md#3-fixed-horizontal-and-finite-variables), use the Hilbert space

```math
\mathcal K=\overline{\operatorname{span}}
\{U_q f^I:q\in G_P,\ I\text{ as above}\}.
```

This is a reducing subspace of the radial representation restricted to $`G_P`$. Associate to $`f=U_q f^I`$ the variable

```math
B_f=X_I(q(t-\tau))-m_I.
```

Given the ordinary incidence point $`\omega\in\Omega`$, this association extends by linearity and isometry to $`\mathcal K`$ by the conditional Gram identity. One may first use a countable dense rational complex span. No identification of additional variables in different conditional probability spaces is needed.

## 2. The operator

Use inner products linear in the first variable. With $`0\le r\le1`$ the horizontal marker weight and $`\gamma_\omega=\mathbb E[r\mid\omega]`$, define

```math
\langle C_\omega f,g\rangle
  =\mathbb E[(r-\gamma_\omega)B_f\overline{B_g}\mid\omega].
```

This is a measurable field of self-adjoint contractions by conditional Cauchy–Schwarz and the preceding isometry. It acts by multiplication on $`L^2(\Omega;\mathcal K)`$. In this definition and below we use conditional probabilities of the extra variables given the ordinary incidence, with $`dz/|z|`$ in the base. Changing the base density from $`dz`$ makes no change to those probabilities.

The marked action gives $`r\circ\mathcal T_q=r`$ and $`B_f\circ\mathcal T_q=B_{U_q f}`$. Conditional distributions transform with their base since the joint law is invariant and the base transformation is invertible. Consequently for every $`q\in G_P`$,

```math
C_{\mathcal T_q\omega}=U_q^* C_\omega U_q
  \qquad\text{almost everywhere}.
```

Equivalently the multiplication operator $`C`$ commutes with the unitaries

```math
F(\omega)\longmapsto U_q F(\mathcal T_q\omega).
\tag{11}
```

Consider the subspace $`\mathcal D`$ of sections independent of the remaining ordinary frame fiber. They depend on $`z`$ and on the vertical finite units off $`P`$, keeping the parameters fixed. This subspace reduces (11) and has singular spectral type, also upon omitting any finite set of primes from $`P`$, by [the spectral calculation](spectrum.md#1-the-constant-incidence-fiber). Its orthogonal complement is spanned densely by bounded local finite-level tests centered on the frame fiber and supported on compact log-error windows, tensored with sparse-space vectors. Indeed the stabilizer description gives a product measure in the chosen coordinates. Use bounded simple functions in the base variables, finite Fourier expansions in the shear and a dense family of centered functions on the lower linear lattice. For other factors use products with each factor constant or centered separately. At least one fiber factor is centered.

For each such test omit the primes of its finite level from $`P`$. The fiber correlation estimate [proved here](hecke.md) applies uniformly on each fixed compact interval of positive ratios $`q`$. Outside such an interval the self-correlation vanishes by the log-error window. By [the absolute continuity criterion](spectrum.md#2-absolute-continuity-criterion) the test in the tensored action has absolutely continuous spectral measure on that subgroup. One can use the full ambient radial space in this check and then restrict to $`\mathcal K`$. Since $`C`$ commutes with (11), it follows that $`C\mathcal D\subseteq\mathcal D`$. In particular $`C_\omega`$ depends almost surely just on the base variables of $`\mathcal D`$. This follows by testing on a countable dense set of constant vectors cut off on bounded log-error windows.

On $`\mathcal D`$ apply the second assertion of [the spectral calculation](spectrum.md#1-the-constant-incidence-fiber). It follows that $`C`$ commutes there with

```math
F(z,\cdot)\longmapsto D_n F(e^n z,\cdot)
```

for each positive integer $`n`$. Thus on this base

```math
\langle C_{e^n z,\cdot} f,g\rangle
  =\langle C_{z,\cdot} D_n f,D_n g\rangle
  \quad\text{almost everywhere}. \tag{12}
```

## 3. The product bound

For the original test vectors the first-moment result [pair-sparse](../pair-sparse/README.md#1-statement) gives

```math
\langle C_\omega f^I,f^J\rangle
  =\mathbb E[(r-\gamma_\omega)Y_{I,J}\mid\omega],
  \qquad
|\langle C_\omega f^I,f^J\rangle|\le m_I m_J.
```

Indeed the centered single counts and the common diagonal $`X_{I\cap J}`$ make no contribution. To use that theorem at a single primitive column, complete it measurably to an independent pair in the primary factor and use the weight on the first index alone. The bound is now by positivity and the ordinary conditional pair identity.

This works also at the simultaneously rescaled intervals. In (12) use

```math
D_n f^I=e^{n/2} f^{e^{-n}I}.
```

The right side is bounded by $`e^{-n}m_I m_J`$ for $`f=f^I,g=f^J`$. The dilation of $`z`$ preserves its measure class, so the same essential bound holds for the original matrix entry. Send $`n`$ to infinity. This proves (2) by testing against the arbitrary weight and every bounded ordinary incidence test. Integrability over bounded windows follows from the ordinary conditional pair identity and the finite incidence there. Conditioning on an arbitrary compact-valued mark uses bounded continuous functions of that mark, reduced to $`[0,1]`$ by real and imaginary parts and affine changes. Countable exhaustion gives the line version.

## 4. Groups after small deletions

For the approximation version of the hypothesis, discard at most $`\epsilon N`$ labels as allowed there and elect internally on the remainder. By [the deletion estimate](../dilation-groups/groups.md#5-deletions) in every joint limit the conditional $`L^2`$ error on the original ordinary observations is $`O_K(\sqrt\epsilon)`$ per single test. Indeed at any changed center either count is dominated there by the full-window discarded original winner. Its conditional second moment is at most $`2K\epsilon+(2K\epsilon)^2`$. By conditional Cauchy–Schwarz the conditional $`L^1`$ error on the product is $`O_K(\sqrt\epsilon)`$ as well, and the same conclusion holds with the diagonal removed. The means change by $`O_K(\epsilon)`$. Thus the estimates can be integrated also over a bounded incidence window with any extra bounded weight, since the incidence is ordinary and has finite mass. Use the proved theorem for the reduced list on its further subsequence and send $`\epsilon`$ to zero. This proves the assertion on every original joint limit.
