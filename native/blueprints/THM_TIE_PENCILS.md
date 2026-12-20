# THM_TIE_PENCILS

[THM_TIE_PENCILS](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_TIE_PAIR].** Fix a prime $`p\ge5`$. Suppose $`2p+1`$ nonzero integral rows on a plane, generating $`\mathbb Z^2`$, have clearance below $`1/(2p)`$ and at most $`p+1`$ rows per projective direction modulo $`p`$, counting zero reductions in each direction. If any row is zero modulo $`p`$, then there is just one such row $`pw`$, and the other $`2p`$ rows use all $`p+1`$ directions. Call these light rows. There are at least two singleton directions. We derive additional integral conditions in Steps 7–12.

By [Double Prime Plane](THM_DOUBLE_PRIME_PLANE.md) Steps 1–4, whose argument for two or more heavy rows uses no indivisibility, only one heavy row remains. Use the same lift $`(y+\beta)/p`$, $`\beta\in\mathbb F_p^2`$, now with $`\|wy\|\ge1/(2p)`$. Each light row $`f`$ supplies the line

```math
f\beta=-\operatorname{nint}(fy)
```

unless $`fy`$ is half-integral but nonintegral, when it ties and supplies none. These lines cover the plane.

**Step 2 [uses 1].** Call two light rows linked when deleting their two linear factors from the homogeneous product of the light forms modulo $`p`$ leaves a nonzero coefficient of $`X^{p-1}Y^{p-1}`$. This depends only on their directions. Nonvanishing is invariant under linear coordinate changes since it means that the remaining product is nonzero modulo $`(X^p,Y^p)`$. Two such deletions are impossible in a cover, by reducing the affine product modulo $`X^p-X,Y^p-Y`$.

For linked $`f,g`$ independent over the reals,

```math
w=a f+b g,\qquad a,b\in\mathbb Z,\quad a\equiv b\bmod2.
```

Indeed the image under $`w`$ of the simultaneous ties $`fy=gy=1/2\bmod1`$ is a coset of a compact subgroup. No nontrivial such coset fits inside the forbidden arc of length $`1/p`$. Thus $`w`$ kills the simultaneous kernel, giving integral coefficients by the dual basis. The image of the ties is zero, giving equal parities.

**Step 3 [uses 2].** Let $`f`$ be nonparallel to $`w`$ over the reals, and use $`u`$ with $`fu=0,wu=1`$. Every row $`g`$ linked to $`f`$ satisfies $`|gu|\le1`$ by the integral coefficients, also true for real parallels. For

```math
y=tu,\qquad 1/(2p)<t<1/2
```

all these rows give lines through zero. If one repeated direction among them gives a duplicate, then all rows linked to that repeated direction likewise have $`|gu|\le1`$. Indeed none can tie in the given range, since deleting a duplicate and a tie contradicts Step 2. For $`|gu|>1`$ the interval $`(|gu|/(2p), |gu|/2)`$ contains a half-integer, by taking $`1/2`$ for $`|gu|<p`$ and by length otherwise.

**Step 4 [uses 2–3].** Suppose some direction is missing. Write the light factors up to units as $`X-sY`$. With multiplicities $`m_s\le p`$, put

```math
P(Z)=\prod_s(Z-s)^{m_s}=Z^p A(Z)+B(Z),\qquad \deg B<p.
```

As in [Prime Plane](THM_PRIME_PLANE.md) Step 5, by long division the tested coefficients are the divided differences of $`A`$ at the two slopes, using $`A'(s)`$ for equal slopes. For any repeated $`r`$ and any slope $`s`$ with an $`f`$ nonparallel to $`w`$, we must have $`A(r)=A(s)`$. Otherwise Step 3 first bounds all rows with value different from $`A(s)`$, then all with value different from $`A(r)`$. Thus all lines pass through zero, impossible given a missing direction.

**Step 5 [uses 4].** There are at least two repeated slopes by the cap and the total $`2p`$. At most one slope has only rows parallel to $`w`$ over the reals. Thus all values of $`A`$ agree at a value $`c`$ except possibly one singleton slope $`s_0`$. Taking polynomial parts in $`P'/Z^p`$ gives

```math
A'(Z)=\sum_s m_s\frac{A(Z)-A(s)}{Z-s}.
```

If $`A(s_0)\ne c`$, then at each repeated $`r`$ one has $`(1-m_r)A'(r)=(c-A(s_0))/(r-s_0)\ne0`$. Hence each repeated slope has size two at most. Otherwise Step 3 in that same slope gives at least two duplicate deletions there, impossible. The total is then at most $`2p-1`$.

If all values agree, comparing simple poles in $`(A-c)'/(A-c)=P'/P`$ shows that $`A-c`$ has order congruent to $`m_s`$ modulo $`p`$ at each $`s`$. The order is positive even at multiplicity $`p`$, so these orders sum to at least $`2p`$, exceeding the degree $`p`$. This proves the full-direction assertion.

**Step 6 [uses 2,5].** Each singleton $`f`$ is linked to every row in a repeated direction. Indeed after deleting such a pair we retain exactly $`p`$ directions, so after sending the missing direction to infinity the remaining homogeneous product is $`(X^p-XY^{p-1})G`$, where $`G`$ has degree $`p-2`$ with nonzero leading coefficient in $`X`$. This also proves linkage of the two members of any direction of size two. Every pair of rows from different directions is linearly independent over the reals.

