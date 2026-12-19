# An odd path with decreasing omissions

[Main results and proof index](README.md)

Keep the [factorization of $`c`$](even.md#1-two-families-of-specified-factors) and fix any assignment $`F\mid |b|`$. Put $`B=|b|/F`$. We now record $`F`$ at the $`z`$ vertices. Use the same letters for the new maxima, with

```math
G_A\mid B\text{ specified by }x,y,d_A,\qquad
U_A\mid C_A\text{ specified by }x,z,F.
```

As before take the $`U_A`$ multiplicative over disjoint blocks. Put $`e_A=[B/G_A]`$, $`u_A=[U_A]`$, $`r_A=\rho_A-u_A`$, $`S_A=e_A+r_A`$. All maxima for the even and odd lemmas, including finitely many different choices of $`F`$, may be taken together on a further large family.

**Lemma 2.** For any fixed $`k\ge1`$ and $`A_1\supseteq\cdots\supseteq A_k`$, repetitions permitted,

```math
\alpha+\sum_{i=1}^k S_{A_i}\notin (1,\mu-1).
\tag{3}
```

Unlike [the constant-tag case](../tagged-paths/walks.md), the $`y`$ tags may have different sizes along one path.

## 1. The residual products

Use $`A_0=A_1`$ and the path

```math
y_0,\ z_0,\ y_1,\ z_1,\ldots,y_k,\ z_k.
```

Use the stationary sampling and coloring of [the even calculation](even.md#2-sampling-the-path), replacing $`z`$ vertices by $`(x,G,z,F)`$. The tag also enters the degree and the opposite bound at these vertices. Namely $`D\ge N^{-o(1)}/F`$ on typical paths, by the harmonic sum as at $`y`$. A list of subpower size with entries $`n>N^\epsilon`$ determined by the history has vanishing probability of containing a divisor of the arriving $`b/F`$ at departure from $`z`$, using the opposite bound with $`Fn`$. The other three tests use $`C_A/U_A`$ at departure from $`z`$ and $`b/(F G_{A_i}),C_{A_i}`$ at departure from $`y_i`$, as in that calculation. Within each $`y_i`$ visit $`F`$ can differ on its two edges, and within each $`z_i`$ visit $`d_{A}`$ can differ.

Use superscripts $`-,+`$ on visit $`i`$ for the edge ending and the edge starting at $`y_i`$, respectively. There is no minus edge at $`i=0`$. Use

```math
H_i^\pm=b_i^\pm/(F^\pm_i G_{A_i}),\qquad
D_i^\pm=\operatorname{sgn}(c_i^\pm) C_{A_i}^\pm.
```

Write $`U_A(z_j)`$ for the value given $`x,z_j`$ and the tag at that vertex. Set

```math
\begin{aligned}
  P &=
    G_{A_0} F_k^+
    \prod_{i=0}^k H_i^+
    \prod_{i=1}^k\frac{D_i^-}{U_{A_i}(z_{i-1})},\\
  Q &=
    d_{A_0}D_k^+
    \prod_{i=1}^k H_i^-
    \prod_{i=0}^{k-1}\frac{D_i^+}{U_{A_{i+1}}(z_i)}.
\end{aligned}
```

The initial factors $`G_{A_0},d_{A_0}`$ refer to the first edge. The nesting makes each denominator divide the corresponding numerator. Directly

```math
[P]=[Q]=\alpha+\sum_{i=1}^k S_{A_i}=:\tau.
```

Indeed $`G_{A_0} F_k^+ H_0^+`$ has exponent $`\alpha`$, and $`d_{A_0}`$ together with all the $`C`$ factors in $`Q`$ before division has exponent $`\alpha+\sum_{i=1}^k\rho_{A_i}`$.

Multiply the edge congruences as in [the even calculation](even.md#3-cancelling-parts-at-consecutive-vertices). At each interior $`y_i`$ cancel the common label, $`G_{A_i}`$ and $`d_{A_i}`$. At each interior $`z_i`$ cancel the common label, $`F_i^+=F_{i+1}^-`$ and $`U_{A_{i+1}}(z_i)`$. All are coprime to $`X`$ up to subpowers, yielding

```math
P Y_0+Q Z_k\equiv0\pmod {X/d},\qquad d\mid X,\quad d=N^{o(1)}.
```

## 2. Gcd and cost

With probability $`1-o(1)`$ the gcd $`(P,Q)`$ is subpower. As in the even calculation, $`b`$ and $`c`$ parts are separated by the coloring. A later $`c`$ factor in $`Q`$ is tested against earlier $`P`$ factors by the opposite bound at $`y_i`$. A later $`c`$ factor in $`P`$ is a residual at $`z_{i-1}`$, so use maximality there, also against the initial $`d_{A_0}`$. For $`b`$ parts, test later $`H_i^+`$ by maximality at $`y_i`$ and later $`H_i^-`$ by the opposite bound at $`z_{i-1}`$, including the initial $`G_{A_0}`$ in the comparisons. The terminal $`F_k^+`$ is compared against each $`H_i^-`$ in reverse order using maximality at $`y_i`$.

At fixed $`x,G,y_0,z_k`$ the spacing argument now gives at most

```math
N^{o(1)}(1+N^{2\tau-\mu})
```

possibilities for $`P,Q`$. Indeed the available range of $`P/Q`$ has length at most $`N^{o(1)}x/M`$, using the relative errors in the slow case, and distinct slopes for fixed $`d`$ are separated by at least $`X N^{-2\tau-o(1)}`$.

Prescribe the indicated factors of $`Q`$ at subpower cost once $`Q`$ is fixed. The cap on $`c`$ at the first step charges $`d_{A_0}`$ and the quotient of $`D_0^+`$ appearing there. At steps out of $`z`$ the cap on $`b`$ charges $`H_i^-`$ using the known departing tag. At intermediate steps out of $`y`$ the cap on $`c`$ charges each indicated quotient of $`D_i^+`$ in the same way. At the last step charge all of $`D_k^+`$. Thus the probability at the fixed labels for each prescribed $`Q`$ is at most $`N^{-2+o(1)}/|Q|`$, using the degrees at the interior steps and the normalization of the first edge. Summing over at most $`N^{3+o(1)}`$ label and divisor settings gives

```math
\tau\le1+(2\tau-\mu)_+,
```

proving (3).
