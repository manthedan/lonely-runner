# THM_WITT_JETS

[THM_WITT_JETS](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [OBJ_CARRY_JETS].** Let $`p`$ be an odd prime. For $`m\le2p-2`$ integral rows $`v_i`$ on $`(\mathbb Z/p^2)^2`$ nonzero modulo $`p`$, take at most $`p-1`$ rows per direction modulo $`p`$. Row $`i`$ forbids any $`p`$ consecutive residues of $`v_i X`$, enlarged to $`p+1`$ consecutive residues on at most $`p-1`$ rows. Put $`d=2p-m`$.

If every $`X`$ is forbidden, some direction contains at least $`2d-1`$ enlarged rows. In fact the extra residue of each enlarged row specifies a line on the low digit plane by reduction modulo $`p`$. Some direction has at least $`d`$ distinct such lines of which at least $`d-1`$ occur twice or more. Consequently failure requires $`3d\le p+1`$.

**Step 2 [1, THM_WITT_RANK].** Suppose there is a cover. For $`X=x+p y`$ with $`x,y`$ digit vectors the first $`p`$ forbidden residues of each row give one line

```math
L_i(y)+C_i(x)=0,\qquad L_i(Y)=v_iY\bmod p.
```

Here translate those residues to $`[-(p-1)/2,(p-1)/2]`$ by an integer shift and take $`C_i`$ as in [Rank](THM_WITT_RANK.md) Step 3. Each extra residue contributes one more parallel line in $`y`$ precisely along its specified low line. Some $`x`$ avoids all low lines by their count. Hence $`m\ge p`$, and in $`R=\mathbb F_p[Y_1,Y_2]/(Y_1^p,Y_2^p)`$ the product $`F=\prod L_i`$ has zero class. All polynomial divisions below precede passage to $`R`$.

**Step 3 [2].** By a coordinate change arrange that every low line has leading form $`L_s(x)=s x_1+x_2`$ up to scale for some finite $`s\in\mathbb F_p`$. Denote the remaining direction $`Y_1`$ by $`\infty`$. For each finite $`s`$ let $`t_s`$ count distinct low lines there and $`h_s`$ those occurring at least twice. Write $`P`$ for the product of the distinct affine low equations. Write $`P_s`$ for the same product omitting the $`t_s-h_s`$ singleton lines of slope $`s`$.

Put $`Z_i=[F/L_i]`$, $`S(x)=\sum_i C_i(x) Z_i`$ in $`R_{m-1}`$. Pointwise

```math
P(x) S(x)=0,\qquad P_s(x)L_s(Y) S(x)=0. \tag{1}
```

Indeed outside $`P=0`$ the next degree of the line product vanishes as in Rank Step 3. Where $`P_s\ne0`$ there can be at most one extra line, of slope $`s`$ by parallelism. Multiplication by that line still gives zero next degree; the extra constant multiplies $`[F]=0`$.

**Step 4 [2–3, THM_WITT_PLANE].** Write $`L_i=u_i L_s`$ and $`D_s=\sum_{i\text{ at }s} u_i Z_i`$, including $`\infty`$. Use coordinates indexed by $`a=0,\ldots,d-1`$ on $`R_{m-1}`$ in monomials $`Y_1^{m-p+a}Y_2^{p-1-a}`$. Then

```math
sD_{s,a}+D_{s,a+1}=0,\qquad D_{\infty,a}=0\qquad (0\le a<d-1)
```

by $`L_s D_s=0`$ for each direction. The $`D_s`$ span $`R_{m-1}`$ by [Plane](THM_WITT_PLANE.md) Steps 6–8 since each nonzero multiplicity is a unit. Each multiplicity is at most $`m-p=p-d`$ there.

**Step 5 [3–4].** By Rank Step 4 the function polynomial $`S`$ has degree at most $`p`$, its degree-$`p`$ part $`S_p`$ having coefficient $`(-1)^j\sum_{s\ne\infty}s^jD_s/j`$ at $`x_1^j x_2^{p-j}`$ for $`1\le j<p`$. Use the monomial pairing into $`x_1^{p-1}x_2^{p-1}`$ in $`\mathbb F_p[x_1,x_2]/(x_1^p,x_2^p)`$. For every polynomial $`H`$ of degree $`\le p`$ put $`H_p=[z^p]H`$ and define

```math
\Lambda(H)=\sum_{s\ne\infty}D_s H(s)+D_\infty H_p
  =-\langle S_p,x_1^{p-2}H'(-x_2/x_1)\rangle. \tag{2}
```

The two endpoint identities follow by differentiating $`[F]=0`$ as in Plane Step 6.

**Step 6 [3,5].** For $`j\ge0`$ use $`H^{[j]}(s)=[w^j]H(s+w)`$. We claim unique vectors $`B_{s,j}\in R_{m-1}`$ give

```math
\Lambda(H)=\sum_{s\ne\infty}\sum_{j=1}^{t_s}B_{s,j}H^{[j]}(s),
  \qquad L_s B_{s,j}=0\quad(j>h_s). \tag{3}
```

Indeed (1) implies the leading homogeneous product of $`P`$ with $`S_p`$ vanishes in the truncated $`x`$ ring. Reducing by $`x_i^p-x_i`$ can only lower degree. Thus (2) vanishes if $`H'`$ is divisible by $`\prod_s (z-s)^{t_s}`$, since its homogenization there is divisible by the leading part of $`P`$.

The functionals displayed in (3) are independent because they prescribe the jets of $`H'`$ up to invertible factors, $`H'`$ ranges over all polynomials of degree at most $`p-2`$, and $`\sum t_s\le p-1`$. Use the polynomial Chinese remainder theorem. This proves existence and uniqueness. Applying the same argument to $`L_s\Lambda`$ using $`P_s`$ now proves the annihilation in (3).

**Step 7 [4–6].** Extend $`B_{s,j}`$ by zero for $`j>t_s`$. For each $`0\le a<d-1`$ and $`\deg Q\le p-1`$ we have

```math
0=\Lambda_a(z Q)+\Lambda_{a+1}(Q)
  =\sum_{s,j}\big[B_{s,j,a}Q^{[j-1]}(s)
  +(sB_{s,j,a}+B_{s,j,a+1})Q^{[j]}(s)\big].
```

These sums use at most $`t_s`$ different jets of $`Q`$ at $`s`$ if $`h_s<t_s`$ by (3). Otherwise at a represented slope they use at most $`t_s+1`$. In total this costs at most the number of enlarged rows, since each repeated line costs at least two rows. Thus interpolation gives

```math
B_{s,1,a}=0,\qquad B_{s,j+1,a}=-sB_{s,j,a}-B_{s,j,a+1}\quad(j\ge1).
```

Hence $`B_{s,j,a}=0`$ if $`j+a<d`$, by induction. Also $`B_{s,j+1,0}=0`$ for $`j>h_s`$ by (3). By Step 4 and interpolation on all $`p+1`$ projective points the functional $`\Lambda_0`$ is nonzero. It follows that some $`s`$ has $`t_s\ge d,\ h_s\ge d-1`$, proving Step 1.


**Step 8 [application, uses 1].** On the continuous two-torus take $`m\le2p-2`$ rows nonzero modulo $`p`$, at most two per direction modulo $`p`$. Allow also one more row $`p^s w`$, $`s\ge2`$, with $`w`$ nonzero modulo $`p`$. For **arbitrary real phases** a point of denominator dividing $`p^{s+2}`$ simultaneously clears all $`m+1`$ tests at $`1/(2p-1)`$. This is a finite grid assertion. When the additional row is absent, denominator $`p^3`$ suffices.

**Step 9 [8].** Write $`\delta=1/(2p-1)`$ and try

```math
t=(X+\xi/p^s)/p^2
```

with $`\xi`$ uniform modulo $`p^s`$ and $`X`$ modulo $`p^2`$, both two-dimensional. The additional row tests $`w\xi/p^2`$ plus its phase, so at most $`p+1`$ of its $`p^2`$ residues fail. Each other row $`v_i`$ now forbids $`p`$ or $`p+1`$ consecutive values at $`v_i X`$ since $`2p^2\delta=p+p/(2p-1)`$. The enlargement event occupies an interval of length $`p/(2p-1)`$ modulo one in $`v_i\xi/p^s`$, translated by the phase times $`p^2`$ and a fixed offset. Indeed an open interval of this length plus $`p`$ contains $`p+1`$ integers precisely when its first and last interior integers can be spaced by $`p`$.

**Step 10 [8–9].** Suppose $`p\ge5`$. Before conditioning each enlargement has probability at most

```math
A=\lceil p^3/(2p-1)\rceil/p^2
```

by uniformity, decomposing the $`p^s`$ mesh into translates of the $`p^2`$ mesh. Condition on clearing the additional row. For $`v_i`$ independent of $`w`$ modulo $`p`$ this has no effect since the pair is invertible modulo $`p^s`$. For the at most two other rows bound by division by the conditioning probability. Thus the expected number of enlargements is at most

```math
A\left(2p-2+2\frac{p+1}{p^2-p-1}\right)<p.
```

At five use $`A=14/25`$. At $`p\ge7`$ use $`A\le p/(2p-1)+1/p^2`$, so $`p-(2p-2)A>1/2-12/49`$ and the last contribution is at most $`2(7/13+1/49)8/41`$. Choose at most $`p-1`$ enlargements and apply Step 1. Without the additional row use $`s=1`$, since $`(2p-2)\lceil p^2/(2p-1)\rceil/p=p-1/p`$.

**Step 11 [at three].** At $`p=3`$, any four tests with the cap two clear on $`X\bmod9`$ even with all four enlarged. Pad shorter lists preserving the cap. Choose two rows independent modulo three as coordinates and translate so both forbid $`0,1,2,3`$. Normalize signs of the remaining rows so their first nonzero entry modulo three is one. Enumerate their lifts and arbitrary four-consecutive intervals, discarding directions violating the cap. The exact [oracle](../oracle.py) verifies in all cases that some $`X`$ remains. Thus Step 9 works at every allowed $`\xi`$.

**Step 12 [checks].** The replay tests all 91,854 lifts in Step 11, 948 carry coefficients in (2), 84 confluent interpolation matrices of size $`p-1`$ in Step 6, and 288 shifted phases in 36 two-level systems with one additional row in Step 9.
