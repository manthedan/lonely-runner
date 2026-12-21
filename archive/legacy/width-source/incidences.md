# High incidence of reduced fractions

Use $`\lesssim`$ for a loss $`H^{o(1)}`$ and $`\asymp_*`$ for upper and lower bounds of this type. All positive scales are polynomially bounded above and below in $`H\to\infty`$. Fixed power savings always refer to $`H`$.

## 1. A pair count

Take a set of $`n`$ points $`t`$ on the circle at mutual distance $`\gtrsim1/X`$. Consider approximations by reduced fractions

```math
\rho\asymp_*Q,\qquad \|t-a/\rho\|\lesssim U/X,
  \qquad U\gtrsim1,\quad P=Q U,\quad Z_*=\frac{Q P}X,
```

where $`P/X`$ saves a fixed power. Each point may use only a subset of these denominators. Let $`g(t,t')`$ be the number used in common. An individual denominator occurs at most once at a point, since its numerator class is unique.

For dyadic $`G\ge2`$, consider pairs

```math
G\le g(t,t')<2G.
```

If $`Z_*^2/Q`$ is smaller than $`G`$ by a fixed power, then for **each fixed** $`t`$ the number of such $`t'`$ is

```math
\lesssim U(Z_*/G)^3. \tag{1}
```

When the points themselves are all reduced fractions with the same denominator $`r\asymp_*Q`$, there are at most

```math
\lesssim (Z_*/G)^2 \tag{2}
```

such $`t'`$. Constants and subpower losses in the definitions can be taken uniformly over the points and the denominators.

For a pair under consideration take the lattice image of integer points $`(\rho,a,a')`$ under

```math
(\rho,a,a')\longmapsto
  \left(\frac{\rho}Q,\frac{X}{P}(\rho t-a),
  \frac{X}{P}(\rho t'-a')\right).
```

Choose representatives $`t,t'\in[0,1)`$ and take nearest integers in the shared approximations. Include zero. The resulting points have subpower size. If they span three dimensions, their number is at most a subpower times the inverse lattice covolume

```math
Q(P/X)^2=Z_*^2/Q.
```

Indeed take three independent points and count translates of their parallelepiped inside a subpower ball in each coset of their generated lattice. This is impossible. They span at least two dimensions since two distinct shared denominators give distinct reduced fractions at either point.

Triangulate in this plane with all the points as vertices. One triangle has area $`\lesssim1/G`$. Take differences from one vertex to the other two. The three minors show that there are integers $`i,j`$ with

```math
|i|,|j|\lesssim Z_*/G,\qquad
\|i t+j t'\|\lesssim (P/X)^2/G. \tag{3}
```

Indeed $`i,j`$ up to signs are the minors of the corresponding integer differences on the coordinate pairs $`(\rho,a'),(\rho,a)`$. Expanding the last minor of the image differences gives the claimed error. Neither coefficient vanishes. The projections onto both coordinate pairs have rank two on the plane, as seen from the two original shared denominators.

At fixed $`i,j`$ the number of possible $`t'`$ by spacing is

```math
\lesssim |j|+P^2/(X G)\lesssim U Z_*/G.
```

This proves (1). In the common denominator case $`t=a_0/r,\ t'=a_0'/r`$, the relation is exact modulo $`r`$ because $`r(P/X)^2/G`$ saves a fixed power. Thus at fixed $`i,j`$ there are at most $`(j,r)`$ choices of $`a_0'`$ modulo $`r`$. The divisor bound gives

```math
\sum_{1\le j\lesssim Z_*/G}(j,r)\lesssim Z_*/G.
```

Summing also over $`i`$ proves (2).

## 2. Assignments using few denominators

Use $`N=H^{\nu+o(1)}`$ with $`\nu>5/2`$ fixed. Take $`M=N/D_0`$ with $`D_0=H^{\omega+o(1)}`$, $`0\le\omega\le1`$. Set $`X=M H`$. Take

```math
K\lesssim H^2/D_0
```

points separated by $`\gtrsim1/X`$. Use as in §1 all reduced approximations with $`\rho\asymp Q`$, $`|t-a/\rho|\lesssim U/X`$ modulo one, where $`U\ge1,\ P=Q U\lesssim H^2`$. Denote the number of points at denominator $`\rho`$ by $`n_\rho(U)`$.

