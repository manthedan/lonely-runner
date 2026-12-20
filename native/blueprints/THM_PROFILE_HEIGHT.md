# THM_PROFILE_HEIGHT

[THM_PROFILE_HEIGHT](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [OBJ_DUAL_LATTICE_ZONOTOPE, OBJ_MINOR_PROFILE].** Write $`L(T)=\max_{x\in T}\min_i\|x_i\|`$ on a connected subtorus of $`\mathbb T^n`$, proper when no coordinate vanishes identically. Let $`A(T)`$ be the sum of absolute maximal minors of a row basis of its integral annihilator, taking $`A=1`$ in rank zero. Changing basis preserves A. Replacing any independent integral row system by the saturated lattice of the same span divides its minor sum by the lattice index.

**Step 2 [relative flatness].** For a symmetric convex body K centered at zero in a d-space with full lattice G, put $`b=\min_{0\ne u\in G^*}\max_{x\in K}u(x)`$. Every point lies within $`(2^d-1)/(2b)`$ of G in the K norm. In dimension one this is exact. Take a shortest primitive u and move to the nearest integral u-level at cost at most $`1/(2b)`$. On the parallel kernel the lattice $`G\cap\ker u`$ has dual minimum at least $`b/2`$ for $`K\cap\ker u`$. Indeed any nonzero dual form there extends to a lattice dual by primitivity. A norm-preserving extension by Hahn–Banach differs by a real multiple of u, so rounding gives a nonzero lattice dual at cost at most $`b/2`$ extra. Apply induction on the integral level.

**Step 3 [1–2].** For connected $`T\subset H`$ with dimension difference $`d>0`$, suppose $`h=L(H)-L(T)>0`$. In $`E=\operatorname{Lie}H`$ modulo $`\operatorname{Lie}T`$, project the cube section $`E\cap[-1,1]^n`$ and lattice $`E\cap\mathbb Z^n`$ to K and G. The ball of open radius h centered at a projected maximizing lift for H misses G by Lipschitz continuity. Every lattice dual extends to an integral character m on ambient space since $`E\cap\mathbb Z^n`$ is primitive. It annihilates T. Its norm is $`\inf_{u\in E^\perp}\|m+u\|_1`$ by Hahn–Banach. Thus there is such an m nonzero on H with this norm at most $`(2^d-1)/(2h)`$. Adjoin m to the old equations for H and take the connected kernel $`H'`$. Expansion in the last row using $`m+u`$ gives

```math
T\subset H'\subset H,\qquad A(H')\le (2^d-1)A(H)/(2h).
```


**Step 4 [1].** $`\operatorname{den}L(H)\le 2A(H)`$. For $`L<1/2`$ write the basis matrix columns $`a_i`$, of rank r. Then $`1-2L`$ is the first scale at which
$`\sum_i[-a_i,a_i]`$
meets $`\sum_i a_i+2\mathbb Z^r`$, by lifting the half-vector and using the saturated equations. A contact facet has tangent directions spanning rank $`r-1`$ among the columns. Taking a normal by determinant with those columns, the support function is a positive integer at most A. Its product with $`1-2L`$ is integral. The case $`L=1/2`$ is immediate.

**Step 5 [3–4].** Fix codimension $`c\ge1`$, rational clearance $`0<\lambda=a/q<1/2`$, and integers $`B_j=(2^{c+1}q)^{2^j-1}`$. For every n and every proper connected codimension c subtorus T,

```math
\lambda\le L(T)<\lambda+1/(4qB_c)
\ \Longrightarrow\ L(T)=\lambda=L(H)
```

for some connected $`H\supseteq T`$ of codimension $`r\le c`$ with $`A(H)\le B_r`$.
Start H at the full torus. At codimension j maintain $`A(H)\le B_j`$. Unless $`L(H)=\lambda`$, Step 4 gives $`L(H)-\lambda\ge1/(2qB_j)`$, so $`h>1/(4qB_j)`$. Step 3 advances j by one with $`A(H')\le2^{c+1}qB_j^2=B_{j+1}`$. The strict gap is impossible at $`j=c`$.

**Step 6 [1,5].** A rank r basis with minor sum A has at most $`A+r-1`$ nonzero columns. Fix one nonsingular block with determinant modulus b. Each other nonzero column participates in a distinct nonzero minor replacing one index of the block. Put the block in row Hermite form with entries of modulus at most b. Every remaining column has entries at most A in modulus by Cramer's rule, since its block coefficients have absolute sum at most $`A/b`$.

**Step 7 [5–6].** Membership in the clearance form of the [Giri–Kravitz spectra](https://arxiv.org/pdf/2304.01462#page=4) is decidable simultaneously for all n at fixed $`c,\lambda`$. For each $`1\le r\le c`$, try all r-row integral matrices of rank r with no zero columns, at most $`B_r+r-1`$ columns, entries bounded by $`B_r`$, and gcd of maximal minors one. Compute connected kernel clearance by the finite rational linear programs maximizing t subject to $`t\le x_i\le1-t,\ Mx\in\mathbb Z^r`$, fixing each possible integral right side. Retain those of clearance $`\lambda`$. With s the smallest retained column count, or infinity for an empty catalogue, the answer is exactly

```math
n\ge\max(c+1,s).
```

Necessity follows by dropping zero columns from Step 5. Conversely pad to n by zero columns, adding free coordinates. A rational maximizing point lifts to a rational vector in the Lie algebra, since the equations are saturated. Take any rational subspace there of dimension $`n-c`$ containing that vector. Its image is a connected subtorus of the required dimension, proper by positive clearance and attaining exactly $`\lambda`$.

**Step 8 [5–7].** At fixed n there are infinitely many realizing subtori precisely when a retained matrix of at most n columns has $`r<c`$. Indeed r=c leaves only the finite catalogue. If $`r<c`$, choose subspaces as in Step 7. Infinitely many exist in dimension $`n-c\ge2`$. In dimension one vary the rational lift by integral multiples of an independent lattice vector. This gives explicit finite bounds for testing the multiplicity alternative of [Giri–Kravitz, Theorem 1.4](https://arxiv.org/pdf/2304.01462#page=3).
