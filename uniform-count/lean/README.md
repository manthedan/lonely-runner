# Uniform kernel sums and the rank-three Davenport constant

This Lean 4.37.0 project proves the sharpness example and several special
cases of [the paper](https://github.com/manthedan/lonely-runner/blob/7f55c62bd64c8ba499829fa2367e935d21c255ba/uniform-count/README.md).
**The general forms of Theorems 1 and 2 remain open in this formalization.**
The two reductions in [Solution.lean](Solution.lean) take an explicit
two-row projection hypothesis. A separate full-rank transfer takes an
explicit supported selection hypothesis. No axiom supplies either.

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

## Conditional results and the exact remaining boundary

There are 20 unconditional exports and three conditional ones.
[`full_rank_of_selection`](UniformCount/FullTransfer.lean) excludes a
counterexample with bounded three-row labels and bounded kernel, assuming
[`Columns.Selection m`](UniformCount/Defs.lean). This is the supported
cyclic selection problem on integer triples at total weight above $m+2$.
It allows arbitrary cyclic marks and negative integer coefficients on
the selected support. Zero-weight slots can be dropped. A zero column
of positive weight gives a supported origin with integer coefficient zero.

[`projection_of_plane`](UniformCount/RowReduction.lean) and
[`projectionInput_of_plane`](UniformCount/PaperIndex.lean) reduce the
original projection hypothesis to [`PlaneCase m`](UniformCount/Defs.lean)
for $2\le m<B$. The reductions `kernel_sums_exact_sequence_of_projection`
and `davenport_uniform_asymptotic_of_projection` have this hypothesis.
Their conclusions use one threshold depending on the real tolerance alone,
uniform over unbounded $q$ without coprimality restrictions. The earlier
`RowCase` and its reduction remain available in the library.
`row_of_plane` proves that the new exclusion suffices for `RowCase`.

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

**Still open.** The general supported selection theorem (including
rank-three parity and moment arguments) and the translated short-slice
planar count are missing. In dimension two the exchange and filling
lemmas still need to be assembled into the vector and lifted pool tests,
including site existence, refinement to three rows, and the loss budget.
The planar branch needs the moving-lattice normalization, passage to
finitely many positive limiting types with simultaneous open-site
containment, and the cone and boundary arguments leading to the
horizontal inequality. These are required to prove `PlaneCase`.
See [Groups](../groups.md), [Projection](../projection.md), [Limits](../limits.md),
[cyclic selection](../../cyclic-selection/README.md) and
[translated colors](../../cyclic-colors/README.md).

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

The only expected warnings are the 23 deliberate placeholders in the
Mathlib-only [Challenge.lean](Challenge.lean). The signature check loads
separate environments, checks all 23 theorem types and six definition
bodies, and rejects a solution importing the challenge. The Comparator
configuration keeps `definition_names` empty. [CheckStatements.lean](CheckStatements.lean)
loads only the challenge and Mathlib in a fresh process. It checks the
uniform conclusions and second row against explicit types, unfolds the
counting predicate and Davenport constant, and constructs split extensions,
lengths above threshold and two coordinate rows of kernel order $n$.
This is an automated statement audit.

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

The independent check covered 46,235 declarations with zero errors.
An extended run checked 46,441 declarations with zero errors after adding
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
```
