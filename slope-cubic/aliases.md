# The nonzero terms after clearing denominators

[Main results and proof index](README.md)

## 1. Three ratios

Fix $`d\ge2`$, $`0<\epsilon<1/4`$ and $`0<\rho<\epsilon/(10^5d)`$. All asymptotics are for $`X\to\infty`$. Let $`\Lambda^*`$ have an integral basis $`v_1,\ldots,v_d`$ in which the coordinates $`x`$ of vectors $`\xi`$ of length at most $`X^\rho`$ satisfy

```math
|x_l|\ll X^\rho T_l,\qquad T_1\ge\cdots\ge T_d\ge1,
  \qquad \prod_l T_l=X^{1+o(1)}.
```

Here and below an integral basis of a lattice means a basis over $`\mathbb Z`$. Suppose $`B^{-\top}\mathbb Z^d\subset\Lambda^*`$ with cyclic quotient of order $`C_0`$ and

```math
\|B\|\ll X^{-2-\epsilon}.
```

Write $`P`$ for the integral matrix of $`B^{-\top}`$ in this basis. Take a fixed positive integer $`g`$.

For $`X^{1/4}\le H\ll X`$ consider three reduced ratios $`a_i/c_i`$ with

```math
1\le|a_i|\ll H,\qquad 1\le c_i\le H X^{o(1)},\qquad
(C_0,c_i)\mid g.
```

Take nonzero vectors $`\xi_i\in\Lambda^*`$ of length at most $`X^\rho`$. At least two of the three must be off the first axis, meaning that some coordinate $`x_{i,l}`$ with $`l\ge2`$ is nonzero. Set $`m=\operatorname{lcm}(c_1,c_2,c_3)`$.

**Claim.** The number of these tuples satisfying

```math
g m\sum_{i=1}^3(a_i/c_i)\xi_i=B^{-\top}j,
  \qquad 0\ne j\in\mathbb Z^d \tag{1}
```

is $`O(H^3 X^{2-\epsilon/4})`$. Both numerator signs are included. The zero case $`j=0`$ will be counted separately.

## 2. The three moduli

Group $`c_i,m,Q_i=m/\operatorname{lcm}_{l\ne i} c_l`$ dyadically. Any polynomially bounded parameter $`Y\ge1`$ can be recorded by the exponent $`[Y]=\lim\log Y/\log X`$ along a subsequence. For upper estimates use upper limits. It suffices to estimate one such group along arbitrary subsequences where the finitely many parameter exponents converge, since the number of groups is $`X^{o(1)}`$ and our bounds have power slack. This convention permits fixed constants and $`X^{o(1)}`$ losses throughout.

Write $`h=[H]`$, $`\alpha_i=h-[c_i]`$, $`\alpha_*=\max_i\alpha_i`$, and

```math
\omega=[c_1c_2c_3/m],\quad B_0=\sum_i\alpha_i-\alpha_*+\omega,
  \qquad [m]=3h-B_0-\alpha_*.
```

All losses $`\alpha_i,\omega`$ are nonnegative. The choices of the three denominators have exponent at most $`[m]`$, by summing over the lcm and then its divisors. Equation (1) bounds

```math
|j|\ll X^{-2-\epsilon+\rho} H m/\min c_i.
```

Thus we can restrict $`j`$ to a box of radius $`X^e`$ with

```math
e=3h-2-\epsilon/2-B_0\ge0,\qquad
e\le h-B_0-\epsilon/2. \tag{2}
```

If this $`e`$ is negative the group is empty eventually.

Put $`\lambda_i=[c_i/Q_i]`$, $`b_i=\alpha_i+\lambda_i`$ and $`q_i=[Q_i]=h-b_i`$. Then

```math
\lambda_i\le\omega,\qquad
\sum_i\lambda_i\le2\omega,\qquad
\sum_i b_i\le 2B_0+\alpha_*. \tag{3}
```

Indeed for a prime whose three valuations in decreasing order are $`r\ge s\ge t`$, the contribution to the loss of the product against the lcm is $`s+t`$, and the valuations of $`c_i/Q_i`$ in the same order are $`s,s,t`$. At least two of the $`b_i`$ are at most $`B_0`$, using the two indices left after dropping one maximum $`\alpha_i`$.

At fixed denominators the coordinate equation is

```math
g\sum_i (m/c_i)a_i x_i=Pj. \tag{4}
```

Each $`Q_i`$ is coprime to $`m/c_i`$, divides $`c_i`$ and divides all other $`m/c_l`$. At a fixed $`j`$ require $`Pj/g`$ integral and obtain the prescription

```math
a_i x_i\equiv Y_i(j)\pmod {Q_i} \tag{5}
```

