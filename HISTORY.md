# History

What each wave and sprint added, newest first. An entry describes the project as it stood
at the time, and later work may supersede it. [STATE.md](STATE.md) says what is true now.
For the current card of any claim named here, run `python3 native/query_graph.py --show CLAIM_ID`.

Add a new entry directly below this line and leave the older ones as they are.

## Deletions and rational times, 1 January 2027

- **Six terms.** [Two complementary proofs](native/blueprints/midnight_near.md) give a lower bound of sharp worst-case order in long blocks of retained upper-half entries near a progression. The strict triple argument alone fails on some sparse changes. The closed-time proof keeps isolated points.
- **Original speeds.** The [distribution of attainable distances](native/blueprints/midnight_clearance.md) is sharp to leading order, even with a single replacement.
- **Rational times.** At height 3n, [seven samples](native/blueprints/midnight_exits.md) test each low interval exactly. The reduction leaves a density bound open.
- **Fixed cutoff.** For sublists of small additive energy, [bounded ratio lists](native/blueprints/midnight_lists.md) capture negligible gated weight. The prime valuation application has additional hypotheses. The uniform estimate remains open.
- **Limits.** Independent AI reviews are archived with the proofs. Human review is pending. The general Lonely Runner Conjecture and the unrestricted six-term test remain open. No numerical onset or priority is claimed.

## Optimal replacements in a progression, 31 December 2026

- **Free placement.** The [free-location proof](native/blueprints/replication_limit.md) answers `OPEN_REPLICATION_LIMIT`. After $`m`$ replacements in $`Q[1,N-1]`$, with $`m\to\infty`$, $`m=o(N)`$ and $`\log^* N=o(m)`$, doubling suitably placed omissions gives the optimal leading strict safe length. It improves strictly on terminal placement. Any two near minimizers agree up to $`o(m)`$ omissions and insertions. Speeds outside $`Q\mathbb Z`$ and arbitrarily tall replacements are allowed.
- **Exact finite search.** The [search program and proof](native/blueprints/frontier_paired_search.md) give a paired minimum and an attaining list of index changes for $`N>4m`$. An explicit size condition identifies this with the unrestricted optimum. For each fixed positive $`m`$ the condition holds for all sufficiently large $`N`$ and the bit cost is polynomial in the length of $`N`$.
- **Ordinary races.** The [original-list test](native/blueprints/frontier_cutoff.md) uses pair-sum frequencies. In an almost cover, either the high-degree labels almost cover at the requested accuracy, or a fixed list of majority ranks detects an excess of simultaneous hits. The required upper bound at a fixed cutoff and the Lonely Runner Conjecture remain open.
- **Audit and sources.** Fresh AI reviews used one model family under the sprint instructions. The [placement](native/replays/replication_limit/audit_report.md) and [degree](native/replays/frontier_cutoff/audit_report.md) reviews include blind reconstructions. The [program review](native/replays/frontier_paired_search/audit_report.md) records the repaired installation and limits on large examples. These results have no human or formal verification. Added `INPUT_KMY_VARIANCE` to the premises of `THM_POLYNOMIAL_HEIGHT_MAJORITY` because [equation (11)](archive/legacy/polynomial-height/denominators.md) uses it directly. All earlier assurance classifications are unchanged.

## External Sprint 10 (29 December 2026, merged on 31 December)

**External Sprint 10** adds 22 AI-audited theorems, eight barriers and one question in eight packages. It also gives a card to an older theorem of this project that it uses. Everything was checked as for Sprints 3 and 5 below. In this entry $`N`$ counts all runners and speeds may have any size. Each speed $`v`$ blocks an arc around every point $`a/v`$, and the *overlap* at radius $`c/N`$ is the length of the times that lie in the arcs of two different points.

- **Two radii detect a progression.** A list of at most $`N`$ speeds is within $`o(N)`$ of some $`g\{1,\dots,N-1\}`$ if and only if its strict safe length and its overlap at a quarter of the radius $`1/N`$ both tend to zero ([proof](native/blueprints/sprint10_two_radius.md), `THM_S10_TWO_RADIUS`). For large $`N`$, a list of at most $`N-1`$ speeds therefore has clearance at least $`1/N`$ when its overlap just below a quarter of the radius is small (`THM_S10_CLOSED_TIME`), and in particular when all but $`\delta N^2`$ pairs satisfy $`v+w\le(4+\delta)N\gcd(v,w)`$ (`THM_S10_PAIR_TEST`).
- **Near a progression.** Replacing up to a small fixed share of $`g\{1,\dots,N-1\}`$ by speeds of any size keeps the clearance at least $`1/N`$ (`THM_NEAR_DILATES`). This is the project's [theorem of 16 December](archive/legacy/bounded-height/replacement.md), which had no card until now and has been audited in full.
- **Arcs that hardly overlap.** At the full radius they cover at most $`6/\pi^2`$ of the circle in the limit, with equality only when almost all of some $`b\{1,\dots,\lfloor N/2\rfloor\}`$ is present ([proof](native/blueprints/sprint10_packing.md)). On the times left free by part of a progression that is separated from the list, overlaps vanish exactly when they vanish on the whole circle ([proof](native/blueprints/sprint10_transfer.md)).
- **Next to part of a progression.** On the times left free by $`g\{1,\dots,\lfloor CN\rfloor\}`$ with fixed $`C<1`$, the number of hits by the other speeds cannot stay in a set without two consecutive integers, and if its mean there is at most $`1`$, the strict safe length is bounded below. At $`C=1`$ this fails ([proof](native/blueprints/sprint10_windows.md)). A half-progression with separated further speeds, $`N-1`$ in all, has strict safe length bounded below ([proof](native/blueprints/sprint10_contacts.md)). For one extra speed the [limit law](native/blueprints/sprint10_one_speed.md) is explicit. With separated further speeds, versions of both hold when only terms [selected by a bounded rule](native/blueprints/sprint10_marked.md) are taken from the progression (`THM_S10_MARKED_HIT`, `THM_S10_ADJACENT_COUNTS`).
- **New question.** `OPEN_FIXED_CUTOFF_TRIPLES` asks whether lists with few additive quadruples can have more triples of simultaneous hits than independent speeds when only times with at most $`K`$ hits are counted. The answer is no at $`K=3`$, and $`K\ge4`$ is open, with [two barriers](native/blueprints/sprint10_fixed_cutoff.md).

## External Sprint 9 (27 December 2026, merged on 31 December)

**External Sprint 9** adds 24 AI-audited theorems, two falsified claims and three questions in ten packages, checked in the same way. Here $`n`$ counts all runners, and speeds may have any size.

