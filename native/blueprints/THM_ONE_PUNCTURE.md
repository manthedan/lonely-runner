# [THM_ONE_PUNCTURE](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [statement]. Take finitely many primitive integer forms $`L_r(x,y)=a_rx+b_ry`$ and a prime $`p`$. Take measurable $`f_r:\mathbb Z_p\to[0,1]`$. Suppose at almost every pair with at least one coordinate a unit,

```math
\max_r f_r(L_r)=1 \quad\text{or}\quad \sum_r f_r(L_r)\ge2. \tag{1}
```

Then $`\sum_r\int f_r\ge1`$ for unrestricted Haar. Arbitrary parallelism, coefficient coincidences and conductor depths are allowed. Equality for $`p\ge3`$ requires that all positive means lie in one projective direction modulo $`p`$ and the total conditional mean in it is one at each first digit. A single full function attains equality.

Step 2 [direction test]. Group by the $`p+1`$ projective classes $`i`$ of forms modulo $`p`$, including empty groups. Write

```math
G_\lambda(c)=1-\sum_i c_i+\sum_{i<j}\lambda_{ij} c_i c_j
```

for symmetric nonnegative weights with zero diagonal and vertex sums at most one. This polynomial decreases weakly in each coordinate on $`[0,1]^{p+1}`$. For $`c_i`$ the sum of the values within group $`i`$, clipped to one, (1) implies $`G_\lambda(c)\le0`$. Indeed a full coordinate alone suffices by monotonicity. Otherwise $`\sum c_i\ge2`$ and the quadratic part is at most $`\frac12\sum c_i`$.

Step 3 [exposing digits, uses 2]. The same conclusion holds after averaging each value at any fixed prefix of the pair with nonzero first digit pair, then summing within the groups and clipping. To see this, first work downwards from a fine depth. Given a prefix, the conditional means at the next digit within group $`i`$ depend on just one linear form of the two fresh digits. The first digits of the labels are fixed and carries from them are fixed too. The forms of distinct groups are independent in pairs. Hence $`G_\lambda`$ of the mean of the clipped child vectors equals the average of its child values. Clipping the parent means instead can only increase the coordinates and decrease $`G_\lambda`$. The argument works at unbounded depths since the clipped vectors of conditional means converge in $`L^1`$ to the true clipped vector by martingale convergence. Thus at any fixed prefix the upper bound is the conditional expectation of the limiting $`G_\lambda`$, which is nonpositive.

Step 4 [uses 3]. For each $`i`$ choose a representative linear form $`\ell_i`$ modulo $`p`$. Write $`c_i(t)`$ for the clipped group means at first digit $`\ell_i=t`$. They are well defined even for $`t=0`$ since each label maps higher digits to uniform higher digits. Put

```math
b_i=c_i(0),\quad u_i=\sum_t c_i(t),\quad U=\sum_i u_i,\quad B=\sum_i b_i.
```

It suffices to prove $`U\ge p`$. At $`p=2`$ set $`a_i=c_i(1)`$. At the nonzero point of kernel $`i`$, put weight one on the other pair $`j,k`$. Step 3 gives $`b_i\ge(1-a_j)(1-a_k)`$, so $`U\ge2+\prod_i a_i+\prod_i(1-a_i)`$. This is sharp even without a single full group, by taking two distinct forms odd only.

Step 5 [large group, uses 3–4]. Suppose $`p\ge3`$ and $`U\le p`$. If $`u_i\ge2`$ put $`W=U-u_i,\ v=p-W\ge2`$. On the line $`\ell_i=t`$, use the weights $`1/p`$ on the star at $`i`$. On its nonzero points the total of all the other coordinates is at most $`W`$ since each other form is bijective on this line. Thus

```math
u_i\ \ge\ (p-1)\frac{p-W}{p-W/p}+\frac{p-1-W}{p-1-W/p}.
```

The right side minus $`v`$ equals

```math
\frac{(p-v)(v^2/p+(p-2)v-(p-1))}{(p(p-1)+v)(p-2+v/p)}.
```

This is positive unless $`v=p`$, while $`u_i\le v`$. In the remaining case $`W=0`$, $`u_i=p`$ as claimed.

Step 6 [spread, uses 3–4]. Suppose $`u_i<2`$ for every $`i`$. Put $`D=p-U\ge0`$. The zero-weight test gives $`B+pD\le1`$ on summing over nonzero points, and $`u_i\le1-D-B+p b_i`$ on summing over kernel $`i`$ without zero. Using all weights $`1/p`$ and the full-plane pair identities,

```math
1-B-pD \ \ge\ \frac{U^2-\sum u_i^2-B^2+\sum b_i^2}{2p}
\ \ge\ \frac{(p-1)(p-D)-(p+D)B-B^2}{2p}.
```

Here $`\sum u_i^2\le (1-D-B)U+2p B`$. Rearranging gives

```math
0\ge p(p-3)+(2p^2-p+1)D+(p-D-B)B.
```

Only $`p=3,\ D=B=0`$ can remain. Then $`\sum u_i^2=U`$ with each $`u_i\le1`$, so exactly three groups have mass one. In each, both nonzero digits have $`c_i(t)\ge1/3`$ by summing the zero-weight test on $`\ell_i=t`$. On the punctured kernel of a used group the other two used groups are therefore positive. Their product gives strict excess by Step 3, contradicting equality in the zero-weight sum on that kernel. This proves the bound and the stated equality condition since equality before clipping entails no clipping loss.

Step 7 [uses 1, THM_PROJECTIVE_MARGINAL]. For functions on $`\widehat{\mathbb Z}`$ assume (1) at almost every primitive pair. Suppose the forms exhaust all projective directions for at most one prime. Then the same unrestricted sum bound holds. Indeed retain that prime or any one prime, and on the others use the tilted primitive laws of THM_PROJECTIVE_MARGINAL. They preserve every single marginal and the product is absolutely continuous. Apply Step 1 on the retained prime at almost every choice of the others and integrate. This covers arbitrary systems of up to three directions. For actual covers, THM_ALL_RAYS supplies (1) for fused ray activations, so the conclusion applies to those probabilities without conductor assumptions whenever the direction criterion holds.

Step 8 [finite checks]. The one_puncture oracle checks the direction inequalities over digit examples, the star identity including the equality edge, and real frames with one or several exhausted prime direction sets. It checks 4,913 parity systems, 2,779 star values, 407 lifted prefixes and 2,949 child products, then 3,802 frames with at most one exhausted prime and 5,298 with several. No composition is assumed when two primes are exhausted.
