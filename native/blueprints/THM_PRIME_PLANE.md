# THM_PRIME_PLANE

[THM_PRIME_PLANE](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_SLOPE_PRODUCT].** Let $`p\ge5`$ be prime, and $`V`$ consist of $`p+1`$ nonzero integral rows on $`\mathbb T^2`$. Write $`L=\max_x\min_{v\in V}\|vx\|`$. Assume every projective direction modulo $`p`$ contains at most $`(p+1)/2`$ rows, counting all zero reductions in each direction. We prove that if $`L<1/p`$, every reduction is nonzero and there is exactly one per projective direction. The first assertion is the substantive one. The second follows by testing $`\beta/p`$ on a missing direction's kernel.

**Step 2 [uses 1].** Suppose $`L<1/p`$ with $`t\ge1`$ rows $`pw`$ reducing to zero (heavy rows), and $`p+1-t`$ others (light rows). Then $`t\le(p-1)/2`$. Lift $`x=(y+\beta)/p`$, where $`y\in\mathbb R^2`$, $`\beta\in\mathbb F_p^2`$. Choose $`y`$ with every $`\|wy\|\ge1/p`$, possible since $`2t<p`$. A light row $`f`$ forbids at most two parallel lines in $`\beta`$, only one if $`fy`$ is integral. We must have a cover. In linear digit coordinates normalize light directions to $`X-sY`$ since at least one direction is missing. With multiplicities $`m_s`$ put

```math
P(Z)=\prod_s(Z-s)^{2m_s}=Z^pA(Z)+B(Z),\qquad \deg B<p.
```

Each $`2m_s<p`$. A cover with specified capacities per direction, allowing padding with repeated lines, forces all coefficients of the leading product at $`X^aY^b`$ with $`a,b<p`$ to vanish. Indeed multiply the affine equations, reduce by $`X^p-X,Y^p-Y`$, and use interpolation. Highest-degree terms of those bidegrees survive unchanged. Set $`Y=1`$, identifying $`X`$ with $`Z`$.

**Step 3 [uses 2].** First let $`t\ge2`$ and $`D=p+2-2t`$. Thus $`\deg P=p+D`$ and $`D<p`$. At full capacities Step 2 gives $`\deg B\le D`$. For each light direction $`s`$ having a row $`f`$ nonparallel over $`\mathbb R`$ to every $`w`$, choose $`y`$ on $`fy=0`$ clearing the heavy tests by the same measure bound on that circle. With one line saved, the coefficient of $`Z^{p-1}`$ in $`P/(Z-s)`$ must vanish. By long division this is $`A(s)`$, hence also $`B(s)=0`$. There are at most $`t`$ exceptional directions, since real parallel light rows necessarily have the same direction modulo $`p`$.

**Step 4 [uses 3].** At $`s`$, $`sA+B`$ vanishes to order at least $`2m_s`$ since $`Z^p-s=(Z-s)^p`$. Thus $`A'B-AB'`$ vanishes to order at least $`2m_s-1`$, improved to $`2m_s`$ when $`A(s)=0`$. The sum of orders is at least $`p+D-t>2D-2`$, the upper degree bound. Therefore the Wronskian vanishes identically. The reduced quotient $`B/A`$ is constant, since numerator and denominator have degrees below $`p`$ and each divides its own derivative if nonzero. This forces a root of multiplicity at least $`p`$ in $`P`$, impossible.

**Step 5 [uses 2].** Now $`t=1`$, with heavy row $`pw`$. For a pair of different light rows $`f,g`$ with respective slopes $`s,r`$, permitting $`s=r`$, the coefficient of $`Z^{p-1}`$ in $`P/((Z-s)(Z-r))`$ is

```math
\lambda_{sr}=\frac{A(s)-A(r)}{s-r},\qquad \lambda_{ss}=A'(s).
```

This follows by long division and divided differences. When $`\lambda_{sr}\ne0`$, on the simultaneous kernel $`fy,gy\in\mathbb Z`$ we must have $`wy\in\mathbb Z`$. Otherwise the image under $`w`$ of that compact subgroup contains a point of distance at least $`1/p`$ and both light rows save one line, contradicting Step 2. If $`f`$ is nonparallel to $`w`$, take the real vector $`u`$ with $`fu=0,wu=1`$. Then $`|gu|\le1`$, since for $`gu\ne0`$ we can test $`u/(gu)`$.

**Step 6 [uses 5].** Suppose $`r`$ is repeated. For every $`s`$ having an $`f`$ nonparallel to $`w`$, $`\lambda_{sr}=0`$. Indeed if nonzero take $`y=u/p`$. Every row of slope $`r`$ except possibly $`f`$ has absolute evaluation at most $`1/p`$ by Step 5. Hence all rows of slope $`r`$ forbid their common line through zero. We save one line there in addition to the one saved by $`f`$. This applies also for $`s=r`$, since $`f`$ itself forbids just the line through zero. The same coefficient contradicts a cover.

**Step 7 [uses 6].** Put $`c=A(r)`$. All light slopes have $`A(s)=c`$ except possibly one slope $`s_0`$ parallel to $`w`$. Differentiate $`P`$, taking polynomial parts after division by $`Z^p`$, to obtain

```math
A'(Z)=\sum_s 2m_s\frac{A(Z)-A(s)}{Z-s}.
```

If $`s_0\ne r`$ is exceptional, $`A'(r)=0`$ by Step 6. Evaluating the identity at $`r`$ forces $`A(s_0)=c`$ too. Thus $`(A-c)'=(A-c)P'/P`$. Since $`A`$ is monic of degree $`p`$, $`A-c`$ is nonzero. Its order at each $`s`$ must be congruent to $`2m_s`$ modulo $`p`$ by comparing simple-pole coefficients of logarithmic derivatives. Their sum is at least $`2p`$, impossible.

