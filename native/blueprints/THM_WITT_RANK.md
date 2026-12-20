# THM_WITT_RANK

[THM_WITT_RANK](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_AFFINE_DIGITS].** Let $`p`$ be an odd prime. For $`X`$ in $`(\mathbb Z/p^2)^D`$ take any $`m`$ light tests $`v_iX+c_i`$ and $`k`$ heavy tests $`p(w_jX+d_j)`$ with integral coefficients and arbitrary integral shifts, every $`v_i,w_j`$ nonzero modulo $`p`$. Write $`r`$ for the joint rank of the $`v_i,w_j`$ modulo $`p`$ and $`e`$ for the rank of the $`w_j`$ there. Assume

```math
m+k-r\le 2p-3,\qquad k-e\le p-2,\qquad
\text{at most }p-1\text{ light rows in any projective direction modulo }p.
\tag{1}
```

Then there exists $`X`$ making the absolute centered representative modulo $`p^2`$ of **every** test at least $`(p+1)/2`$. The light cap can be dropped if there are no heavy tests and the light shifts are all zero. We use empty rank zero. No generation hypothesis is made.

**Step 2 [greedy].** A list of $`s`$ nonconstant affine forms of rank $`u`$ over $`\mathbb F_p`$ with $`s-u\le p-2`$ can be made simultaneously nonzero. Set the outputs at a basis to independent uniform nonzero values. Each further form has nonzero linear part, so costs probability at most $`1/(p-1)`$ by conditioning on all but one basis value.

Use digits $`X=x+py`$, taking representatives for $`x`$ from $`0`$ through $`p-1`$. The heavy conditions are $`w_j x+d_j\ne0`$ over the field. At fixed $`x`$, the light conditions in $`y`$ are also affine nonvanishings, with linear parts $`L_i=v_i\bmod p`$. One may first reduce $`D`$ to $`r`$ by restricting to independent columns, preserving all ranks, dependencies and nonzero directions modulo $`p`$.

**Step 3 [uses 2, THM_WITT_PLANE].** First let $`r=2`$ and impose the light cap. Suppose there is no witness. For each $`x`$ avoiding the heavy lines, the forbidden light lines cover in $`y`$. Some such $`x`$ exists by Step 2, so $`m\ge p`$ and $`m+k\le2p-1`$. In $`R=\mathbb F_p[Y_1,Y_2]/(Y_1^p,Y_2^p)`$ put $`F=\prod_i L_i,\ Z_i=[F/L_i]`$, taking each quotient before reduction. By [Witt Plane](THM_WITT_PLANE.md) Steps 2–3 we obtain

```math
[F]=0,\qquad S(x)=\sum_i C_i(x) Z_i=0,\qquad
C_i(x)=(z_i-[z_i]_p)/p\bmod p,\quad z_i=v_i x+c_i,
```

where $`[z_i]_p`$ denotes the centered integer representative. These are the homogeneous top and next degrees of the line product. By Steps 7–8 there the $`Z_i`$ span the full degree $`m-1`$ piece of dimension $`2p-m`$.

**Step 4 [uses 3].** The reduced polynomial of $`C_i(x)`$ has degree at most $`p`$. Its mixed terms of degree $`p`$ are unchanged by $`c_i`$. Indeed $`(z_i-z_i^p)/p`$ has the same degree-$`p`$ mixed terms, and the remaining function $`([z_i]_p^p-[z_i]_p)/p`$ is univariate in $`z_i`$ over the field. Hence by Witt Plane Steps 5–6 the degree-$`p`$ coefficient vectors of $`S`$ have span of dimension $`2p-m`$. Concretely the mixed coefficients are nonzero multiples of $`\sum_i a_i^j b_i^{p-j}Z_i`$ for $`0<j<p`$, with $`L_i=a_iY_1+b_iY_2`$. The endpoint sums vanish by differentiating $`[F]`$. Interpolation on the projective line recovers the deletion classes, since light multiplicities are units.

**Step 5 [uses 4].** Multiply $`S(x)`$ by $`\prod_j(w_jx+d_j)`$, giving the zero function. Thus every scalar projection of its original degree-$`p`$ part $`S_p`$ lies in the kernel of multiplication by $`\prod_j w_j x`$ in the truncated ring in $`x`$ from degree $`p`$ to degree $`p+k`$. This kernel has dimension $`k`$, since $`k\le p-1`$. Indeed for $`k\le p-2`$ the dual map by monomial pairing into top degree $`2p-2`$ is ordinary injective multiplication from degree $`p-2-k`$ to degree $`p-2`$. At $`k=p-1`$ the target is zero. This bounds the coefficient span in Step 4 by $`k`$, contradicting $`2p-m>k`$. Thus Step 1 holds at rank two. Ranks zero and one follow from Step 2, using the cap.

