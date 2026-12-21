# THM_APEX_MOMENTS

[THM_APEX_MOMENTS](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_APEX_MOMENTS].** Let $`p\ge11`$ be prime. Let $`v_1,\ldots,v_{p+1}`$ be integral rows in two variables, representing the $`p+1`$ different directions modulo $`p`$. Suppose $`L=\max_x\min_i\|v_i x\|<1/p`$. Call an index an apex if its vector is a vertex of the real convex hull of all $`\pm v_i`$. Let $`m`$ count apices without signs. We prove

```math
(p+1)/3\le m,\qquad \lfloor(m-1)/4\rfloor^2\le p+1-m. \tag{1}
```

In particular this is impossible for $`p\ge127`$, since $`\lfloor(m-1)/4\rfloor\ge(p-11)/12`$.

**Step 2 [uses 1].** For an apex $`j`$ choose real $`y`$ with $`v_j y=1`$, $`0<|v_i y|<1`$ for every $`i\ne j`$ by strict separation. Test $`x=(y+\xi d)/p`$ for a digit $`d`$ with $`v_i d=\det(v_j,v_i)`$ modulo $`p`$. For each $`\xi\ne0`$, row $`j`$ clears, so some other row must have $`\xi v_i d=-\operatorname{sgn}(v_i y)`$. Hence the signed determinants cover $`\mathbb F_p^\times`$ once plus one duplicate. Its square $`R^2\ne0`$ is independent of $`j`$ by multiplying. Indeed $`\prod_{i\ne j}\det(v_j,v_i)`$ is constant in $`j`$. For representatives $`(1,t),(0,1)`$ it is $`-1`$ by differentiating $`X^p-X`$, and any rescalings multiply each product by their common product since $`a^p=a`$.

**Step 3 [uses 2].** Every index $`i`$ has an apex $`j`$ with $`\det(v_j,v_i)^2=R^2`$. Take a real functional zero on $`v_i`$ and normalize its absolute maximum to one, attained at some vertex $`\pm v_j`$. Flip the functional if needed. In Step 2 row $`i`$ now excludes no nonzero digit, and the remaining $`p-1`$ rows each exclude one even when their absolute evaluation equals one. Thus their squared determinants have every nonzero square twice. Step 2 proves the assertion and bounds the number served by each $`j`$ by three. This gives the first bound in (1).

Put $`Q(u)=\sum_i\det(u,v_i)^2`$ over $`\mathbb F_p`$. At every apex $`Q(v_j)=R^2`$, since the full square sum vanishes. More generally

```math
\sum_i\det(u,v_i)^{2k}=Q(u)^k,\qquad 0\le 2k<\min(m,p-1), \tag{2}
```

by agreement at all $`m`$ distinct apex directions and homogeneity. The zeroth sum is $`p+1=1`$ in the field.

**Step 4 [uses 3].** Suppose $`Q`$ has rank two. The conic $`Q=R^2`$ has at most $`p+1`$ points by projection from any one of them, as each of the $`p+1`$ lines through it contributes at most one new point and the tangent none. Thus $`m\le(p+1)/2`$ counting both signs. Take $`r=\lfloor(m-1)/4\rfloor`$. Over an algebraic closure take coordinates with $`Q=XY`$ and write $`\det(u,v_i)=a_i X+b_iY`$. Hence $`a_i b_i`$ has one common value $`c`$ on the apices, since in these same coordinates the form is a fixed nonzero scalar times $`X(v_i)_Y-Y(v_i)_X`$. By (2), for $`i+j`$ even up to $`4r`$ the sum of $`a^i b^j`$ over all points is zero when $`i\ne j`$ and $`M_i=1/\binom{2i}i`$ otherwise.

**Step 5 [uses 4].** On monomials of even total degree at most $`2r`$ the matrix of summed products is nonsingular. Indeed group by exponent difference $`2d`$. Each group pairs only with the opposite one, with block

```math
(M_{2|d|+i+j})_{0\le i,j\le h},\qquad h=r-|d|.
```

For $`n=2|d|+i`$, divide the row by $`M_n`$ and multiply by $`\prod_{l=1}^h(4n+4l-2)`$. Column $`j`$ is now

