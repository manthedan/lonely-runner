# THM_WITT_STAR

[THM_WITT_STAR](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [OBJ_DIGIT_CARRY].** Let $`p\ge5`$ be prime. On the two-dimensional torus assume every integral row is nonzero modulo $`p^2`$, the heavy rows $`pw`$ have one projective direction $`W=w\bmod p`$, and the $`m\le 2p-1`$ light rows have multiplicities at most $`p-1`$ in each direction modulo $`p`$. If one light row has direction $`W`$, some point with denominator dividing $`p^2`$ clears every row at $`(p+1)/(2p^2)>1/(2p-1)`$. More generally, failure requires $`m=2p-1`$, with exactly the $`p`$ directions other than $`W`$ represented.

**Step 2 [1, THM_WITT_PLANE].** Assume failure. By [the plane theorem](THM_WITT_PLANE.md), $`m=2p-1`$. Change variables invertibly modulo $`p^2`$ so $`W=x`$. Write $`Y_1,Y_2`$ for the high digits. Normalize the light factors to $`Y_1`$ and $`rY_1+Y_2`$ for $`r\in\mathbb F_p`$, and let $`F`$ be their product. Let $`z_r`$ be the multiplicity of $`r`$ times the coefficient of $`(Y_1 Y_2)^{p-1}`$ in the product with one such factor removed, zero if absent.

By Steps 3–6 there, $`\sum_r z_r r^j=0`$ for $`0\le j\le p-2`$. Indeed $`j=0`$ comes from differentiating in $`Y_2`$, and the carry sum supported at $`x=0`$ has only $`x^{p-1}y`$ possible in degree $`p`$. Thus all $`z_r`$ coincide. They cannot all vanish since differentiation in $`Y_1`$ would then kill the remaining weighted deletion coefficient too. The full-span argument of Steps 7–8 there still applies with $`G=1`$, independently of the strict dimension comparison.

**Step 3 [2].** All $`p`$ finite slopes occur. Suppose $`W`$ occurs too. If any $`r`$ were repeated, its deletion would retain all $`p+1`$ directions, hence a factor $`Y_1^pY_2-Y_1Y_2^p`$, contradicting $`z_r\ne0`$. The resulting configuration has $`p-1`$ light rows along $`W`$ and a single row

```math
\lambda_r(r,1)+p(\alpha_r,\epsilon_r)
```

for each $`0\le r<p`$, with $`\lambda_r`$ a unit. Take arbitrary integral lifts throughout.

**Step 4 [3].** Write $`R=(p-1)/2`$, $`C(z)=\lfloor(z+R)/p\rfloor`$. At $`(a+p X,b+p Y)/p^2`$ with $`a\not\equiv0\bmod p`$ all heavy rows clear. The $`p-1`$ light rows in direction $`W`$ each forbid a single $`X`$ affine in $`b`$, of slope independent of $`a`$. For each remaining $`X`$, the $`p`$ singletons must forbid all $`Y`$. Thus

```math
r X+\lambda_r^{-1}\big(C(\lambda_r(a r+b))+\alpha_r a+\epsilon_r b\big)
```

over $`r`$ is a permutation modulo $`p`$. Its sum and sum of squares vanish.

**Step 5 [4].** Put $`D(z)=([z]_p-z^p)/p\bmod p`$, with $`[z]_p`$ centered. This is an odd function of $`z\bmod p`$, represented by an odd polynomial of degree at most $`p-2`$. The coefficient of $`z^{p-2}`$ is $`1/24`$. Indeed

```math
D(z+1)-D(z)=(z+1/2)^{p-1}-1-
  \sum_{j=1}^{p-1}(\tbinom pj/p)z^j
```

since the centered lift jumps at $`R`$. The coefficient of $`z^{p-3}`$ on the right is $`1/4-1/3`$, while on the left it is $`-2`$ times the required coefficient.

**Step 6 [4–5].** In $`C(z)=(z-z^p)/p-D(z)`$ the first part, summed with weights $`1/\lambda_r`$ at $`z=\lambda_r(ra+b)`$, agrees with a linear form in $`a,b`$ when $`a`$ is a unit. Indeed put $`Q(v)=(v-v^p)/p`$. Then $`Q(uv)=Q(u)v^p+uQ(v)`$, so pure terms $`Q(a),Q(b)`$ cancel by $`\sum r=\sum1=0`$. Mixed terms at $`a^j b^{p-j}`$ have factors $`\sum r^j`$ by Fermat, hence only $`a^{p-1}b=b`$ survives. Step 4 thus makes $`\sum_r D(\lambda_r(ra+b))/\lambda_r`$ linear on these inputs. The degree bound gives a polynomial identity by interpolation in $`p-1`$ values of $`a`$ and all $`b`$. Degree $`p-2`$ yields

```math
\sum_r r^j\lambda_r^{-2}=0\qquad (0\le j\le p-2).
```

The Vandermonde matrix has kernel exactly the constants. Hence all $`\lambda_r`$ agree up to sign modulo $`p`$. Changing row signs and applying a single scalar unit to both coordinates, we may now use $`\lambda_r=1`$ throughout.

**Step 7 [4,6].** Fix $`a\ne0\bmod p`$. Write $`f_r(b)=C(ar+b)+\alpha_r a+\epsilon_r b`$. In passing from $`b`$ to $`b+1`$ exactly the index $`r=(R-b)/a`$ has its carry increased. The permutation sum gives $`\sum_r\epsilon_r=-1`$. For $`U(b)=\sum_r r f_r(b)`$ this update gives

```math
U(b+1)-U(b)=(R-b)/a+\sum_r r\epsilon_r.
```

The function $`U`$ is periodic modulo $`p`$ since $`\sum r=0`$, and is quadratic with leading coefficient $`-1/(2a)`$ by the difference formula.

**Step 8 [4,7].** The sum of squares $`\sum_r(f_r(b)+rX)^2`$ is affine in $`X`$ with slope $`2U(b)`$ because $`\sum r^2=0`$. Whenever two of the $`p-1`$ affine blockers of $`X`$ in Step 4 meet, at least two $`X`$ values are unblocked. At such $`b`$ the sum of squares vanishes identically in $`X`$. Hence meetings occur over at most two $`b`$ values, and no lines coincide.

**Step 9 [8].** If exactly two slopes occurred, the two intercept sets would have difference set of size at most two. Each has size at most two, forcing $`p=5`$ and both sizes two. Two translates of the same two-element set would coincide, impossible over $`\mathbb F_5`$. If at least three slopes occur, any triple with distinct slopes must concur since a triangle would have three distinct meeting abscissas. Fixing such a triple and comparing any other line with two of the triple forces common concurrence. No two slopes then coincide.

Consequently the sum of squares vanishes at $`X=X(a)+Tb`$ for all $`b`$, where $`T`$ is independent of $`a`$. In the parallel case use the missing intercept at the common slope. In the concurrent case use the missing slope through the common point, invoking Step 8 at that point. The slopes are independent of $`a`$.

**Step 10 [7–9].** Put $`e_r=\epsilon_r+Tr`$, $`S=\sum e_r^2`$, $`Y_r(b)=C(ar+b)+rX(a)+\alpha_r a+e_r b`$. Then $`\sum e_r=-1`$ and $`\sum Y_r(b)^2=0`$ identically. For each $`r`$, take $`b=R-ar`$, $`c=a^{-1}\bmod p`$ and $`s=r-c`$ in $`\mathbb F_p`$. In two consecutive updates the vectors of increments are $`e+\mathbf1_r,e+\mathbf1_s`$, with distinct unit vectors. The second difference of half the sum of squares is therefore

```math
0=S+Y_s(b)-Y_r(b)+2 e_s.
```

**Step 11 [10].** With $`r,s`$ represented in $`[0,p)`$ one has $`C(ar+b)=0`$, $`C(as+b)=(1+a(s-r))/p`$. Write $`B_r=r+p(\alpha_r-r e_r)`$. Multiplying the identity of Step 10 by $`p`$ and using $`R+1\equiv-R\equiv1/2\bmod p`$ gives

```math
0\equiv 1+a(B_s-B_r)+p(S-cX(a))+p(e_r+e_s)/2\pmod{p^2}.
```

Thus for each nonzero $`c`$ there is $`D_c`$ independent of $`r`$ with

```math
B_r-B_{r-c}\equiv D_c+pc(e_r+e_{r-c})/2\pmod{p^2}.
```

Comparing $`c=2`$ with two successive uses of $`c=1`$ shows $`e_r-2e_{r-1}+e_{r-2}`$ is constant modulo $`p`$. Hence $`e_r`$ is quadratic or lower, with sum zero over $`\mathbb F_p`$ for $`p\ge5`$. This contradicts Step 10 and proves Step 1.

**Step 12 [sharpness at three].** For $`p=3`$ the six rows $`(0,1),(1,0),(1,1),(1,2),(1,3),(3,0)`$ have the configuration in Step 3. At each of the 81 denominator-nine points some numerator lies in $`\{0,\pm1\}\bmod9`$, as checked by the [oracle](../oracle.py). This is a grid obstruction only.

**Step 13 [checks].** The oracle also tests the leading coefficient for $`p=5,7,11,13,17,19`$, the two forms of the second difference in 11,304 cases, all 2,500 five-entry vectors of nonzero sum modulo five, and all 150 four-line systems over $`\mathbb F_5`$ whose meetings use at most two abscissas.