- **Half of a progression is enough.** For large $`n`$, a list of at most $`n-1`$ speeds that contains all but $`\eta n`$ of $`G\{1,\dots,\lfloor n/2\rfloor\}`$ for some $`G`$ has clearance at least $`1/n`$ (`THM_S9_HALF_SAFE`). If the strict safe length of such lists tends to zero, they contain almost all of $`G\{1,\dots,n-1\}`$ or of $`\frac G2\{1,\dots,n-1\}`$ ([proof](native/blueprints/sprint9_half.md)). For a prefix longer than half, only the first case occurs ([proof](native/blueprints/sprint9_prefix.md)). The constants are not effective, and shorter prefixes are open (`OPEN_S9_SHORT_PREFIX`).
- **Equality.** A list of $`n-1`$ speeds that contains such a longer prefix and has strict safe length zero is the progression with some terms replaced by multiples of themselves, and its safe times are exactly the reduced $`a/(Gn)`$ ([proof](native/blueprints/sprint9_equality.md)).
- **Erasing two speeds.** For large $`n`$, a list has a safe time if and only if some two speeds can be erased so that a random safe time of the others hits each erased speed with probability below $`1/2`$ ([proof](native/blueprints/sprint9_pair_laws.md)). The proof uses `THM_POLYNOMIAL_HEIGHT_MAJORITY`, which rests on a preprint, and is not effective. A single law that works for all speeds up to $`n^2`$ can fail beyond (`FALSE_S9_SAME_LAW_ALL_HEIGHTS`).
- **Near a progression with many holes,** [one probability law](native/blueprints/sprint9_translated_law.md) on the strictly safe times hits every translated arc with probability $`O(1/s)`$, where $`s`$ is about the number of holes.
- **Divisors.** If a majority of the speeds has controlled height and the strict safe length is zero, all but $`o(n)`$ of the integers up to $`n`$ [divide a speed](native/blueprints/sprint9_orders.md) after a common rescaling.
- **Two exact examples.** Changing an inserted speed $`2q`$ to $`2q+1`$ raises the number of arcs needed to cover the safe times [by exactly one](native/blueprints/sprint9_replacement.md). For lists near $`D\{1,\dots,n\}`$, the first $`D`$ at which fewer than half of the lifts of a time can be guaranteed safe together [is 10005](native/blueprints/sprint9_first_modulus.md).
- **A linear test for replacing a speed.** Delete one speed and give each interval of safe times of the others an unknown. Whenever at most six of these intervals, repeats allowed, contain times that add up to an integer, require their unknowns to add up to the same integer. If these equations contradict each other and $`n\ge6`$, every replacement speed is at distance at least $`1/6`$ at some safe time of the others ([proof](native/blueprints/sprint9_six_term.md)). One such contradiction covers 65,536 races with 36 runners (`THM_S9_SIX_TERM_FAMILY`). If every race had a deletion with a contradiction, the conjecture would follow (`OPEN_S9_SIX_TERM_DELETION`). When there is no contradiction, there need not be a speed that stays closer than $`1/6`$ (`FALSE_S9_SIX_TERM_CONVERSE`).
- **Fewest strictly safe fractions.** For $`8\le n\le21`$ [a table](native/blueprints/sprint9_witness.md) gives the smallest number of strictly safe reduced fractions with denominator at most $`6n`$, over lists of $`n-1`$ speeds up to $`3n`$ that miss an eighth, a sixth or a quarter of $`n`$ terms of every $`G\{1,\dots,\lfloor n/2\rfloor\}`$. A second program confirms part of the table, and `THM_S9_WITNESS_MINIMA` says which part. Whether the number is at least $`c_\varepsilon n^2`$ for large $`n`$ when each list misses $`\varepsilon n`$ terms is open (`OPEN_S9_HALF_PREFIX_DENSITY`).

## External Sprint 5 (26 December 2026, merged on 31 December)

**External Sprint 5** adds 44 AI-audited theorems and one barrier in 28 packages. It ran before Sprints 6–8 but was merged after them, so one of its theorems is already contained in a Sprint 6 theorem and is marked superseded. An independent AI check compared every proof with its card before the import. The `review.md` in each replay folder says what was checked and corrected. Below, $`n`$ counts all runners, and unless stated otherwise the lists have at most $`n+o(n)`$ speeds through $`\lfloor9n/4\rfloor`$ and either vanishing strict length or few missed tests.

- **Rates instead of structure.** For every fixed height $`C<3`$, [constant rates within each parity](native/blueprints/sprint5_homogeneous.md) force one of the two grids. If the rates only have limits at $`1`$ and $`2`$, these limits satisfy [an inequality](native/blueprints/sprint5_traces.md) with equality for the two grids alone. At every fixed height $`C<8/3`$, a failure must select a positive share of the odd integers just below $`2n`$ ([proof](native/blueprints/sprint5_descent.md)).
- **One missing ingredient suffices for the doubled grid.** This holds with few odd labels in $`(n/2,n]`$ ([proof](native/blueprints/sprint5_upper.md)), with few odd speeds in all up to height $`3n`$ ([proof](native/blueprints/sprint5_upper_endpoint.md)), and with few evens missing together with their doubles and few upper odds whose double is missing ([proof](native/blueprints/sprint5_reflection_odd.md)). The ordinary grid follows from few missing upper evens, few selected multiples of four in $`(n,2n]`$ and few speeds above $`2n`$ ([proof](native/blueprints/sprint5_fusion_bands.md)), and the first of these conditions is not needed ([proof](native/blueprints/sprint5_four_windows.md)). If almost no evens of $`[1,n]`$ are missing, tests at reduced fractions alone force one of the two grids ([proof](native/blueprints/sprint5_sparse_evens.md)).
- **What a failure at $`9/4`$ must look like.** Somewhere in [a finite list of places](native/blueprints/sprint5_dyadic_uniform.md) many missing labels share a small prime factor and almost none is free of them. The list has [many odd speeds with few small prime factors](native/blueprints/sprint5_differences.md), [three middle classes modulo 6](native/blueprints/sprint5_middle.md) (also at $`7/3`$), [two prime deficits](native/blueprints/sprint5_exterior.md) and [a biased divisor for more than half of the odds](native/blueprints/sprint5_saturation.md). The prime sets $`\{3,5,7\}`$ and $`\{3,5,11\}`$ are [excluded under local detection](native/blueprints/sprint5_saturation_next.md).
- **Deletions and insertions in a progression.** At any height there are [an exact formula for deletions and sharp orders for insertions](native/blueprints/sprint5_strips.md) and an $`O(n\log n)`$ [algorithm](native/blueprints/sprint5_sweep.md) for deletions. Through $`9n/4`$, [a linear-time search](native/blueprints/sprint5_pivot.md) finds a strictly safe time near $`2[1,n]`$. The [least strict length](native/blueprints/sprint5_minimum.md) with exactly $`r=o(n)`$ holes is known to leading order for deletions alone and near $`2[1,n]`$ through $`9n/4`$.
- **Which tests are needed.** Through $`9n/4`$, [one finite family of times](native/blueprints/sprint5_orders.md) decides whether the strict length vanishes. Counting the distinct missed rows instead of the missed times does not (`BARRIER_S5_DISTINCT_ROWS`).

The checks also settled part of four open questions, whose texts now say what is left: `OPEN_W80E_S15_AND_MIXED`, `OPEN_W33B_BELOW_288`, `OPEN_W30B_BELOW_HALF_AFTER_THIRD` and `OPEN_W79E_UNIT_TILING_C94`.

## External Sprint 3 (26 December 2026, merged on 31 December)

**External Sprint 3** adds 30 AI-audited theorems, one falsified claim and one question in 13 packages, checked in the same way. Sprint 4 had already answered the question (`OPEN_S3_LINEAR_EXCESS_FREE_G`), and four theorems are contained in later ones and marked superseded. Lists are as above. A hole is a label of $`[1,n]`$ that $`V`$ omits.

- **How many holes fit.** With few odd holes above $`n/2`$ and few holes $`q`$ whose double is missing too, [saturation](native/blueprints/sprint3_saturation.md) keeps their number below $`(5/12-c)n`$ through height $`3n`$. Under further conditions, [ordinary denominators alone](native/blueprints/sprint3_blocks.md) keep the lower holes and the upper holes $`\equiv2\pmod 4`$ together below $`(1/3-c)n`$.
- **Doubles must be present.** [Removing residue classes](native/blueprints/sprint3_stripes.md), [exact incidence](native/blueprints/sprint3_incidence.md) and [nearby omissions](native/blueprints/sprint3_spacing.md) force many doubles of upper holes to be selected when there are many lower holes. Replacing such doubles by their halves opens strictly safe time in proportion to their number.
- **Single holes that force safe time.** Given few holes of certain other kinds, they lie near $`n/4`$ ([proof](native/blueprints/sprint3_eight.md)), at $`n/2`$ ([proof](native/blueprints/sprint3_other_half.md)) and near $`2n/3`$ ([proof](native/blueprints/sprint3_centers.md)), with [local](native/blueprints/sprint3_centers_residues.md) and [two-prime](native/blueprints/sprint3_centers_torus.md) matching laws.
- **A refuted shortcut.** The proposed prime floor for the linear program fails (`FALSE_S3_PRIME_HALF_LP_FLOOR`, [joint rows](native/blueprints/sprint3_joint.md)). A [residue graph](native/blueprints/sprint3_permutation.md) gives the obstruction at equality.

