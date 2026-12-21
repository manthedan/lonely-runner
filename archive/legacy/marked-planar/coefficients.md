# Conditioning on polynomial data

[Main results and proof index](README.md)

The [affine theorem](affine.md) still holds with all the polynomial
coefficient observations of [pair incidence](../pair-incidence/README.md#1-presentations-and-observations)
in either of the following cases.

1. All coefficient groups have only degree one.
2. The planar height satisfies $`H\ge N^{1+\delta}`$ for a fixed $`\delta>0`$.

In the second case the degrees can be arbitrary fixed positive integers,
including nonabelian nilmanifold observations with the indicated
hypotheses. In the model of two independent phases there is **no** height
condition for this extension. We give the proof here.

## 1. Reference identities

Let $`\mathcal Z`$ denote the ordinary and coefficient observations at all
levels. Use the same affine prescriptions, shifted sparse list and election
in a bounded-row containing list as before. We will use in both scalar and
torus models the unweighted identity

```math
\mathbb E[Y_q\mid\mathcal Z]=\mu_1\mu_2/q^2. \tag{1}
```

In the scalar model apply the [conditional pair proof with polynomial marks](../marked-pairs/pairs.md),
using the following planar inputs instead of its high-pair estimates.
The [planar moment argument](../planar-moments/mixed.md#3-unmarked-conditional-second-moments)
already verifies the unmarked formula, the scaled pair means and
uniform integrability, the sparse factorial tails and the additional
lattice-window bound. These hold for all fixed scales, arbitrary sublists
with the original elections and every fixed system of lifted
presentations, with no upper height bound. Each retained offset subsystem
in the shift proof is still lifted to bounded rows.

The coefficient proof uses precisely the ordinary base case, the same
relaxations and simultaneous lifts, the factorial tails for the centered
terms and the additional lattice-window estimate for the prime means.
Its group calculations require only the presentation conditions and
scalar independence. Thus (1) holds for the scalar model. For the torus
model use the [starred coupling](reference.md#1-the-model). Indeed the
small left shear between the extended physical frames does not change the
actual physical coefficient, since that coefficient uses only horizontal
variables. As a left action on observations with coefficients it therefore
converges to the identity on compact sets. Changes of numerator representatives
by evaluations of multiples of the common level give exactly equivalent
observations. The elections and uniform integrability transfer as in that
coupling.

For later use the unweighted marked incidence law without $`Y_q`$ is the
same in the two models, given the same horizontal weights and original
horizontal indices. This follows from the [one-column law with coefficients](../pair-incidence/polarization.md#3-conditional-independence-and-one-column-laws),
applied to the original and starred presentations and the preceding
coupling. In each case the density relative to reference incidence is
determined by the horizontal empirical law, including the coefficient
restriction along the marked line. That restriction is exactly the
polynomial obtained by substituting the original horizontal index in the
given maps. In particular any bounded continuous function of that
one-variable coefficient observation can be included in the original
horizontal weight.

## 2. Induction in the torus model

With $`J`$ as in [the prime argument](fiber.md), we want

```math
J(F)=\mu_1\mu_2\,\mathbb E\sum_{\mathrm{prim}}r F. \tag{2}
```

The position $`y`$ of the prescribed primitive column includes its fixed
layer. We allow any fixed level $`m`$ and tests $`F`$ of the position,
original residue, and any set of inspected factors. This can include
the primary factor, in which case we keep its required offset if there
is one. We may omit the primary factor entirely from the inspected set,
retaining the position and all original residues of the marked column.
The primary mark itself is still an arbitrary function of its horizontal
index. We can include the line restriction of the primary coefficient
in this mark even when the primary factor is omitted.

Induct on the number of inspected factors plus the number of their
offsets. The case of no inspected factors follows from the
[position and residue identity](residues.md#3-identifying-the-numerator-residue)
and its [affine version](affine.md#3-reference-and-lift-estimates).
For every number of factors we already have (2) in the ordinary case,
also with the line restriction as part of the mark.

At a given induction step take the
[central torus descent](../nil-incidence/proof.md#1-restriction-to-a-line)
for the inspected factors. Use the subgroups $`K_a`$ of logarithms of
degrees at least $`a`$, vanishing on the marked line in the primary
factor if that factor is inspected. In any other inspected factor use
all terms of those degrees. On the quotient by $`K_{a+1}`$ take a
nontrivial torus mode of $`K_a/K_{a+1}`$ on a compact ordinary chart, with
fixed character index and, if inspected, fixed column index.

Take support in a compact position window away from the origin. Denote this
test pulled back to the full observations by $`F`$. Its integral on the
right of (2) is zero by the one-column law in §1, since that density uses
only the old point data at all levels and the line restriction. To see this
directly one may first condition on all ordinary data and then approximate
the line restriction tests by a finite higher level. The transverse central
character pulls back nontrivially and averages to zero on the kernel of
line restriction at that level. The same holds with any further
deterministic horizontal restrictions.

Thus we need to show $`J(F)=0`$. Descending through the central tori will
then leave the ordinary case with the primary line data, already covered.
All these approximations are legitimate in the reference incidence
measure on a bounded window. By (1) both sides of (2) are bounded by a
constant times its integral of $`|F|`$, so bounded chart approximations
and compact exhaustion suffice.

For $`p\equiv1\bmod m`$ use the [bad and good restrictions](shifts.md)
$`B_p,D_p`$ with $`\mathcal R`$ generated by **all** horizontal and offset
columns of every inspected factor. Include the required offset when the
primary factor is inspected. In the nonzero layer take $`m`$ divisible by
$`l`$. On the good restriction use the usual prime transform on the full
inspected data. On the bad restriction we prove

```math
J(F;B_p)=o_F(1). \tag{3}
```

## 3. Bad restrictions

Apply the [rectangle and translation calculation](shifts.md#1-reducing-to-restrictions-on-the-two-sparse-labels).
The affine change uses determinant forms in $`j`$ with constant term,
as in [the affine shift argument](affine.md#4-active-factors-and-shifts).
If a selected row after the translation is $`(L_0,0,T)`$ in the primary
factor, it annihilates the prescribed column modulo $`p`$ because
$`b_3=C_0j+D_0k_0\in G`$. Its entries include those of the required offset.
In extending the row table, one may always put a nonzero row in some
other inspected factor, or use any nonzero row annihilating $`(j,k_0)`$
in the primary variables. If no such choice exists then the only inspected
factor is the primary with $`d=1`$ and no offsets. In that case $`j\ne0\bmod p`$ implies $`B_p`$ is impossible and the exceptional cost is $`O(1/p)`$.

The change of the physical phases does not change the actual polynomial
coefficient. The shifted tests therefore use exactly the maps of
[the incidence shift lemma](incidence-shift.md#1-statement), now on a
sufficiently fine level including all degrees. Compact exhaustion and
the mask comparison only use the ordinary incidence, as before. Thus up
to $`O_F(1/p)`$ we can replace $`J(F;B_p)`$ by a sum on disjoint rectangles
of the restrictions to the two sparse labels, testing the average over
the shifts in the row table.

At a fixed prime and a fixed rectangle, select the projection of
[the uniform shift conclusion](incidence-shift.md#5-uniform-form) on
each finer original residue of the column. In the sum of integrals the
replacement of the average by $`PF`$ costs $`o_F(1)`$ altogether.

Indeed take absolute values inside, discard the mark and use (1) on each
rectangle. The resulting error per rectangle is at most the product of its
two limiting winner means times the integral of the absolute difference
in the unweighted incidence law. That integral tends uniformly to zero
by the uniform shift result, with the negligible horizontal exception
on the primary zero layer. All mean products sum to at most $`\mu_1\mu_2`$.
This argument uses a fixed prime before taking the $`N`$ limit. There are
only finitely many rectangles, residues and chosen projections there.
One can pass to the joint law at that prime with these data. In particular
measurable tests on the projection are used **in the limit**, where the
domination by (1) permits approximation.

Every resulting projection is proper. It is an allowed smaller observation
in the induction, including the full primary line restriction as part of the
horizontal mark if the primary is dropped. An offset sublattice retained
in a primary factor with nonzero layer contains the first basis vector
in the normalized layer coordinates. All the presentations obtained by
restriction have bounded rows on fixed windows and keep the absence of
bounded relations. Restriction of the coefficient observation agrees
with the prescribed coefficient group there, since a polynomial in
the retained variables extends by the same polynomial on the full space,
also for all period lattices. The original horizontal maps remain unchanged.
The fine point residue used to select the projection is an allowed
observation in this smaller formula.

Apply the inductive identity to each projected test. The resulting
ordinary marked integral of $`PF`$ on any fine residue equals the
corresponding integral of $`F`$, hence is zero by §2. Here is a verification
of the conditional measures used in this assertion. In the reference
incidence law at fixed $`y,\eta`$, conditional on the old observations the
higher column residues are uniform on the compatible lifts by stabilizer
lifting. The higher restrictions of the coefficient to the marked line
are uniform among the lifts of its old line observation, even given the
higher ordinary orientation. Indeed in the old frame every one-variable
polynomial period extends to a period by using an integral functional
equal to one on the primitive column and taking its powers. This works
at each level, so projection between the corresponding finite right coset
spaces sends uniform lifts to uniform lifts. Consequently weighting by
any function of the full point residues and line information, or by a
density depending on these, leaves the old conditional law over the
retained observations and the old line unchanged. The one-column density
of the mark has exactly this form. This proves the assertion for $`PF`$,
including the finer residue selection. Thus (3) holds.

## 4. The prime means and centered terms

On $`D_p`$ the translated prime operation on all inspected observations
agrees with the operation at $`ps`$ at level $`m`$, since the translations
are integral shears there with trivial reduction. Each source coefficient
is carried to the target by the substitution giving the vertical stretch,
which again leaves the actual polynomial maps unchanged. The real point
and its old residue are carried as before.

For the transformed test $`F'_p`$, its conditional mean over the extra
prime choices has unweighted incidence integral in absolute value
$`O_F(p^{-2})`$. Indeed apply the [transverse character test](../nil-incidence/proof.md#2-averaging-the-lifts)
in any coordinate of the nonzero character in §2. In an inspected factor
different from the primary, a nonzero mean requires a nonzero extended
lattice point of bounded horizontal position and layer with vertical
coordinate $`O_F(1/p)`$. In the primary factor such a point is required
independent of the prescribed column. These conclusions follow by
varying the lifted coefficients by the old periods in $`K_a`$ and testing
the character on all degree-$`a`$ integral polynomials in an integral
basis of the vertically stretched source lattice, vanishing at the
prescribed point when in the primary factor. The projected dual basis
argument of [the same calculation](../nil-incidence/proof.md#3-a-second-short-vector)
gives the indicated witness. The prescribed point already has vertical
coordinate $`O_F(1/p)`$. Thus in separate factors the cost follows by
independence. In the same factor the independent pair intensity gives
the result in all cases except two zero layers with $`d=1`$. In that case
the determinant of the two bounded columns would be $`O_F(1/p)`$, so
independence is impossible for large $`p`$.

The [centered-block argument](fiber.md#3-centered-prime-differences)
is unchanged. Indeed lifts at distinct primes are conditionally independent
given the old observations and column, also on the coefficient covers.
They use the fixed degree bound, and all finitely many needed levels can
be retained on a block. Replace the bad/good tests by their sparse
rectangle partitions as before. After summing the centered terms inside
each cell before taking absolute values and dropping the horizontal mark,
use (1) for the enlarged symmetric windows at scale $`Q`$ on the block
$`Q\le p<2Q`$. The $`L^2`$ maximal bound $`O_F(Q^{5/2})`$ for the differences
with weights $`p^2`$ gives the same summable cost $`O_F(Q^{-1/2})`$ after
multiplication by the narrow pair mean and unweighted incidence. For
the conditional means use (1) at scale $`p`$ to cancel the multiplier
$`p^2`$. This leaves the summable bound just proved.

Consequently the [one-sided comparison and majorant argument](fiber.md#1-centered-tests)
applies to $`F`$, taking real and imaginary parts. The position majorant
uses only the previously proved ordinary mixed identity and the compact
transport of the ordinary frames. We obtain

```math
\sum_{p\le P}\frac1p J(F;D_p)
  =o_F\left(\sum_{p\le P}1/p\right).
```

Use (3) on the complementary restrictions. This gives $`J(F)=0`$ and
finishes the induction. We have proved (2) in the torus model with
polynomial observations of all fixed degrees.

## 5. Scalar time with degree-one coefficients

Use the [chart transfer](transfer.md) with its [affine modifications](affine.md#5-returning-to-scalar-time).
On the compact ordinary charts take products of the previous chart tests
with continuous functions of the coefficients read in the chart frame.
For degree one the coefficient group is abelian, since brackets add
degrees. Thus it suffices to use fixed characters on each of its coordinate
tori. Approximation can be taken uniform and the exact test to be
transferred may still be taken nonnegative.

In a candidate frame whose extended physical columns are
$`(P k,z,c)`$, with $`c`$ the fixed layer of each column, the pulled-back
polynomial coefficient is precisely the polynomial evaluated on the
matrix of original horizontal indices $`k`$. This is because its physical
definition ignores vertical and layer variables. Each character therefore
multiplies the candidate test by a product of factors

```math
\exp(2\pi i\,\theta_N k),
```

one per frame column, with arbitrary real row frequencies. This is exact,
including for sheared and affine charts.

In the [separated expansion](transfer.md#3-admissible-expansion) keep each
such factor inside the lattice sum over the corresponding mesh box. It
translates the arguments of the one-dimensional interval kernels in
each horizontal variable, with an extra constant phase from the residue
class. The product Fejér majorant has the same integral as before.
Indeed every surviving frequency must satisfy
$`g m_0 C V u=0`$ with $`|u_i|\ll L_i`$ in the notation of that argument, so
$`u=0`$. Translation of the arguments does not change the constant
coefficient. The same subpower $`L^1`$ bound thus holds with all these
modulations, independently of the frequencies.

The remaining transfer and complementation are unchanged, using (1)
for the unweighted equality and the marked one-column comparison of §1
for the target ordinary and coefficient law. For $`H>N^{10}`$ one can
also use the direct coupling with the original generators as in §1.

## 6. Scalar time above the quadratic scale

Now take $`H\ge N^{1+\delta}`$ and arbitrary fixed polynomial degrees.
Again $`H>N^{10}`$ follows directly by coupling, so assume $`H\le N^{10}`$,
decreasing $`\delta`$ if necessary. Here the quadrature argument in the
[planar comparison](../planar-moments/residues.md#2-quadratic-and-larger-heights)
permits any bounded joint test of the three labels. We give the needed
details since this part does not use the degree-one expansion.

Use [the preliminary cuts](transfer.md#1-reductions), with compact
ordinary charts and bounded coefficient tests on their fibers. On each
triple of surviving labels enumerate the rational coordinates in
[the augmented rows](transfer.md#2-a-chart-from-three-augmented-rows).
There are subpower many tuples and, for each possible frame column, its
bounded horizontal index is determined by those three labels and the
chosen rational coordinates. The numerator of a column and its residue
are still tested on the three numerators modulo a subpower modulus.
For a fixed choice of candidate tuple every coefficient test in the
chart coordinates is just a bounded function of those horizontal indices,
as in §5, independent of all errors. Thus there is no need for Fourier
expansion in the coefficients. The remaining dependence on the errors
is Lipschitz of subpower size for each candidate, after taking the
ordinary chart functions Lipschitz. Products of these ordinary and
coefficient tests approximate compact tests uniformly, and all choices
of signs and numerator masks are the same as in the ordinary calculation.

For this upper comparison retain only the label cuts, including the
normalized pair determinant lower bounds, and the nonzero numerator
levels. One can drop further displacement cuts by nonnegativity of the
exact test. Write $`G`$ for the gcd of the three scalar speeds,
$`R=H/G`$, $`a`$ for the primitive relation of the planar rows, and $`D`$
for the gcd of their minors. On the nonzero levels $`G\mid D`$ and
$`D|\ell|=O(K)`$, hence $`R\ge H N^{-o(1)}`$. For each indicated level
and fixed label triple, in the notation of [the integer and real
fiber formulas](../planar-moments/torus.md#3-integer-and-real-fibers)
the allowed multipliers lie on the line with step $`M a`$ for a numerator
residue specification of modulus $`M`$ satisfying $`a^T n\equiv\ell\bmod M`$,
or the contribution vanishes in both models. The scalar multiplier sum
carries prefactor $`1/(M N^2 R)`$. The line kernel there has supremum and
variation $`N^{o(1)}`$, since the velocity is bounded below in norm by
$`N^{-o(1)}`$ from the determinant lower bound and the kernel integrates
the bounded-support Lipschitz error test over a straight line. It may
be complex.

Replacing the sum by its line integral therefore costs
$`N^{o(1)}/(N^2R)`$ for each residue specification and gives exactly the
torus integral by the cited area formula. There are $`O(N^3)`$ label
triples and subpower many levels, residues and chart candidates per
triple. Thus the total error is

```math
O(N^{1+o(1)}/H)=o(1).
```

This comparison is independent of the dependence among the horizontal
index tests. Restore the exact nonnegative test before enlarging the
torus sum, then apply (2) and the same complement argument as in §5.
This finishes the second case.