**Step 6 [uses 2–5].** Induct on $`r\ge3`$ in the capped case. Suppose a rank-two subspace of forms contains $`b\ge p+1`$ light rows, or $`b=p`$ light rows and at least one heavy direction. Use coordinates adapted to that space modulo $`p`$, by an invertible change modulo $`p^2`$, and write the two inside coordinates first. Call the remaining ones outside. Let $`a`$ be the rank of the outside parts of all heavy rows. Then

```math
b+k-a\le 2p-1,
```

since $`r\le2+a+(m-b)`$. For a basis of the outside heavy parts, prescribe the corresponding $`a`$ heavy outputs $`w_jx+d_j`$ to be nonzero constants. This makes the outside low digits affine functions of the inside ones, setting any remaining free low digits to zero. Of the other $`k-a\le p-1`$ heavy forms at most $`p-2`$ can become constant in the two inside variables. Indeed if equality $`k-a=p-1`$ holds then $`b=p`$ and the heavy direction inside the plane stays nonconstant. The prescribed constants can ensure all these are nonzero by Step 2's independent choice argument, since each affected constant uses some prescribed value with nonzero coefficient. This last fact holds because the original heavy rows were nonzero.

The $`b`$ inside lights depend on outside coordinates only through $`p`$ times their low digits. After substitution these are therefore ordinary affine light tests of the same reductions. Apply Steps 3–5 on the plane with the retained heavy constraints to solve them. For the other $`m-b`$ light rows solve for the outside high digits by Step 2. Their outside rank is at least $`r-2-a`$, and

```math
(m-b)-(r-2-a)\le 2p-1-b-(k-a)\le p-2.
```

**Step 7 [uses 2,6].** Now every rank-two subspace contains at most $`p`$ light rows, strictly fewer if a heavy direction is also present. Choose a projective direction $`u`$ occurring among the heavy rows if any, and otherwise among the light rows. Write $`t`$ for the number of light rows along $`u`$. If heavy rows occur and $`k-e+t\ge p-1`$, first solve all heavy conditions on $`x`$ by Step 2. Then choose $`uy`$ meeting all $`t\le p-1`$ light requirements in that direction. Outside this direction the remaining light forms restricted to the free high digits have rank at least $`r-e`$ and no zero row. Since

```math
m-t-(r-e)\le 2p-3-(k-e+t)\le p-2,
```

Step 2 finishes.

**Step 8 [uses 7].** Otherwise take the direction $`u`$ as first coordinate, lifting it to an actual chosen row, using an invertible coordinate change modulo $`p^2`$. Fix the low digit there to clear all parallel heavy forms. There are at most $`p-1`$ by $`k-e\le p-2`$. Next fix its high digit to clear all parallel lights which become constant, possible by $`t\le p-1`$. Any other light along $`u`$ is now a heavy condition in the remaining variables. Indeed its remaining coefficients are multiples of $`p`$, so it forbids one value of a nonzero linear form over the field, regardless of the constant shift. All other forms stay of the same type.

The rank is now $`r-1`$, and at least one row disappeared, namely the chosen one. Projected light multiplicities are at most $`p-t`$ by Step 7. They are at most $`p-1`$ even if $`t=0`$, since in this case $`u`$ was chosen heavy. With heavy rows originally, their projected rank before adding converted rows is $`e-1`$, and at least one heavy disappeared. Thus the new heavy excess is at most $`k-e+t\le p-2`$. Without heavy rows originally, at most $`t-1\le p-2`$ new ones occur.

These are all the inductive hypotheses, proving (1).

**Step 9 [uncapped homogeneous case].** If at least $`p`$ light rows lie in a single direction, use $`x=0`$ and any nonzero high value there. This solves the whole class. The remaining rows in the free high variables have excess at most $`(m-p)-(r-1)\le p-2`$, so Step 2 applies. In particular, in the coordinates of any connected torus of codimension at most $`2p-3`$ with no coordinate character divisible by $`p`$, one gets the clearance $`(p+1)/(2p^2)`$ at a point of denominator dividing $`p^2`$. Its coordinate characters generate by injectivity, hence span modulo $`p`$.

**Step 10 [sharpness].** All three numerical bounds in (1) are individually necessary for such a universal implication. For the heavy excess use all $`p+1`$ homogeneous heavy directions on a plane. For the light cap use $`(1,pj)`$ for $`0\le j<p`$ with one heavy row $`p(0,1)`$, as in Witt Plane Step 12. For the total excess, including under the light cap, write $`R=(p-1)/2`$ and use the $`2p`$ light tests

```math
X_a-pj-R\quad(a=1,2,\ 1\le j<p),\qquad
X_1+X_2-R,\quad X_1+X_2-p-R.
```

The first tests force both coordinates into $`[0,p-1]`$. The last two forbid their entire sum range. For the uncapped homogeneous case use the $`2p`$ light rows of Witt Plane Step 12. In every example one can increase rank while preserving the excesses by adjoining independent coordinates.

