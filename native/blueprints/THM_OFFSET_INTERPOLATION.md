# THM_OFFSET_INTERPOLATION

[THM_OFFSET_INTERPOLATION](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_OFFSET_INTERPOLANT].** Let $`p`$ be odd prime, $`m=2p-d`$ with $`d\ge2`$. Each of $`m`$ integral plane rows nonzero mod $`p`$ forbids $`p`$ or $`p+1`$ consecutive residues of its value mod $`p^2`$. Allow at most $`p-1`$ rows per direction mod $`p`$. Take the affine lines of the repeated residues of the longer intervals in the low digit plane, counted with multiplicity $`h(\ell)`$.

Suppose for some $`0\le q\le d-2`$ we can set aside $`q`$ distinct such lines, with

```math
\sum_{\ell\ \mathrm{remaining}}\binom{h(\ell)+1}{2}
  <\binom{d-q}{2}. \tag{1}
```

Then some grid point clears every test, with **no restrictions** on the translations. In particular even when every interval is enlarged and all lines are distinct, $`d(d-1)>2m`$ suffices.

**Step 2 [uses 1, THM_WITT_JETS].** The case $`m<p`$ follows since $`m(p+1)<p^2`$. Suppose $`m\ge p`$ and the grid is covered. Use [Jets](THM_WITT_JETS.md) Steps 2–5, writing $`X=x+p y`$ with two digit vectors. Let $`F`$ be the product of the $`m`$ leading linear forms in $`Y`$ after normalizing each as $`L_s=sY_1+Y_2`$ or $`L_\infty=Y_1`$. Brackets reduce modulo $`(Y_1^p,Y_2^p)`$. Let $`E_x`$ be the product of the $`L_s`$ of the extra lines through $`x`$ with multiplicities.

At each $`x`$ the high digit line cover forces $`[E_x F]=0`$ by leading degree. Hence $`[F]=0`$ if any $`x`$ avoids the extra lines. Otherwise $`d\ge3`$ since at $`d=2`$ (1) allows no extra lines and (6) is impossible. Some $`x`$ sees just one by averaging, since $`m<2p`$. Off the union of all extra lines in this one direction the average number through a point is still below two: every other line intersects each parallel once, and at least one unselected parallel exists by the cap. We obtain two independent linear annihilators of $`[F]`$. This again gives $`[F]=0`$ since its degree is below $`2p-2`$.

**Step 3 [uses 2, THM_WITT_PLANE].** In the same conventions put

```math
Z_s=[F/L_s],\qquad D_s=\mu_s Z_s,\qquad
S(x)=\sum_i u_i^{-1} C_i(x)Z_{s_i}
```

where $`\mu_s`$ is the row multiplicity, missing entries give zero, and $`u_iL_{s_i}+C_i(x)`$ is the high digit form of the first $`p`$ forbidden residues. Then

```math
E_x S(x)=0. \tag{2}
```

Indeed take the next degree of the high line product as in Jets Step 3, since terms using an extra constant contain $`[F]`$. Reduction by $`Y_i^p-Y_i`$ can drop degree only by multiples of $`p-1\ge2`$.

Use the $`d`$ coordinates of Jets Step 4. The $`D_s`$ span by [Plane](THM_WITT_PLANE.md) Steps 6–8. At finite $`s`$ write $`D_{s,a}=w_s(-s)^a`$ for $`0\le a<d`$. Only the final coordinate of $`D_\infty`$ can be nonzero. Thus at least $`d-1`$ finite $`w_s`$ are nonzero. Differentiation of $`F`$ gives

```math
\sum_{s\ne\infty} w_s s^i=0\quad(0\le i<d). \tag{3}
```

**Step 4 [uses 3].** If a direction is missing send it to infinity. Otherwise send a singleton there, possible since $`m<2p`$. Equivalently make this change before Step 2. Thus $`\mu_\infty\le1`$. Drop the extra line there from (1), if present, as we shall include $`Y_1`$ in every high test. Reduce $`q`$ accordingly if that line was set aside. For the remaining finite lines write

