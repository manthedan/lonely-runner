# Moments at a matched frequency

[Results](README.md) · [Pieces](fixed.md) · [Scores](scores.md) · [Completion](completion.md)

## 1. A bounded number of coefficients

Let $`\sigma,\tau`$ belong to the same finest interval in $`I_R`$. Use [the cuts and notation of Scores](scores.md#1-cuts-and-weights). In (19)–(21) take $`u_p=v_{h(p)}/v_i`$ at a cut in stage $`i`$. Work initially on sequences at fixed horizontal index $`u`$, with $`U`$ defined in [Pieces](fixed.md#3-pieces). Take a sparse input $`F`$ as in (10), omitting scalar factors. In this calculation the integral vertical indicators on the block are understood. At each $`p\in\mathcal Q`$, projection $`E_p`$ on these tests acts by averaging integral translations in $`a'_p`$.

On a piece $`\Pi_A F`$ with $`G=U\setminus A`$, the last product in (21) acts exactly as

```math
\Pi_A \prod_{\substack{p\in U\\p\text{ through cut}}}
(I+z_0 u_p r_p\bar\zeta_p L_p)F \tag{23}
```

by (16) of [the local calculation](fixed.md#4-local-functions-and-estimates-on-the-original-sequences). Here and below the expression on the right is a sequence calculation. We may sum squared coefficient norms over the kept pieces and bound them by the squared norm of the corresponding coefficient in the **one product before the projections**. In particular we use $`L^1,L^\infty`$ bounds only on the original input.

Write $`F_k`$ for the coefficient of $`z_0^k`$ in this unprojected product. Let

```math
j=\lfloor c B/\log B\rfloor
```

for a sufficiently small absolute constant $`c>0`$. Uniformly in the cut, in $`U`$ and in the phases we claim

```math
\|F_k\|^2\ll_{F,K} e^{-B/2} \qquad(1\le k\le2j). \tag{24}
```

Also at fixed $`B`$, every fixed coefficient norm is bounded uniformly in the final stage.

Apply the [ordered product estimate](../prime-counts/products.md#2-counting-the-competing-products). For terms corresponding to products $`d\ge d'`$ each of $`k`$ different primes, move the lowering operators from $`d`$ by adjunction. Their integrand is then bounded by

```math
C_F |F| d^{-1}
\prod_{p\mid d}1_{\{\nu_p(a'_p)=-1\}}.
```

Indeed $`r_p L_p`$ has supremum norm at most one as an operator on functions, and $`r_p L_p^*`$ has supremum norm $`1/\sqrt{p(p-1)}`$ and image on that first shell. The normalization factor $`p^{k_p}`$ in both volumes cancels. The product of $`(1-1/p)^{-1/2}`$ for the primes of $`d`$ on this support is bounded by (8) and $`\sum_{h>B}Kh^3\exp(-e^{h-1})\ll_K1`$. None of this requires constancy on the integral ball.

For $`s\le\log\log d<s+1`$, count possible $`d`$ at an input point using (8), and count $`d'`$ by (9) of the ordered product estimate. Integrating $`|F|`$ gives

```math
\|F_k\|^2\ll_{F,K}\sum_{s\ge B-1}
e^{-s} k\binom{\lfloor K(s+2)^3\rfloor}{k}
  \frac{(s+C)^{k-1}}{(k-1)!}.
```

Here $`C`$ is absolute and the symbol $`s`$ in this sum is an integer. The series is finite at every fixed degree. For $`1\le k\le2j`$ the factor after $`e^{-s}`$ is at most $`(C_K s^4)^k\le e^{s/3}`$ for $`B`$ sufficiently large, by the choice of $`c`$. This proves (24). The estimates remain true on finite linear combinations of the comparison tests of [Pieces §4](fixed.md#4-local-functions-and-estimates-on-the-original-sequences), after omitting a sufficiently long fixed initial prime segment, with constants allowed to depend on the tests.

## 2. Earlier cuts

Sum the spectral moments of $`(S-2V)/v_i`$ in each of the kept pieces at $`\Pi_A F`$. Their exponential generating series through degree $`2j`$ agrees with that of an analytic function bounded for $`|z_0|\le1`$ by

```math
C_{F,K}\exp(C|z_0|+Ci|z_0|^2). \tag{25}
```

In this exponent $`i`$ denotes the stage. To see this, in (19) retain the scalar factors and the block diagonals, using (20), and in (21) retain the error exponential. Truncate just the last product in (21) on $`F`$ at degree $`2j`$, by (23), on both sides of the scalar product using reflected adjoints. This leaves all coefficients through degree $`2j`$ unchanged. On the unit disk the sum of squared norms of the truncated vectors over the pieces is bounded by

```math
\Big(\sum_{k=0}^{2j}\|F_k\|\Big)^2\ll_{F,K}1
```

by (24). The scalar exponent after centering on each piece is

```math
2z_0(Z-V)/v_i+z_0^2 W/v_i^2+O(|z_0|R^{-1/3}).
```

Use (18) and $`W/v_i^2\ll i`$ to conclude (25) by Cauchy–Schwarz. All constants are uniform on the horizontal partitions in use.

By Cauchy's coefficient estimate at radius $`\sqrt{j/i}`$, multiplying by $`(2j)!`$, the sum of moments of order $`2j`$ is at most $`C_{F,K}(C j i)^j`$. The mass at a cut with

```math
S\le 3V/2+1
```

is therefore at most $`C_{F,K}(Cj/i)^j`$ in the sum over the pieces. Indeed $`V/v_i\ge i/10`$ and $`V\to\infty`$ uniformly for $`i\ge2B`$. All moment estimates pass by polynomial identities to the limiting Gram space at each fixed finite block.

## 3. The terminal test and its weak limit

Set $`\Psi(t)=\min(1,\max(t,0))`$. Use the joint spectral calculus on each kept piece. For each finest interval in $`I_R`$, use its centers and all ancestor centers in the corresponding scores, and multiply that part of the input $`f`$ in (10) by

```math
\Psi\big((S_{\mathrm{end}}-2V_{\mathrm{end}})/\sqrt L-2\big),
```

where the subscript indicates the final cut. Add these terms, undo the coordinate changes and sum over the kept pieces, taking zero on all discarded pieces. Call the vector $`f_{\mathrm{term}}`$. Its norm is at most $`\|f\|`$ by orthogonality. At fixed $`B`$ we have

```math
f_{\mathrm{term}}\rightharpoonup
\beta P_{B,\infty} f\qquad(L\to\infty), \tag{26}
```

where $`\beta=\mathbb E\Psi(\sqrt2 X-2)>0`$ for a standard real normal $`X`$.

To prove this, consider each fixed moment of the normalized centered score on a sparse input as in §1. We may omit a fixed initial prime segment for comparison tests. All the estimates below are uniform in the horizontal index and the choice of $`\tau`$ within its finest interval. Take $`u_p=v_{h(p)}`$ and substitute $`z_0=t/\sqrt L`$ in (19)–(21). For computing any one moment only a fixed number of coefficients is needed. After centering, the scalar factors on every kept piece have product tending coefficientwise to $`e^{t^2}`$ by (18), since $`W_{\mathrm{end}}/L\to1`$ and $`Z_{\mathrm{end}}-V_{\mathrm{end}}=O(1)`$. By (20) and Cauchy's estimates on the unit disk, every fixed positive-degree coefficient in $`t`$ of the error operators is $`O_K(L^{-1/2})`$. Each such coefficient of the last product on the input in (21) has sum of squared norms over the pieces $`O_{F,K,B}(L^{-1})`$ by (23) and the fixed-degree bound in §1. Consequently the generating coefficients for the summed measures differ from those of

```math
e^{t^2}\sum_{\text{kept }A}\|\Pi_A F\|^2
```

by $`o(1)`$, using Cauchy–Schwarz for mixed terms. This holds equally on sequences with the auxiliary coordinates and then by their Gram limits. Thus integrating $`\Psi(\cdot-2)`$ gives $`\beta`$ times the indicated mass, up to $`o(1)`$. Indeed along every subsequence on which the bounded masses converge this follows by moment convergence to the determinate Gaussian measure times that limiting mass.

For the mixed test against any fixed dense comparison vector use the omission and polarization argument of [the earlier terminal calculation](../prime-telescope/input.md#1-the-terminal-test). In detail, omit the scores and centering from any fixed initial segment needed for the comparison. Their omission changes the multiplier in norm by $`O_{\mathrm{test}}(L^{-1/2})`$ by commutativity and the Lipschitz bound. At those primes undo any conjugations before the inner product. On sequences the remaining scores on the input $`f`$ may be computed without their rotations at other primes, since these rotations preserve $`f`$ and commute with the projections and the remaining local operators on this input. Polarize using those local operators without rotations. This calculation is valid even if the comparison test itself changes under the rotations at omitted primes.

In (23) the projections at omitted primes are merely additional orthogonal projections commuting with every remaining $`L_p`$, so the same summed bound applies with arbitrary fixed vertical cylinders at those primes. Beyond the omission, the required integral projections and support bounds for both inputs and their linear combinations hold by [Pieces §4](fixed.md#4-local-functions-and-estimates-on-the-original-sequences). Integrate the resulting uniform mixed estimates against the scalar base and frequency weights, using Cauchy–Schwarz. We obtain weak testing as $`\beta P_{B,L}f`$ up to $`o(1)`$, which gives (26) by density and strong convergence of the projections.

## 4. The earlier restrictions

In constructing $`f_{\mathrm{term}}`$ multiply also by

```math
\prod_{\text{cuts}} \Psi(S-3V/2)
```

using all cuts starting at the end of stage $`2B`$. Write $`f_{\mathrm{new}}`$ for this vector. For some $`c'>0`$,

```math
\|f_{\mathrm{new}}-f_{\mathrm{term}}\|
  \ll_{f,K}\exp\big(-c' B\log\log B/\log B\big). \tag{27}
```

Indeed on each finest interval the loss in squared norm is at most the spectral mass of the union of the earlier failures in §2, since all scores commute. Summing first over pieces, integrating in frequency with the input weight, and using $`O(i^4)`$ cuts at stage $`i`$ bounds the squared loss by

```math
O_{f,K}\left(\sum_{i\ge2B}i^4(Cj/i)^j\right)
  \ll_{f,K} B^5(Cj/(2B))^j.
```

This proves (27), uniformly for $`L>2B`$. The extra factor $`\log\log B`$ in the exponent will allow the first correction to be removed at the count in (1).
