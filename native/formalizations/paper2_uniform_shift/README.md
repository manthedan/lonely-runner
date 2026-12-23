# Paper 2: uniform separation for runners with a free common shift

Lean 4 package for the main results of
[`manuscript.tex`](../../../paper/uniform-free-shift-separation/manuscript.tex): the statements of
Theorems 1.1, 1.2, 1.3 and 1.4 completely.
Sources are in [`lean/`](lean). Toolchain `leanprover/lean4:v4.37.0`, Mathlib `v4.37.0`
(`b19a33db`), as in the sibling packages.

The circle `𝕋` is Mathlib's `UnitAddCircle`, whose norm is the distance to the nearest integer.
`Gamma V` is the paper's `Γ(V) = min_α max_{s,t} min_{v ∈ V} ‖s + α_v + v t‖` for a finite set `V` of
integers, `GammaRank V` is the version for `V ⊂ ℤʳ`, `aConst k` is `a_k = inf_{|V|=k} k Γ(V)`, and
`L1 v α` and `LTime v α` are `L₁(v; α) = max_{0≤t≤1} min_i ‖v_i t + α_i‖` and
`L(v; α) = sup_{t≥0} min_i ‖v_i t + α_i‖` for real speeds.

## What is proved

| Manuscript | Lean (`Paper2.`) | Statement |
|---|---|---|
| Thm 1.1 | `uniform_separation` | `a_k ≥ 1 + 10⁻⁶⁰⁰/2` for every `k ≥ 3` |
| Thm 1.1 | `one_lt_iInf_aConst`, `uniform_separation_paper` | `inf_{k≥3} a_k > 1`; and the weaker bound `a_k ≥ 1 + 10⁻³⁰⁰⁰⁰⁰⁰⁰⁰/2` printed in an earlier draft of the manuscript |
| Thm 1.1 | `exists_large_gap`, `separation` | for distinct integer speeds and all starting points, some arc between consecutive runners is longer than `(2 + 10⁻⁶⁰⁰)/k` at some time; `k Γ(V) ≥ 1 + 10⁻⁶⁰⁰/2` |
| Thm 1.1 | `uniform_separation_rank`, `uniform_separation_real` | the same bound for `V ⊂ ℤʳ`, and for distinct real speeds with real time |
| Thm 1.4 (i) | `sInf_real_eq_sInf_nat` | for all fixed phases the infimum of `L(v; α)` over distinct positive real speeds equals the infimum over distinct positive integer speeds |
| Thm 1.4 (i), free shift | `isGLB_real` | `a_k` is also the infimum of `k Γ` over `k` distinct real speeds, with real time |
| (Kronecker) | `exists_orbit_mem` | if `β` is linearly independent over `ℤ`, the half-line `τβ`, `τ ≥ 0`, is dense in the torus |
| §5.2 | `weight`, `integral_weight` | `f(t) = min(1, 2s - 1 + 2 min(t, 1-t))`, `s = 1/√2`, has `∫₀¹ f = 2(√2 - 1)` |
| §5.2 | `tangency`, `tangent_line` | `1 - (1-d)(4s - 2 + 2d) = 2(1 - d - s)²`, hence `4s - 2 + 2d ≤ 1/(1-d)` for `d < 1` |
| §5.2 | `fibre_sum`, `integral_slab` | `f` sums to at most `v` over a fibre of `t ↦ vt + α`; `∫₀¹ f · 1[‖vt+α‖ ≤ δ] ≤ 2δ` |
| Thm 1.4 (ii) | `window_lower_bound`, `window_exists` | `k L₁(v; α) ≥ √2 - 1` for all `k ≥ 1`, real `v_i ≥ 1` (repetitions allowed) and real `α` |
| Thm 1.4 (ii) | `window_sharp_even`, `window_attained` | the infimum over distinct speeds is `√2 - 1` for every even `k`; it is attained if speeds may repeat |
| Thm 1.4 (ii) | `window_odd`, `window_odd_tendsto` | for `k = 2m + 1` the infimum is at most `(√2 - 1)(1 + 1/(2m))`; the infima tend to `√2 - 1` |
| Lemma 2.2 | `forest_card`, `forest_lemma` | pairs which strictly maximise the expansion time `(b - \|δ\|)/\|v_p - v_q\|` across a cut number at most `\|S\| - 1` |
| Lemma 2.2 | `joins_card_le` | a window with `n` runners contains at most `(n - 1)₊` joins |
| (2.2) | `branch_formula`, `transfer` | the time integral as a sum over the branches of one displacement |
| (2.3), (2.4) | `lintegral_joins_total`, `lintegral_win_total` | the averages of the two sides of the window inequality |
| Prop. 2.3 | `one_le_card_mul_Gamma`, `one_le_aConst` | `k Γ(V) ≥ 1` for every `V` with `k = \|V\| ≥ 2`; `a_k ≥ 1` for `k ≥ 2` |
| (new) | `not_covered`, `one_lt_card_mul_Gamma` | `k Γ(V) > 1` for every `V` with `k = \|V\| ≥ 3` |
| §1 | `aConst_two`, `Gamma_singleton` | `a_2 = 1`; `Γ({a}) = 1/2` |
| Thm 1.2 (i) | `aConst_le_rank`, `isGLB_rank` | `k Γ(V) ≥ a_k` for `V ⊂ ℤʳ`, with infimum `a_k`; so both bounds hold in every rank (`one_le_card_mul_GammaRank`, `one_lt_card_mul_GammaRank`) |
| Thm 1.2 (ii) | `shifted_lower_bound` | `k max_t min_i ‖α_i + v_i t‖ ≥ a_k - kD/(4m)` for distinct positive integers with midpoint `m` and diameter `D`, all phases |
| Thm 1.2 (iii) | `grid_lower` | `2n Γ({0,1} × {0,…,n-1}) ≥ 1 + n/(4(n-1))` for every `n ≥ 2` |
| Thm 1.2 (iii), `n = 2` | `grid22`, `grid_lower_sharp` | `4 Γ({0,1}²) = 3/2`, equality in the grid bound |
| Thm 1.3 | `aConst_six_eq` | `a_6 = 48/35` |
| Thm 1.3, vectors | `six_le_rank`, `six_eq_iff_rank` | `6 Γ(V) ≥ 48/35` for six distinct vectors in `ℤʳ`, any `r`, with equality exactly for `{a, a+d, …, a+5d}`, `d ≠ 0` |
| Thm 1.3, real speeds | `six_le_real`, `six_eq_iff_real` | the same for six distinct real speeds with real time |
| Thm 1.3, integers | `six_le`, `six_eq_iff` | the same for `V ⊂ ℤ` |
| Thm 1.3, the list | `six_lt_iff`, `Gamma_image` | for `V ⊂ ℤ`, `\|V\| = 6`: `6 Γ(V) < 24/17` exactly if `V` is `012345`, `012456`, `012346` or `012347` up to translation and nonzero dilation, which do not change `Γ` |
| Thm 1.3, the values | `six_012345`, `six_012456`, `six_012346`, `six_012347` | `6 Γ = 48/35, 18/13, 7/5, 7/5` |
| Thm 1.3, the boundary | `six_012567` | `6 Γ({0,1,2,5,6,7}) = 24/17` |
| Thm 1.3, not on a line | `isLeast_noncollinear_three`, `…_four`, `…_five`, `…_six` | the minimum of `k Γ(V)` over non-collinear `V ⊂ ℤʳ`, any `r`, is `3/2, 3/2, 25/16, 3/2` for `k = 3, 4, 5, 6` |
| Thm 1.3, the grid | `grid23` | `6 Γ({0,1} × {0,1,2}) = 3/2` |
| Thm 1.3, `k = 3` | `noncollinear_three` | `3 Γ(V) = 3/2` for every three vectors not on a line |
| after Thm 1.3 | `shifted_six` | `max_t min_i ‖α_i + v_i t‖ ≥ 8/35 - D/(4m)` for six distinct positive integer speeds, all phases |
| (new) | `GammaRank_eq_half` | `Γ(V) = 1/2` for affinely independent vectors |
| §4, `012345` | `six_witness`, `six_upper` | the phases `(0,2,5,19,9,0)/35` give `6 Γ({0,…,5}) ≤ 48/35` |
| §4, classification | `classify` | six runners with distinct integer speeds are at some time within `9/34` of one point, for all starting points, unless the speeds are an affine image of one of the four lists |

