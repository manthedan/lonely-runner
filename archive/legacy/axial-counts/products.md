# A mixed cubic with one central factor

[Theorem 1](README.md#1-counts)

## 1. Setting and conclusion

Take lists as in Theorem 1 with $`\mathcal R=\{1,2\}`$ and $`\mathcal Z=\{3\}`$. Roles may repeat. Use parameters

```math
H^\epsilon\le M_i\le D\le H,\qquad
0<\eta<\epsilon/4,\qquad 0<\beta<1/10.
```

Here we will choose $`M,A`$ in Theorem 1 after identifying the large levels. For complex weights $`|c_{i,v}|\lesssim1`$ define

```math
G_i(t)=\frac1N\sum_{v\in V_i}c_{i,v}
\sum_{m\in\mathbb Z}\psi_i(m/M_i)e(m v t),
  \qquad e(x)=\exp(2\pi i x),
```

where the tests are smooth with common compact support away from zero and each fixed derivative bounded by a subpower. On each of the disjoint arcs

```math
t=z/q+u/(Y_i M_i)\bmod1,\qquad
(z,q)=1,\quad q\le h_i M_i H^\eta,\quad |u|\le H^\eta
```

let $`Z_i`$ be the part on labels divisible by $`q`$. Elsewhere set $`Z_i=0`$. Write $`R_i=G_i-Z_i`$, $`\rho_i=|V_i|/N`$, $`\rho=\max_i\rho_i`$.

**Corollary 2.** Suppose $`\rho>0`$ and

```math
\int_{\max(|R_1|,|R_2|,|Z_3|)\ge H^\beta}
|R_1 R_2 Z_3|\,dt\gtrsim\rho D/N. \tag{9}
```

Then $`\rho_i\asymp_*1`$ and $`M_i\asymp_*D`$ in each role. For some $`H^\beta\lesssim A\le D`$ all conclusions of Theorem 1 hold with $`M=D`$. In particular, we obtain a common progression as in (2) with $`\gtrsim N`$ labels off the axis in each of the first two roles, and $`\gtrsim N`$ labels on its axis in the third. The latter role has $`\gtrsim D/A`$ distinct divisors of size $`\asymp_*h_3 D/A`$ as in Theorem 1.

Thus, for instance, if for some fixed $`\kappa>0`$,

```math
|V_3\cap a[1,N H^\kappa]|<N H^{-\kappa}
  \quad\text{for all integers }a\ge1,
```

the integral in (9) is at most $`H^{-\delta}\rho D/N`$ eventually for a fixed $`\delta>0`$. This follows by letting the loss tend to zero along a diagonal sequence if no such power saving holds. Here the test and coefficient bounds can be specified by any common subpower envelopes. A similar conclusion holds if, in either remaining role, no translated progression of length $`N H^\kappa`$ contains at least $`N H^{-\kappa}`$ labels. Indeed the progression in (2) has only subpower many values of $`y`$.

## 2. Matching the scales

For $`i=1,2`$ we use

```math
\int |R_i|^3\lesssim\rho_i M_i/N,\qquad
\int_{|R_i|\ge H^{\beta/2}}|R_i|^3\lesssim\rho_i^2 M_i/N,\qquad
\int |R_i||Z_3|^2\lesssim\rho_3 M_3/N. \tag{10}
```

The first two estimates are [Cluster Planes (20)](../cluster-planes/residual.md#2-products-of-three-residuals), by the raw tail and cubic estimates. Test normalization costs a subpower and one may decrease the fixed exponent in the high tail estimate before normalizing. The last estimate is [the residue computation with the origin removed](../wiener-cubics/mixed.md#2-a-residue-sum-with-the-origin-removed). Indeed each arc in role 3 has $`|Z_3|\lesssim M_3\nu_{3,q}(1+|u|)^{-2}`$ by Poisson summation, and

```math
\frac{M_3}{N h_3}\sum_q q\nu_{3,q}^2
  \lesssim \rho_3 M_3/N
```

by the divisor bound and $`q\nu_{3,q}\le h_3`$. All Poisson estimates here cost only subpowers because they use fixed derivative orders.

Use dyadic bands of $`|R_1|,|R_2|,|Z_3|`$ with respective levels $`A_1,A_2,B`$ to retain a set of measure $`p`$ with

```math
p A_1 A_2 B\gtrsim\rho D/N,\qquad
\max(A_1,A_2,B)\gg H^\beta.
```

This is possible as all values are $`\lesssim H`$, $`\rho\ge1/N`$, and values below $`H^{-3C-10}`$ in any position are negligible.

By (10),

```math
B\lesssim\min(A_1,A_2),\qquad
A_1^2\lesssim A_2 B,\qquad A_2^2\lesssim A_1 B.
```

Hence the three levels are comparable up to subpowers. In particular the two residual levels exceed $`H^{\beta/2}`$ on this band for large $`H`$. Now (10) implies

```math
\rho_i^2 M_i\gtrsim\rho D\quad(i=1,2),\qquad
\rho_3 M_3\gtrsim\rho D.
```

Since $`\rho_i\le \rho\le1`$ and $`M_i\le D`$, the size and multiplier conclusions follow.

## 3. Transfer to hits

Let $`A=\min(D,\max(A_1,A_2,B))`$. By the trivial pointwise bounds this changes scales by at most a subpower. The retained measure satisfies $`p\gtrsim D/(N A^3)`$. Choose a sufficiently large subpower $`B_0\ge1`$ such that outside

```math
\|v t\|\le B_0/D \tag{11}
```

the labels contribute $`o(1)`$ to each sum, even after the absolute value around the multiplier sum at each label. This follows by Poisson summation using a fixed large decay order for each choice $`B_0=H^\lambda`$ with $`\lambda>0`$ fixed, then letting $`\lambda`$ decrease sufficiently slowly. One has $`B_0/D<1/2`$ eventually. Each relevant label contributes $`\lesssim D/N`$.

Thus in each of the first two roles there are $`\gtrsim N A/D`$ labels fulfilling (11) and surviving the subtraction. No center can carry half these hits. If it did, counting multiples would give a reduced denominator $`\lesssim h_i D/A`$, and the hit condition would place $`t`$ within $`2B_0/(N h_i D)`$ of the center. The corresponding subtraction arc in role $`i`$ removes all such labels. Therefore after deleting one center there are still $`\gtrsim N A/D`$ hits. This bound remains true when the whole list is used.

In role 3 the labels in $`Z_3`$ are multiples of the denominator of the arc. Throughout the arc, their phases differ from integers at that center by at most $`H^\eta/M_3<1/2`$. Thus (11) supplies $`\gtrsim N A/D`$ hits at that one center.

Apply Theorem 1 with $`M=D/B_0`$, level $`A/B_0`$ and a smaller fixed lower exponent such as $`\beta/2`$. Its count thresholds are unchanged and its required measure changes by a subpower. This proves Corollary 2.