by reducing (4) after division by $`g`$. The numerator is a unit modulo $`Q_i`$. If the other two slots are known, the last product $`a_i x_i`$ is fixed over the integers. It has only $`X^{o(1)}`$ factorizations, by a nonzero component and the divisor bound.

For an index with $`b_i\le B_0`$, (2) gives $`q_i\ge e+\epsilon/2`$. A fixed product $`a_i x_i`$ allows $`O_g(1)`$ values of $`j`$. More generally, if $`x_i`$ lies in a fixed rational $`r`$-plane through zero, there are $`O_{d,g}(X^{re})`$ choices of $`j`$. To see this, write $`Q=Q_i`$. The integer points of the plane reduce to a subgroup of size at most $`Q^r`$. Its inverse image under $`P`$ modulo $`Q`$ has size at most $`gQ^r`$ since the cyclic Smith form gives kernel size $`(C_0,Q)\mid g`$. The estimate for a fixed product follows by the same kernel bound with a single target. For the subgroup, expose the coordinates in order. The successive numbers of residues available given any feasible prefix are $`n_l\le Q`$ with $`\prod_l n_l\le g Q^r`$, by the constant sizes of fibers of homomorphisms. The choices inside the box are at most a constant times

```math
\prod_l(1+X^e n_l/Q).
```

In fact on each coordinate the available residues are a coset of the subgroup of order $`n_l`$ of $`\mathbb Z/Q`$. Terms of degree $`s`$ in the expansion are $`O_{d,g}(X^{se}\min(1,Q^{r-s}))`$, sufficient since $`X^e\le Q`$.

## 3. Estimates for a single slot

Use a fixed index $`i`$, suppressing the subscript. Enclose $`x`$ in the integral box with real radii $`L_l=C X^\rho T_l`$ and write $`V_b=\prod_l L_l`$. Thus $`[V_b]=1+d\rho`$. Count only $`x`$ off the first axis. At a given $`j`$ let $`P_i(j)`$ count the pairs $`a,x`$ satisfying (5) and the single-slot restrictions. Group $`j`$ by the dimension $`r`$ of the span of all available $`x`$ there.

First consider a pointwise bound for any prescribed residue $`Y`$ modulo $`Q\mid c`$, with $`[Q]=h-b`$ and $`(a,c)=1`$. This includes (5) and will also be used with a different modulus. Let $`D=(Q,Y_1,\ldots,Y_d)`$. Each $`x`$ is a multiple of $`D`$ and $`x/D`$ lies modulo $`Q/D`$ in the cyclic span of $`Y/D`$. Since the latter vector is primitive at this modulus, $`x`$ fixes $`a`$ modulo $`Q/D`$. For $`r\ge2`$, project onto any $`r`$ coordinates injective on the span. In this projection $`x/D`$ belongs to a lattice of index at least $`(Q/D)^{r-1}`$ in $`\mathbb Z^r`$, by the cyclic condition. Independent feasible vectors span the projection over the reals. The number of projected vectors in the box is therefore

```math
\ll_d \frac{V_b}{D^r(Q/D)^{r-1}}.
```

Here we used the elementary full-rank box estimate. After rescaling to a unit box, $`r`$ independent vectors of bounded length give bounded successive minima, and the count is bounded by a constant times inverse covolume. Equivalently triangulate the convex hull including zero with all the lattice points as vertices and use the minimum simplex volume. The count of numerators per vector is $`O(1+HD/Q)`$, so altogether

```math
P_i(j)\ll_d \frac{V_b}{Q^{r-1}}(1+H/Q). \tag{6}
```

In a fixed span $`L`$ of dimension $`r`$ one may replace $`V_b`$ by $`V_L`$, the reciprocal covolume in that span of $`L\cap\mathbb Z^d`$ after rescaling all coordinates by $`1/L_l`$ and taking induced Euclidean volume. Indeed reduction of the primitive lattice $`L\cap\mathbb Z^d`$ modulo $`Q/D`$ injects into ambient reduction, and the same cyclic index and full-rank bounds apply inside the rescaled plane.

For $`r=1`$ let $`w`$ be the primitive direction, up to sign, and $`K`$ the maximum positive integer with $`Kw`$ in the box. Then $`K\le L_2`$. Each $`x`$ is $`l w`$ with $`1\le |l|\le K`$, and primitivity prescribes $`a l`$ modulo $`Q`$. Factoring this nonzero product gives

```math
P_i(j)\ll X^{o(1)}(1+HK/Q). \tag{7}
```

We now assume $`b_i\le B_0`$ and return to modulus $`Q_i`$. We claim the unnormalized norm over the box for $`j`$ satisfies