## Replication sprint, 31 December 2026

[One replacement can cover two omissions](native/blueprints/replication.md). Among arbitrary new integer speeds, doubling gives the sharp leading minimum of strict safe length for consecutive terminal omissions. For omissions at $`N-2i`$ on an even grid, tripling a specified subset saves about 11.4% over doubling those same omissions. [The exact 42-runner example](native/replays/replication/Example.md) shows the sign reversal.

The [review map and replay](native/replays/replication/blueprint.md) cover 22 AI-audited results, four falsified strengthenings and two open questions. In particular, one missing partner can spoil near minimality. The proposed limit when the positions are free has no independent review. Unrestricted Lonely Runner remains open.

## External Sprints 4, 6, 7 and 8

**External Sprints 4, 6, 7 and 8** add 42 AI-audited results in 27 packages. [The two-replacement theorem](native/blueprints/sprint8_outliers.md) (`THM_S8_OUTLIERS_TWO`) resolves `OPEN_W20A_R2_CLASSIFICATION`. For $`n\ge9`$ it classifies equality after replacing two speeds in a scaled grid of $`n-1`$ speeds, with no upper bound on the insertions. The original question keeps its historical `OPEN` status.

These 27 packages add 42 AI-audited theorems and 22 objects. The replays check finite computations and certificates. The analytic steps rely on the arguments in the blueprints.

**Two replacements at arbitrary heights.** [Sprint 8](native/blueprints/sprint8_outliers.md) proves `THM_S8_OUTLIERS_TWO`. For $`n\ge9`$, remove $`gq_1,gq_2`$ from $`g[1,n-1]`$ and insert two distinct positive integers outside the grid. Then $`L(V)\ge1/n`$. Write $`d_i=n-q_i`$. Equality holds exactly when the insertions can be paired with the holes as $`gk_iq_i`$, where each integer $`k_i\ge2`$ satisfies $`2k_id_i<n`$ and $`[d_i,k_id_i)`$ contains no integer coprime to $`q_i`$. Taking $`g=1`$ and $`n=k+1`$ resolves `OPEN_W20A_R2_CLASSIFICATION` for every $`k\ge8`$. Both holes exceed $`k/2`$ and satisfy the acceleration criterion. The original card retains its historical `OPEN` status.

- **Sprint 4** gives an [exact cubic for clear measure](native/blueprints/sprint4_cubic.md) when selected upper-half speeds are doubled, and [grid stability with few upper odd omissions](native/blueprints/sprint4_wide.md).
- **Sprint 6** combines a [unit-class estimate](native/blueprints/sprint6_floor.md) with a [repaired certificate](native/blueprints/sprint6_support.md) to force five middle residue classes away from both grids at height $`9/4`$ under the stated tests.
- **Sprint 7** relates [a single free order to grid stability](native/blueprints/sprint7_edge.md) under two bands of tests below height three. The [corrected gap proof](native/blueprints/sprint7_gap.md) uses a uniform lower bound in Step 10 and allows the equality threshold to depend on the limiting profile.
- **Sprint 8** also compares [clear measure and reduced fractions](native/blueprints/sprint8_farey.md) and proves [coverage equivalences for periodic masks](native/blueprints/sprint8_mesh.md).

## External Sprints 1–2

**External Sprints 1–2** add 16 AI-audited theorems and two falsified packing claims. For $`n-1`$ distinct positive integer speeds through $`\lfloor9n/4\rfloor`$, $`n\ge3`$, [strict clearance](native/blueprints/sprint2_clearance.md) exceeds $`1/n`$ if at least 499 times as many labels are missing in the lower half of $`[1,n]`$ as in the upper half. [Find a rational time](native/replays/sprint2_clearance/find_time.py) by passing the speeds as integer arguments.

These 11 packages add 16 AI-audited theorems and two falsified claims. Here $`n`$ counts all runners and the speed ceiling is $`H=\lfloor9n/4\rfloor`$ unless stated otherwise.

- **Strict clearance.** For $`n-1`$ distinct positive integer speeds, let $`a,b`$ count missing labels in $`[1,n/2]`$ and $`(n/2,n]`$. For $`n\ge3`$ and $`a\ge499b`$, the [strict window proof](native/blueprints/sprint2_clearance.md) gives at least $`M=\max(1,(a-499b)^2/12000000)`$ reduced fractions of denominator strictly between $`n`$ and $`3n`$ with clearance above $`1/n`$, and $`p_n(V)\ge M^2/(40an^3)`$. The [ordinary packing proof](native/blueprints/sprint2_ranges.md) supplies the analytic bounds. [Parity and mixed packing](native/blueprints/sprint2_packing.md) includes counterexamples to requiring every row to meet a lower-half omission or requiring one uniform choice.
- **Structure away from the grids.** For lists of size at most $`n+o(n)`$ a fixed linear distance from both grids, [four populations](native/blueprints/sprint2_mixed.md) must each have linear size if the ordinary and shifted tests miss only $`o(n^2)`$ indices. The proof combines the [first grid gap](native/blueprints/sprint2_high.md), [paired upper omissions](native/blueprints/sprint2_exterior.md), [modulo-four count](native/blueprints/sprint2_four.md), [even omissions](native/blueprints/sprint2_even.md) and [odd interior speeds and second grid gap](native/blueprints/sprint2_odd.md).
- **Alternative tests.** The [parity proof](native/blueprints/sprint_astra_parity.md) is accompanied by an [ordinary-fraction reformulation](native/replays/sprint_astra_parity/triangle.md) for $`2n\le H\le18n/7`$. The [stationary profile](native/blueprints/sprint_stationary.md) and [six-step counting proof](native/replays/sprint_stationary/elementary.md) exclude sublinear periods across the full window. The [periodic margin](native/replays/sprint_stationary/periods.md) also allows translations, dilations and sparse edits.

## Wave 80E and Waves 82A–82D

**Wave 80E and Waves 82A–82D** add 19 AI-audited results and three open questions. [82A](native/blueprints/wave82a.md) forces mass above 0.5365 for zero-miss charts with $`b=1`$ and height at most 17/5 at every conductor. [82C](native/blueprints/wave82c.md) excludes a single adelic lattice copy in dimensions six and seven at threshold 1.6049.

Sol’s AI reviews cleared 19 theorems and barriers. Three new questions remain open.

- [80E](native/blueprints/wave80e.md) excludes 14 of 15 residue pairs and 6 of 20 triples modulo 6 for middle support at heights 9/4, 7/3 and 12/5. The exterior doubling bound reaches 12/5. The pair {1,5} and mixed profiles remain among the cases in `OPEN_W80E_S15_AND_MIXED`.
- [82A](native/blueprints/wave82a.md) combines two-line tests with the ray bound to force mass above 0.5365 for zero-miss charts with $`b=1`$ through height 17/5 at every conductor. Taller candidates remain in `OPEN_W82A_TALL_UNSCANNED_FLOOR`.
- [82B](native/blueprints/wave82b.md) shows that polynomial-height almost covers agreeing up to $`o(N)`$ speeds with a full proper symmetric rank-two box with growing sides agree up to $`o(N)`$ speeds with one dilated initial interval. The sparse sample existence question remains open.
- [82C](native/blueprints/wave82c.md) excludes one adelic lattice copy in dimensions at least six at threshold 1.6049. `OPEN_W82C_RESIDUAL_COUNT_JOIN` retains windows in dimensions three through five and the realization problem.
- [82D](native/blueprints/wave82d.md) extends the heavy chart exclusion through height 201/200 under positive translated-part miss, predecessor closure through prime 31 up to negligible exceptions and two prefix comparisons. [81D](native/blueprints/wave81d.md) Step 9 now takes both residues odd, so odd cell indices give even differences.

## Waves 81A–81D

