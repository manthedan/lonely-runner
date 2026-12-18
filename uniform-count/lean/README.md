# Uniform kernel sums and the rank-three Davenport constant

This Lean 4.37.0 project proves the sharpness example and several special
cases of [the paper](https://github.com/manthedan/lonely-runner/blob/7f55c62bd64c8ba499829fa2367e935d21c255ba/uniform-count/README.md).
**The general forms of Theorems 1 and 2 remain open in this formalization.**
[Solution.lean](Solution.lean) exports 31 unconditional results and six
conditional reductions. Wave 5 completes the normalized planar argument
and proves the two-row exclusion for every $m\ge22$. A single supported
selection problem remains for $2\le m\le21$. The list can be restricted
to at most 32 pairwise nonparallel integer triples with rational weights.

## Proved results

All names below are in the namespace `UniformCount`. Write
$B=2\cdot10^{114}$ and $D(n,q)=D(C_n\oplus C_n\oplus C_{nq})$.
The input is a tuple indexed by positions. A mark is a residue $c$ whose
image under the kernel injection equals the sum on a nonempty set of
positions. Witness sets for different marks may overlap.

| Declaration | Result |
| --- | --- |
| `kernel_sums_sharp` | For every positive $n$ and $1\le m\le q$, the standard extension has a zero-sum-free tuple of length $(m+2)n-3$ with exactly the marks $1,\ldots,m-1$. |
| `davenport_lower` | $D(n,q)\ge nq+2n-2$ for all positive $n,q$. |
| `davenport_prime_powers` | Equality when $n=p^k$ and $q=p^j$, including zero exponents. |
| `short_vector_zero` | At least $Bn$ terms in $C_n^3$ force an exact $n$-term zero sum for every positive $n$. |
| `kernel_sums_linear` | Length at least $(m-1+B)n$ gives zero or at least $m$ marks in every extension. |
| `davenport_linear` | $D(n,q)\le(q-1+B)n$. |
| `kernel_sums_one` | Theorem 2 at $m=1$ for every kernel order, uniformly in the extension. |
| `davenport_shared_power` | Theorem 1's inequalities whenever $p^k\mid n$ is sufficiently large in terms of $\varepsilon$ and $q=p^j$, uniformly in $p,k,j,n$. |
| `davenport_cube` | $D(C_n^3)=3n-2+o(n)$ through all positive integers. |
| `kernel_sums_prime_kernel` | With $n=p^k$ and kernel order $p$, length $(m+2)n-2$ suffices for zero or $m$ marks, including nonsplit extensions. |
| `exchange_growth` | A translate of the subset sums of $m$ shifts outside the $(m-1)!$-torsion contains at least $m$ elements. |
| `exchange_exponent` | The pair, triple and generator comparisons in the exchange argument imply annihilation by $b$ on the kernel and by $bn$ on the generated subgroup. |
| `plane_disjoint` | For $b\mid c$, at least $b+lc-1$ positions over $C_b\oplus C_c$ force $l$ disjoint nonempty zero sums. |
| `box_disjoint` | For $a\mid b\mid c$, the threshold $B(a-1)+1+b+lc-2a$ suffices in rank three. |
| `first_vector_projection` | Over sufficiently large prime-power cubes, a list of length at least $(m+2)n$ with neither a zero of length at most $n$ nor $m$ disjoint zeros admits a first row of bounded index and height after any prescribed positive fractional loss. |
| `second_vector_projection` | For positive $L$ and length above $(m+2+\varepsilon)n$, assuming no vector zero of size at most $(1+\varepsilon/2)n$ and no $m$ disjoint vector zeros, two bounded rows have a common kernel of order $O(n)$ after losing at most $n/L$ positions. This holds at every sufficiently large prime power. |
| `class_lift_concentration` | If a vector zero uses more than $m$ entries of a single vector class and leaves at least $m$ unused, then outside at most $2m$ exceptions its lifts agree after multiplication by $(m-1)!$, provided fewer than $m$ marks are allowed. |
| `supported_selection_line` | On the line, total weight above $m$ forces zero or $m$ marks, even with all real counts strictly positive. |
| `translated_planar_long` | With horizontal color of order $s$, horizontal mass above $s$ and off-line mass above $m$, every open translate has at least $\min(ms,\lvert G\rvert)$ colors for an onto coloring. |
| `horizontal_packets` | The final horizontal packet inequality of Limits §8 forces a genuine zero, with an explicit floor allowance of one per packet type. |
| `third_projection_split` | At sufficiently large prime powers, the two-row data with loss $n/L$ give a bounded third row with bounded common kernel or `PlanarData`, with total loss at most $2n/L$. |
| `supported_moment_separation` | For any integer polynomial nonzero at the origin, weight above dimension plus total degree gives a supported site where it is nonzero. |
| `supported_selection_one` | Supported selection for integer triples of total weight above three, with no allowed marks. |
| `seven_parities` | If every nonzero nonnegative count vector below capacity hitting an integer point costs more than one and total weight exceeds $L\ge6$, then $L<7$ and compression gives seven distinct nonzero parities with a real pullback. |
| `translated_planar_short_runs` | Horizontal mass above $n$ and transverse mass above $m$ give at least $\min(n,s)\min(m,d)$ colors in every open translate, with $s$ the step order and $d$ the transverse order modulo that step. |
| `moving_lattice_bound` | Under the contracted-box and off-line conditions in the statement, a lattice basis gives weighted $\ell^1$ width at most $8(\lvert A\rvert+1)/\sigma$. |
| `supported_selection_plane` | For marked pairs of integers, positive weights of total above $2+\lvert A\rvert$ force a supported selection outside any finite mark set $A$ avoiding zero. |
| `supported_short_site` | In rank at most three, total weight above 24 gives a supported site of cost below $1+\delta$ for every $\delta>0$. |
| `supported_selection_reduction` | The full supported selection family is equivalent to the bounded-list cases for $2\le m\le21$. |
| `planar_exclusion` | The terminal planar exclusion `PlanarCase m` holds for every $m\ge2$. |
| `plane_case_large` | The two-row exclusion `PlaneCase m` holds for every $m\ge22$, including the full-rank branch. |

## Conditional results and the exact remaining boundary

The two new reductions `kernel_sums_exact_sequence_of_selection` and
`davenport_uniform_asymptotic_of_selection` assume only

```lean
∀ m : ℕ, 2 ≤ m → m ≤ 21 → Columns.BoundedSelection m
```

[The predicate](UniformCount/Defs.lean) uses at most 32 pairwise
nonparallel vectors in $\mathbb Z^3$. Each weight is a positive rational
at most one. Their sum exceeds $m+2$. For any $q\ge m$, any column marks
in $C_q$ and any set $A$ of $m-1$ nonzero marks, find a nonempty support
with positive real counts strictly below capacity and integer coefficients
on that support giving the same vector and a mark outside $A$. The integer
coefficients can be negative. Coordinates, denominators and group orders
are unbounded. The range of $m$ alone does not give a finite enumeration.

The conclusions retain the paper's quantifiers. For every $\varepsilon>0$
there is a single threshold for $n$ before any choice of $m,q$, extension
or list. The count applies to nonsplit exact sequences and uses the strict
length bound $(m+2+\varepsilon)n$. The Davenport bounds have additive
error $\varepsilon n$, uniformly over all $q\ge1$.

The four earlier conditional results remain available. `full_rank_of_selection`
uses `Columns.Selection m`. The two inputs of `plane_case_of_planar` are
`Columns.Selection m` and the now proved `PlanarCase m`. The original
`kernel_sums_exact_sequence_of_projection` and
`davenport_uniform_asymptotic_of_projection` use `PlaneCase m` for
$2\le m<B$. [PaperIndex](UniformCount/PaperIndex.lean) proves that
`PlaneCase m` just for $2\le m\le21$ suffices as well.

For fixed $m$ and $\varepsilon>0$, choose a loss denominator $L\ge1$.
For **every** integer bound $H\ge2$, a threshold may depend on
$m,\varepsilon,L,H$. Above it, exclude the following configuration.

* The modulus is $n=p^k$, with $q\ge m$ and $q\ne p$ (other multiples
  of $p$ are allowed). A tuple in an exact extension has length
  $r>(m+2+\varepsilon)n$. All nonempty vector zeros have more than
  $(1+\varepsilon/2)n$ positions.
* Exactly $m-1$ marks occur. They avoid zero, have trivial translation
  stabilizer, and all survive every deletion of at most
  $(1+\varepsilon/2)n$ positions.
* On some $S$ with $L(r-|S|)\le n$, two homomorphisms
  $f,g:C_n^3\to C_n$ have $|\ker(f,g)|\le Hn$. Both coordinates of
  every projected position in $S$ have signed representatives of
  absolute value at most $H$.

The first two conditions come from [Induction.lean](UniformCount/Induction.lean).
The two-row assertion is proved for any requested $L$, with $H$ depending
only on $m,L,\varepsilon$. Thus an argument excluding these configurations
can choose the tolerable loss before seeing the height or kernel bound.

## Wave 5 proof map

[PaperIndex](UniformCount/PaperIndex.lean) gives two sufficient inputs
for the projection proof. `projectionInput_of_bounded` takes the
bounded-list statement above. `projectionInput_of_small_critical` takes
`Columns.Critical k` for $1\le k\le20$, with $k=m-1$ allowed marks.
Each route now uses the proved `planar_case`.

### Dimension two and the split

* [PlaneCorrection](UniformCount/PlaneCorrection.lean) constructs a scaled
  inverse on the column span, including deficient ranks. [PlaneSamples](UniformCount/PlaneSamples.lean)
  and [PlaneStage](UniformCount/PlaneStage.lean) turn comparisons against
  fixed representatives into exact relations or a bounded correction.
  [PlanePool](UniformCount/PlanePool.lean), [PlaneTest](UniformCount/PlaneTest.lean)
  and [PlaneIteration](UniformCount/PlaneIteration.lean) perform the pool
  tests and subgroup descent. [PlaneLabels](UniformCount/PlaneLabels.lean)
  accounts for the positions used by the refinement.
* [PlanePhases](UniformCount/PlanePhases.lean) first tests the vector
  exchanges. If the lifted quotient already has the required mark
  containment, the procedure stops. Otherwise a violating site provides
  the target needed to bound the kernel intersection and start the
  lifted iteration. [PlaneBudget](UniformCount/PlaneBudget.lean),
  [PlaneFixed](UniformCount/PlaneFixed.lean) and [PlaneUniform](UniformCount/PlaneUniform.lean)
  pay for both phases and pass to real counts uniformly in $q$.
* [ThirdProjection](UniformCount/ThirdProjection.lean) proves the split.
  [PlaneReduction](UniformCount/PlaneReduction.lean) uses the full-rank
  transfer on the third-row branch. In [Defs](UniformCount/Defs.lean),
  `PlanarCase` keeps the length, short-zero, period and survival conditions
  above, takes $L\ge4$ and $\varepsilon L\ge4$, and permits loss $2n/L$.
  The surviving classes have distinct bounded integer pairs $y_i$ and
  values $c_i$ in $G/K$ respecting all integral relations, with
  $\pi(K)\subseteq\ker F$. Every site represented in the contracted
  box of class counts $[N_i/L,(1-1/L)N_i]$ has every lift of its
  quotient mark in $A$.

### Selection

[MomentCarry](UniformCount/MomentCarry.lean) and [SupportedMoment](UniformCount/SupportedMoment.lean)
use signed binomial coefficients and a large prime avoiding the orders
of the finitely many relevant site classes modulo their support lattices.
[SelectionWitness](UniformCount/SelectionWitness.lean) gives the one-mark
case. [SelectionMinimal](UniformCount/SelectionMinimal.lean) and
[ConeMix](UniformCount/ConeMix.lean) prove aperiodicity, survival after
removing a unit and the lower cost bound on all representations of a
supported site. [ParityEnergy](UniformCount/ParityEnergy.lean) and
[ParityCompression](UniformCount/ParityCompression.lean) discretize the
weights, minimize integer energy by halving and averaging, then merge
equal particles. The pullback preserves the real site without increasing
cost. It makes no assertion about the support of an integer witness.

[ShortSupport](UniformCount/ShortSupport.lean) lifts short zeros modulo
a sufficiently large prime on their actual support. [SupportCaps](UniformCount/SupportCaps.lean)
bounds the mass of a line by one and a plane by three in the absence
of such a selection. [SelectionPlane](UniformCount/SelectionPlane.lean)
uses the short planar selection and induction on the number of allowed
marks. The base case follows from the supported moment theorem.

[SupportInterior](UniformCount/SupportInterior.lean) finds two distinct
columns in any class of mass above three whose midpoint admits a positive
representation on the entire list. [SupportEnergy](UniformCount/SupportEnergy.lean)
keeps two representations, one recording cost and another exposing the
integer support. Averaging eligible pairs in the generated lattice and
minimizing the sum of squares bounds each of eight parity classes by
three. [SelectionCutoff](UniformCount/SelectionCutoff.lean) proves
`Columns.Critical k` for $k\ge21$. [ShortRound](UniformCount/ShortRound.lean)
and [ShortTransfer](UniformCount/ShortTransfer.lean) also use this estimate
to produce a short vector zero directly in bounded full-rank charts.
This proves `PlaneCase m` at $m\ge22$ without any smaller-count input.

[Available](UniformCount/Available.lean) composes the support witnesses
through successive replacements and assigns marks after merging copies.
[FaceMinimum](UniformCount/FaceMinimum.lean) rules out parallel directions
and available integral midpoints. In [FacePlane](UniformCount/FacePlane.lean)
a plane has at most four columns by parity in its own lattice. If a
global parity class had more than four, it would contain an independent
triple and a fourth direction. The same midpoint argument would then
contradict minimality. [FaceCompression](UniformCount/FaceCompression.lean)
gives the bound $8\cdot4=32$. [BoundedSelection](UniformCount/BoundedSelection.lean)
combines the two reductions and proves the equivalence.

[SelectionReduction](UniformCount/SelectionReduction.lean) reduces the
problem to positive weights at most one and $k$ allowed marks avoiding
zero, of total **column weight** above $3+k$. The generated lattice
contains every integer point of its real span in the new coordinates.
The alternatives still to exclude are

* one or two allowed marks,
* a nonzero global site of cost at most one with no supported integer
  representation even after mixing counts on its face, or
* exactly three allowed marks and a compression to seven parities.

The facet analysis and the remaining color arguments, including
saturation, reflection and the index-two moment argument, are open.

### Planar limit

[SiteCoordinates](UniformCount/SiteCoordinates.lean) and
[PlanarModel](UniformCount/PlanarModel.lean) put the lattice of all kernel
sites in integer coordinates. They preserve subset incidence, cancellation
of zero-column sums modulo $K$, and mark containment on the real box.
[PlanarLines](UniformCount/PlanarLines.lean) proves the vertical mass
bound in every basis. [WidthReduction](UniformCount/WidthReduction.lean)
minimizes the sum of the two widths and tests integral shears.
[WidthSlices](UniformCount/WidthSlices.lean) and [MovingLattice](UniformCount/MovingLattice.lean)
bound the longer width by lifting integer levels inside the contraction.
[PlanarWidth](UniformCount/PlanarWidth.lean) applies this to the actual
quotient, giving (8) with bound $8m/\sigma$. [PlanarTightness](UniformCount/PlanarTightness.lean)
bounds the mass outside radius $R>0$ by the first moment divided by $R$.

[NormalizedCase](UniformCount/NormalizedCase.lean) proves that it suffices
to handle the planar configurations above with a bound $C$ on the weighted
first moment of the new integer columns. For any $C>0$ and prescribed
lower bound on $L$, the exclusion may choose $L$ before the original
height bound. The estimate does not require bounded character order.
[ShortSlices](UniformCount/ShortSlices.lean) counts partial runs on
distinct quotient levels. [BoundaryRun](UniformCount/BoundaryRun.lean)
proves return to the horizontal subgroup and the pointed-ray contradiction
given the terminal-color condition. [BoundaryGrowth](UniformCount/BoundaryGrowth.lean)
proves growth upon restoring the shortened interval and the final
inequality given the off-line mass bound.

[PlanarGrid](UniformCount/PlanarGrid.lean) and
[PlanarSlack](UniformCount/PlanarSlack.lean) retain finitely many
positive types and correct the displacement from all lower endpoints
using two retained columns. The first moment controls that displacement
uniformly. [PlanarResidual](UniformCount/PlanarResidual.lean) transfers
deletion survival to the retained types. [PlanarPackets](UniformCount/PlanarPackets.lean)
counts disjoint packets in the original list, including rounding losses.

[PlanarSurvivors](UniformCount/PlanarSurvivors.lean) derives the mark
and cost restrictions in every basis. [PlanarExclusion](UniformCount/PlanarExclusion.lean)
straightens a cheap site and reduces to a half-plane. With the longer
horizontal reach at most one, [PlanarShort](UniformCount/PlanarShort.lean)
forces $m=2$ and applies the packet bound. Otherwise
[PlanarRay](UniformCount/PlanarRay.lean) forces both reaches above one.
[FirstLevel](UniformCount/FirstLevel.lean) confines the height-one
off-axis slice to one gap between consecutive integers, even after
spending the unused cost horizontally. [LevelSpread](UniformCount/LevelSpread.lean)
uses the two bounding slopes to obtain a wide interval on that level
and too many marks. This bypasses the general translated count under
line caps, which remains unformalized as a separate theorem.

[PrunedExclusion](UniformCount/PrunedExclusion.lean) and
[PlanarClosure](UniformCount/PlanarClosure.lean) finish `NormalizedCase m`
and `PlanarCase m` for every $m\ge2$. The truncation radius, mesh and
loss denominator are chosen before the height bound.

See [Groups](../groups.md), [Projection](../projection.md), [Limits](../limits.md),
[cyclic selection](../../cyclic-selection/README.md) and
[translated colors](../../cyclic-colors/README.md).

## Wave 3 proof map

* [RowExchange](UniformCount/RowExchange.lean) orients the smallest
  nonzero absolute row height $w$ positively. All first arms use pivot
  positions of height $w$. Exchanging $w$ copies of another height $z$
  against $z$ pivot copies (moving negative terms to the second arm)
  implements a class relation. [RowSamples](UniformCount/RowSamples.lean)
  charges each position a bounded family of comparisons. The estimates
  give either exact class relations in a smaller quotient or a bounded
  correction to the next row.
* [RowFill](UniformCount/RowFill.lean) and [RowCover](UniformCount/RowCover.lean)
  turn coverage into a short vector zero. Positive blocks of $w$ entries
  advance by at least $w$ pivot units. A negative class can instead cancel
  the initial pivots with a bounded final adjustment. This avoids the
  lifted phase in dimension one. [RowSize](UniformCount/RowSize.lean)
  proves the $w^3$ torsion allowance and common-kernel bound.
  [RowTest](UniformCount/RowTest.lean), [RowDescent](UniformCount/RowDescent.lean)
  and [RowBudget](UniformCount/RowBudget.lean) pay for all tests and losses.
  [SecondProjection](UniformCount/SecondProjection.lean) and
  [PlaneProjection](UniformCount/PlaneProjection.lean) assemble the result.
* [ClassRelations](UniformCount/ClassRelations.lean) realizes generators
  of the integer relation kernel as disjoint arms. [Incidence](UniformCount/Incidence.lean)
  factors the quotient map through the column lattice. It keeps the
  whole preimage of the marks in unscaled coordinates, including sites
  outside the $n$-multiples. [PlaneVolume](UniformCount/PlaneVolume.lean)
  proves Groups (2) using a basis of the generated lattice.
  [LatticeRound](UniformCount/LatticeRound.lean) bounds the integral
  correction by a finite set of possible discrepancies.
  [SiteFill](UniformCount/SiteFill.lean) reserves endpoints and realizes
  each permitted target given a covering pool and two-sided slack.
* In full rank [ClassSplit](UniformCount/ClassSplit.lean) discards at
  most $2m$ exceptions from each concentrated vector class and splits it
  into at most $(m-1)!$ constant classes. [FullClasses](UniformCount/FullClasses.lean)
  excludes any remaining diffuse class on a used support.
  [FullFibre](UniformCount/FullFibre.lean) proves annihilation on all
  relations from bounded generators. [UniformSites](UniformCount/UniformSites.lean)
  chooses open representations uniformly on the finite set of sites.
  [SupportedTransfer](UniformCount/SupportedTransfer.lean) and
  [FullTransfer](UniformCount/FullTransfer.lean) use a finite capacity
  grid and all supports simultaneously. The cutoff is independent of
  the cyclic order and the integer witness.
* [PlaneLimits](UniformCount/PlaneLimits.lean) proves quantitative
  zero-column and line bounds and the last trivial-intersection deduction.
  [Survival](UniformCount/Survival.lean) proves a finite form of Limits (9)
  with one rounding loss per type. [Allocation](UniformCount/Allocation.lean)
  and [FractionalPackets](UniformCount/FractionalPackets.lean) allocate
  integer packets from arbitrary feasible fractional demands.
  [Horizontal](UniformCount/Horizontal.lean) applies this to the zero
  class and every positive-negative pair.

## Wave 2 proof map

* [PlanePacking.lean](UniformCount/PlanePacking.lean) proves the prime
  short-zero lemma and inducts on the smaller modulus.
  [BoxPacking.lean](UniformCount/BoxPacking.lean) uses disjoint Alon–Dubiner
  packets. [CubeFactors.lean](UniformCount/CubeFactors.lean) splits off
  successive coordinates of maximal image order at prime powers.
  [SmallSubgroup.lean](UniformCount/SmallSubgroup.lean) gives the quadratic
  and cubic size lower bounds of Groups §1 quantitatively.
* [PoolGrowth.lean](UniformCount/PoolGrowth.lean) proves a cover, descent
  or new row given robust generation and a valid exchange budget.
  [DigitGrowth.lean](UniformCount/DigitGrowth.lean) groups digit lengths
  until their product reaches the truncation scale.
  [FourierProjection.lean](UniformCount/FourierProjection.lean) controls
  exceptional weight using translation boundaries. [ExtendRow.lean](UniformCount/ExtendRow.lean)
  uses finite duality to extend the reduced character.
  [FirstProjection.lean](UniformCount/FirstProjection.lean) iterates the
  test on actual subgroups. In dimension zero, a covering pool cancels
  one unused position, giving a short zero.
* [PoolBound.lean](UniformCount/PoolBound.lean) proves Projection (4) for
  labeled covering pools given a fillable site. It includes the disjoint
  configuration deletion and permits all subsequent subgroups.
* [FullRank.lean](UniformCount/FullRank.lean) proves the fixed-support
  rounding step given integral relations spanning the real correction,
  sufficient slack, and mark containment for feasible counts. Its bound
  is independent of the integral representative. [LiftConcentration.lean](UniformCount/LiftConcentration.lean)
  supplies the exceptional-lift bound. [LineSites.lean](UniformCount/LineSites.lean)
  and [PlanarSlices.lean](UniformCount/PlanarSlices.lean) give the
  one-dimensional coset count and the long-slice planar result.

## Other proof details

* [Carry.lean](UniformCount/Carry.lean) lifts each coordinate generator.
  On a projected zero, the binomial coefficient of order $p^k$ recovers
  the corresponding carry modulo $p$. Multiplication by one linear
  factor per forbidden mark then gives Boolean cancellation in
  [PrimeKernel.lean](UniformCount/PrimeKernel.lean).
* [Marks.lean](UniformCount/Marks.lean) appends a deleted block to every
  residual witness, including the empty set. Unless the residual tuple
  already has a zero sum, including the empty set adds a distinct mark.
  This proves the induction for large $m$ without spending any surplus.
* [Transfer.lean](UniformCount/Transfer.lean) compresses disjoint blocks
  and tests their sums in a pullback extension. Every sufficiently large
  integer has a large prime-power divisor, since an integer greater than
  $D!$ has a prime-power divisor greater than $D$. This gives the passage
  to arbitrary moduli with a uniform length allowance.
* The Davenport basics, Boolean differences and prime Alon–Dubiner proof
  are adapted locally from the [rank-three development](https://github.com/manthedan/lonely-runner/tree/31be2205ece1d880a08ac7554599544f142490cd/rank-three/lean).
  This package has no build dependency on that checkout.

## Verification

Run from this directory with Lean and Mathlib v4.37.0. The manifest pins
[Mathlib](https://github.com/leanprover-community/mathlib4/commit/b19a33db3379b26e9dd8e640ee93c4f0548fca0a).

```sh
lake exe cache get
lake build
lake env lean --run CheckSignatures.lean
lake env lean CheckAxioms.lean
lake env lean CheckStatements.lean
```

The only expected warnings are the 37 deliberate placeholders in the
Mathlib-only [Challenge.lean](Challenge.lean). The signature check loads
separate environments, checks all 37 theorem types and nine definition
bodies, and rejects a solution importing the challenge. The Comparator
configuration keeps `definition_names` empty. [CheckStatements.lean](CheckStatements.lean)
loads only the challenge and Mathlib in a fresh process. It checks the
uniform conclusions and second row against explicit types, unfolds the
counting predicate and Davenport constant, and constructs split extensions,
lengths above threshold, two coordinate rows of kernel order $n$, and
a nonempty planar class. For each remaining $m$, the integer moment
curve gives $m+3$ admissible columns with unit weights, even at $q=m$.
The audit checks both new uniform reductions and derives the original
projection hypothesis from their common input. It runs independently
of the proof library.

With matching LeanExport and Nanoda executables on the path, run

```sh
lake env leanexport Solution -- $(python3 -c 'import json; print(*json.load(open("comparator.json"))["theorem_names"])') > .lake/exports.jsonl
cat > .lake/nanoda.json <<'JSON'
{
  "export_file_path": ".lake/exports.jsonl",
  "num_threads": 8,
  "stack_size_bytes": 268435456,
  "permitted_axioms": ["propext", "Quot.sound", "Classical.choice"],
  "unpermitted_axiom_hard_error": true,
  "nat_extension": true,
  "string_extension": true,
  "pp_to_stdout": true,
  "print_success_message": true
}
JSON
lake env nanoda_bin .lake/nanoda.json
```

The clean Wave 5 build took 60.988 seconds for 151 Lean files (16,443 lines).
The independent check covered 47,395 declarations with zero errors.
An extended run checked 47,435 declarations with zero errors after adding
the following library results.

```text
UniformCount.Switch.pool_bound
UniformCount.full_rank_round
UniformCount.Columns.plane_span
UniformCount.Columns.realize_site
UniformCount.Columns.incidence
UniformCount.Columns.all_multiples
UniformCount.Columns.survival
UniformCount.Columns.coset
UniformCount.plane_line
UniformCount.plane_zero
UniformCount.trivial_intersection
UniformCount.row_of_plane
UniformCount.Columns.selection_of_critical
UniformCount.Columns.polynomial_witness
UniformCount.Columns.selection_cost
UniformCount.Columns.face_cost
UniformCount.Columns.planar_width
UniformCount.Columns.PlanarModel.tail
UniformCount.Levels.boundary_run
UniformCount.Levels.pointed
UniformCount.Levels.shortening
UniformCount.Levels.packet_gap
UniformCount.projectionInput_of_critical
UniformCount.projectionInput_of_small_critical
UniformCount.projectionInput_of_small_planes
UniformCount.normalized_case
UniformCount.Planar.finite_exclusion
UniformCount.Columns.critical_large
UniformCount.Columns.Expensive.total_bound
UniformCount.Columns.compress_failure
UniformCount.Columns.short_transfer
UniformCount.plane_of_selection
```