```math
x_2+s x_1=b.
```

Let $`K(x)`$ be the product of affine equations of the $`q`$ lines set aside, and $`Q(t)=\prod(t-s)`$ on those same lines.

By (1) there is a nonzero polynomial $`J(z,b)`$ of total degree $`\le d-q-2`$ vanishing at each remaining parameter $`(s,b)`$ to order at least $`h(\ell)`$. Indeed setting coefficients below that order to zero after translation imposes at most the indicated number of homogeneous linear constraints. Let $`c(z)b^j`$ be its highest term in $`b`$, so $`\deg c+j\le d-q-2`$.

**Step 5 [uses 2–4].** Take the homogeneous polynomial $`B_x`$ of degree $`d-1`$ in $`Y`$ given by

```math
B_x(1,-z)=J(z,x_2+z x_1).
```

It contains a factor $`Y_1`$ by degree. Where $`K(x)\ne0`$, each remaining line through $`x`$ gives divisibility by $`(z-s)^{h(\ell)}`$ in this substitution. Parallel distinct lines do not trigger together. Hence $`E_x\mid B_x`$ there, including if $`B_x=0`$. Thus by (2)

```math
K(x) B_x S(x)=0
```

pointwise in the low digit plane. The product in $`Y`$ is in degree $`2p-2`$ and gives a scalar by its top coefficient.

**Step 6 [uses 3–5, THM_WITT_JETS].** Write $`t=-x_2/x_1`$ in homogeneous expressions. Pair this identity with $`x_1^{p-2-q-j}W(t)`$ for arbitrary $`W`$ of degree $`\le p-2-q-j`$. By Jets Step 5 the function polynomial $`S`$ has degree at most $`p`$. Thus the coefficient at $`x_1^{p-1}x_2^{p-1}`$ comes only from leading terms and vanishes, since reduction by $`x_i^p-x_i`$ only drops degree.

Specifically $`K`$ contributes $`(-x_1)^q Q(t)`$ and the term from $`B_x(1,-z)`$ is $`x_1^j c(z)(z-t)^j`$. Multiplying $`D_s`$ by a high test of degree $`d-1`$ gives $`w_s`$ times its evaluation at $`(1,-s)`$ by the coordinate convention. Infinity contributes zero. Hence Jets Step 5's derivative pairing gives

```math
\sum_s w_s c(s)\int_0^s (s-t)^j Q(t) W(t)\,dt=0. \tag{4}
```

Indeed expand the polynomial in $`z`$ and use the pairing separately at each coefficient with test derivative the corresponding coefficient of $`c(z)(z-t)^j Q(t) W(t)`$. All these polynomials in $`t`$ have degree at most $`p-2`$, so use formal primitives with constant zero.

**Step 7 [uses 6].** The integral as a polynomial in $`s`$ has zero coefficients through degree $`j`$ and $`(j+1)`$st derivative $`j! Q(s) W(s)`$ by formal differentiation. With $`W=t^i`$, $`0\le i\le p-2-q-j`$, its degree is exactly $`j+1+q+i`$.

Together with $`1,s,\ldots,s^{q+j}`$ these polynomials span every polynomial of degree at most $`p-1`$. On the latter monomials the same zero sum with weights $`w_s c(s)`$ follows from (3) since $`\deg c+q+j<d`$. Thus interpolation gives $`w_s c(s)=0`$ at every finite point. This contradicts $`\deg c<d-1`$ and Step 3.

**Step 8 [uses 1].** For a count-only consequence put $`r=\lceil m^{1/3}\rceil`$ and set aside lines occurring more than $`r`$ times. Then $`q\le m/(r+1)`$ and the remaining sum in (1) is at most $`(r+1)m/2`$. Thus

```math
d>1+m/(r+1)+\sqrt{(r+1)m} \tag{5}
```

