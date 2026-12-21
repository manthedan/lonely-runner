# THM_WITT_PLANE

[THM_WITT_PLANE](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [OBJ_DIGIT_CARRY].** Let $`p`$ be an odd prime and let integral rows act on the two-dimensional torus. No row is zero modulo $`p^2`$. The $`m`$ light rows have nonzero reduction modulo $`p`$. The heavy rows $`p w`$ give $`k`$ distinct projective directions $`w\bmod p`$. Assume

```math
k\le p,\qquad m+k\le 2p-1,\qquad
\text{each projective direction among the light rows occurs at most }p-1\text{ times}.
```

Then some point of denominator dividing $`p^2`$ has every phase at distance at least $`(p+1)/(2p^2)`$ from the integers. With no heavy rows, the multiplicity assumption is unnecessary and the conclusion holds on every positive-dimensional torus.

**Step 2 [1].** Write a test point as $`(x+p y)/p^2`$, using digits $`x,y\in\mathbb F_p^2`$ with representatives $`0,\ldots,p-1`$. A heavy row clears precisely when $`wx\ne0`$. For a light row $`v_i`$, let $`L_i(Y)=v_iY\bmod p`$ and

```math
c_i(x)=\frac{v_ix-[v_ix]_p}{p}\bmod p,
```

where brackets denote the centered integer representative. Exactly the line $`L_i(y)+c_i(x)=0`$ is forbidden. With no witness these lines cover for every $`x`$ outside the $`k`$ heavy kernels. Some such $`x`$ exists since there are $`p+1`$ projective directions, so $`m\ge p`$.

**Step 3 [2].** Work in $`R=\mathbb F_p[Y_1,Y_2]/(Y_1^p,Y_2^p)`$ with degree pieces $`R_j`$. Write $`F=\prod_i L_i`$ as a polynomial and $`Z_i`$ for the class of $`F/L_i`$ in $`R_{m-1}`$. Then

```math
[F]=0,\qquad S(x)=\sum_i c_i(x)Z_i=0
```

for all permitted $`x`$. Indeed the product of affine line equations vanishes on the plane. Reducing modulo $`Y_j^p-Y_j`$ gives zero by interpolation. Each reduction drops degree by at least $`p-1\ge2`$, so the top two degrees vanish modulo the homogeneous ideal. With no heavy rows, at $`x=0`$ all directions must occur, hence each multiplicity is at most $`m-p\le p-1`$.

**Step 4 [3].** The coefficient vectors of mixed degree-$`p`$ monomials in the reduced function polynomial of $`S(x)`$ span a space of dimension at most $`k`$. In fact $`S(0)=0`$, and $`S`$ is supported on $`k`$ lines. Its contribution from a line $`W(x)=0`$ has the form

```math
(1-W(x)^{p-1}) f(T(x)),
```

where $`T`$ is a linear form independent of $`W`$ and $`f`$ is univariate of degree at most $`p-1`$, zero at zero. Total degree is at most $`2p-2`$. Reduction of a higher term brings it strictly below $`p`$, so only the linear coefficient of $`f`$ can contribute to degree $`p`$.

**Step 5 [2–4].** Conversely write $`L_i=a_iY_1+b_iY_2`$. The mixed coefficient at $`x_1^j x_2^{p-j}`$ for $`1\le j<p`$ is

```math
-\frac{\binom pj}{p}\sum_i a_i^j b_i^{p-j}Z_i.
```

Indeed for $`z=v_i x`$, the carry splits as

```math
(z-z^p)/p+([z]_p^p-[z]_p)/p\bmod p
```

since $`z^p\equiv [z]_p^p\bmod p^2`$. The second term is a function of one linear form, of reduced degree at most $`p-1`$. In the first term all pure contributions are univariate functions, leaving exactly the displayed mixed terms.

**Step 6 [3–5].** The binomial factors are nonzero modulo $`p`$. Also $`\sum a_i Z_i=\sum b_i Z_i=0`$, by differentiating $`F`$ in the homogeneous ideal. Thus the two missing endpoint sums at $`j=0,p`$ vanish as well. The degree-$`p`$ monomials evaluated at the $`p+1`$ projective directions form an invertible matrix by interpolation (take $`(s,1)`$ for each $`s`$ and $`(1,0)`$). Normalizing the $`i`$th linear form rescales its monomial by the normalization factor modulo $`p`$ and the quotient by that form inversely, keeping $`F`$ fixed. Hence each represented direction contributes its multiplicity times its normalized deletion class. These multiplicities are units. Therefore the span of the $`Z_i`$ has dimension at most $`k`$.

**Step 7 [3,6].** In fact the deletion classes span $`R_{m-1}`$ of dimension $`2p-m>k`$. Otherwise the perfect monomial pairing into $`R_{2p-2}`$ supplies a nonzero homogeneous $`G`$ of degree $`2p-1-m`$ annihilating them. Each multiplicity $`l`$ in $`F`$ satisfies $`l\le m-p`$. Indeed after sending its factor to $`Y_1`$, the term $`Y_1^l Y_2^{m-l}`$ has nonzero coefficient, and $`l<p`$. The ideal is invariant under linear changes.

Over the algebraic closure put $`P=FG`$. It has degree $`2p-1`$ and every factor multiplicity is below $`p`$. For **each** linear factor $`L`$ of $`P`$ we have $`P/L\in(Y_1^p,Y_2^p)`$, by annihilation if $`L\mid F`$, and by $`[F]=0`$ if $`L\mid G`$.

**Step 8 [7].** Write uniquely $`P=Y_1^p A+Y_2^p B`$ with $`A,B`$ homogeneous of degree $`p-1`$. Each $`L`$ above divides both $`A,B`$, by writing the corresponding expression for $`P/L`$ and multiplying back. In the chart $`(z,1)`$ at a root $`s`$ of multiplicity $`l`$, one has $`(z-s)^l\mid s^p A+B`$ since $`l<p`$. Thus $`A'B-AB'`$ vanishes there to order at least $`l`$, as is seen by replacing $`B`$ with $`s^pA+B`$ and using $`A(s)=0`$. Reversing the chart transforms this Wronskian up to sign as a form of degree $`2p-4`$, giving the same conclusion at infinity. Required orders sum to $`2p-1`$, so it vanishes identically. Then $`A,B`$ are proportional: after cancellation of their common factor each nonzero term divides its own derivative at degree below $`p`$. Hence $`P`$ has a factor of multiplicity at least $`p`$, a contradiction.

**Step 9 [1–8].** With no heavy rows in arbitrary dimension, choose two independent random samples of integer columns modulo $`p`$. Any given light row vanishes on both with probability $`p^{-2}`$, and $`(2p-1)/p^2<1`$. A choice avoiding all such events pulls the problem back to a plane with no heavy rows, even if the chosen columns are linearly dependent. This proves Step 1.

**Step 10 [1–9, volume lemma].** On any connected subtorus of codimension at most $`2p-3`$, with no coordinate divisible by $`p`$ in its character lattice,

```math
L\ \ge\ (p+1)/(2p^2)\ >\ 1/(2p-1).
```

Otherwise take $`p-1+1/(p+1)<a<1/(2L)`$ and maximize $`|F|-a\,\operatorname{rank}(F)`$ over coordinate sublists. On a connected component of a fixed $`F`$-fiber every outside sublist has size at most $`a`$ times its restricted rank by maximality. Hence the [volume lemma](../../archive/legacy/torus-lines/volume.md#appendix-a-a-lower-bound-on-the-measure-of-avoidance) with arc widths just above $`2L`$ clears the rest strictly beyond $`L`$. Thus $`F`$ is nonempty and has clearance $`L`$. Its rank $`s`$ satisfies $`as\le|F|\le s+2p-3`$, so $`s\le2`$ and $`|F|\le2p-1`$. Step 9 contradicts this.

**Step 11 [1, application].** Let $`3\le n\le2p-2`$, $`V=\{E\}\cup U`$ of size $`n`$, and $`p\nmid E`$. Suppose some $`D\mid E`$ satisfies $`D>p^2(2p-1)/(p-1)`$ and every $`u\in U`$ is $`\pm1`$ modulo $`D`$. Change signs to use $`+1`$. In two variables use the rows $`(E,0)`$ and $`(u,1)`$. Step 1 gives $`(x,y)`$ at clearance $`(p+1)/(2p^2)`$. At a nearest $`t=x+j/D`$ to $`x+y`$ modulo one the original clearance is at least $`(p+1)/(2p^2)-1/(2D)>1/(2p-1)`$. This proves exact LRC for this family at $`n=2p-2`$.

**Step 12 [sharp grid barrier].** The $`2p-1`$ bound on light rows is sharp at denominator $`p^2`$. Take the $`2p`$ rows

```math
(1,pj)\ (0\le j<p),\quad (1,s)\ (1\le s<p),\quad (0,1).
```

At $`(a,b)/p^2`$ with $`p\nmid b`$ the first family gives the entire congruence class of $`a`$ modulo $`p`$ among numerators. With $`b`$ a nonzero multiple of $`p`$ modulo $`p^2`$, the second family and $`(1,0)`$ do the same. This yields a centered numerator of absolute value at most $`(p-1)/2`$. If $`b=0`$ the last row vanishes. With heavy rows, the light multiplicity cap matters: take just the first family and $`(0,p)`$. Also $`p+1`$ heavy directions alone block every base point. These are denominator obstructions only.

**Step 13 [checks].** The [oracle](../oracle.py) replays 3,200 mixed carry coefficients, 617,652 digit cases at $`p=3`$ and 35,496 points on the two obstructing families. It also checks deletion span on 725 normalized products at $`p=3,5,7`$ having $`[F]=0`$ and multiplicity at most $`m-p`$. At least three directions then occur, and the three heaviest may be placed at prescribed distinct projective points by a linear change.
