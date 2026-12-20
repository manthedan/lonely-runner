# THM_AFFINE_RANK

[THM_AFFINE_RANK](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_OFFSET_INTERPOLANT, OBJ_AFFINE_MARGIN].** Put $`L=\lceil\sqrt p\rceil`$ for an odd prime $`p`$. Let $`m`$ integral rows in arbitrary dimension be nonzero modulo $`p`$, of joint rank $`r`$ there, with at most $`p-1`$ in each projective direction. Each forbids $`p`$ or $`p+1`$ consecutive residues of its value modulo $`p^2`$, with arbitrary individual translates. If

```math
m-r\le 2p-24L, \tag{1}
```

then they do not cover the grid. Equivalently, arbitrary real phases admit simultaneous clearance $`(p+1)/(2p^2)`$ at denominator dividing $`p^2`$, since open forbidden windows of that diameter attain either residue count with any translate. In particular the condition applies to connected subtori of codimension at most $`2p-24L`$ under the same nonvanishing and multiplicity hypotheses on the intrinsic coordinate characters, which generate their character lattice.

**Step 2 [plane with exclusions, uses THM_OFFSET_INTERPOLATION].** Take $`b`$ such rows on a plane with maximum multiplicity $`t`$ modulo $`p`$. Write $`X=x+py`$ in digits. Let $`Q(x)`$ be any nonzero polynomial of degree $`q`$ over $`\mathbb F_p`$. We claim there is a witness with $`Q(x)\ne0`$ provided

```math
q+t\le p-5L,\qquad q+b\le2p-20L. \tag{2}
```

Suppose otherwise. With $`F,E_x,S`$ as in [Offsets](THM_OFFSET_INTERPOLATION.md) Steps 2–3, $`E_x[F]=0`$ at each $`x`$ with $`Q(x)\ne0`$.

**Step 3 [uses 2].** For each direction at least $`5Lp`$ choices of $`x`$ avoid both the polynomial zero set and every extra line of this direction, by the polynomial zero bound applied to their product. Indeed a nonzero polynomial of total degree $`D`$ vanishes at most $`Dp`$ times by counting fibers of its leading coefficient in one variable. Since $`\sum_x\deg E_x\le bp`$, among those choices some $`E_x`$ has degree $`\le L`$.

The selected products have no common factor, since all split and each direction is avoided somewhere. All their homogeneous multiples of degree $`L`$ annihilate $`[F]`$. Their span contains two coprime forms over the algebraic closure: take a nonzero member and avoid its finitely many roots by a generic combination. Their degree-$`(2L-1)`$ multiples span all forms there since the two spaces have dimension $`L`$ each and zero intersection. Hence $`[F]=0`$ by the perfect pairing into degree $`2p-2`$, as $`b+2L-1\le2p-2`$. In particular $`b\ge p`$.

**Step 4 [uses 3, THM_OFFSET_INTERPOLATION].** Put $`d=2p-b`$. Send a missing or singleton direction to infinity as in Offsets, transporting $`Q`$ too. Set $`R=2L`$. As in Offsets Step 10 take a nonzero high test $`B(z,x)`$ with the same divisibilities, of low degree $`r_0\le R`$ and $`z`$-degree at most $`d-2-R-q`$. This is possible since $`(d-1-R-q)(R+2)>2b`$ by (2). Use the same leading coefficients $`P_k(z)`$ as there. In the chart $`u=-x_2/x_1`$ write the leading part of $`Q`$ as $`x_1^q \sum_{j=0}^h c_j u^j`$, $`h\le q`$, $`c_h\ne0`$.

**Step 5 [uses 4, THM_OFFSET_INTERPOLATION].** Apply Offsets Step 11 with high test $`z^a B(z,x)`$, now multiplying by $`Q(x)`$ to get zero everywhere and using low test $`x_1^{p-2-r_0-q}u^i`$. For $`0\le a\le r_0+q`$ and $`0\le i\le p-2-r_0-q`$ this gives

```math
\sum_{k=0}^{r_0}\sum_{j=0}^h
  \frac{c_j M_{k,i+a+j}}{i+j+k+1}=0,\qquad
M_{k,n}=\sum_s w_s s^{n+k+1}P_k(s).
```

By Offsets (3) the moments vanish for $`n+k\le r_0+q`$ and, reducing the exponent, for $`n+k\ge p-1`$ with $`0\le n\le p-2`$. Induct on $`n`$ in this range. For each remaining $`k`$ use

```math
i=n+k-r_0-q,\qquad a=r_0+q-k-h.
```

These are allowed. All terms for $`j<h`$ have vanished. The same Cauchy inversion as in Offsets Step 12 gives every remaining $`M_{k,n}=0`$. Its Step 13 now contradicts the nonzero leading part. This proves Step 2.

**Step 6 [inductive assertion, uses THM_WITT_RANK].** Adjoin $`k`$ heavy tests, each forbidding one value of a nonzero linear form on the low digits. Let $`r`$ now be joint rank and $`e`$ heavy rank modulo $`p`$, $`t`$ the largest light multiplicity (zero for an empty list). We prove feasibility by induction on $`r`$ under