**The baseline needs `k ≥ 2`.** For one runner `k Γ(V) = 1/2` (`Gamma_singleton`), so `k Γ(V) ≥ 1` is
false for `k = 1`; the manuscript also states it for `k ≥ 2`.

## The proof of Theorem 1.1

Appendix A of the manuscript writes out this proof lemma by lemma, with the same constants and the same
margin `10⁻⁶⁰⁰/2`, and lists the Lean declaration behind each lemma. The first step is shared with the
soft proof in Section 3 of the manuscript, the rest is not. No attempt was made to optimise the margin.
Distances are multiplied by
`k`, so the mean gap is `1`. Assume that all gaps are at most `2 + ρ` at all times, with `ρ = 10⁻⁶⁰⁰`.

1. The window inequality is nearly an equality on average over the window length (`window_ineq`,
   `turnover_le`). So for most runners and times the runner and its successor stay consecutive on nearly
   all of every interval of displacements in `(0, 2)` around the present one (`prob_bad_le`). Call such
   a pair persistent.
2. Suppose a runner is faster than both its neighbours, by at least `β`. By persistence the two gaps
   have sum at least about `2`, and the sum is rarely close to `2`. If it is larger, a still faster
   runner arrives from behind, with a speed excess bounded below (`two_sub_lt_add`, `arrival`).
