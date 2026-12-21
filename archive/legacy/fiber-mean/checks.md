# Verification of the inequalities

[Main results and proof index](README.md)

Use the notation and data of [the comparison proof](proof.md). Both scripts read the two integer tables without optimization software. Their conclusions use the tables exactly as supplied.

## 1. Integer and quadratic comparisons

[The first script](check_prices.py) starts with inequality (8). For each row and each bit value form twice the difference between the two sides times the positive row denominator. Test directly up to 65 in both $`x,y`$, skipping total zero. Where $`x\ge65`$ or $`y\ge65`$ the indicator of total two vanishes. At fixed $`y<65`$ use forward differences of orders zero to three in $`x`$ at $`65`$ and similarly for $`x<65`$ with $`y`$ variable. With both variables at least $`65`$ take all mixed differences of orders zero to three in each at $`(65,65)`$. All tested coefficients are nonnegative. These are the coefficients in the Newton expansion in binomials of the respective increments, so the inequalities follow for all remaining integers.

The script verifies the signs, coverage and determinant conditions for the price vectors. The expected inequality is checked on the polygon of [§1 of the proof](proof.md#1-price-vectors). The tested abscissas are the two endpoints of the $`u`$ interval and the possible switch point at $`5/9+i/40`$. For each use both endpoints of the $`\tau`$ interval. The smallest margin before subtracting $`3/2000`$ is $`1927/1280000`$.

For (5) take the left side minus the right side. On $`H+L=S`$ split at $`H=S-R,1`$. Test also the two coordinate rays from $`(0,S),(S,0)`$ and the two rays from $`(1,R)`$ with one coordinate increasing. These cover the required boundaries since $`S\le1+R`$ and the two omitted segments ending at $`(1,R)`$ have affine dependence on the varying coordinate. On a segment or ray reconstruct the polynomial from three values and test its maximum at endpoints and a possible interior critical point. On the piece above both switches solve the two linear stationary equations as well. The largest excess is $`-49661/8000000`$.

## 2. Local polynomial comparisons

[The second script](check_local.py) proves the last comparison required for (7). Use boxes in $`(p,r,m)`$, splitting initially at $`p=3/4`$ and checking the two formulas for $`\min(p,r)`$ whenever both can apply. At $`p=r`$ they agree. Each price vector is used on the full range $`(m-1)\in[i/40,(i+1)/40]`$ indicated by its first integer. The check takes the strongest required comparison over all price vectors in that range.

For the two endpoints $`A=0`$ and $`A=r\min(p,r)`$, both sides for a fixed integer row are polynomials of degree at most three in each variable. We use Bernstein coefficients of degree three separately in each variable. In one variable on $`[a,b]`$ the four entries of $`x`$ are $`((3-j)a+jb)/3`$ for $`0\le j\le3`$. The entries for $`x^2`$ are

```math
a^2,\quad (a^2+2ab)/3,\quad (2ab+b^2)/3,\quad b^2,
```

and the entries for $`x^3`$ are $`a^{3-j}b^j`$. These formulas follow by expanding against $`\binom{3}{j} t^j(1-t)^{3-j}`$ with $`x=(1-t)a+tb`$. For products across variables take the products of the corresponding entries. The resulting 64 basis functions are nonnegative and sum to one.

All box endpoints are stored as integers in units of $`1/D_0`$ for $`D_0=40\cdot2^{14}`$. In the code $`D`$ denotes this scale. The moment vector and price polynomial entries are multiplied by $`54D_0^3`$, a common scale since the total degrees are at most three and a factor $`1/2`$ can occur. The functions in the script use $`r,m,d`$ as the linear entries above times $`3D_0`$, their square entries times $`3D_0^2`$, and their cube entries times $`D_0^3`$. The same scaling applies to $`p`$. For example $`H=4p^2-3p`$ on the high branch, and $`Hz`$ uses only products between distinct variables after expanding $`z=r+d`$.

At each endpoint of $`A`$ and each of the 64 entries, subtract the largest required price value from the value for the given integer row, including the subtraction of $`m^3`$. The script clears the price denominator $`10^5`$ and the row denominator. Take the two minima across entries, one at each endpoint. A row passing at both endpoints suffices on the whole box. One may stop evaluating a row when both minima are already negative.

If no single row suffices, use two rows with minima $`(a,-b)`$ and $`(-c,d)`$ where all four numbers are positive. A common nonnegative combination works when $`ad\ge bc`$. This is unchanged by the separate positive row denominators. The script keeps the best ratios $`a/b`$ and $`d/c`$ encountered. Thus the combination works at both endpoints, hence throughout the allowed interval by linearity in $`A`$. The interpolation parameter can depend on the point of the box.

Begin with $`0\le r\le3/2`$ and discard boxes strictly above $`p+r=3/2`$. A box not yet certified is bisected in a longest coordinate, using an integer mesh point. If subdivision reaches the size limit without a proof the script raises an assertion. The ten bands of $`d`$ use respectively 585, 273, 180, 166, 191, 160, 117, 85, 126 and 47 accepted boxes.