```math
m+k-r\le2p-24L,\qquad k-e+t\le p-8L. \tag{3}
```

As in [Rank](THM_WITT_RANK.md) Step 2 restrict to $`r`$ columns preserving all reductions' dependencies. Recall that $`s`$ nonconstant affine forms of rank $`u`$ can be made nonzero if $`s-u\le p-2`$, by prescribing independent uniform nonzero basis values. At rank zero there is nothing to prove. At rank one choose a low value avoiding all heavy and extra conditions ($`k+t<p`$), then avoid all $`t<p`$ forbidden high values.

**Step 7 [uses 6].** Suppose every two-dimensional subspace of forms contains $`b`$ light rows with $`b+k-e<p-8L`$. Choose the direction of an actual heavy row if possible, else a light row, as first coordinate modulo $`p^2`$. If $`t_0`$ lights lie along it, avoid all parallel heavy conditions and all their light extra lines in this low digit. There are at most $`k-e+1+t_0<p`$ forbidden values. Fix its high digit so all parallel lights now constant are cleared, possible since $`t_0<p`$. Every remaining parallel light becomes a single heavy condition, since its other coefficients are divisible by $`p`$ and the extra digit has been avoided.

At least one test disappears and the rank is $`r-1`$. The new heavy excess is at most $`k-e+t_0`$ since an original heavy if present was removed while projected heavy rank drops by one. Projected light multiplicities are at most $`b-t_0`$ for the corresponding original planes. Thus (3) holds for the smaller problem.

**Step 8 [uses 6].** Otherwise choose a plane with $`b+k-e\ge p-8L`$, as the first two coordinates. Write $`a`$ for the rank of the outside parts of the heavy forms, so $`e-2\le a\le e`$. Choose a basis of these parts, completed to outside rank $`r-2`$ using lights. The number of outside lights left over is

```math
M=m-b-(r-2-a)\le 2p-24L+2-b-(k-a)\le p-16L+2.
```

Prescribe the chosen $`r-2`$ low outputs independently uniformly, avoiding the forbidden value for a heavy and any extra for a light. Thus the outside low coordinates are affine in the two inside ones. Each of the other $`k-a`$ heavy tests becoming constant after substitution fails with probability at most $`1/(p-1)`$ as its value depends nontrivially on some prescribed output. Likewise each of the $`M`$ other outside lights whose low output becomes constant has probability at most $`1/(p-1)`$ of triggering its extra. Condition on no constant heavy failure. The expected number of these constant extra triggers is at most

```math
M/(p-1-k+a)\le M/(8L-3)<L.
```

Fix a choice with at most $`L`$.

**Step 9 [uses 8].** Nonconstant extra triggers among those $`M`$ tests give at most $`p`$ affine lines with repetitions on the inside low plane. There is a nonzero polynomial of degree at most $`2L`$ vanishing wherever $`8L`$ or more trigger. First include a linear factor per line of multiplicity at least $`4L`$, costing $`\le p/(4L)`$. In the remaining family every such point accounts for at least $`8L\cdot4L`$ ordered pairs on different lines, out of $`\le p^2`$ in total, since distinct lines meet at most once. A nonzero polynomial of degree $`\le L`$ vanishes on all these points by linear interpolation.

**Step 10 [uses 2,8–9].** Include also as factors the at most $`k-a`$ nonconstant heavy exclusions. This gives a nonzero $`Q`$ with $`q\le k-a+2L`$. Then

```math
q+t\le p-6L+2,\qquad q+b\le 2p-22L+2
```

by (3) and $`M\ge0`$. After substitution the $`b`$ inside lights remain affine tests on the plane with unchanged linear parts modulo $`p`$, since their outside coefficients are multiples of $`p`$.

Apply Step 2. All heavy tests and inside lights are now cleared. On the free outside high digits the remaining tests are ordinary affine nonvanishings. They have rank at least $`r-2-a`$, with excess at most $`M+9L\le p-2`$ by Steps 8–9. Step 6 finishes the induction.

**Step 11 [uses 6–10].** Return to (1), without heavy conditions. If $`t\le p-8L`$, use (3). Otherwise take a direction with $`t`$ lights as first coordinate, fixing its low value to avoid the $`\le p-1`$ extra triggers there. Prescribe low outputs of an outside basis of $`r-1`$ lights avoiding extras, independently uniformly. Of the remaining $`M=m-t-(r-1)< p-16L+1`$ outside lights, each extra triggers with probability at most $`1/(p-1)`$ since the outside part is nonzero. Thus a choice avoids all. Fix the first high digit to clear the $`t<p`$ parallel lights, which depend on outside coordinates only through low digits. Step 6 solves the other high tests with excess $`M`$. This proves Step 1.

**Step 12 [checks].** The replay tests 21,080 weighted Cauchy systems with 53,064 unknowns. It finds explicit witnesses for 200 translated systems at ranks 2, 3, 6 and 10, with 84,217 rows and exclusion factors in total, including 45 nonconstant plane exclusions and 60 higher-rank systems with heavy tests.
