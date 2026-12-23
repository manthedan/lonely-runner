# Paper 2: free-shift separation, baseline, explicit witnesses and the first unit window

Lean 4 package for the elementary part of
[`manuscript.tex`](../../../paper/uniform-free-shift-separation/manuscript.tex).
Sources are in [`lean/`](lean). Toolchain `leanprover/lean4:v4.37.0`, Mathlib `v4.37.0`
(`b19a33db`), as in the sibling packages.

The circle `𝕋` is Mathlib's `UnitAddCircle`, whose norm is the distance to the nearest integer.
`Gamma V` is the paper's `Γ(V) = min_α max_{s,t} min_{v ∈ V} ‖s + α_v + v t‖` for a finite set `V` of
integers, `GammaRank V` is the version for `V ⊂ ℤʳ`, `aConst k` is `a_k = inf_{|V|=k} k Γ(V)`, and
`L1 v α` is `L₁(v; α) = max_{0≤t≤1} min_i ‖v_i t + α_i‖` for real speeds and phases.

## What is proved

| Manuscript | Lean (`Paper2.`) | Statement |
|---|---|---|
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
| Thm 1.2 (iii), `n = 2` | `grid22` (`grid22_upper`, `grid22_lower`) | `4 Γ({0,1}²) = 3/2` |
| (new) | `grid23_upper` | `6 Γ({0,1} × {0,1,2}) ≤ 3/2` |
| Thm 1.3, upper bound | `six_witness`, `six_upper`, `aConst_six` | the phases `(0,2,5,19,9,0)/35` give `6 Γ({0,…,5}) ≤ 48/35`, so `1 ≤ a_6 ≤ 48/35` |

**The baseline needs `k ≥ 2`.** For one runner `k Γ(V) = 1/2` (`Gamma_singleton`), so `k Γ(V) ≥ 1` is
false for `k = 1`; the manuscript also states it for `k ≥ 2`.

**The proof for `k ≥ 3` is not the one in the manuscript.** The manuscript obtains `W ≥ 2` from the
density of the gaps. Here the strict bound is proved directly, by contradiction:

1. If the arcs of radius `ℓ = 1/k` around the runners always cover the circle, then averaging over
   `b ∈ (ℓ, 2ℓ)` with weight `b - ℓ` turns the window inequality into an equality almost everywhere
   (`ae_joins_eq`).
2. Then every short consecutive pair is a join (`succ_iff_succ`), so after a collision adjacency is
   constant while the displacement runs through `(0, 2ℓ)` (`persist`).
3. When the fastest runner `I` meets a runner, some `J` is exactly `2ℓ` behind `I`, and nobody has met
   `I` since `J` did (`behind`). Together with the same fact for the reversed motion this forces two
   different runners to have the same speed (`not_covered`).

## What is not proved here

- Theorem 1.1. Strictness is proved for each set `V` separately. It gives neither
  `inf_{k ≥ 3} a_k > 1` nor `a_k > 1` for a single `k`, since `a_k` is an infimum over infinitely many
  sets; the effective margin is not touched either.
- Theorem 1.2 (ii), and the lower bound of Theorem 1.2 (iii) for `n ≥ 3`.
- The lower bound `a_6 ≥ 101/100` of Theorem 1.3.
- That the largest gap for the phases `(0,2,5,19,9,0)/35` is equal to `16/35`; only `≤` is proved.
- Theorem 1.4 (i).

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