**Waves 81A–81D** add 15 AI-audited results and three open questions. [81A](native/blueprints/wave81a.md) extends the all-conductor height bound to 3 for zero-miss charts with $`b=1`$. [81B](native/blueprints/wave81b.md) proves the additive cylinder independently and gives a single-grid subcover of relative size at least $`211/400`$ in the bounded-rank regime described in the state report. [81C](native/blueprints/wave81c.md) excludes single adelic lattice copies in dimensions at least eight and tightens the four-count bound. [81D](native/blueprints/wave81d.md) gives a local exclusion test for heavy unit-height charts.

Sol’s AI reviews cleared 15 theorems and barriers after revisions, including a second pass on 81C. Three new questions remain open.

- [81A](native/blueprints/wave81a.md) forces mass above 0.5364 for zero-miss $`C\le3`$ charts with $`b=1`$ at every conductor. The taller unscreened case remains open in `OPEN_W81A_TALL_UNSCANNED_FLOOR`.
- [81B](native/blueprints/wave81b.md) gives a single-grid almost subcover of lower limiting relative size at least $`211/400`$ for polynomial-height almost covers with bounded-rank tight mass $`1/2\le c\le94/125+d`$, where $`d`$ is the internal ownership deficit fraction. The independent additive cylinder proof leaves the historical `THM_ADDITIVE_CYLINDER` at `DOUBLE_AUDITED`. The sparse sample question is `OPEN_W81B_POWER_SPARSE_SAMPLE`.
- [81C](native/blueprints/wave81c.md) excludes one adelic lattice copy in dimensions at least eight at threshold 1.6049. Under fourth-level transport and the budget, the $`B=4`$ mass cutoff is $`m<14244/10000`$ for unit lengths and $`m<14354/10000`$ for variable lengths with exact pairs. `OPEN_W81C_RESIDUAL_COUNT_JOIN` records the remaining count laws and realization gap.
- [81D](native/blueprints/wave81d.md) excludes heavy unit-height charts in IIb-2 under positive limiting translated-part miss, monotone total and even densities, and prime predecessor closure through 31 up to negligible exceptions. It also bounds completion cost by packet spread and proves a strict burst gap for sufficiently narrow bands.

## Wave 79E and Waves 80A–80D

**Wave 79E and Waves 80A–80D** add 19 AI-audited results and four open questions. [80B](native/blueprints/wave80b.md) closes the grid assembly and promotes `THM_GRID_INPUT`, completing **4 of 4 foundational structure audits**. [79E](native/blueprints/wave79e.md) bounds Case 1 middle mass at $`C=7/3`$. [80A](native/blueprints/wave80a.md) bounds unit-cell spillover, [80C](native/blueprints/wave80c.md) proves contiguous support, and [80D](native/blueprints/wave80d.md) removes speed bands from the partial sweep bound.

Sol’s AI review cleared 19 new theorems and barriers. Four new questions remain open. Wave 80B received an unconditional acceptance without revisions and explicit approval to promote `THM_GRID_INPUT`.

- [79E](native/blueprints/wave79e.md) forces middle mass at least $`1/1600`$ at $`C=7/3`$ and excludes parity-only four-band Case 1 profiles at $`C=9/4`$. General unit tiling remains open.
- [80A](native/blueprints/wave80a.md) forces mass above 0.5375 under zero miss when $`s_1(\rho)\ge99/200`$. A uniform floor outside the conductor screens remains open.
- [80B](native/blueprints/wave80b.md) closes `OPEN_W79B_GRID_ASSEMBLY` via `THM_W80B_GRID_INPUT_COMPLETE`, now the sole dependency of `THM_GRID_INPUT`. The historical question retains its `OPEN` card and therefore still appears in the generated index. The separate prime-path extension is also audited.
- [80C](native/blueprints/wave80c.md) proves contiguous support and excludes two independent identical adelic lattice copies at 1.6049 in dimensions above two for bounded measurable sections and in dimension two for the default interval. Residual count-law exclusion and realization of the globally elected count both remain open.
- [80D](native/blueprints/wave80d.md) bounds the chart proportion without speed bands in branch IIb-2. For fixed bands, completion by a single mark has a sharp intensity cost. Whether almost coverage forces zero splits remains open.

## Wave 79A–79D

**Wave 79A–79D** adds 18 AI-audited results and three open questions. [79A](native/blueprints/wave79a.md) bounds primitive-ray mass. [79B](native/blueprints/wave79b.md) proves the rough-composite sieve and label-cut spectrum. [79C](native/blueprints/wave79c.md) excludes the planar Haar lattice with an interval section. [79D](native/blueprints/wave79d.md) studies simultaneous chart avoidance and recurrent bursts.

After Sol’s AI review and revisions, all 18 new theorems and barriers are `AUDITED` with unconditional dependencies in the graph. Of the three questions added here, Wave 80B resolves the grid assembly.

- [79A](native/blueprints/wave79a.md) forces more than 0.1960 mass outside each half-length primitive ray under zero miss. The conductor bound exceeds 0.5427 for at most six distinct primes under the stated layer hypotheses. A uniform floor outside the fixed screens remains open.
- [79B](native/blueprints/wave79b.md) proves the rough-composite planar sieve, direction concentration and the ordinary spectrum estimate with a label cut. Wave 80B completes the downstream assembly.
- [79C](native/blueprints/wave79c.md) characterizes count coupling and excludes the Haar-averaged planar lattice with interval section at 1.6049. The remaining count laws and their connection to the effective-cover argument still require proof.
- [79D](native/blueprints/wave79d.md) uses a joint affine action to test simultaneous chart avoidance. Recurrent bursts alone do not guarantee that a single profinite mark can encode every division decision.

## Wave 78A–78C

**Wave 78A–78C** adds 15 AI-audited results, one unaudited proof and four open questions. [78A](native/blueprints/wave78a.md) studies zero-miss charts. [78B](native/blueprints/wave78b.md) proves a prime-modulus planar sieve and a polynomial-height dichotomy. [78C](native/blueprints/wave78c.md) separates the asymptotic and exact-LRC cases in the Master Reduction Theorem.

Gemini Helium xhigh authored the bundles. After the Codex gpt-6.2-sol xhigh review, 15 results are AI-audited, one proof remains unaudited and four questions remain open. Three audited results retain conditional dependencies through the twelve-speed input.

- [78A](native/blueprints/wave78a.md) reduces independent-bit coverage to the Boolean core. The mass floor for general marked charts remains open. The marginal-repair barrier and rough-conductor bounds are conditional.
- [78B](native/blueprints/wave78b.md) establishes the prime-modulus planar sieve and a polynomial-height dichotomy at effective intensity 1.504. The ordinary spectrum lemma remains unaudited and Wave 80B proves `THM_GRID_INPUT` via the label cut. The weighted Poisson estimate fails.
- [78C](native/blueprints/wave78c.md) gives a unique tight covering chart for hypothetical failures at fixed $`c\le94/125`$ and classifies the remaining exact-LRC cases. The finite-atlas refinement is conditional. The Master Reduction leaves both the tight-chart and remainder questions open.

## Wave 77A–77E

**Wave 77A–77E** adds 21 AI-audited results, one unaudited grid proof and three open questions. [77A](native/blueprints/wave77a.md) proves the dilation and finite atlas bounds without the twelve-speed input. [77B](native/blueprints/wave77b.md) shows why matching limiting single and pair moments can still leave a clearance deficit. [77C](native/blueprints/wave77c.md) bounds exceptional sizes uniformly across prime bands. [77D](native/blueprints/wave77d.md) rules out collective coverage by independent finite-mass charts when none covers alone. [77E](native/blueprints/wave77e.md) clears three legacy structure audits.

All 21 new AI-audited results have unconditional dependencies in the graph. Three new questions remain open. The grid proof `THM_W77E_GRID` is unaudited and the separate proof of `THM_GRID_INPUT` was audited in Wave 80B.

