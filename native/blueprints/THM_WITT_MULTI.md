# THM_WITT_MULTI

[THM_WITT_MULTI](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [THM_WITT_PLANE, THM_WITT_ENDPOINT].** Let $`p\ge5`$ be prime. On the two-torus take integral rows nonzero modulo $`p^2`$, with $`m`$ light rows and $`k`$ projective directions of heavy rows as in [Plane](THM_WITT_PLANE.md). Assume

```math
1\le k\le p,\qquad m+k\le2p,\qquad
\text{at most }p-1\text{ light rows per direction modulo }p.
```

Then a point of denominator dividing $`p^2`$ clears every row at $`(p+1)/(2p^2)`$. Plane covers $`m+k<2p`$, and [Endpoint](THM_WITT_ENDPOINT.md) covers $`k=1`$. Assume failure with $`m+k=2p,\ k\ge2`$.

**Step 2 [1, Plane Steps 2–8].** Write $`a,b`$ for low digits, $`X,Y`$ for high digits, and normalize light factors to $`L_r=rX+Y`$ for $`r\in\mathbb F_p`$ and $`L_\infty=X`$. Use the same normalization for the heavy directions $`h\in H`$. Let $`F`$ be the product of the normalized light factors with multiplicities $`\mu_r`$. Write $`z_r=\mu_r[F/L_r]`$ in degree $`m-1`$ of $`\mathbb F_p[X,Y]/(X^p,Y^p)`$, with $`z_r=0`$ if absent. By Plane Steps 3 and 7–8, $`[F]=0`$ and the $`z_r`$ span this space of dimension $`2p-m=k`$ since nonzero multiplicities are units. The full-span argument uses no strict comparison to $`k`$.

**Step 3 [2, Plane Steps 4–6].** On homogeneous polynomials $`P(U,V)`$ of degree $`p`$ use

```math
T(P)=\sum_{r\in\mathbf P^1(\mathbb F_p)} P(r)z_r,
```

evaluating at $`(r,1)`$ or $`(1,0)`$. Let $`\partial_hP`$ mean the derivative in $`U`$ at $`(h,1)`$ for finite $`h`$ and the derivative in $`V`$ at infinity. Then there exist vectors $`A_h`$ in the degree piece of Step 2 with

```math
T(P)=\sum_{h\in H} A_h\partial_hP.
```

Indeed the carry sum using the actual light equations divided by their normalizing units is supported on the heavy kernels. Its degree-$`p`$ part is a linear combination with vector coefficients of $`(ha+b)^{p-1}a`$ for finite $`h`$ and $`a^{p-1}b`$ for infinity. Take the coefficient at $`a^j b^{p-j}`$ for $`1\le j\le p-1`$ and divide by $`\binom pj/p`$. Plane Step 5 gives $`-T(U^j V^{p-j})`$. The finite heavy terms become $`j h^{j-1}`$ by $`\binom{p-1}{j-1}/(\binom pj/p)=j`$, and the infinite one gives $`1_{j=p-1}`$. Absorb signs into $`A_h`$. The two pure powers have zero derivative and zero $`T`$ by differentiating $`[F]`$.

**Step 4 [2–3].** The evaluation basis consists of

```math
P_r=V^p-V(U-rV)^{p-1},\qquad P_\infty=U^p-UV^{p-1}.
```

As $`T(P_r)=z_r`$, the $`A_h`$ span the degree piece and are independent. Differentiation gives $`\partial_hP_r\ne0`$ whenever $`h\ne r`$. Since $`k\ge2`$, every $`z_r`$ is nonzero, so every direction occurs among the light factors. A repeated direction is impossible since deleting a copy would still leave the product over all directions, proportional to $`X^pY-XY^p`$, zero in the quotient. Hence $`m=p+1`$ and $`k=p-1`$.

**Step 5 [4].** Exactly two projective directions of low inputs avoid the heavy kernels. Make an invertible change of variables modulo $`p^2`$ taking them to the two axes. The light rows have the form

```math
\lambda_r(r,1)+p(\alpha_r,\epsilon_r),\qquad
\lambda_\infty(1,0)+p(\alpha_\infty,\epsilon_\infty),
```

where $`\lambda_r`$ are units, including at infinity. For each nonzero permitted low input the $`p+1`$ forbidden high lines cover the plane, one in each direction. They concur. Indeed their multiplicities $`u`$ satisfy $`\sum(u-1)=p`$ and $`\sum\binom u2=\binom{p+1}2`$, forcing equality everywhere in $`\binom u2\le(p+1)(u-1)/2`$.

**Step 6 [5, THM_WITT_STAR].** Set $`C(z)=\lfloor(z+(p-1)/2)/p\rfloor`$. At low digits $`(a,0)`$ the common high point satisfies

```math
X=-C(\lambda_\infty a)/\lambda_\infty-\alpha_\infty a/\lambda_\infty,\qquad
Y=-\alpha_0 a/\lambda_0.
```

Substitution into the other lines shows that for every nonzero $`r`$ the function
$`C(\lambda_r r a)/\lambda_r-r C(\lambda_\infty a)/\lambda_\infty`$ is linear in $`a`$. The condition at zero holds automatically. Likewise $`(0,b)`$ makes $`C(\lambda_r b)/\lambda_r-C(\lambda_0 b)/\lambda_0`$ linear in $`b`$. By the centered difference calculation of [Star](THM_WITT_STAR.md) Steps 5–6, the degree $`p-2`$ coefficient of $`C(\lambda a)/\lambda-C(\lambda'a)/\lambda'`$ equals $`-(\lambda^{-2}-(\lambda')^{-2})/24`$. Thus $`(r\lambda_r)^2=\lambda_\infty^2`$ and $`\lambda_r^2=\lambda_0^2`$. Taking $`r=1,2`$ contradicts $`p\ge5`$.

**Step 7 [1–6, finite checks].** At $`p=3`$, the heavy rows $`(0,3),(3,3)`$ and light rows $`(0,2),(1,0),(1,2),(2,2)`$ exclude all 81 grid points. The exact routine `verify_witt_multi` checks this obstruction, concurrent covers over $`\mathbb F_3`$, and Steps 3–4 and 6 on primes through 23. The exclusion example concerns the specified grid.
