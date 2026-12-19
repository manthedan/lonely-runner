# Removing rare terms from the two signed factors

[Main results and proof index](README.md)

Use the notation of [the high-ratio estimate](../slope-common/beta-high.md) and the [return to the signed comparison](../slope-shift/inputs.md). We work with fixed $`0<\theta<1/6`$ in $`\|B\|\ll X^{-2+\theta}`$. Write $`H=H_0`$ for the upper height scale at fixed repetition band $`K`$, so $`X^{1/10}\ll H\ll U\ll X`$. The two smaller parameters $`\lambda,\rho`$ in the high-ratio proof can be made sufficiently small given fixed power savings below.

## 1. Permitted omissions

The three-frequency count in that argument has two signed positions and one positive position. Each position involves a fraction $`a_i/c_i`$ and a dual vector $`\xi_i`$ with integer coordinates $`x_i`$ in the basis at the first speed $`v`$. The first two vectors are off the first axis. At every position

```math
1\le |a_i|,c_i\ll H X^\lambda,\qquad |\xi_i|\le X^\rho
```

up to negligible truncation errors. Here $`\rho`$ controls the truncation of the rapid Fourier decay. As in the cited arguments it suffices to use sequences with $`\lambda,\rho\to0`$ when proving the uniform power savings. We require the following omissions only for the new three-frequency count.

* At all three positions one may remove the same family of at most $`H^2 X^{-\sigma}`$ fractions, deleting them on the physical side.
* In the signed positions one may further remove at most $`H^2 U X^{-\sigma}`$ fraction-vector pairs, on the Fourier side.

Here $`\sigma>0`$ can be arbitrarily small and fixed. The cuts are made at the first speed and may depend on the fixed parameters of the sum before averaging the second speed. They must be independent of that variable and of the subsequent sieve and congruence expansions. At the signed positions use the same retained sum and its conjugate, so signs can be taken freely for upper bounds.

In particular, in a contradiction argument using limiting logarithms with base $`X`$, we can impose

```math
\begin{gathered}
|a_i|,c_i=H X^{o(1)},\\
|x_{i,1}|=T_1 X^{o(1)},\qquad
\gcd(x_i)=X^{o(1)},\qquad
\xi_i\notin\mathbb R\nu_v
  \qquad\text{at each signed position}.
\end{gathered} \tag{1}
```

One may also impose $`(a_i,F),(c_i,F)=X^{o(1)}`$ for any fixed finite list of prescribed nonzero integers $`F`$ of polynomial size in $`X`$. They may depend on $`v`$, and at a signed position also on $`x_i`$.

Indeed use cuts with small fixed exponent $`\sigma'`$ in place of $`o(1)`$. Short fractions in either coordinate have count at most $`H^2 X^{-\sigma'+o(1)}`$. For the gcd restriction on either coordinate, each $`F`$ has subpower many divisors. Work in the dual box with side parameters $`X^{o(1)}T_j`$ and volume parameter $`U X^{o(1)}`$. The first side satisfies $`T_1\gg U^{1/d}`$, giving a power saving on $`|x_{i,1}|\le T_1 X^{-\sigma'}`$ for sufficiently small $`\sigma'`$. Every nonzero multiple of an integer $`s`$ off the first axis requires $`s\ll X^{o(1)}T_2`$. The number of such vectors is at most $`UX^{o(1)}/s^2`$ by counting multiples in the first two coordinates. Sum over $`s\ge X^{\sigma'}`$. Finally a line through the origin gives at most $`X^{o(1)}T_2\ll X^{o(1)}\sqrt U`$ nonzero vectors off the first axis by using a nonzero coordinate beyond the first. These estimates give the asserted savings on all omitted sets, taking $`\sigma`$ smaller than $`\sigma'`$. For (1) one first establishes the arithmetic savings with sufficiently small **fixed** $`\sigma'`$ by a contradiction sequence where $`\sigma'\to0`$. One then fixes this choice before taking $`\lambda,\rho`$ sufficiently small for the omissions. In particular the cost of making the cuts need not be uniform as $`\sigma'\to0`$.

## 2. Small second moment of the omissions