- [77A](native/blueprints/wave77a.md) replaces the twelve-speed premise for the dilation and finite atlas conclusions with a ten-speed estimate of $`4/69`$. The block scores alone admit positive-miss examples. `OPEN_W77A_HIGHER_INTERACTIONS` asks how actual gate coverage restricts them.
- [77B](native/blueprints/wave77b.md) gives the conditional fiber law for separated blocks. For aligned three-term progressions every conditional single and pair moment tends to its Poisson value while the clearance deficit tends to $`p_G(2/N^2)(1-4/N)>0`$ for $`N`$ at least six.
- [77C](native/blueprints/wave77c.md) bounds exceptional sizes for strict clearance uniformly across prime valuation bands. `OPEN_W77C_SUBLATTICE` retains the unrestricted majority question.
- [77D](native/blueprints/wave77d.md) proves that independent charts of finite total mass cover only if one covers alone. `OPEN_W77D_COUNT_JOIN` asks whether coupling a dilation-invariant remainder count to chart miss forces cost above $`16049/10000`$.
- [77E](native/blueprints/wave77e.md) clears `THM_STRUCT_DUAL_FREIMAN`, `BARRIER_LOW_DET_NOT_ADDITIVE` and `THM_DENSE_GRAPH_INPUT`. For actual runner sets, small pair energy gives an all-size improvement past $`3/4`$ via Palm and an asymptotic implication at $`94/125`$.

## Wave 76A–76E

**Wave 76A–76E** adds eight AI-audited theorems, two AI-audited barriers and one open question. [Wave 76A](native/blueprints/wave76a.md) proves $`L(V)>1/(k+1)`$ for every $`k\ge3`$ when a strict majority of the distinct positive integer speeds share the highest 3-adic valuation. The threshold is sharp by $`\{1\}`$ and $`\{1,2\}`$.

The eight new AI-audited theorems and two AI-audited barriers have unconditional dependencies in the graph. One new question remains open.

- [76A](native/blueprints/wave76a.md) proves strict unshifted clearance $`L(V)>1/(k+1)`$ for every $`k\ge3`$ when more than half the speeds have maximal 3-adic valuation. At $`k=7`$ four ternary shells always suffice and three can fail.
- [76B](native/blueprints/wave76b.md) forces mass at least $`1/360`$ in $`(1,13/8)`$ for actual Case 1 profiles at $`C=9/4`$. With support above one confined to $`(7/4,2)`$, full even marks and a fixed admissible odd mask, the combined strip and four-direction tests cost at least $`9/8`$. Each test separately admits a profile of mass below one.
- [76C](native/blueprints/wave76c.md) clears any fixed number of full lower grids simultaneously with a fast tail on a uniformly positive measure of times for large $`N`$. The earlier tail proportions still apply, even when the tail touches the highest grid.
- [76D](native/blueprints/wave76d.md) forces the unique multiple of 25 in a failing ten-speed corner to be divisible by 15,125. No eight other speeds can agree up to sign modulo 125. `OPEN_W76D_DEEP_ORBITS` asks whether all nine remaining powers of eleven can be excluded.
- [76E](native/blueprints/wave76e.md) shows that either unrestricted outsider bound in `OPEN_W74E_COMPACT_LOADS` is equivalent to asymptotic clearance for the designated grid majority with arbitrary complement. A three-gate example preserves the separate rescaled laws and pair moments but violates joint dilation on a gate void and a fringe hit.

## Wave 75A–75E

**Wave 75A–75E** adds nine AI-audited theorems and five open questions. [Wave 75B](native/blueprints/wave75b.md) proves $`k`$ distinct positive integer speeds have $`L(V)>1/(k+1)`$ for $`k\ge2056`$ if at least $`\lceil k/2\rceil+2`$ speeds have 2-adic valuation within three of the maximum. [Wave 75C](native/blueprints/wave75c.md) excludes a stationary lift of the last of three projected contact tables from Wave 73C.

All nine new AI-audited theorems have unconditional dependencies in the graph. Five new questions remain open. The unrestricted order question stays under `OPEN_W74E_COMPACT_LOADS`.

- [75A](native/blueprints/wave75a.md) forces 27 positive coordinates for every second-round cover of mass at most ten at $`(C,N)=(4,11)`$. It gives $`\gamma_1(13)\le859/72`$ at $`C=3`$ and $`\limsup\gamma_0/N\le3360235/4234464`$. The unrestricted gap between ranks zero and one remains open.
- [75B](native/blueprints/wave75b.md) proves $`L(V)>1/(k+1)`$ for $`k\ge2056`$ if at least $`\lceil k/2\rceil+2`$ speeds lie in the top four 2-adic levels. With only a strict majority, at most $`B^{o(1)}`$ sizes per dyadic block $`2B<k+1\le4B`$ remain possible exceptions.
- [75C](native/blueprints/wave75c.md) tracks successive contacts to exclude a stationary lift of the maximizing ratio-two table in `EX_W73C_COUPLED`. The mixed-band tail proportions reach $`809/1000`$ at ratio two and $`159/200`$ at ratio three.
- [75D](native/blueprints/wave75d.md) rules out two multiples of 25 in the ten-speed reduction. At a failing corner the sole multiple of 25 must have zero start and be divisible by 125. The case of nine remaining speeds is open.
- [75E](native/blueprints/wave75e.md) proves a sharp worst-case uncovered count of order $`n/\log(2M)`$ for fixed apertures and $`1\le M\le cn/\log n`$ grids. For edits of multiples of 12 through height $`20(n-1)`$, clearance $`1/n`$ holds for large $`n`$ with at most $`n/25`$ holes regardless of insertion type. Two further ranges allow more holes under restrictions on insertions.

## Wave 74A–74E

**Wave 74A–74E** adds nine AI-audited theorems and five open questions. [Wave 74B](native/blueprints/wave74b.md) settles the remaining odd sizes. For every $`k\ge16`$, if more than half of the $`k`$ distinct positive integer speeds have 2-adic valuation within two of the maximum, then $`L(V)>1/(k+1)`$.

All nine new AI-audited theorems have unconditional dependencies in the graph. Five new questions remain open. The graph retains the original `OPEN_W73B_ODD_TAIL` card resolved by 74B.

- [74A](native/blueprints/wave74a.md) gives $`\limsup \gamma_0/N\le746741/940992`$ for speeds below $`3N`$. For odd $`N`$ with $`\varphi(N)/N`$ bounded away from zero, near-optimal covers have linear discrepancy in both profile tests. At $`(3,13)`$ a first-round cover has mass $`215/18`$. The four unrestricted second-round crossings remain open.
- [74B](native/blueprints/wave74b.md) excludes all 117 surviving cells from Wave 73B by tracking periodic endpoint phases. For every $`k\ge16`$, if more than half the speeds have 2-adic valuation within two of the maximum, then $`L(V)>1/(k+1)`$.
- [74C](native/blueprints/wave74c.md) extends the uniform mixed-band tail proportion to $`15061/20000`$. Consecutive gaps and marked windows rule out stationary lifts of the first two tables in `EX_W73C_COUPLED`. Wave 75C excludes the third table.
- [74D](native/blueprints/wave74d.md) reduces possible failures of $`1/11`$ clearance for ten speeds with one arbitrary start to primitive sets of maximum at most 15,487,963,315,898 with exactly one or two multiples of 25 and at least seven units modulo 11. Wave 75D excludes the case of two multiples. The unrestricted case remains open.
- [74E](native/blueprints/wave74e.md) forces linearly many speeds outside a grid family under the compact coverage and majority hypotheses. For edits through height $`20k`$, up to $`6/17`$ of insertions may lie outside multiples of $`G\in\{2,4,6,12\}`$ when all holes count. A separate test for $`G=2`$ removes several score requirements.

## Wave 73A–73E

**Wave 73A–73E** adds ten AI-audited results and five open questions. [Wave 73D](native/blueprints/wave73d.md) proves clearance of at least $`1/10`$ for any nine distinct positive integer speeds with seven zero starts, one half start and one arbitrary real start. [Wave 73B](native/blueprints/wave73b.md) proves strict clearance under a strict majority in the top three 2-adic levels for every even $`k\ge16`$ and every odd $`17\le k\le2^{33}-1`$.