```math
\left[\left(\sum_j P_i(j)^2\right)^{1/2}\right]
  \le 1+b_i-\frac{B_0-b_i}{2}-\frac{\epsilon}{4}+d\rho. \tag{8}
```

Empty cases are understood as zero. Write $`b=b_i`$, $`q_i=h-b`$ as before.

* For $`r\ge3`$, a fixed $`a,x`$ permits $`O_g(1)`$ possible $`j`$, giving first moment $`O_g(H V_b)`$. Multiplying by the pointwise estimate (6) and taking the square root gives exponent at most $`1+b-q_i/2+d\rho`$, sufficient by (2).
* For $`r=1`$ the exponent of (7) is at most $`b+[K]`$. A given primitive direction permits $`O_{d,g}(X^e)`$ choices of $`j`$. The number of directions with $`K\ge K_0`$ is $`O_d(V_b/K_0^2)`$ for $`1\le K_0\le L_2`$, by shrinking the two longest sides by $`K_0`$ and leaving the others unchanged. Thus $`\sum_w K^2\ll V_b \log(2L_2)`$. The norm has exponent at most $`(e+1+d\rho)/2+b`$, sufficient since $`1-e\ge B_0+\epsilon/2`$.

* For $`r=2`$ each possible plane $`L`$ permits $`O_{d,g}(X^{2e})`$ choices of $`j`$. We have

```math
\sum_L V_L^2\ll_d V_b^2. \tag{9}
```

Indeed in the rescaled plane choose independent vectors attaining its two minima $`\mu_1,\mu_2\ll_d1`$ in Euclidean norm. Their product is comparable to $`1/V_L`$. Combinations with integral coefficients of size at most $`C_d/\mu_i`$ lie in a fixed enlargement of the box, with $`\gg_d V_L`$ such combinations. Choose $`C_d`$ large enough that the two coefficient intervals each contain at least five integers. At most one fifth of the combinations lie on any one line through zero, by fixing one coefficient. Thus each plane gives $`\gg_d V_L^2`$ independent ordered pairs and each independent pair determines its plane, proving (9). Now use (6) with $`V_L`$ and sum its square over $`j`$ and $`L`$. The norm has exponent at most $`e+1-q_i+b+d\rho`$, sufficient by $`q_i-e\ge B_0-b+\epsilon/2`$.

This proves (8).

## 4. Combining the three slots

Take the indices $`i,l`$ with the two smallest $`b`$ values, breaking ties arbitrarily. If both are off the first axis, use (8) twice and Cauchy–Schwarz in $`j`$. The third product is determined by (4). For fixed denominators the resulting count has exponent at most

```math
2+\tfrac32(b_i+b_l)-B_0-\epsilon/2+2d\rho
  \le 2+B_0+\alpha_*-\epsilon/2+2d\rho,
```

using (3) and the choice of the two indices.

It remains to allow one vector on the first axis among the two chosen slots. Call this index $`i`$, so $`b_i\le B_0`$. Of the two other indices let $`k`$ have the smaller denominator and let $`l`$ be the last index. By §2, $`j`$ has at most $`O_{d,g}(X^e)`$ choices. Write $`t_p=[T_p]`$, so $`t_1+t_2\le1`$. As in (7), the first-axis product gives at most exponent $`t_1+b_i+\rho`$ at fixed $`j`$.

After fixing that product use (4) for the two remaining slots. Divide out $`g m/\operatorname{lcm}(c_l,c_k)`$, requiring integrality, and then reduce modulo

```math
Q_l'=\operatorname{lcm}(c_l,c_k)/c_k.
```

The coefficient of $`a_l x_l`$ is a unit here. Put $`b_l'=h-[Q_l']`$. Telescoping the two lcm ratios gives

```math
b_i+b_l'=B_0+\alpha_*-\alpha_k,\qquad b_l'\le B_0.
```

For the second bound, either $`\alpha_k=\alpha_*`$ or $`\alpha_i=\alpha_*\le b_i`$. The prescribed residue at $`l`$ allows exponent at most

```math
\max(t_2+b_l',1-h+2b_l')+d\rho
```

by (6) and (7), since $`x_l`$ is off the first axis. The product in slot $`k`$ is then fixed. The combined exponent is at most

```math
e+t_1+b_i+\max(t_2+b_l',1-h+2b_l')+(d+1)\rho
  \le 2+B_0+\alpha_*-\epsilon/2+(d+1)\rho.
```

In the first branch use $`e\le1-\epsilon/2`$ and $`t_1+t_2\le1`$. In the second use $`e\le h-B_0-\epsilon/2`$, $`t_1\le1`$ and $`b_l'\le B_0`$.

Finally add the denominator exponent $`3h-B_0-\alpha_*`$. This leaves the asserted saving with room for the dyadic grouping.