**Step 7 [uses 6].** Fix a singleton $`f`$ nonparallel to $`w`$. There is at least one by the total count. For two members $`g,h`$ of one repeated direction, orient them so that

```math
w=a f+b g=c f+d h,\qquad b,d>0.
```

Set $`l=\gcd(b,d,a-c)`$ and $`(A,B,D)=(b,d,c-a)/l`$. Thus

```math
D f=A g-B h,\qquad p\mid D,\quad p\nmid AB
```

by primitivity and the different directions. We claim $`D`$ is odd and $`A+B\le p`$. In particular $`g,h`$ are independent over the reals and their signed convex hull contains every such $`f`$.

**Step 8 [uses 7].** Choose $`fy=n+1/2`$ with $`n`$ integral. As a function of $`t=wy`$, the rows $`g,h`$ give the same line through zero if respectively $`t`$ lies in open intervals of radii $`b/2,d/2`$ centered at

```math
a(n+1/2)+p b j,\qquad c(n+1/2)+p d k,\qquad j,k\in\mathbb Z.
```

Indeed their nearest integers are then $`pj,pk`$. At a permitted $`t`$ this duplicate deletion together with the tie of $`f`$ is impossible.

As $`n,j,k`$ vary, differences of the centers in the second minus first order fill

```math
pl\,\big(D/(2p)+\mathbb Z\big)
```

since $`\gcd(D/p,A,B)=1`$. If $`D`$ is even, zero difference is attainable. If $`D`$ is odd and $`A+B>p`$, difference $`pl/2`$ is attainable. In either case an overlap has length at least $`1/2`$, longer than any forbidden arc in $`t`$. This proves the claim. Any singleton parallel to $`w`$ instead satisfies $`w=2a f`$ with integral $`a`$ by Step 2.

**Step 9 [uses 6–8].** Now assume $`w=2W`$ with $`W`$ nonzero modulo two, writing $`\alpha=W\bmod2`$. Every singleton is odd, meaning nonzero modulo two. Indeed if a singleton $`f=2F`$ occurs it is nonparallel to $`w`$. For any odd repeated row $`g`$, Step 2 gives $`w=a f+b g`$ with $`b`$ even, hence $`a`$ even. Thus $`g`$ has parity $`\alpha`$. Each other nonparallel singleton belongs modulo two to the span of any repeated pair by Step 7. A parallel singleton also has parity $`\alpha`$. This contradicts generation modulo two.

**Step 10 [uses 9].** Suppose a singleton $`f`$ has parity $`\sigma\ne\alpha`$. Then **all** light rows are odd. Indeed an even repeated $`g`$ forces $`a,b`$ even in $`w=a f+b g`$, giving $`\alpha=\sigma`$. In each repeated direction no two rows $`g,h`$ can have the same parity. Otherwise their common parity must be $`\sigma`$ by Step 7. Then

```math
\det(f,g)\mid\det(f,w),\qquad
\det(f,h)\mid\det(f,w),
```

and all three determinants have exactly one factor of two. Hence in $`Df=A g-Bh`$ both $`A,B`$ are odd, contradicting odd $`D`$. Each repeated direction therefore has size two or three.

**Step 11 [uses 10].** For each nonzero parity $`\sigma\ne\alpha`$ there are at most $`(p+3)/2`$ rows of that parity in this case. Take $`y=u/4`$ with $`u`$ nonzero modulo two and perpendicular to $`\sigma`$, so the heavy test clears. In coordinates $`z=4\beta+u`$ modulo $`p`$, rows of parity $`\sigma`$ either tie or give lines through zero. All other light rows give lines $`v z=\pm1`$. Fix any $`z\ne0`$. In the direction annihilating $`z`$ at most one row has parity $`\sigma`$. Choose the higher bits of $`u`$ to tie it if present. Then $`z`$ and $`-z`$ must be covered by two different rows of the other parities.

Thus the product $`P=\prod_v(1-(vz)^2)`$ over these other light rows vanishes doubly at all nonzero inputs and equals one at zero. Its degree is at least $`3p-3`$. Otherwise, writing $`z=(X,Y)`$ and reducing gives

```math
P=(1-X^{p-1})(1-Y^{p-1})+(X^p-X)U+(Y^p-Y)V
```

with $`U,V`$ of degree $`\le2p-4`$. Differentiate in $`X`$. The derivative of $`P`$ vanishes everywhere including zero. Hence $`U`$ represents $`X^{p-2}(1-Y^{p-1})`$, impossible by uniqueness of reduced representatives. This proves the count.

**Step 12 [uses 6,10–11].** If further $`p\nmid w`$, every repeated direction has size three. Indeed a double direction forces $`w`$ to lie in it modulo $`p`$ by Steps 2,6 and real independence from Step 8. Thus there is at most one double, and there are evenly many since the total excess above singletons is $`p-1`$. Consequently $`(p-1)/2`$ directions use all three parity vectors each, and of the $`(p+3)/2`$ singletons all but at most four have parity $`\alpha`$. Moreover $`w`$ can be parallel over the reals to at most one light singleton. These are necessary conditions, without any assumption on ordinary clearance of smaller lists.