The exact replay [verify_witt_rank](../oracle.py) uses 1,924 affine examples at maximum total excess, 1,045 with parallel heavy and light rows, and tests the three obstructions at five primes.

**Step 11 [arbitrary real shifts, uses 1–8].** The capped result has a real phase version. For any offsets $`\theta_i,\psi_j\in\mathbb T`$, simultaneously

```math
\left\|\frac{v_iX}{p^2}+\theta_i\right\|\ge\frac1{2p},\qquad
  \left\|\frac{w_jX}{p}+\psi_j\right\|\ge\frac1{2p}.
```

Indeed round $`p^2\theta_i`$ and $`p\psi_j`$ separately to nearest integers. The light centered distance loses at most $`1/(2p^2)`$ and heavy distance at most $`1/(2p)`$ from at least $`1/p`$. On a single digit with arbitrary real shifts the same $`1/(2p)`$ conclusion holds by Step 2 whenever the excess over rank modulo $`p`$ is $`\le p-2`$. Each nonzero form then has at most one forbidden residue by strictness.

**Step 12 [sharp precision, uses 11].** Take $`n`$ nonzero integral rows $`a_i`$ in any dimension, of joint rank $`r`$ modulo $`p`$, and arbitrary real phases $`\theta_i`$. Assume

```math
n-r\le 2p-3,\qquad
\text{each rational direction contains at most }p-1\text{ rows}.
```

Define $`s`$ to be the largest $`p`$-adic valuation of a row or a nonzero wedge $`a_i\wedge a_j`$, taking the minimum valuation of the entries in each such array. Then there is $`x`$ of denominator dividing $`p^{s+2}`$ with

```math
\|a_i x+\theta_i\|\ge 1/(2p)\quad\text{for every }i.
```

In particular this applies on any connected subtorus of codimension $`\le 2p-3`$ with no zero coordinate and the same cap on rational directions, since in intrinsic torus coordinates the character rows generate.

**Step 13 [uses 12].** Induct on $`s`$. If some light direction contains $`t\ge p`$ rows, retain these and the $`k`$ rows vanishing modulo $`p`$. Put the direction along the first axis by integral elementary column operations and permutations. These preserve all array valuations. Divide all columns except the first by $`p`$ on the retained list. The new list has at most $`2p-2`$ rows, since the $`n-t-k`$ discarded rows number at least $`r-1`$. Its rank modulo $`p`$ is at least one. Every nonzero wedge drops in valuation by at least one, as each minor uses a divided column. The list has rational rank at least two by the rational cap. Every row valuation is therefore bounded by a new wedge valuation, so $`s`$ has dropped.

Apply induction and divide the resulting point's coordinates other than the first by $`p`$, keeping the bound on the original denominator. One may add any digit $`y/p`$ with $`y_1=0`$, preserving all retained rows. On this digit space the other rows are nonzero of rank $`r-1`$ and excess $`n-k-t-(r-1)\le p-2`$. Step 11 solves them.

**Step 14 [uses 13].** Otherwise, if $`k\ge p-1`$, solve just those $`k`$ rows by induction after dividing all their coefficients by $`p`$. Here $`k\le n-r\le2p-3`$ and $`s`$ decreases. Divide the resulting point by $`p`$, then adjust by $`y/p`$ in all coordinates. The remaining rows have rank $`r`$ modulo $`p`$ with excess $`n-k-r\le p-2`$.

It remains to treat $`k\le p-2`$ with all light multiplicities below $`p`$. First solve the rows divisible by $`p^2`$ by Step 11 one digit at a time. For exact valuation $`j\ge2`$ add a vector divided by $`p^{j+1}`$, starting at the highest valuation and descending. These shifts preserve all earlier outputs, and at any stage at most $`p-2`$ tests need attention. Next apply the two-digit part of Step 11 to all other rows, using their phases at the current point. Their joint rank in (1) is at least $`r`$, and the second inequality follows from $`k\le p-2`$. Adding this shift of denominator dividing $`p^2`$ completes the induction.

**Step 15 [sharpness and checks].** The exponent $`s+2`$ is optimal even for zero phases and lists generating $`\mathbb Z^2`$. For any $`s\ge0`$ use

```math
(1,p^s j)\quad(0\le j<p),\qquad (0,p^s),\quad (0,1),
```

omitting the last row if $`s=0`$. These satisfy Step 12 with the indicated $`s`$. At denominator $`p^{s+1}`$ the first vertical test forces $`p^s x_2`$ to be nonzero modulo one, thus of order $`p`$. The first $`p`$ tests now force $`x_1`$ to be a midpoint of two consecutive multiples of $`1/p`$, impossible at odd denominator.

The replay [verify_witt_precision](../oracle.py) tests the obstruction and the upper grid at 36 prime and exponent pairs, and checks translated witnesses in 119 systems, 50 at $`s=2`$.