**Step 8 [uses 5,7].** Thus all $`p`$ light slopes are distinct. Then $`P=(Z^p-Z)^2`$, $`A=Z^p-2Z`$, so $`\lambda_{sr}=-1`$ for $`s\ne r`$. Orient the light rows in a half-plane in angular order, choosing the cut so the first $`p-1`$ are nonparallel to $`w`$. Choose a digit vector $`d`$ with $`a_j=f_jd\ne0`$ for each light row, by the missing direction. For $`i=1,\ldots,p-1`$ use the vector $`u`$ from Step 5 at $`f_i`$ and $`y=u/p`$. For $`j\ne i`$, $`0<|f_j y|\le1/p`$ with signs opposite on the two sides of $`i`$. On $`\beta=\xi d`$, $`\xi\ne0`$, row $`i`$ never fails, and each other row forbids a single nonzero $`\xi`$, given by $`\xi a_j=-\operatorname{sgn}(f_jy)`$. To cover all nonzero digits we need

```math
\{a_j:j<i\}\cup\{-a_j:j>i\}=\mathbb F_p^\times
```

by inversion, up to common sign. Summing for consecutive $`i`$ gives $`a_i=-a_{i+1}`$ for $`1\le i\le p-2`$, so $`a_2=a_4`$, contradicting the test at $`i=1`$. This proves Step 1.

**Step 9 [uses 1–8].** For $`p=7`$, assume the eight rows generate $`\mathbb Z^2`$ and no projective direction contains more than four counting zeros. Suppose $`L<1/7`$. By Step 1 normalize the first two rows modulo seven to unit vectors by a digit basis change. Up to signs and permutation the others are $`(s_i,is_i)`$ for $`1\le i\le6`$ and $`s_i\in\{1,2,3\}`$. For this matrix $`R`$ test a word $`w\in(\mathbb Z/m)^8`$ by checking if some $`\beta\in\mathbb F_7^2`$ gives every entry of $`7w+mR\beta`$ modulo $`7m`$ in $`[m,6m]`$. When $`w/m`$ belongs to the image plane $`T`$, this must fail since $`R\beta/7`$ also belongs.

**Step 10 [uses 9].** The exact [verify_prime_plane](../oracle.py) takes every pair of distinct nonzero failing words at $`m=2`$ whose sum also fails. Among 729 matrices, 56 admit one binary plane and seven admit four. On each choose two coordinates with invertible projection. By generation the row map is injective, hence on $`T[4]`$ this projection remains invertible by odd determinant. Each basis column normalized at these coordinates has 64 possible lifts modulo four. Require each lift and each sum of lifts to fail also after all translates by the binary plane. None survives, a contradiction.

**Step 11 [uses 9–10, THM_VOLUME_ANCHOR, INPUT_SIX_SPEEDS].** In clearance coordinates, for every $`k\ge1`$,

```math
S_k(k+6)=\operatorname{acc} S_k(k+7)=S_1(7)\quad\text{on }(0,1/7].
```

Here $`S_k(n)`$ is the set of clearances on connected $`k`$-subtori of $`\mathbb T^n`$ with no zero coordinate. For codimension at most six and $`L<1/7`$ represent by nonzero integer rows. Maximize $`|F|-a\operatorname{rank}F`$ with $`7/2<a<1/(2L)`$. On any component of an attainable $`F`$-fiber the remaining rows have each sublist size at most $`a`$ times its restricted rank by maximality. By the [volume lemma](../../archive/legacy/torus-lines/volume.md#appendix-a-a-lower-bound-on-the-measure-of-avoidance) we can lift with outside distances $`>L`$ since $`2aL<1`$. Thus $`F`$ is nonempty with clearance $`L`$. For $`s=\operatorname{rank}F`$, $`as\le|F|\le6+s`$, giving $`s\le2`$. By the [six-speed theorem](https://arxiv.org/pdf/2610.40694v3#page=2) rank one forces seven rows. Rank two forces eight by size. In either case outside coordinates are free by rank.

**Step 12 [uses 11].** In rank two take a basis of the row lattice. By Step 10 some projective direction modulo seven contains at least five rows counting zeros, and at most seven by generation. If these have rank two, orient representatives of two consecutive real projective directions so their sum points into the intervening gap. Restrict to a circle annihilating the sum. No row of this class vanishes and the chosen two agree up to sign, leaving at most six speeds. Clear the class at $`1/7`$ and translate by seven multiples of an orthogonal digit divided by seven. Each remaining row forbids at most two choices, a contradiction. If the class has rank one and size at most six use the same translations after the six-speed theorem. Thus in every surviving case we have a seven-speed circle times free coordinates.

**Step 13 [uses 11–12].** Any distinct limiting sequence of values in $`S_k(k+7)`$ has a subsequence with every integral character eventually trivial or eventually nontrivial on the corresponding subtorus. Those eventually trivial form a saturated lattice. Its kernel contains all sufficiently late tori by finite generation, and their Haar measures converge to its Haar measure by characters. Thus the clearances converge to its clearance, and it must have larger dimension, since equal dimensions would force eventual equality. The limiting torus has codimension at most six. Hence Steps 11–12 apply below $`1/7`$. The endpoint is realized by $`1,\ldots,6`$ with one speed repeated. Conversely append to a seven-speed list a large multiple of all maximizing-time denominators. The maximum strictly decreases since the old maximum occurs only at finitely many rational breakpoints or intersections and the added speed vanishes at each. Moving an old maximizer by half the reciprocal added speed proves convergence, and adding free coordinates gives the lower inclusion.