```math
\prod_{l=1}^j(n+l)\prod_{l=j+1}^h(4n+4l-2).
```

These polynomials are independent by triangular evaluation at $`n=-1,\ldots,-h-1`$, with nonzero diagonal since $`4r<p`$. They therefore evaluate invertibly at our distinct row arguments. All row operations are valid since $`2(n+h)\le4r<p`$.

Evaluation on the $`p+1`$ points is therefore injective on this polynomial space. Multiples of $`ab-c`$ by monomials of even degree at most $`2r-2`$ give an $`r^2`$-dimensional subspace vanishing at the $`m`$ apices. This proves (1) in rank two.

**Step 6 [uses 3].** Suppose instead $`Q`$ has rank one. In determinant-one coordinates over $`\mathbb F_p`$ write $`Q=R^2 X^2`$, possible since an apex gives a nonzero square value. Our representatives are $`a_s(1,s)`$ for $`s\in\mathbb F_p`$ and $`(0,b)`$ at infinity. All apices have $`a_s^2=1`$. Infinity is served by some apex, so $`b^2=R^2`$. Thus every apex serves infinity, leaving only two slots each for all $`p`$ finite directions, so $`m\ge(p+1)/2`$.

Write $`h=(p-1)/2`$. For $`1\le 2k\le h`$, (2) now gives $`\sum_s a_s^{2k}s^i=0`$ for $`0\le i\le2k`$ by subtracting infinity's contribution. The polynomial of degree below $`p`$ representing $`s\mapsto a_s^{2k}`$ therefore has degree at most $`p-2-2k`$ by sums of powers. At $`k=\lfloor h/2\rfloor`$ this is below $`m`$, so $`a_s^{2k}=1`$ everywhere by interpolation. If $`h`$ is odd, $`\gcd(k,h)=1`$ forces $`a_s^2=1`$ for all $`s`$.

**Step 7 [uses 6].** If $`h`$ is even, $`a_s^h=1`$. At $`k=h/2-1`$ the polynomial $`G`$ of $`a_s^{-2}`$ has degree at most $`h+1`$. If nonconstant, then $`m=h+1`$ and $`G=1+cD`$ with $`D`$ monic of degree $`m`$ vanishing at the apex slopes, $`c\ne0`$. Put $`DS=X^p-X`$. At $`k=h/2-2\ge1`$, $`G^2`$ reduced modulo $`DS`$ has degree at most $`m+2`$. So does $`D^2`$, forcing

```math
D=(X+d)S+T,\qquad \deg T\le2,
```

by comparing degrees in the remainder $`DT`$.

**Step 8 [uses 7].** Let $`U=D+(X+d)S`$. Then $`U^2=T^2+4(X+d)(X^p-X)`$, whence

```math
2(X+d)UU'-U^2=2(X+d)TT'-T^2-4(X+d)^2.
```

The right side has degree at most four and is divisible by $`U`$ of degree $`m>4`$, so vanishes. A quadratic $`T`$ gives three times its squared leading coefficient in degree four, impossible. A constant cannot give the required quadratic term. Thus $`T`$ is linear. At the $`h`$ distinct roots of $`S`$, $`G=1+cT`$ takes $`h`$ distinct values. But $`a_s^{-2}`$ ranges over a group of size at most $`h/2`$, impossible. Therefore all $`a_s^2=1`$.

**Step 9 [uses 8].** Reparametrize the real torus by a basis of the row lattice, of index prime to $`p`$ by independence modulo $`p`$. This retains the normalized representatives up to a common invertible transformation. The half-period words form a binary plane by generation. For the support $`W`$ of any nonzero word and $`i\in W`$, the determinants $`\det(v_i,v_j)`$ for $`j\in W\setminus\{i\}`$ must give every nonzero residue up to sign. Indeed add to this half-word the digits $`\xi d/p`$ of Step 2 with $`\xi\ne0`$. All rows outside $`W`$ and row $`i`$ clear. Inside, failure requires $`\xi\det(v_i,v_j)=\pm(p-1)/2`$. The asserted property is unchanged by the common transformation.