suffices. For any fixed $`\epsilon>0`$ this includes every $`m\le(2-\epsilon)p`$ for sufficiently large $`p`$. For **arbitrary real phases**, forbidding strictly smaller distances than $`(p+1)/(2p^2)`$ on that grid gives precisely such windows. No lift to a finer grid is needed.

**Step 9 [uses 1–3].** There is a stronger count-only conclusion, with no hypotheses on the offsets or their multiplicities. If

```math
\left\lfloor(d+1)^2/4\right\rfloor>2m \tag{6}
```

then the same grid guarantee holds. In particular it suffices that $`m\le 2p-4\sqrt p`$. The point is to use all coefficients in the two low variables, then separate the leading ones by a Cauchy matrix.

**Step 10 [uses 9].** Assume a covering and $`m\ge p`$, sending a missing or singleton direction to infinity as in Step 4. Choose an integer $`0\le R\le (d-2)/2`$ with $`(R+2)(d-1-R)>2m`$, by taking $`R=\lfloor (d-3)/2\rfloor`$. Here $`d\ge3`$ by (6). Seek a nonzero polynomial $`B(z,x)`$ of degree $`\le d-2-R`$ in $`z`$ and total degree $`\le R`$ in the low variables. Require for every finite extra line $`\ell`$ of direction $`s`$

```math
(z-s)^{h(\ell)}\mid B(z,x)\quad(x\in\ell).
```

This takes at most $`(R+1)h(\ell)`$ linear constraints by parametrizing the line and setting the relevant coefficients to zero. The variable count $`(d-1-R)\binom{R+2}2`$ exceeds $`(R+1)m`$. Write $`r\le R`$ for the actual low-variable degree of a solution, with leading part

```math
x_1^r\sum_{k=0}^r P_k(z)t^k,\qquad t=-x_2/x_1.
```

**Step 11 [uses 5–6,10].** For every $`0\le a\le r`$, $`0\le i\le p-2-r`$, use the high test $`z^a B(z,x)`$ in the convention of Step 5. Its homogenization has a $`Y_1`$ factor. As before it is divisible by $`E_x`$ at every $`x`$. Apply Step 6 with no set-aside factors and low multiplier $`x_1^{p-2-r} t^i`$. Writing $`n=i+a`$, obtain

```math
\sum_{k=0}^r \frac{M_{k,n}}{i+k+1}=0,\qquad
M_{k,n}=\sum_s w_s s^{n+k+1}P_k(s). \tag{7}
```

**Step 12 [uses 3,11].** Fix $`0\le n\le p-2`$. By (3) and $`\deg P_k\le d-2-r`$, $`M_{k,n}=0`$ if $`n+k\le r`$. This also holds if $`n+k\ge p-1`$ by reducing the exponent by $`p-1`$ (still positive and at most $`r`$). For every remaining $`k`$ we can use $`i=n+k-r`$ in (7), since $`0\le i\le p-2-r`$ and $`a=r-k`$. This supplies a square Cauchy matrix with distinct row and column parameters and no zero denominator since $`1\le i+k'+1\le p-1`$ for every $`0\le k'\le r`$. Hence all $`M_{k,n}`$ vanish. Equivalently, clearing denominators gives a polynomial of degree less than the number of rows vanishing at every row, then evaluation at the poles forces every numerator to vanish.

**Step 13 [uses 12].** For each $`k`$ the powers $`n+k+1`$ cover a complete set of residues modulo $`p-1`$. Interpolation on the nonzero field elements gives $`w_sP_k(s)=0`$ there. The same holds at zero by (3). Step 3 therefore forces every $`P_k=0`$, contradicting the definition of $`r`$. This proves Step 9.

**Step 14 [checks].** The replay checks 3,984 leading coefficients in Step 7 and the full ranks of 3,852 systems in Step 12 on 22,381 unknowns. Exact tests find points on 639 grids, including 608 with distinct parallel extra lines and 555 with repeated ones. At $`p=401`$, $`m=722`$, ninety lines of multiplicity eight and one of multiplicity two give an instance of (6) outside (1).