The nine new AI-audited theorems and one AI-audited barrier have unconditional dependencies in the graph. Five new questions remain open.

- [73A](native/blueprints/wave73a.md) gives $`\limsup \gamma_0/N\le4457/5616`$ for speeds below $`3N`$. For odd $`N`$ with $`\varphi(N)/N`$ bounded away from zero, even near-optimal fractional covers have linear interval discrepancy. In four finite cases, deleting speed $`2N`$ forces $`\gamma_2>N-1`$.
- [73B](native/blueprints/wave73b.md) rules out both nine-outsider orbits at $`k=19,20`$ by testing through denominator 1024. A strict majority in the top three 2-adic levels gives strict clearance for every even $`k\ge16`$ and every odd $`17\le k\le2^{33}-1`$. The replay checks 1,193 terminal certificates and leaves 117 possible cells at depth 32 for larger odd sizes.
- [73C](native/blueprints/wave73c.md) extends the mixed-band conclusions to tail proportions through $`15053/20000`$ uniformly, $`101/125`$ at ratio two and $`397/500`$ at ratio three. Projected contact tables pass the incidence tests at costs $`13/8`$ and $`8/5`$ respectively. Wave 74C excludes stationary covers realizing these two tables.
- [73D](native/blueprints/wave73d.md) proves $`L(V;e_i/2+\alpha e_j)\ge1/10`$ for any nine distinct positive integer speeds, distinct indices $`i,j`$ and real $`\alpha`$, without height or divisibility restrictions. The quinary argument settles the two-half corner. Wave 72D and the one-coordinate fold give the arbitrary second start.
- [73E](native/blueprints/wave73e.md) uses shared-center energy to extend the $`\Omega(n/\log n)`$ outsider bound to dispersed loads under the new partition tests. For edits through height $`20k`$ satisfying the order tests, up to 20% of insertions may lie outside multiples of $`G`$, or 25% for $`G=4`$.

## Wave 72A–72E

**Wave 72A–72E** adds ten AI-audited results and five open questions. [Wave 72D](native/blueprints/wave72d.md) settles the remaining nine-speed case. For any nine distinct positive integer speeds with eight zero starts and one arbitrary start, some time gives clearance at least $`1/10`$.

All ten new AI-audited theorems have unconditional dependencies in the graph. Five new questions remain open. The graph retains the original `OPEN` card for the question resolved by 72D.

- [72A](native/blueprints/wave72a.md) gives $`\limsup \gamma_0/N\le743/936`$ for speeds below $`3N`$. Every first-round cover pays a linear penalty in excess mass plus the discrepancy of clipped weights on residue intervals. The bound on excess mass alone remains open.
- [72B](native/blueprints/wave72b.md) shows that for a strict majority in the top three 2-adic levels, at most $`B^{o(1)}`$ odd values of $`k`$ per dyadic block $`2B<k+1\le4B`$ can cover all tested shells. In the two nine-outsider orbits at $`k=19,20`$, continuous failure requires at least eight speeds of valuation two or three.
- [72C](native/blueprints/wave72c.md) extends the Wave 69C mixed-band conclusions to tail proportions up to $`6009/8000`$ at every fixed ratio and $`1601/2000`$ at ratio $`5/2`$. The specific contact table `EX_W71C_MATCH` cannot arise from a covering packet law. Other tables at cost $`13/8`$ remain possible.
- [72D](native/blueprints/wave72d.md) resolves `OPEN_W71D_EIGHT_LIGHTS`. For any nine distinct positive integer speeds, eight zero starts and one arbitrary start, clearance reaches at least $`1/10`$. A grid of denominator $`10H`$ handles both remaining corners with stationary speed $`H`$ divisible by 125. The replay checks all 7,035 slope orbits.
- [72E](native/blueprints/wave72e.md) counts unions of divisibility events to handle shared denominators in dense grid families. Under the majority, load and resonance hypotheses, strict failure forces $`\Omega(n/\log n)`$ speeds outside the family. For edited grids meeting the extremal order tests, up to 15% of insertions may lie outside the multiples of $`G`$.

## Wave 71A–71E

**Wave 71A–71E** adds ten AI-audited results and six open questions. For odd $`17\le k\le32767`$, a strict majority in the top three 2-adic levels gave strict clearance except possibly at $`k=19`$.

All ten new AI-audited results have unconditional dependencies in the graph. Of the six questions added in Wave 71, Wave 72D resolves `OPEN_W71D_EIGHT_LIGHTS`.

- [71A](native/blueprints/wave71a.md) proves that for speeds below $`3N`$, every first-round Chvátal–Gomory cover pays a linear penalty in excess mass plus distance from the 108-class profiles. For speeds below $`4N`$ at $`N=10`$, round two first forces mass above $`N-1`$.
- [71B](native/blueprints/wave71b.md) removes the height bound for $`k=2B+3`$ with $`B\ge16`$ a power of two. Together with Wave 70B this proves strict LRC for a strict majority in the top three 2-adic levels for every odd $`17\le k\le32767`$ except possibly 19.
- [71C](native/blueprints/wave71c.md) matches recovered endpoints to earlier losses. Under the Wave 69C mixed-band hypotheses, the tail proportion can reach $`321/400`$ at ratio two and $`3/4+1/20000`$ at every fixed ratio. A periodic mixture shows why the projected matching tests alone cannot exclude cost $`13/8`$.
- [71D](native/blueprints/wave71d.md) proves clearance at least $`1/10`$ for nine distinct positive integer speeds with one arbitrary start and eight zero starts unless exactly one primitive speed is divisible by 25. In a failing zero- or half-start corner that speed must be stationary and divisible by 125.
- [71E](native/blueprints/wave71e.md) bounds the number of speeds outside dense families of dilates from below by $`\Omega(n/\log n)`$ under strict failure, a fixed majority margin and restrictions on reduced numerators. It also proves LRC for edits satisfying the top-order tests and the allowance for speeds outside multiples of $`G`$, without per-core budgets or seed-length bounds.

## Wave 70A–70E

All ten new AI-audited results have unconditional dependencies in the graph. Five new questions remain open.

- [70A](native/blueprints/wave70a.md) determines the first Chvátal–Gomory round forcing mass above $`N-1`$ for speeds below $`4N`$ through $`N=9`$. The first case requiring two rounds is $`N=8`$, where the second round forces mass at least $`43/6`$.
- [70B](native/blueprints/wave70b.md) proves strict LRC for a strict majority in the top three 2-adic levels for odd $`17\le k\le32767`$, except possibly $`k=2B+3`$ for powers of two $`B`$. It also classifies the two patterns of nine outsiders that cover the directed samples at $`k=19,20`$. Continuous failure for arbitrary lifts remains open.
- [70C](native/blueprints/wave70c.md) balances endpoint losses and recoveries by numerator class. Under the Wave 69C mixed-band hypotheses this gives uniform positive measure of strict clearance with up to $`633N/800`$ speeds in $`[M,2M]`$. The projected contact equations alone admit witnesses at tail proportions $`13/16`$ and $`7/8`$.
- [70D](native/blueprints/wave70d.md) proves clearance at least $`1/9`$ for eight distinct positive integer speeds with six zero starts, one half start and one arbitrary start after a common time translation. This includes every pair of half starts.
- [70E](native/blueprints/wave70e.md) extends the $`\Omega(n/\log n)`$ bound on uncovered speeds under strict failure to families of dilates with a fixed majority margin on boundedly many steps and controlled growth in ratio height. It also proves LRC for smooth-core edits under local multiplier restrictions that allow violations of divisor closure.

## Wave 69A–69E

