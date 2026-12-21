# A rational shift with one prescribed column

[Main results and proof index](README.md)

This is a version of the [shift lemma for polynomial data](../marked-pairs/shifts.md#2-statement)
on a primitive incidence fiber. Use the observation conventions of
[pair incidence](../pair-incidence/README.md#1-presentations-and-observations).
In each factor take horizontal dimension $`d\ge1`$, linear dimension
$`D=d+1`$, and $`r\ge0`$ extra affine offsets. The full real space of a point is
$`E\oplus\mathbb R^r`$ with $`E=\mathbb R^D`$. An ordinary frame has the form

```math
M=\begin{pmatrix}K&W\\0&I_r\end{pmatrix},\qquad K\in\mathrm{SL}_D(\mathbb R).
```

Let $`e\in E`$ be the vertical unit vector. The observable coefficient $`u`$
is a polynomial map in physical coordinates with the
[coefficient periods](../nil-marks/coefficients.md#1-the-coefficient-group-and-its-lattice).
At principal level $`m`$, in frame coordinates these are right periods
$`\Lambda(m)`$ with logarithm coefficients integral multiples of $`mL`$
in the adapted rational bases. We use invariant probability in each
coefficient fiber, independently given the ordinary observations. The
coefficient group may be trivial.

## 1. Statement

At most one factor is primary, in which case prescribe a primitive extended
column with given layer $`k_0`$. If nonzero take $`k_0=l e_1`$ in layer
coordinates. Take a fixed level $`m`$, divisible by $`l`$ when applicable. Use the
unweighted incidence at a fixed nonzero real position $`y`$ and original
coordinate residue $`\eta`$ at level $`m`$. This is a probability measure on
the fiber there. Other factors retain their ordinary and coefficient laws.
We may equally allow no primary factor with this prescription kept in an
unobserved independent factor.

For an increasing sequence of primes $`p\nmid m`$, use a level $`mp^B`$
with $`B`$ sufficiently large and fixed in terms of the degree bound. In a
primary factor fix any finer residue $`\eta_p`$ of the primitive column
lifting $`\eta`$. In the case $`k_0=0`$, require its horizontal index nonzero
modulo $`p`$. Take an integral row $`\alpha=(L_0,0,T)`$ in each factor, with
$`\alpha\eta_p=0\bmod p`$ in the primary factor. On each fine observation
apply the map

```math
(M,u)\longmapsto(M C_s,u),\qquad
C_s=I+(s m/p)e\alpha,\qquad 0\le s<p,
```

retaining the physical point in the primary factor and taking the result at
level $`m`$. Use the same $`s`$ in the product.

For any fixed bounded continuous old-level test $`F`$, write $`F_s`$ for the
resulting test on the finer space. Pass to a subsequence of primes as follows.

* If $`L_0\ne0\bmod p`$ throughout in a factor, remove that factor. For a
  primary factor still retain $`y,\eta`$ and the restriction of $`u`$ to
  the line of $`y`$ at level $`m`$.
* Otherwise take $`L_0=0\bmod p`$ throughout there. Pass to a subsequence on
  which each fixed integral $`k`$ has $`Tk=0\bmod p`$ eventually always or
  eventually never. Keep the saturated sublattice of eventual solutions,
  with the corresponding offsets and the coefficient restricted to these
  variables together with the linear variables. In a primary factor it
  contains $`e_1`$ when $`k_0=l e_1`$. One can retain this as first basis
  vector. Always retain the primary position and residue.

Let $`P F`$ be conditional expectation onto these data in the original
old-level law. Use its pullback on the finer level. Then

```math
\left\|\frac1p\sum_{s=0}^{p-1}F_s-PF\right\|_2\to0. \tag{1}
```

The norm is in the reference law conditional on $`y,\eta_p`$ when a primary
factor is present. The choices of the subsequence and projection need
only use the rows. The same conclusion holds after integrating the squared
norm over positions in a bounded window with a fixed test there.

## 2. The fine observation

The map to the old level only uses the row modulo $`p`$ and is well defined
from every sufficiently fine indicated level. Indeed frame conjugation
loses at most two powers of $`p`$ and monomial substitution at most the
degree, as in the [ordinary shift setup with coefficients](../marked-pairs/shifts.md#1-the-coefficient-space).
We may use $`B=2A+4`$ for a common degree bound $`A\ge1`$, permitting the
first of two shifts to leave the intermediate level $`mp^{A+2}`$ for
a relative shift. A change of row by $`p`$ times an integral row annihilating
$`e`$ gives the same old map.

Write $`q`$ for the integral column in the fine frame. The column
$`C_s^{-1}q`$ remains integral, is unchanged modulo $`m`$, and is primitive
since the action is invertible away from $`p`$ and the horizontal and layer
indices are unchanged. At intermediate levels its residue is determined
by the initially prescribed one. The ordinary measure in each resulting
incidence fiber is the invariant probability by left equivariance and
[transitivity on primitive incidences](../progressions/incidence.md#2-a-primitive-incidence-and-its-congruence-orbit).
That transitivity and the stabilizer lifting there also hold at $`D=2`$
on layer zero, using the elementary shear stabilizer. The coefficient law
still projects to invariant probability since its finer right period group
is contained in the target period group. Each shifted old marginal is
therefore exactly the given old measure. In particular we can use
$`L^2`$ approximations on that measure. Each projected test $`PF`$ is fixed
by the shifts for all sufficiently large $`p`$, since they preserve the
line restriction or act as the identity on the retained variables.

We explain the orientation in a comparison of two different shifts in a
primary factor. Take the first shift as reference on the intermediate level
and write $`h`$ for the nonzero difference of the two parameters. In
a first old chart, let $`c`$ be the integral coordinate of the prescribed
point. The intermediate frame is the old one times $`\gamma`$, where
$`\gamma`$ varies in the old integral principal group with
$`\gamma^{-1}c`$ prescribed modulo the intermediate level. Its reduction
modulo $`p`$ is uniform among the frame group elements carrying the
prescribed intermediate residue to $`c`$. This follows from the stabilizer
lifting just cited and the Chinese remainder theorem, or by uniform
counting on the finite cover before conditioning on the finer column.
Write $`q=\gamma^{-1}c`$ afresh.

For the relative shift we can choose the row representative with
$`\alpha q=0`$ **over the integers**. Indeed, let $`g`$ be the gcd of the
horizontal and layer entries of $`q`$. Then $`p\nmid g`$, and $`g`$ divides
$`\alpha q/p`$. Subtract $`p`$ times a row vanishing on $`e`$ and pairing to
$`\alpha q/p`$ with $`q`$. This operation is valid for each orientation
individually and has no effect on the old comparison. Thus in the first old
chart the relative change is

```math
C=I+(h m/p)v\ell,\qquad v=\gamma e,\qquad
\ell=\alpha\gamma^{-1},\qquad Cc=c. \tag{2}
```

If only offset entries survive and the horizontal part is zero we may
take the row supported just on the omitted offsets. This already gives
$`\alpha q=0`$.

Suppose $`L_0\ne0\bmod p`$. Then $`\ell`$ is uniform modulo $`p`$ on the set

```math
\{\ell:\ell c=0,\ \ell|_E\ne0\}. \tag{3}
```

Indeed for layer zero the horizontal condition on $`q`$ forces $`d\ge2`$ in
this case. In the stabilizer of $`c`$ the quotient special linear block
acts transitively on nonzero covectors of the quotient, and the free offset
columns give uniform layer entries. For $`k_0=l e_1`$ the linear block is
unrestricted, and the first offset is forced by the column equation.
Thus the linear covector is uniform nonzero, the free entries uniform, and
$`\ell c=0`$ determines the remaining entry. In both cases the excluded
zero-linear subset of the annihilator of $`c`$ has proportion $`O(1/p)`$.

## 3. A nonzero horizontal shift in the primary factor

Work in the primary factor at fixed $`y,\eta`$. Write $`K_a`$ for the subgroup
of the coefficient group whose logarithm has degrees at least $`a`$ and
vanishes along the line of $`y`$. As in [the line calculation](../nil-incidence/proof.md#1-restriction-to-a-line)
this gives a central torus at each degree $`a`$ after factoring out
$`K_{a+1}`$, with periods on the homogeneous terms given by the integral
polynomials vanishing at $`c`$, scaled by $`mL`$ in frame coordinates.
Descend from the largest degree and take a fixed nonzero character on such
a torus. Use compact old frame charts with fixed column index $`c`$ and fixed
frequency index. It suffices to show the unequal-shift correlations of
each such bounded Fourier mode tend to zero uniformly.

In the first chart use an integral basis with first column $`c`$, including
the layer coordinates in this basis change for the polynomial test. The
functional defining the character in one nontrivial multiplicity direction
is integral on homogeneous integral polynomials vanishing at $`c`$, using the
scaled convention. Extend by zero on the pure first-coordinate monomial.
Write $`Q(\xi)`$ for its value on $`(\xi X)^a`$ for a variable row $`\xi`$
and column $`X`$. This is a nonzero homogeneous integral polynomial with no
pure first power.

Use the [period test](../marked-pairs/shifts.md#3-testing-a-period-on-the-coefficient-fiber)
on these two observations. For a period $`\lambda`$ in degree $`a`$, the
difference of its logarithm after substitution of $`C^{-1}`$ and before
substitution vanishes at $`c`$ by (2). Hence its image is central modulo
$`K_{a+1}`$, since every bracket has larger degree and still vanishes at
$`c`$. This holds for **every** monomial in degree $`a`$. The character on
each such difference must be trivial for the correlation to survive.
Indeed the common law of the two coefficient tests is given by Haar
measure modulo the intersection of their period groups, since the finer
periods lie in both. Right multiplication by the transformed period
preserves this law on the quotient by $`K_{a+1}`$, normalizing both
period groups there by centrality of their difference. It fixes the
second test and acts on the first by the indicated character.
Thus the necessary condition is integrality of every coefficient of

```math
Q\big(\xi-(h m/p)(\xi v)\ell\big)-Q(\xi). \tag{4}
```

Write $`\xi=(\xi_1,\xi')`$. Let $`\xi_1^{a-k}Q_k(\xi')`$ be the component
of largest degree $`k\ge1`$ in $`\xi'`$. Since $`\ell_1=0`$ exactly, multiplying
(4) by $`p^k`$ and reducing modulo $`p`$ requires

```math
(\xi v)^k\xi_1^{a-k}Q_k(\ell')=0\bmod p.
```

The vector $`v`$ is nonzero modulo $`p`$. A fixed nonzero integral polynomial
$`Q_k`$ is nonzero at all but $`O(1/p)`$ of the choices in (3), for large
$`p`$, by the elementary polynomial zero bound. This proves the required
correlation estimate, uniformly in the allowed fine residues and rows.

Fourier approximation and descent now leave just the coefficient
restriction to the designated line. Conditional on every ordinary
orientation this restriction has the same law, with the period group of
one-variable polynomials, by primitivity. It is common to both shifts
because the physical column is fixed. Products of tests of that restriction
and tests of ordinary data suffice by $`L^2`$ approximation. After subtracting
the conditional mean given this restriction, the ordinary correlations
vanish by [the incidence calculation](shifts.md#4-cancellation-on-the-incidence-fiber)
and its [affine extension](affine.md#4-active-factors-and-shifts).
For the nonzero layer the required offset is determined at a fixed
enlarged level by the position and residue, and the horizontal unit acts
on the remaining variables by the ordinary shift there. For this ordinary calculation one may first lift to level $`ml`$,
partition by the finitely many compatible column residues there, and use
a representative of the row divisible by $`l`$ entrywise. This preserves the
column residue modulo $`ml`$ and gives the same old map. The additional
residue is independent of the old fiber by stabilizer lifting, so the
old centered mean remains zero in this calculation.
This proves (1) in this case.

## 4. Pure offset shifts and products

For pure offset shifts in the primary factor, the proof of
[the shift lemma for omitted offsets](../marked-pairs/shifts.md#5-units-only-on-omitted-offsets)
continues to work, with one elementary exception in its final ordinary
step. Here are details. In retained and omitted layer coordinates take
the row supported on the omitted coordinates. It is unchanged by
$`\gamma^{-1}`$ and eventually pairs nontrivially modulo $`p`$ with every
fixed nonzero integral vector on those coordinates. In each lower central
layer take the ideal of logarithms vanishing on the retained variables
and quotient by the corresponding ideal in the next lower central layer.
The difference of logarithms of a period and its transform at the present
layer belongs to the first ideal and is central in this quotient, so the
period test (4) applies to any nonzero character of that ideal's torus.
Use the original chart variables and extend the index by zero off the
omitted-variable monomials. Each monomial of $`Q`$ uses an omitted variable.
For its highest degree $`k`$ in these variables, with component $`Q_k`$, the
part of omitted degree $`k-1`$ of (4) is

```math
-\frac{hm}{p}(\xi v)\partial_\ell Q_k(\xi).
```

Some coefficient of the derivative is eventually nonzero modulo $`p`$ by
the defining property of the omitted variables, and $`v`$ is a nonzero
linear vector. Thus this correlation is zero for all sufficiently large
$`p`$. On descent only the restricted coefficients and the ordinary extra
offsets remain.

Given the retained data, the omitted ordinary offsets are uniform on the
free offset tori as they do not enter the column. A nonconstant mode at
a fixed matrix frequency $`V`$ gains the phase

```math
\exp(2\pi i s v^T V T^T/p),\qquad
V T^T\ne0\bmod p
```

eventually. With a nonzero primary layer, $`v`$ is uniform nonzero in $`E`$
modulo $`p`$. With a zero layer and $`d\ge2`$, it is uniform outside the
column line. In either case the mean phase for a nonzero $`s`$ tends to
zero uniformly by character orthogonality and the negligible excluded
set. In the zero layer with $`d=1`$ the vector $`v`$ is uniform on an affine
line avoiding zero, as in [the affine calculation](affine.md#4-active-factors-and-shifts).
The phase numerator is then uniform or a nonzero constant, so averaging
over $`s`$ still gives a term tending to zero in $`L^2`$. In this last case
we need only the estimate on the average.

For all other factors use the unconditioned [shift lemma](../marked-pairs/shifts.md#2-statement).
On products of bounded modes write each as the sum of its projection
and a centered term. Each projected factor is unchanged under all the
shifts for large $`p`$. Whenever a nonprimary centered factor is present
its unequal-shift correlation vanishes uniformly on the dense classes in
that proof. The other factors have bounded correlations and the reference
factors are independent, giving (1) by squaring the norm. If only the
primary factor is centered, use (1) there with the other projected
factors fixed. Approximation by finite products and contraction of the
norms finish (1). The argument applies at each fixed $`y`$ and old residue,
and integration over a bounded window follows by bounded convergence.

## 5. Uniform form

Suppose at least one row is nonzero modulo $`p`$. The projection above
then drops at least one factor or one offset. Call a projection of this
type a proper projection, allowing every fixed integral change of offset
basis that retains the primary layer. For any fixed bounded continuous
$`F`$ supported on a bounded position window, the following quantity tends
to zero:

```math
\sup_{\eta_p,\ (\alpha_i)}
\inf_{\text{proper }P}
  \left\|\frac1p\sum_s F_s-PF\right\|_2.
```

Use the indicated norm at fixed fine residue integrated over positions.
Otherwise a counterexample sequence would admit the subsequence giving
(1) for a single proper projection. Thus the projection may be selected
separately at every entry of a table of rows indexed by the fine residue.
The resulting squared error, averaged over all its residues, still tends
to zero. No bound on the number of projections as $`p`$ grows is asserted.
