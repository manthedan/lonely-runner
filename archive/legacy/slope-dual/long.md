# Choosing the long coordinates before the divisor count

[Main results and proof index](README.md)

Work at one pair of labels, a fixed $`P`$ and one of the $`r`$ choices of $`\theta`$ in [the multiplier description](geometry.md#3-displacements-and-common-lifts). The remaining multiplier $`E`$ ranges over

```math
\varepsilon H/P\le E\le2H/P,\qquad (E,r)=1.
```

We want an upper bound on the number of these $`E`$ for which a retained occurrence is possible. For each such $`E`$ use just one occurrence and its witness $`h`$. All the counting below concerns these necessary conditions.

## 1. A basis independent of the multiplier

Choose a reduced basis $`f_1,\ldots,f_s`$ of $`\Gamma^*`$, of lengths $`1/T_i`$ in increasing order. Here and in later basis choices, reduced means lengths comparable to the successive minima, with product comparable to covolume and coordinate bounds by cofactors, with constants depending only on the dimension. Thus the dual basis $`g_i`$ of $`\Gamma`$ has lengths $`O(T_i)`$ and

```math
\prod_{i=1}^s T_i\asymp J=\frac{qH}{P}.
```

By the [last cut in Geometry](geometry.md#4-a-lattice-for-all-the-multipliers) we can require every $`T_i`$ to exceed any fixed threshold at fixed $`q`$. Write $`c_i`$ for the vertical integer $`y`$ of $`f_i`$. The $`c_i`$ have gcd one. Each is nonzero since $`c_i=0`$ would give a nonzero bounded vector of $`B^{-\top}\mathbb Z^d`$, impossible with shrinking $`B`$.

Call an axis long if $`T_i\ge X^\alpha`$. Write $`l`$ for the number of long axes and $`k=s-l`$. There is at least one long axis since $`J=X^{1+o(1)}`$ at fixed $`q`$. We have

```math
k\le2. \tag{1}
```

For $`d=2`$ this is immediate. If $`d\ge3`$ and three of the remaining axes occur, use the corresponding three $`g_i`$ in [relation (4)](geometry.md#4-a-lattice-for-all-the-multipliers) with $`e=1`$. The three pairs of coefficients have size $`O(rP X^\alpha)`$. A nonzero integer dependence among them has coefficients $`O((rP X^\alpha)^2)`$ by minors, also in deficient rank. This gives a nonzero vector of $`\Gamma`$ of length $`O((rP)^2 X^{3\alpha})`$ with horizontal speed zero. It cannot be purely vertical since $`U`$ exceeds that bound. It contradicts $`\kappa_N\ge X^\rho`$ by the choice of $`\alpha`$.

Put $`C_*=(c_1,\ldots,c_l)>0`$. For each $`E`$ define

```math
e=\prod_{\substack{p\mid C_*,\ P_0<p\le Z\\p\mid E}}p.
```

Then $`e\mid C_*`$, $`e\mid E`$, $`(e,r)=1`$, and $`E/e`$ has no prime factor in these bins dividing $`C_*`$, by [the prime power cut](profiles.md#1-parameters-and-profile).

## 2. Bounding the extra divisor

In the original basis of $`\Gamma^*`$ every actual dual vector retained in [Geometry (2)](geometry.md#2-many-small-dual-points) maps by $`D_t^\top`$ to $`\sum_i n_i f_i`$ with $`|n_i|\ll\delta T_i`$ and $`y=E\ell`$. The projections of all these vectors to the last $`k`$ integer coordinates span $`\mathbb R^k`$. Indeed otherwise the rows of projections have a nonzero integral normal with entries $`O(X^{(k-1)\alpha})`$ by minors. This gives a nonzero combination of $`g_i`$, $`i>l`$, of norm $`O(X^{k\alpha})`$. Its image by $`D_t`$ annihilates the actual dual vectors. They span $`h^\perp`$, so the image lies on the line of $`h`$, contrary to the [second consequence of (4)](geometry.md#4-a-lattice-for-all-the-multipliers).

If $`k=0`$ then $`C_*=1`$. Otherwise the last $`k`$ coordinates of every such vector satisfy

```math
\sum_{i>l} c_i n_i=0\bmod e.
```

The row in this congruence is primitive modulo $`e`$, by primitivity of all the $`c_i`$ and $`e\mid C_*`$. The projection lattice has index $`e`$ in $`\mathbb Z^k`$. Taking a nonzero $`k`$-row determinant therefore gives

```math
e\ll\prod_{i>l}T_i\ll X^{k\alpha}.
```

In particular $`e\le X^{3\alpha}`$ for all large $`N`$, as required for the simultaneous cuts.

## 3. Keeping the long axes

For each possible $`e`$ replace $`\Gamma^*`$ by $`\Gamma_e^*`$. This is the sublattice with $`e\mid y`$, of index $`e`$. Keep each $`f_i`$ with $`i\le l`$ and replace the last $`k`$ by a reduced basis of their sublattice satisfying the index-$`e`$ congruence just used. This is a basis of $`\Gamma_e^*`$ since $`e\mid C_*`$. Its two parts still have angles bounded away from degeneracy, by the product bound for the old basis. Thus the combined basis has the product and coordinate comparisons above. Write $`f'_i`$ for the new vectors, $`g'_i`$ for the dual basis and $`1/T'_i`$ for their lengths on the $`f'_i`$ side, ordering only the last $`k`$ among themselves by increasing length. Then

```math
\begin{gathered}
T'_i=T_i\ (i\le l),\qquad T'_i\ll X^\alpha\ (i>l),\qquad
\prod_i T'_i\asymp J/e,\quad \|g'_i\|\ll T'_i,\\
y'=\sum_i c'_i n_i,\qquad c'_i=c_i/e\ (i\le l).
\end{gathered} \tag{2}
```

Here the $`n_i`$ from now on are in the new basis. The upper bound on $`T'_i`$ for the shorter axes follows from the old coordinate bound, since a nonzero vector in their span in the old lattice has a nonzero integral coordinate there. We can again require all $`T'_i`$ arbitrarily large at each fixed $`q`$, by applying the simultaneous lower bound for the shortest vector of $`\Gamma_e`$ to the $`g'_i`$. The row $`c'`$ is primitive since $`y'`$ takes every integer value.

For a sufficiently large fixed $`C_3`$ depending only on dimension, the vectors supplied by the actual dual count necessarily lie in the integral box

```math
|n_i|\le M_i=C_3\delta T'_i,\qquad
\prod M_i\asymp \delta^{s}J/e. \tag{3}
```

All $`M_i\ge1`$. They also satisfy

```math
y'=(E/e)\ell,\qquad \ell\ne0. \tag{4}
```

Our remaining task is to count such divisors of the one linear form in (2).

The same argument by a small integral normal as in §2 shows that the actual dual vectors project with full rank onto the last $`k`$ coordinates in this basis. It uses (2) and the second consequence of (4) in Geometry, now for $`\Gamma_e`$. Equivalently, the line of $`h`$ intersects the image by $`D_t`$ of

```math
G_*=\operatorname{span}_{\mathbb R}
\{g'_i:i>l\}
```

only at zero. In particular we may exclude from the dual count any two hyperplanes given by annihilating nonzero specified vectors of $`G_*`$, with no loss in the order of (2) of Geometry. This observation will be useful when the last axes are very short.