3. Let `S` be a set of fastest runners, a proportion `P` of all, whose neighbours are mostly slower by
   `β`. Following a runner and its successor forward in time shows that at least `P k/10⁵` runners are
   faster than some runner of `S` by `β/(1000 P)` (`step`).
4. Start with the fastest `⌈10⁻²⁰ k⌉` runners and with `β = 2ⁿ k`, where `n + 1` is the first exponent
   for which the assumption of step 3 fails. Two steps give a set `U` of runners, a definite proportion
   of all, that is much faster than some pair of neighbours with relative speed at most `2β`.
5. By a second moment bound some runner of `U` is at a bounded distance behind the pair
   (`prob_far_le`). It passes the pair while the gap hardly changes, so the pair is not persistent
   (`frozen_pair`). This is the contradiction (`not_tight`).

For `k ≤ 10²⁰` step 3 with the single fastest runner is already contradictory (`step_one`).

**The strict bound for one set `V` also has a direct proof** (`not_covered`), independent of the above:

1. If the arcs of radius `ℓ = 1/k` around the runners always cover the circle, then averaging over
   `b ∈ (ℓ, 2ℓ)` with weight `b - ℓ` turns the window inequality into an equality almost everywhere
   (`ae_joins_eq`).
2. Then every short consecutive pair is a join (`succ_iff_succ`), so after a collision adjacency is
   constant while the displacement runs through `(0, 2ℓ)` (`persist`).
3. When the fastest runner `I` meets a runner, some `J` is exactly `2ℓ` behind `I`, and nobody has met
   `I` since `J` did (`behind`). Together with the same fact for the reversed motion this forces two
   different runners to have the same speed (`not_covered`).

## The proof of Theorem 1.3