Let $`C`$ be the finite slopes outside $`W`$. For $`u,v\in C`$ the midpoint lies in $`C`$ unless $`u-v=\pm2b`$ and infinity belongs to $`W`$. Indeed otherwise that midpoint in $`W`$ could not realize the absolute difference $`(u-v)/2`$. Equal inputs are automatic.

**Step 10 [uses 9].** By Step 9, $`n=|C|\le h+1`$ since $`|W|\ge h+1`$. If $`n\ge4`$ the polynomial

```math
((X-Y)^2-4b^2)(X+Y)^{n-4}\prod_{u\in C}(X+Y-2u)
```

vanishes on $`C^2`$. Yet the coefficient of $`X^{n-1}Y^{n-1}`$ is $`-2\binom{2n-4}{n-2}/(n-1)\ne0`$, impossible by grid interpolation after reduction by the two monic vanishing polynomials. Thus every nonzero half-word omits at most three finite slopes. The sum of two distinct such words has at most six finite slopes in its support, fewer than $`p-3`$. This contradiction finishes Step 1.

**Step 11 [uses 1–10, THM_PRIME_PLANE, THM_VOLUME_ANCHOR].** For every prime $`p\ge127`$ and all $`k\ge1`$, in clearance convention,

```math
S_k(k+p-1)=\operatorname{acc} S_k(k+p)=S_1(p)
  \qquad\text{on }(0,1/p].
```

Here $`S_k(n)`$ denotes all clearances of connected $`k`$-subtori of $`\mathbb T^n`$ with no zero coordinate. No lower bound for the ordinary $`p`$-speed or smaller cases is assumed. In fact below $`1/p`$ the torus contains a sublist of at most $`p`$ parallel rows of equal clearance.

Represent a torus of codimension at most $`p-1`$ by integral nonzero rows. If $`L<1/p`$, maximize $`|F|-a\operatorname{rank}F`$ over sublists, with $`p/2<a<1/(2L)`$. On each connected component of an attainable $`F`$-fiber outside sublists have size at most $`a`$ times their restricted rank by maximality. Thus the [volume lemma](../../archive/legacy/torus-lines/volume.md#appendix-a-a-lower-bound-on-the-measure-of-avoidance) with $`2aL<1`$ gives all outside distances $`>L`$ on that component simultaneously. Hence $`F`$ is nonempty of clearance $`L`$. Since $`as\le|F|\le s+p-1`$ with $`s=\operatorname{rank}F`$, either $`s=1`$ as desired or $`s=2`$ and $`|F|=p+1`$.

**Step 12 [uses 11].** In rank two take a basis of the row lattice of $`F`$. By [Prime Plane](THM_PRIME_PLANE.md) and Step 1, a projective direction modulo $`p`$ contains at least $`(p+3)/2`$ rows counting zero reductions, and at most $`p`$ by generation. Call this sublist $`B`$. It has clearance $`L`$. Otherwise lift a better point by translating by the $`p`$ multiples of an orthogonal digit divided by $`p`$, which fixes $`B`$ and gives at most two forbidden choices at radius $`L`$ for each of at most $`(p-1)/2`$ other rows. If $`B`$ still has rank two, repeat the maximization inside $`B`$. The same fiber argument applies, but rank two would require more than $`p`$ rows. This proves the parallel sublist assertion.

**Step 13 [uses 11–12].** For any converging sequence of distinct values in $`S_k(k+p)`$, take a subsequence with every integral character eventually trivial or eventually nontrivial on the corresponding torus. The eventually trivial characters form a saturated lattice. Its kernel contains all late tori by finite generation, and their Haar measures converge to its Haar measure by characters. Clearances therefore converge to that on this kernel, a connected torus with no zero coordinate. It has larger dimension since equal dimensions would force eventual equality. Its codimension is at most $`p-1`$. Thus below $`1/p`$ all these values lie in $`S_1(p)`$ by repeating rows as needed. At the endpoint take speeds $`1,\ldots,p-1`$ with one repeated.

Conversely adjoin free coordinates to any $`p`$-speed circle. For accumulation first append a speed tending to infinity through multiples of all maximizing-time denominators. Every old maximizer is a rational breakpoint or intersection from a finite list. Hence each new maximum is strictly smaller, and shifting one old maximizer by half a new period proves convergence.