**Wave 69A–69E** adds 13 AI-audited results and five open questions. Eight speeds with seven zero starts and one arbitrary start admit clearance at least $`1/9`$. For every $`k\ge16`$, a strict majority in the two highest adjacent 2-adic levels gives strict LRC. Other results address covering cuts, mixed speed bands, grid covers and edits to smooth seeds.

All 13 new AI-audited results have unconditional dependencies in the graph. Five new questions remain open.

- [69A](native/blueprints/wave69a.md) determines the first Chvátal–Gomory round forcing mass above $`N-1`$ on speeds below $`3N`$ for $`8\le N\le13`$. At $`N=13`$ the second round forces at least $`913/76`$, while the first admits mass 12.
- [69B](native/blueprints/wave69b.md) completes the odd case of the two-level majority theorem for $`k\ge16`$. With three protected levels, nine outside speeds are necessary and sufficient to cover the directed samples for $`16\le k\le20`$.
- [69C](native/blueprints/wave69c.md) gives uniform positive measure of strict clearance for sufficiently large $`N=k+1`$ with up to $`39N/50`$ speeds in $`[M,2M]`$, $`M\ge N`$, and the rest in $`[cN,CN]`$ for fixed $`0<c\le1`$ and $`C\ge2`$. The sharp tail budget remains open.
- [69D](native/blueprints/wave69d.md) proves clearance at least $`1/9`$ for eight distinct positive integer speeds with seven zero starts and one arbitrary start, settling the eight-speed part of `OPEN_W67E_FINITE_DEFECT`.
- [69E](native/blueprints/wave69e.md) shows that under strict failure, any fixed number of dilates of $`[2n]`$ misses $`\Omega(n/\log n)`$ speeds for $`n=k+1`$. It also proves LRC for simultaneous smooth-core edits under height, divisibility and divisor-closure conditions.

## Wave 68A–68E

**Wave 68A–68E** adds 11 AI-audited results and five questions. Wave 68C resolves the mixed-band question for sufficiently large sets, and 68D proves clearance of at least $`1/8`$ for seven speeds with five zero starts, one half start and one arbitrary start. The other results bound the first covering closure, extend strict clearance to two dyadic levels under size conditions, and constrain grid covers and edits to smooth seeds.

All 11 new AI-audited results have unconditional dependencies in the graph. Five new questions remain open.

- [68A](native/replays/wave68a/blueprint.md) gives a mass-12 point surviving every first-round Chvátal–Gomory cut at $`N=13`$, where the integral minimum is 13. A five-cycle packing raises the asymptotic lower bound for first-closure mass above $`3N/4`$.
- [68B](native/replays/wave68b/blueprint.md) proves strict LRC for even $`k\ge16`$ when the two highest adjacent 2-adic levels carry a majority. It also covers part of the odd range and characterizes feasibility of uniform slack in periodic transport.
- [68C](native/replays/wave68c/blueprint.md) resolves `OPEN_W67D_MIXED_BAND`, retained under its original graph status. For sufficiently large $`k`$, completing the integers in $`(k/4,k/2]`$ to $`k`$ speeds arbitrarily in $`[M,2M]`$ with $`M\ge k+1`$ gives a uniform positive measure of strict clearance times.
- [68D](native/replays/wave68d/blueprint.md) proves clearance of at least $`1/8`$ for seven speeds with five zero starts, one half start and one arbitrary start. This settles the seven-speed part of `OPEN_W67E_FINITE_DEFECT`. Wave 69D treats the eight-speed case.
- [68E](native/replays/wave68e/blueprint.md) uses missing orders near $`2(k+1)`$ to constrain affine grid covers. At height at most $`20k`$, strict failure for large $`k`$ requires a smooth seed longer than $`(2+\varepsilon)(k+1)`$ under the per-core budgets. The finite replay proves LRC for $`15\le k\le45`$ with core 1 fixed and the four specified seed steps.

## Wave 67A–67E

**Wave 67A–67E** adds 12 AI-audited results and six open questions. For $`k\ge4`$ speeds, strict LRC holds when more than half have maximal 2-adic valuation. The wave also classifies affine grid covers and minimal blockers, constructs translated windows, and limits possible failures for edited progressions and selected nonzero starts.

An OpenAI language model reviewed all five bundles, including a second pass on 67E. The graph adds 12 audited results with unconditional dependencies and six open questions. General LRC remains open.

- [67A](native/replays/wave67a/blueprint.md) gives a finite test for fixed families of affine grids with residue restrictions. A gap forces $`\Omega(N/\log N)`$ grids when $`L(V)\le1/N`$. Otherwise polylogarithmically many grids cover the consecutive set.
- [67B](native/replays/wave67b/blueprint.md) generates minimal blockers at $`C=3`$ from 25 potentially overlapping Farey types. At $`N=13`$, the pitch-two bound rounds up to 11 against an integral minimum of 13. A six-row cut excludes every pitch-two optimum.
- [67C](native/replays/wave67c/blueprint.md) proves strict LRC for $`k\ge4`$ when more than half the speeds have maximal 2-adic valuation. Exactly half suffices when $`k`$ is a power of two.
- [67D](native/replays/wave67d/blueprint.md) exhibits strict clearance where every admissible prefix average exceeds one. Translated windows certify clearance for selected cubic-height families even when every denominator through $`k+1`$ divides a speed.
- [67E](native/replays/wave67e/blueprint.md) shows that failure at $`k\ge15`$ and height at most $`20k`$ requires linearly many distinct hole cores in each Wave 66F seed. It also characterizes equality for simultaneous top-interval replacements and reduces eight speeds with one half start and seven with two to finite cases.

## Wave 66A–66F

**Wave 66A–66F** adds 15 AI-audited results and five open questions on general LRC. Short grid covers, 2-adic valuations and divisor grids give sufficient conditions for strict zero-phase clearance. The sprint also determines the sharp size bound for minimal blockers, treats selected half starts and proves LRC for edits confined to one smooth core under size and height restrictions. General LRC remains open.

The general LRC sprint adds 15 audited results with clean dependencies and five open questions. A Google language model reviewed A, B, E and F. An OpenAI language model reviewed C and D in a second pass. The general zero-phase problem remains open.

- [66A](native/replays/wave66a/blueprint.md) shows that for fixed $`0<\varepsilon<1`$ and large $`N=k+1`$, any set with $`L(V)\le1/N`$ needs $`\Omega_\varepsilon(N/\log N)`$ dilates of $`[1,\lfloor(1-\varepsilon)N\rfloor]`$ to cover it.
- [66B](native/replays/wave66b/blueprint.md) bounds inclusion-minimal blockers on $`[1,CN-1]`$ by $`3C-2`$, sharply for $`N\ge8C`$. At $`C=3,N=13`$ the fractional cover costs less than 12 while the integral minimum is 13. Stability remains open.
- [66C](native/replays/wave66c/blueprint.md) gives strict LRC for primitive sets when more than $`(3k-1)/4`$ speeds have maximal 2-adic valuation. For fixed nonempty even sector $`E`$, the infimum over finite odd sectors is the reciprocal of the least positive even integer dividing no member of $`E`$.
- [66D](native/replays/wave66d/blueprint.md) proves strict LRC for $`k\ge4`$ speeds in $`\bigcup_{d\mid q}d[1,\lfloor(k+1)/4\rfloor]`$ when $`2\le q<(k+1)/2`$. A family with a tail of large primes defeats several bounds based on a single modulus.
- [66E](native/replays/wave66e/blueprint.md) proves zero-phase LRC for eight speeds when none is divisible by 32 after gcd normalization. The same condition allows one arbitrary start. Further divisibility tests treat selected half starts for seven through ten speeds.
- [66F](native/replays/wave66f/blueprint.md) proves LRC for $`k\ge15`$ and height at most $`20k`$ when all edits to $`g[1,N]`$ ($`N\ge k`$, $`g\in\{2,4,6,12\}`$) share one core after removing factors of 2, 3, 5 and 7. Edits across cores remain open.

## Wave 65D

