# Uniform kernel sums and the rank-three Davenport constant

This Lean 4.37.0 project proves the sharpness example and several special
cases of [the paper](https://github.com/manthedan/lonely-runner/blob/7f55c62bd64c8ba499829fa2367e935d21c255ba/uniform-count/README.md).
**The general forms of Theorems 1 and 2 remain open in this formalization.**
[Solution.lean](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/Solution.lean) exports 31 unconditional results and six
conditional reductions. Wave 6 proves the two-row exclusion for every
$m\ge6$ and `Columns.Critical k` for every $k\ge5$. Four cases of supported
selection remain, with $2\le m\le5$ and $k=m-1$ allowed marks. It suffices
to consider at most eight pairwise nonparallel integer triples with
rational weights. The normalized planar case is complete for all $m\ge2$.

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
| `supported_short_site` | In rank at most three, total weight above eight gives a supported site of cost below $1+\delta$ for every $\delta>0$. |
| `supported_selection_reduction` | The full supported selection family is equivalent to the bounded-list cases for $2\le m\le5$. |
| `planar_exclusion` | The terminal planar exclusion `PlanarCase m` holds for every $m\ge2$. |
| `plane_case_large` | The two-row exclusion `PlaneCase m` holds for every $m\ge6$, including the full-rank branch. |

## Conditional results and the exact remaining boundary

The reductions `kernel_sums_exact_sequence_of_selection` and
`davenport_uniform_asymptotic_of_selection` assume only

```lean
∀ m : ℕ, 2 ≤ m → m ≤ 5 → Columns.BoundedSelection m
```

[The predicate](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/Defs.lean) uses at most eight pairwise
nonparallel vectors in $\mathbb Z^3$. Each weight is a positive rational
at most one. Their sum exceeds $m+2$. For any $q\ge m$, any column marks
in $C_q$ and any set $A$ of $m-1$ nonzero marks, find a nonempty support
with positive real counts strictly below capacity and integer coefficients
on that support giving the same vector and a mark outside $A$. The integer
coefficients can be negative. Coordinates, denominators and group orders
are unbounded. At eight columns, the generated lattice must contain
half of at least one column and the midpoint of two distinct columns.
The integer coefficients in these two conditions can use the entire
list. In the required selection, every nonzero integer coefficient
must lie on the positive real support.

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
$2\le m<B$. [PaperIndex](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PaperIndex.lean) proves that
`PlaneCase m` just for $2\le m\le5$ suffices as well.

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

The first two conditions come from [Induction.lean](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/Induction.lean).
The two-row assertion is proved for any requested $L$, with $H$ depending
only on $m,L,\varepsilon$. Thus an argument excluding these configurations
can choose the tolerable loss before seeing the height or kernel bound.

## Projection and selection proof map

[PaperIndex](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PaperIndex.lean) gives two sufficient inputs
for the projection proof. `projectionInput_of_bounded` takes the
bounded-list statement above. `projectionInput_of_small_critical` takes
`Columns.Critical k` for $1\le k\le4$, with $k=m-1$ allowed marks.
Each route now uses the proved `planar_case`.

### Dimension two and the split

* [PlaneCorrection](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlaneCorrection.lean) constructs a scaled
  inverse on the column span, including deficient ranks. [PlaneSamples](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlaneSamples.lean)
  and [PlaneStage](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlaneStage.lean) turn comparisons against
  fixed representatives into exact relations or a bounded correction.
  [PlanePool](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlanePool.lean), [PlaneTest](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlaneTest.lean)
  and [PlaneIteration](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlaneIteration.lean) perform the pool
  tests and subgroup descent. [PlaneLabels](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlaneLabels.lean)
  accounts for the positions used by the refinement.
* [PlanePhases](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlanePhases.lean) first tests the vector
  exchanges. If the lifted quotient already has the required mark
  containment, the procedure stops. Otherwise a violating site provides
  the target needed to bound the kernel intersection and start the
  lifted iteration. [PlaneBudget](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlaneBudget.lean),
  [PlaneFixed](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlaneFixed.lean) and [PlaneUniform](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlaneUniform.lean)
  pay for both phases and pass to real counts uniformly in $q$.
* [ThirdProjection](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/ThirdProjection.lean) proves the split.
  [PlaneReduction](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlaneReduction.lean) uses the full-rank
  transfer on the third-row branch. In [Defs](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/Defs.lean),
  `PlanarCase` keeps the length, short-zero, period and survival conditions
  above, takes $L\ge4$ and $\varepsilon L\ge4$, and permits loss $2n/L$.
  The surviving classes have distinct bounded integer pairs $y_i$ and
  values $c_i$ in $G/K$ respecting all integral relations, with
  $\pi(K)\subseteq\ker F$. Every site represented in the contracted
  box of class counts $[N_i/L,(1-1/L)N_i]$ has every lift of its
  quotient mark in $A$.

### Selection

[MomentCarry](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/MomentCarry.lean) and [SupportedMoment](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/SupportedMoment.lean)
use signed binomial coefficients and a large prime avoiding the orders
of the finitely many relevant site classes modulo their support lattices.
[SelectionWitness](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/SelectionWitness.lean) gives the one-mark
case. [SelectionMinimal](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/SelectionMinimal.lean) and
[ConeMix](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/ConeMix.lean) prove aperiodicity, survival after
removing a unit and the lower cost bound on all representations of a
supported site. [ParityEnergy](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/ParityEnergy.lean) and
[ParityCompression](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/ParityCompression.lean) discretize the
weights, minimize integer energy by halving and averaging, then merge
equal particles. The pullback preserves the real site without increasing
cost. It makes no assertion about the support of an integer witness.

[ShortSupport](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/ShortSupport.lean) lifts short zeros modulo
a sufficiently large prime on their actual support. [SupportCaps](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/SupportCaps.lean)
bounds the mass of a line by one and a plane by three in the absence
of such a selection. [SelectionPlane](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/SelectionPlane.lean)
uses the short planar selection and induction on the number of allowed
marks. The base case follows from the supported moment theorem.

### Wave 6 and the eight-direction bound

[Available](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/Available.lean) composes the real and integral
representations needed to pull a supported selection back to the
original list. [HullTransfer](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/HullTransfer.lean) proves
that this property persists under limits of the weights and under a
transfer to a point of the convex hull with zero. [HullMinimum](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/HullMinimum.lean)
minimizes the weighted sum of squared lengths on a compact set.
[HullSupport](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/HullSupport.lean) restricts to positive weights.
Strict convexity forces each available point of the hull to be a vertex.
Here availability means that a nonnegative real representation has
positive entries on the support of an integer representation.

[RayParity](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/RayParity.lean) takes parities in the lattice
generated by the current list, including on a plane. [HullVertex](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/HullVertex.lean)
excludes a midpoint if its positive coefficients allow a representation
on the whole cone. [HullPlanes](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/HullPlanes.lean) bounds
each plane by three columns. [OddPlane](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/OddPlane.lean)
shows that if two columns share a nonzero parity then their plane has
at most two odd columns.

[HullSector](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/HullSector.lean) uses descent on an integral
minor to find new parity classes between two rays. [ParitySlots](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/ParitySlots.lean)
associates each repeated parity with a missing nonzero parity.
[SlotCount](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/SlotCount.lean) proves that different classes
cannot use the same missing parity and that a class of three needs
two missing parities. Counting the used and missing parities
bounds the list by eight. Equality requires an even column.
[PlaneParity](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlaneParity.lean) proves that equality also
requires a repeated parity. Thus in [HalfSite](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/HalfSite.lean)
a minimizing list of mass above seven has an unsupported lattice point
formed by one or two counts of $1/2$.

[EightDirections](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/EightDirections.lean) proves
`Columns.critical_five` since weight above $3+k$ exceeds eight for
$k\ge5$. It also transfers a failure to rational weights on the same
active list. [BoundedSelection](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/BoundedSelection.lean)
proves the equivalence for the four remaining cases.
[ShortRound](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/ShortRound.lean) and [ShortTransfer](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/ShortTransfer.lean)
turn the short supported site into a short vector zero in bounded
full-rank charts. [PlaneReduction](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlaneReduction.lean)
therefore gives `PlaneCase m` for $m\ge6$ independently of the smaller cases.

### Remaining selection cases

[SelectionReduction](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/SelectionReduction.lean) reduces the
problem to positive weights at most one and $k$ allowed marks avoiding
zero, of total **column weight** above $3+k$. The generated lattice
contains every integer point of its real span in the new coordinates.
The alternatives still to exclude are

* one or two allowed marks,
* a nonzero global site of cost at most one with no supported integer
  representation even after mixing counts on its face, or
* exactly three allowed marks and a compression to seven parities.

For $k=4$ the reduced list must have eight columns because the total
exceeds seven. The half-count result identifies an unsupported point
but does not exclude the mark configuration. For $k=3$ the alternative
with seven parities can also occur in the reduction. The facet analysis
and the remaining color arguments, including saturation, reflection
and the index-two moment argument, are open.

### Planar limit

[SiteCoordinates](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/SiteCoordinates.lean) and
[PlanarModel](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlanarModel.lean) put the lattice of all kernel
sites in integer coordinates. They preserve subset incidence, cancellation
of zero-column sums modulo $K$, and mark containment on the real box.
[PlanarLines](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlanarLines.lean) proves the vertical mass
bound in every basis. [WidthReduction](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/WidthReduction.lean)
minimizes the sum of the two widths and tests integral shears.
[WidthSlices](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/WidthSlices.lean) and [MovingLattice](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/MovingLattice.lean)
bound the longer width by lifting integer levels inside the contraction.
[PlanarWidth](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlanarWidth.lean) applies this to the actual
quotient, giving (8) with bound $8m/\sigma$. [PlanarTightness](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlanarTightness.lean)
bounds the mass outside radius $R>0$ by the first moment divided by $R$.

[NormalizedCase](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/NormalizedCase.lean) proves that it suffices
to handle the planar configurations above with a bound $C$ on the weighted
first moment of the new integer columns. For any $C>0$ and prescribed
lower bound on $L$, the exclusion may choose $L$ before the original
height bound. The estimate does not require bounded character order.
[ShortSlices](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/ShortSlices.lean) counts partial runs on
distinct quotient levels. [BoundaryRun](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/BoundaryRun.lean)
proves return to the horizontal subgroup and the pointed-ray contradiction
given the terminal-color condition. [BoundaryGrowth](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/BoundaryGrowth.lean)
proves growth upon restoring the shortened interval and the final
inequality given the off-line mass bound.

[PlanarGrid](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlanarGrid.lean) and
[PlanarSlack](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlanarSlack.lean) retain finitely many
positive types and correct the displacement from all lower endpoints
using two retained columns. The first moment controls that displacement
uniformly. [PlanarResidual](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlanarResidual.lean) transfers
deletion survival to the retained types. [PlanarPackets](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlanarPackets.lean)
counts disjoint packets in the original list, including rounding losses.

[PlanarSurvivors](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlanarSurvivors.lean) derives the mark
and cost restrictions in every basis. [PlanarExclusion](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlanarExclusion.lean)
straightens a cheap site and reduces to a half-plane. With the longer
horizontal reach at most one, [PlanarShort](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlanarShort.lean)
forces $m=2$ and applies the packet bound. Otherwise
[PlanarRay](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlanarRay.lean) forces both reaches above one.
[FirstLevel](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/FirstLevel.lean) confines the height-one
off-axis slice to one gap between consecutive integers, even after
spending the unused cost horizontally. [LevelSpread](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/LevelSpread.lean)
uses the two bounding slopes to obtain a wide interval on that level
and too many marks. This bypasses the general translated count under
line caps, which remains unformalized as a separate theorem.

[PrunedExclusion](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PrunedExclusion.lean) and
[PlanarClosure](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlanarClosure.lean) finish `NormalizedCase m`
and `PlanarCase m` for every $m\ge2$. The truncation radius, mesh and
loss denominator are chosen before the height bound.

See [Groups](https://github.com/manthedan/lonely-runner/blob/7f55c62bd64c8ba499829fa2367e935d21c255ba/uniform-count/groups.md), [Projection](https://github.com/manthedan/lonely-runner/blob/7f55c62bd64c8ba499829fa2367e935d21c255ba/uniform-count/projection.md), [Limits](https://github.com/manthedan/lonely-runner/blob/7f55c62bd64c8ba499829fa2367e935d21c255ba/uniform-count/limits.md),
[cyclic selection](https://github.com/manthedan/lonely-runner/blob/7f55c62bd64c8ba499829fa2367e935d21c255ba/cyclic-selection/README.md) and
[translated colors](https://github.com/manthedan/lonely-runner/blob/7f55c62bd64c8ba499829fa2367e935d21c255ba/cyclic-colors/README.md).

## Wave 3 proof map

* [RowExchange](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/RowExchange.lean) orients the smallest
  nonzero absolute row height $w$ positively. All first arms use pivot
  positions of height $w$. Exchanging $w$ copies of another height $z$
  against $z$ pivot copies (moving negative terms to the second arm)
  implements a class relation. [RowSamples](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/RowSamples.lean)
  charges each position a bounded family of comparisons. The estimates
  give either exact class relations in a smaller quotient or a bounded
  correction to the next row.
* [RowFill](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/RowFill.lean) and [RowCover](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/RowCover.lean)
  turn coverage into a short vector zero. Positive blocks of $w$ entries
  advance by at least $w$ pivot units. A negative class can instead cancel
  the initial pivots with a bounded final adjustment. This avoids the
  lifted phase in dimension one. [RowSize](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/RowSize.lean)
  proves the $w^3$ torsion allowance and common-kernel bound.
  [RowTest](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/RowTest.lean), [RowDescent](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/RowDescent.lean)
  and [RowBudget](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/RowBudget.lean) pay for all tests and losses.
  [SecondProjection](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/SecondProjection.lean) and
  [PlaneProjection](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlaneProjection.lean) assemble the result.
* [ClassRelations](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/ClassRelations.lean) realizes generators
  of the integer relation kernel as disjoint arms. [Incidence](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/Incidence.lean)
  factors the quotient map through the column lattice. It keeps the
  whole preimage of the marks in unscaled coordinates, including sites
  outside the $n$-multiples. [PlaneVolume](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlaneVolume.lean)
  proves Groups (2) using a basis of the generated lattice.
  [LatticeRound](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/LatticeRound.lean) bounds the integral
  correction by a finite set of possible discrepancies.
  [SiteFill](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/SiteFill.lean) reserves endpoints and realizes
  each permitted target given a covering pool and two-sided slack.
* In full rank [ClassSplit](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/ClassSplit.lean) discards at
  most $2m$ exceptions from each concentrated vector class and splits it
  into at most $(m-1)!$ constant classes. [FullClasses](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/FullClasses.lean)
  excludes any remaining diffuse class on a used support.
  [FullFibre](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/FullFibre.lean) proves annihilation on all
  relations from bounded generators. [UniformSites](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/UniformSites.lean)
  chooses open representations uniformly on the finite set of sites.
  [SupportedTransfer](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/SupportedTransfer.lean) and
  [FullTransfer](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/FullTransfer.lean) use a finite capacity
  grid and all supports simultaneously. The cutoff is independent of
  the cyclic order and the integer witness.
* [PlaneLimits](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlaneLimits.lean) proves quantitative
  zero-column and line bounds and the last trivial-intersection deduction.
  [Survival](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/Survival.lean) proves a finite form of Limits (9)
  with one rounding loss per type. [Allocation](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/Allocation.lean)
  and [FractionalPackets](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/FractionalPackets.lean) allocate
  integer packets from arbitrary feasible fractional demands.
  [Horizontal](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/Horizontal.lean) applies this to the zero
  class and every positive-negative pair.

## Wave 2 proof map

* [PlanePacking.lean](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlanePacking.lean) proves the prime
  short-zero lemma and inducts on the smaller modulus.
  [BoxPacking.lean](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/BoxPacking.lean) uses disjoint Alon–Dubiner
  packets. [CubeFactors.lean](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/CubeFactors.lean) splits off
  successive coordinates of maximal image order at prime powers.
  [SmallSubgroup.lean](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/SmallSubgroup.lean) gives the quadratic
  and cubic size lower bounds of Groups §1 quantitatively.
* [PoolGrowth.lean](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PoolGrowth.lean) proves a cover, descent
  or new row given robust generation and a valid exchange budget.
  [DigitGrowth.lean](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/DigitGrowth.lean) groups digit lengths
  until their product reaches the truncation scale.
  [FourierProjection.lean](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/FourierProjection.lean) controls
  exceptional weight using translation boundaries. [ExtendRow.lean](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/ExtendRow.lean)
  uses finite duality to extend the reduced character.
  [FirstProjection.lean](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/FirstProjection.lean) iterates the
  test on actual subgroups. In dimension zero, a covering pool cancels
  one unused position, giving a short zero.
* [PoolBound.lean](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PoolBound.lean) proves Projection (4) for
  labeled covering pools given a fillable site. It includes the disjoint
  configuration deletion and permits all subsequent subgroups.
* [FullRank.lean](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/FullRank.lean) proves the fixed-support
  rounding step given integral relations spanning the real correction,
  sufficient slack, and mark containment for feasible counts. Its bound
  is independent of the integral representative. [LiftConcentration.lean](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/LiftConcentration.lean)
  supplies the exceptional-lift bound. [LineSites.lean](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/LineSites.lean)
  and [PlanarSlices.lean](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PlanarSlices.lean) give the
  one-dimensional coset count and the long-slice planar result.

## Other proof details

* [Carry.lean](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/Carry.lean) lifts each coordinate generator.
  On a projected zero, the binomial coefficient of order $p^k$ recovers
  the corresponding carry modulo $p$. Multiplication by one linear
  factor per forbidden mark then gives Boolean cancellation in
  [PrimeKernel.lean](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/PrimeKernel.lean).
* [Marks.lean](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/Marks.lean) appends a deleted block to every
  residual witness, including the empty set. Unless the residual tuple
  already has a zero sum, including the empty set adds a distinct mark.
  This proves the induction for large $m$ without spending any surplus.
* [Transfer.lean](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/UniformCount/Transfer.lean) compresses disjoint blocks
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
Mathlib-only [Challenge.lean](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/Challenge.lean). The signature check loads
separate environments, checks all 37 theorem types and nine definition
bodies, and rejects a solution importing the challenge. The [Comparator configuration](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/comparator.json)
keeps `definition_names` empty and enables Nanoda. [CheckStatements.lean](https://github.com/manthedan/lonely-runner/blob/formalize-uniform-count/uniform-count/lean/CheckStatements.lean)
loads only the challenge and Mathlib in a fresh process. It checks the
uniform conclusions and second row against explicit types, unfolds the
counting predicate and Davenport constant, and constructs split extensions,
lengths above threshold, two coordinate rows of kernel order $n$, and
a nonempty planar class. For each remaining $m$, the integer moment
curve with the initial column doubled gives $m+3$ admissible columns
with unit weights, even at $q=m$. The check supplies explicit integer
representations for both required halves at eight columns.
The audit checks both uniform reductions and derives the original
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

The clean Wave 6 build took 91.038 seconds for 164 Lean files (18,116 lines).
The independent check of the 37 exports covered 47,506 declarations with zero errors.
An extended run checked 47,606 declarations with zero errors after adding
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
UniformCount.Columns.Vertex.count
UniformCount.Columns.Vertex.eight
UniformCount.Columns.Vertex.eight_pair
UniformCount.Columns.Vertex.cheap_half
UniformCount.Columns.critical_five
UniformCount.Columns.Expensive.eight
UniformCount.Columns.eight_failure
UniformCount.Columns.selection_of_four
```