Suppose no subset of $`\gtrsim K`$ points can be assigned approximations in such a band with only $`\lesssim K^2/P^2`$ denominators, including after further subsequences. As in [Projected sampling §3](../one-grid/projected.md#3-the-two-inputs), we allow actual dyadic offset bands in the hypothesis, taking bounded offsets as a single band. Then after removing $`o(K)`$ points we have, for some fixed $`c>0`$,

```math
\sum_{\rho\asymp Q} n_\rho(U)^2\ll P^2 H^{-c} \tag{4}
```

on all these ranges.

To prove this, fix the actual dyadic bands first. There is a fixed small $`\gamma>0`$ such that any $`\lfloor H^\gamma K^2/P^2\rfloor`$ denominators in a band together use at most $`K H^{-\gamma}`$ points. Otherwise use $`\gamma\downarrow0`$ and assign just one fraction to each covered point on a violating sequence. The implied subpower ranges of the approximation lemma can be fixed in advance. At each band remove the points covered by one denominator of largest remaining occupancy and repeat up to $`\lfloor H^\gamma K^2/P^2\rfloor`$ times, stopping if all occupancies vanish. Do this successively over the logarithmically many pairs of scales. It costs $`o(K)`$ points and leaves every occupancy in its respective band bounded by

```math
P^2/(K H^\gamma).
```

Indeed the removed counts at the steps in one band are nonincreasing, and the bound also holds with no removal when the integer part is zero.

If no power saving in (4) is possible on the remaining points, a subsequence has a band with $`D`$ denominators, each carrying comparable numbers of points of size $`n`$, with

```math
D n^2\gtrsim P^2.
```

Thus $`D n\gtrsim K H^\gamma`$. Of the points incident to these denominators keep $`K'`$ points of comparable degree $`z`$ among just those denominators, giving

```math
K'z\asymp_*D n,\qquad z\gtrsim H^\gamma,\qquad
D\lesssim K'^2 z^2/P^2. \tag{5}
```

Spacing of distinct reduced fractions gives $`z\lesssim1+Z_*`$ so $`z\lesssim Z_*`$ and $`Z_*`$ grows by a fixed power.

Count ordered pairs of distinct shared denominators. Cauchy over the $`D^2`$ possible pairs gives

```math
\sum_{t,t'}g(t,t')(g(t,t')-1)
\gtrsim K'^2 z^4/D^2
\gtrsim P^4/K'^2. \tag{6}
```

Here $`g`$ counts common choices among the $`D`$ denominators on this band. Some dyadic $`G\ge2`$ accounting for this lower bound up to subpowers has

```math
G\gtrsim z^2/D\gtrsim P^2/K'^2.
```

In particular

```math
\frac{Z_*^2}{QG}\lesssim
  \frac{Q K^2}{X^2}\lesssim H^4/N^2
```

saves a fixed power. Apply (1) to this band and include the possible diagonal. By (6),

```math
P^4/K'^2\lesssim K' U Z_*^3/G
  \lesssim K' P^6/X^3.
```

But $`K'^3 P^2/X^3\lesssim H^7/N^3`$ saves a fixed power. This contradiction proves (4) for the actual bands. Summing the smaller actual offsets and using Cauchy gives (4) as stated.

## 3. High multiplicity on the input

Here take $`X=N`$ and choose $`D`$ distinct denominators $`r\asymp_*Q`$. About each of their reduced fractions $`a/r`$ take a window of radius $`U/N`$ up to a subpower factor. Keep $`U\gtrsim1`$ and $`P=QU`$, with $`P/N`$ saving a fixed power. Fix one denominator $`r`$ and count the reduced numerator classes $`a`$ whose window has a point covered by windows at least $`Z`$ times, where $`Z`$ grows as a fixed positive power. Let $`J`$ be their number times $`U`$. We have

```math
J\lesssim D P^2/(N Z). \tag{7}
```

Indeed at each other denominator $`r'`$ at most $`\lesssim Q^2 U/N`$ pairs of fractions can be at such distances. Their differences are nonzero modulo one. The unrestricted numerator difference map has cyclic image with equal fibers, and the proportion of nonzero elements within $`\lesssim U/N`$ of zero is $`\lesssim U/N`$. Sum over $`r'`$ and use that each counted numerator uses at least $`Z-1`$ other denominators.

If $`Z^2/D`$ exceeds $`1+Z_*^2/Q`$ by a fixed power, we also have

```math
J\lesssim U(D Z_*/Z^2)^2. \tag{8}
```

For proof let $`t`$ range over these $`J/U`$ fractions at $`r`$, taking as its set of denominators the witnesses of multiplicity at least $`Z`$ in its window. These give approximations within the allowed distance up to subpowers. By Cauchy on denominators the average number $`g(t,t')`$ in common is at least $`Z^2/D`$ over all ordered pairs including the diagonal. Some dyadic $`G\gtrsim Z^2/D`$ retains this first-moment lower bound up to subpowers. By (2),

```math
(J/U)^2 Z^2/D \lesssim (J/U)(Z_*/G)^2 G.
```

Rearranging gives (8).