**Wave 65D** determines the global free-shift constant $`a_6=48/35`$. Exactly the six-term arithmetic progressions attain it. The [proof and replay](native/replays/wave65d/blueprint.md) impose no diameter bound.

For six distinct offsets the global free-shift minimum is $`a_6=48/35`$, attained exactly by arithmetic progressions (`THM_W65D_SIX_EXACT`). The [proof](native/replays/wave65d/blueprint.md) uses collision times and a residue tree to classify every integer set with $`6\Gamma<24/17`$ without a diameter cutoff. For $`3\le k\le6`$, the least largest-gap value off a line equals $`w_{k-1}`$ (`THM_W65D_NONCOLLINEAR`).

`THM_W65D_COLOUR_TYPES` proves attainment for all six residue types modulo 3 and determines four minima. The values for (4,2) and (4,1,1) remain open (`OPEN_W65D_COLOUR_MINIMA`), as does the noncollinear bound for $`k\ge7`$ (`OPEN_W65D_NONCOLLINEAR_SEVEN`). The [audit report](native/replays/wave65d/audit_report.md) records the three revisions. Run `python3 native/reproduce_all.py --wave wave65d` for the isolated replay.

## Wave 64

**Wave 64** settles the unrestricted Fourier degree at $`\Theta(m/\log m)`$ for coordinate radii at most $`c/m`$ with fixed $`c>0`$. The sharp lower leading constant remains open.

7 audited results with clean dependencies and one new question. Weighted signs give positive hyperplane cubature, closing the logarithmic degree gap (`THM_W64A_WEIGHTED_SIGNS`, Result K; `OPEN_W62D_DEGREE_GAP` now asks for the leading constant). Vanishing uncovered density forces contact concentration (`THM_W64B_CONTACT_CHAINS`), while time-domain reductions have limits (`BARRIER_W64B_TIME_DOMAIN`). Dispersion forces early arrival (`THM_W64C_DISPERSION`, `BARRIER_W64C_DENSITY`). For seven speeds with ratio $`\le32`$ the first-arrival supremum is $`26433/17672`$ (`THM_W64C_SEVEN`; `OPEN_W64C_TAIL`).

## Wave 62

**Wave 62** proves clearance of at least $`1/7`$ for six distinct positive integer speeds when at most two starts are nonzero after a common time translation.

17 audited results with clean dependencies. Six speeds with two arbitrary starts reach $`1/7`$ (`THM_W62C_TWO_SIX`). Hyperplane cubature and sparse affine cores (`THM_W62A_CUBATURE`, `THM_W62A_AFFINE_CORE`), local $`B_h`$ sums (`THM_W62D_LOCAL_SUMS`), majority concentration for late arrival (`THM_W62G_CONCENTRATION`), finite decision for fixed-residue shifted lifts (`THM_W62H_FINITE`), Sidon cut bounds (`THM_W62I_CUTS`), and `THM_W62E_TRANSFER` (Section 6).

## Waves 60–61

**Waves 60–61** give an explicit uniform free-shift margin and a counterexample of degree at most 111 to the proposed sign-free degree bound at 226 coordinates. Six distinct positive integer speeds with four zero starts, one half start and one arbitrary start attain clearance at least $`1/7`$.

Earlier free-shift bounds (since sharpened in Result J): an explicit margin and $`101/100\le a_6\le48/35`$. Singer numerators have $`O_C(k\log k)`$ exceptional cuts (`THM_W60B_NUMERATORS`). A degree-111 test at 226 coordinates refutes part (2) of `OPEN_W20B_HIGHER_DEGREE_RESIDUAL` (`THM_HARMONIC_TAPER`, `THM_WEIGHTED_SPARSE_EXTENSION`). Six speeds with four zero, one half and one arbitrary start reach $`1/7`$. `BARRIER_W60C_UNALIGNED` stays `PROVED_UNAUDITED`.

## Waves 58–59

**Waves 58–59** prove a uniform gap $`\inf_{k\ge3}a_k>1`$ for the free-shift problem and settle all sufficiently large square-order Singer lifts. Seven distinct positive integer speeds with at most one arbitrary start after translation attain clearance at least $`1/8`$.

$`S_6=55/42`$ unattained (`THM_W58C_SIX`); arithmetic progressions cannot force late arrival (`BARRIER_W58C_AP`). Uniform gap $`\inf_{k\ge3}a_k>1`$ (`THM_W58D_UNIFORM_SEPARATION`). All large square-order Singer lifts clear $`1/k`$ strictly (`THM_W58B_SQUARE`). Seven speeds with one arbitrary start reach $`1/8`$ (`THM_W58E_ONE_SEVEN`).

## Waves 56–57

**Waves 56–57** settle the five-speed first-arrival supremum and rule out rank-two crossing below one. After a time translation, five speeds with at most two nonzero starts attain clearance at least $`1/6`$, and six speeds with at most one attain at least $`1/7`$.

$`S_5=95/66`$ unattained (`THM_W56A_FIVE`). Positive miss probability under retained-band control (eight separated blocks exceed $`1/k`$). Six speeds with one nonzero start reach $`1/7`$, five with two reach $`1/6`$. `OPEN_W54A_CROSSING` resolved: $`\min k\Gamma>1`$ for each $`k`$. Conditional Poisson decomposition under prime dilation invariance.

## Waves 54–55

**Waves 54–55** add 22 AI-audited theorems and barriers. Five speeds attain clearance at least $`1/6`$ for every half start, even with one arbitrary phase change. The [coprime audit](native/replays/wave55g/blueprint.md) clears the remaining local draft inputs to the polynomial-height majority theorem.

22 audited theorems and barriers. All five-speed half starts survive at $`1/6`$, even with one phase change. Case 1 excluded through $`2+1/2048`$ (later extended). The Wave 55G audit clears the last local inputs to the polynomial-height majority theorem.

## Waves 52–53

**Waves 52–53** add 16 AI-audited theorems and barriers on exceptional lifts, shifted covers, Sidon cuts and marked dilation models. The corrected local replacement rule gives $`\limsup c_k\le 2888791/2916000`$. The [frontier index](FRONTIER_INDEX.md) lists all verification tiers.

16 audited theorems and barriers: lifts at $`q=6,8`$ without speed bound; the corrected replacement rule giving $`\limsup c_k\le2888791/2916000`$ (improves Fang); Sidon cut exceptions; marked dilation models.

## Wave 51 · Integrity

A 12-speed example gives $`k\bar L=6409391227/19884636200<32/99`$, refuting the proposed mean-window infimum (`FALSE_W51_MEAN_32_99`). Ten restored dependencies on six cards changed assurance. Validation now checks stated proof inputs against `depends_on`. The AST checker rejects inexact math and requires a visible `Fraction` operand for division in replays from Wave 51 onward.

## Waves 50, 56 and 58 · Rifford’s first-lap problem

Let $`S_k`$ be the supremum of the first time all runners reach distance $`1/(k+1)`$ or more from the origin, measured in laps of the slowest runner.

- **Four speeds.** The supremum $`S_4=31/45`$ is unattained. The strict bound for real speeds in `THM_W50A_FOUR` resolves `OPEN_W50O_FOURTAIL`.
- **Five speeds.** The unrestricted supremum $`S_5=95/66`$ is unattained for both real and integer speeds (`THM_W56A_FIVE`).
- **Six speeds.** The supremum $`S_6=55/42`$ is unattained for both real and integer speeds. Three open intervals of fastest-to-slowest ratios permit arrival after $`6/7`$ (`THM_W58C_SIX`).
- **Nine speeds.** An explicit nine-speed set gives $`S_9\ge 5050/3077`$ (`THM_W50O_LOWER`).
- **General case.** `THM_W50A_DECIDE` decides finiteness for each fixed $`k\ge 2`$. `THM_W50O_GAP` gives a residue test for earliest possible arrival and an upper bound for separated speeds. Fixed additive perturbations of dilated consecutive speeds eventually arrive in less than one lap (`BARRIER_W50O_CONSECUTIVE`). Growth with $`k`$ remains open.