At a fixed $`l`$ as in [High §2](../slope-common/beta-high.md#2-the-signed-and-positive-sums), consider either omitted signed sum $`D_l`$. The first type of omission is included in the second size bound up to a subpower factor after expanding and truncating the Fourier series. We show that for some $`c>0`$

```math
\frac1N\sum_{W\text{ actual}} |D_l(W)|^2
  \ll_q X^{-c}. \tag{2}
```

As in [High §3](../slope-common/beta-high.md#3-averaging-on-a-progression), this can be bounded by a weighted square over the whole progression, using the extended trigonometric expression for $`D_l`$ and a smooth nonnegative majorant of the interval $`W\ll A`$. No divisibility sieve is needed for (2). The finitely prescribed classes have subpower multiplicity. Their indicators may be removed after forming the square. By (5) there the summed absolute coefficients at a fraction-vector pair are at most $`X^{o(1)}/(UH)`$ in the limit $`\rho,\lambda\to0`$.

The completion costs $`U X^{o(1)}`$ and leaves equation (9) there, with the usual subpower shifts. Thus a power saving against $`H^2 U`$ in the pair count suffices. With $`j_*\ne0`$ this follows for the full family by [the two-frequency bound](two.md). With $`j_*=0`$ we must count equality of rational vector products $`(a/c)x`$ up to translation by a fixed vector. By Cauchy–Schwarz under translation it suffices to treat zero translation. One may negate products first, taking the union with the negative family if needed.

Write $`x=s w`$ on a primitive direction up to sign, and let $`K_w`$ be the maximum positive multiplier in the dual box. The number of collisions on the full direction is

```math
\ll X^{o(1)} H^2 K_w^{3/2}
```

by [the rational product count](../slope-cubic/cubic.md#4-exact-collisions). The number of directions off the axis with $`K_w\ge D`$ is $`\ll X^{o(1)}U/D^2`$ by shrinking the two longest sides. Thus the directions with $`K_w\ge X^{\sigma/2}`$ contribute $`\ll H^2 U X^{-\sigma/4+o(1)}`$ by dyadic summation. On all other directions one omitted pair permits $`O(X^{\sigma/2})`$ partners, since the integer multiplier of $`w`$ determines the reduced fraction. By the size of the omitted family this gives $`\ll H^2 U X^{-\sigma/2+o(1)}`$, proving (2).

## 3. Using a square estimate before a cubic

Take the first type of omission simultaneously on the signed and positive physical sums, before Fourier expansion. Let $`S_l,P_l^+`$ denote the remaining sums. The pointwise inequality $`|S_l|\le P_l^+`$ persists on the class indicator $`I`$ under the whole interval extension in [High §3](../slope-common/beta-high.md#3-averaging-on-a-progression). The physical coefficients on each retained row are still nonnegative before the horizontal tests are inserted. Their ratio and repetition parameters are unchanged. Denote by $`D_l`$ the second type of omission, and put $`S_l'=S_l-D_l`$ up to the rapid Fourier truncation error. Equivalently one can subtract the finite trigonometric omission from the untruncated sum in the pointwise comparison.

Split $`S_l`$ into the part with $`|S_l|\le2|D_l|`$ and its complement $`G_l`$, setting each part to zero outside its defining set. On the entire class

```math
|G_l|^3\le4 |S_l'|^2 P_l^+.
```

In the first absolute moment the first part and the physical omission both cost a power saving by Cauchy–Schwarz and (2), since there are at most $`N`$ actual partners. This saving remains after summing over the divisor indices $`l\le X^\lambda`$, their coefficients and all other parameters. Indeed all such extra multiplicities and bounds have limiting exponent zero as $`\lambda,\rho\to0`$.

For $`G_l`$ use [High (7)](../slope-common/beta-high.md#3-averaging-on-a-progression) with the constant four, the two copies of $`S_l'`$ and the restricted $`P_l^+`$. The rapid truncation errors are negligible as before. The zero frequency of $`P_l^+`$ only decreases. Its accompanying square estimate still holds. For the exact zero shift the signed sieve is summed before absolute values for each retained pair, since the cuts are independent of the sieve indices. The remaining positive counts there, the nonzero translations and the exact three-frequency estimates with $`j_*=0`$ can all be bounded using the original larger sets. For the new two-frequency terms with $`j_*\ne0`$ use the same bound as in §2. Consequently the remaining arithmetic estimate only needs to treat three nonzero frequencies with $`j_*\ne0`$ under the stated cuts. The subsequent divisor Hölder and class summations are unchanged, apart from absolute constants.