**From arcs to `Γ`.** If at some time all runners lie within `ρ` of one point, then its antipode has
distance at least `1/2 - ρ` from all of them. So lower bounds for `Γ` are statements that runners can be
gathered on a short arc (`Gathers`). The upper bounds are explicit phases, checked with closed chains.

**Sets off a line** (`Planar.lean`, `Noncollinear.lean`). As in the manuscript, two vectors of the set
are made to coincide by one linear form. The classes of that form are gathered with one time and moved
against each other with a second one. This reduces the bounds to three, four and five integer speeds,
which are gathered within `1/8`, `3/16` and `1/4` of a point by splitting them into parity classes
(`GatherSmall.lean`, `GatherFive.lean`).

**Six integers** (`classify`). The scheme is the manuscript's; the finite check is a different one.

1. If the speeds have at most two residues modulo 17, gather each class and align them
   (`gathers_two_residues`). Otherwise a unit-affine map and a permutation take the residues to one of
   282 patterns (`linked_patterns`).
2. A certificate for a pattern modulo `M` starts at a meeting of two, three or four runners. It is a
   decision tree: each node names a time `n/M` and the runner at the start of the arc, and the starting
   points for which this fails are cut by difference bounds. `chk` checks a certificate and `chk_sound`
   proves that it is sound. A table of 36 bounds is packed in one natural number (`Packed.lean`), so
   that the kernel can run the checker with its built-in arithmetic.
3. 260 patterns are excluded modulo 17. The others are lifted to the moduli 34, 68, 136 and 272
   (`Data/`).
4. Six patterns remain at every modulus: the four lists, `000112` and `011223`. For them 90
   certificates that do not depend on the modulus exclude all other lifts from `272 · 2ʰ` to
   `272 · 2ʰ⁺¹` (`Tail.lean`). So the speeds agree with the pattern modulo all powers of two, up to an
   affine map, and hence are an affine image of it. The two patterns with a repeated entry would give
   two equal speeds.

The certificates in `Data/` and `SixRunners.lean` were found by a randomised search outside Lean. That
program is not part of the package and nothing depends on it: Lean's kernel evaluates `chk` on every
certificate (`decide +kernel`, not `native_decide`).

**Vectors and real speeds.** Collinear vectors reduce to one coordinate, which keeps the equality case
(`collinear_six`). Real speeds are written in an integral basis, and Kronecker's theorem replaces real
time by the torus (`exists_GammaRank_le_real`).

## What is not proved here

- The table of minima of `6 Γ` by residue class modulo three (end of Section 4), which is not part of
  Theorem 1.3.
- In Lemma 4.2: the values `w₃, w₄, w₅` as stated (the lower bounds are `gathers_three`, `gathers_four`
  and `gathers_five`, but of the matching upper bounds only that for `w₄`, `four_witness`, is proved),
  and the margin `1/288` for five integers that do not form an arithmetic progression.
- The manuscript's collision test with its stability argument (Theorem 1.3 is proved with other
  certificates, see above), and the Fourier comparison at the end of Section 4.
- Remark 4.1, and the statement after Theorem 1.4 that the infimum of `L₁` is zero without `v_i ≥ 1`.
- The soft proof of `inf_{k≥3} a_k > 1` in Section 3 (limiting line system and infinite descent).
  Theorem 1.1 does not depend on it.

## Check

```bash
cd native/formalizations/paper2_uniform_shift/lean
lake exe cache get          # skip if .lake/packages already holds a built Mathlib v4.37.0
lake build
lake env lean CheckStatements.lean   # main results with the definitions unfolded
lake env lean CheckAxioms.lean       # fails on any axiom beyond the three standard ones
LEAN_NUM_THREADS=1 lake env leanchecker Paper2UniformShift
```

`leanchecker` replays the modules in parallel, each with its own copy of the imports; with one thread it
needs about 2 GB of memory.

There is no `sorry`, `axiom` or `native_decide` in any file. As in the Paper 1 package,
`CheckStatements.lean` takes the place of a `Challenge.lean`.
