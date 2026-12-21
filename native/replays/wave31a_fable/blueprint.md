# Wave 31A blueprint: shifted lonely runner `L_shift(V)` and the shift-invariance barrier

Base: brief pins `native/` @ `29cbb415` (394 claims). Local `native/` held 649 claims when this ran, so collisions and dangling refs are checked against the live copy.
Replay: `./reproduce.sh` (about 7 s, exact `int`/`Fraction`). `./reproduce.sh --deep` adds the two exact k=6 lower bounds (about 35 s more).

**Verdict.** Distinct speeds do drop below `1/(k+1)` under adversarial shifts, first at `k=5`: `L_shift([5]) = 15/94 = 1/6 - 1/141`. No translation-invariant covering-radius argument can prove LRC for `k >= 5`. For `k <= 4` the floor `1/(k+1)` holds on every replayed box.

**Not new here (say so plainly).**
- The dictionary `1 - 2 L_shift(V) = mu(Lambda_v*, K_v)`, the pair gauge `||pi(b)||_K = max 2|b_i v_j - b_j v_i|/(v_i+v_j)` and the k=2 formula are already AUDITED in native (`THM_W15C_INDEX2_COSET_PACKING`, `THM_W15C_SHIFTED_GAP_WITNESSES`).
- The statement "`L_shift(V) >= 1/(k+1)` for distinct speeds" is the published shifted Lonely Runner Conjecture (sLRC). Reported proved for `k <= 4` (the `k = 4` case is Alcántara–Criado–Santos, arXiv:2506.13379). Refuted for `k in [5,17]` (Blanco–Criado–Santos, arXiv:2603.24784). The three k=5,6 shifts below are theirs. I replayed them exactly and re-derived the exact values with an independent engine.
- Read through a fetch summary, not replayed: sLRC for all `V` at `k=3,4`, failure for `k=7..17`, and Poliakova's bound `inf L_shift <= 1/(k+1+floor(k/287))`.

## Definitions
- N1 `L(V;alpha) = max_t min_i ||v_i t + alpha_i||`, `L_shift(V) = min_alpha L(V;alpha)`, `rho(alpha) = 1/2 - L(V;alpha)`.
- N2 Bad comb `B_i(alpha) = {t : ||v_i t + alpha_i|| <= d}`: `v_i` closed arcs of length `2d/v_i`, time offset `s_i = -alpha_i/v_i mod 1/v_i`.
- N3 Touching graph of a cover: `i ~ j` when an arc of `B_i` ends exactly where an arc of `B_j` starts (`OBJ_W31A_TOUCHING_TREE`).
- N4 `Phi_V`, `M_2(V,d)`, `PZ(V,d)`, `c_k`: `OBJ_W31A_PEAK_CONE`, `OBJ_W31A_SHIFT_MOMENTS`, `OBJ_W31A_SHIFT_CONSTANT`.

## Q2.1 Dictionary and exact engine
- Step 01 [uses THM_W15C_INDEX2_COSET_PACKING]: `L(V;alpha) >= d` iff some `n in Z^k`, `t` have `|v_i t - y_i| <= 1/2 - d` for all `i`, `y = n + 1/2 - alpha`. Intervals on a line meet iff they meet pairwise (Helly), so `rho(alpha) = min_n max_{i<j} |v_j y_i - v_i y_j|/(v_i+v_j)`. Replay: 156 shifted evaluations.
- Step 02: `{N <= r} = r[-1,1]^k + Rv`, so `||pi(y)||_{K_v} = 2N(y)` and `1 - 2L_shift = mu(Lambda_v*, K_v)` with no extra constant. `rho` is continuous and piecewise linear with rational data on a torus, so the maximum is attained at a rational `alpha*`.
- Step 03: `L_shift(V) <= d` iff some `alpha` has `union B_i = R/Z` (closed arcs, compactness).
- Step 04 (normal form): covers of one cyclic type form a polyhedron `{s : s_i - s_j <= c_ij}`, one constraint per consecutive pair of arcs in the covering chain. Its constraint graph is connected on the combs used, so it has a vertex, and a vertex has a spanning tree of tight constraints. Unused combs are redundant and may be placed touching. So a cover exists iff a touching-tree cover exists.
- Step 05: a tree edge fixes `s_i - s_j = +-d(1/v_i+1/v_j) mod 1/lcm(v_i,v_j)`. Candidates: `k^(k-2)` trees, `2^(k-1)` signs (one fixed by `t -> -t`), `v_parent/gcd` residues per edge.
- Step 06: `L_shift(V) >= d` iff no cover at radius `d - eps`. Endpoints become integer pairs `(X, Y) = X + Y eps`, compared lexicographically. `certify(V, d, alpha)` = witness `L(V;alpha) = d` plus an empty search at `d - eps`.

## Q1 Threshold on distinct speeds
- Step 07 (k=2): `L_shift({u,v}) = 1/2 - g/(2(u+v)) >= 1/3`, equality iff `v = 2u`. Replay: all 91 pairs `u < v <= 14`.
- Step 08 (k=3,4): all 196 gcd-1 3-subsets of `[1,12]` exact, minimum `1/4` only at `[3]`. Of the 493 in `[1,16]`, all except `[3]` are `> 1/4`. All 125 gcd-1 4-subsets of `[1,9]` exact, minimum `1/5` exactly at `[4]`, `{1,3,4,6}`, `{1,3,4,7}`. `{1,3,4,6}` is tight only when shifted (`L = 2/7`).
- Step 09 (k=5): `L([5]; (0,46,38,47,72)/94) = 15/94 < 1/6` and no cover at `15/94 - eps`, so `L_shift([5]) = 15/94`. Among the 21 gcd-1 5-subsets of `[1,7]` only `[5]` is below `1/6`. Six sit exactly at `1/6`.
- Step 10 (k=6): `L([6]; (0,39,37,51,62,54)/67) = 9/67 < 1/7` and `L({2,3,4,5,6,8}; (0,29,17,0,16,22)/30) = 2/15 < 1/7`. Both are exact under `--deep`.
- Step 11: hence `c_5 <= 75/94 < 5/6` and `c_6 <= 4/5 < 6/7` for `c_k = k inf L_shift`.
- Step 12 (rank-two ceiling): `{vt}` lies in `{s 1 + vt}`, so `L_shift(V) <= Gamma(V) = inf_alpha sup_{s,t} min_i ||s + v_i t + alpha_i||`, which depends only on `V - V`. For k=3, `Gamma = 1/2 - g/(4(v_3 - v_1))`, `g = gcd(v_2-v_1, v_3-v_2)`. So `L_shift({M+1,M+2,M+3}) <= 3/8` for all `M`. Replay: the ceiling holds on all 196 box sets.
- Step 13 (isolated frequency): if the combs cover at radius `d` then `E = sum 1_{B_i} - 1 >= 0` has mean `2kd - 1`. Only the slowest comb has frequency `min V`, so `sin(2 pi d)/pi <= 2kd - 1`. Thus `L_shift(V) > 1/(2k)` always, and `>= 1/(2k - 4/pi) > 4/(8k-5)` for `k >= 3`.
- Step 14 (its ceiling): the inequality of Step 13 holds for every `d >= 1/(2k-2)`. One isolated frequency never gives `c/k` with `c > 1/2`. Equal speeds attain `1/(2k)`.

## Q2 Deep-hole rigidity
- Step 15: for `L(V) < 1/2`, near `alpha = 0`, `L(V;alpha) = L(V) + Phi_V(alpha)`, `Phi_V = max_r min_{i in R_r, j in F_r} (v_j alpha_i - v_i alpha_j)/(v_i+v_j)` over top peaks `t_r` with rising set `R_r` and falling set `F_r`. Replay: exact on 1408 perturbations.
- Step 16: `t -> -t` swaps `R` and `F`. If all top peaks are simple then `Phi_V = max_r |<g_r, alpha>| >= 0`: the origin is a local deep hole. `{1,2,4}` has `R = {1,4}`, `F = {2}` at `t = 1/3`, `Phi_V` changes sign, and `L_shift = 2/7 < 1/3`.
- Step 17: local is not global. `[5]` has the single pair `(1,5)`: `L([5];alpha) = 1/6 + |5 alpha_1 - alpha_5|/6` near 0, a flat 3-dimensional plateau, yet `L_shift = 15/94`. No half-integer shift goes below `1/6` on `[5]`, and on `{1,2,4}` the half-integer minimum is `3/10 > 2/7`.
- Classification: k=2, origin is a deep hole iff `(u+v)/g` is odd. k=3, on 72 of 196 box sets. k=4, on 24 of 125. No parity rule survives `k >= 3`. `[k]`: deep hole for `k = 2,3,4`, not for `k = 5,6`.

| V | L_shift | L | alpha* | origin deep hole |
|---|---|---|---|---|
| [2] | 1/3 | 1/3 | 0 | yes |
| [3] | 1/4 | 1/4 | 0 | yes |
| [4] | 1/5 | 1/5 | 0 | yes |
| {1,3} | 3/8 | 1/2 | (0, 1/2) | no |
| {2,3} | 2/5 | 2/5 | 0 | yes |
| {1,2,4} | 2/7 | 1/3 | (0, 1/7, 3/7) | no |
| {1,3,4} | 2/7 | 2/7 | 0 | yes |
| {1,3,5} | 5/16 | 1/2 | (0, 3/4, 1/12) | no |
| {2,3,4} | 3/10 | 1/3 | (0, 1/4, 29/30) | no |
| {2,3,5} | 2/7 | 2/7 | 0 | yes |
| {1,3,4,7} | 1/5 | 1/5 | 0 | yes |
| {2,3,4,6} | 1/4 | 1/4 | 0 | yes |
| {1,2,4,7} | 1/4 | 1/3 | (0, 6/7, 13/28, 0) | no |
| {1,3,4,5} | 3/14 | 2/9 | (0, 1/7, 1/42, 0) | no |
| {1,3,4,6} | 1/5 | 2/7 | (0, 19/20, 0, 1/2) | no |
| [5] | 15/94 | 1/6 | (0, 46, 38, 47, 72)/94 | no |
| [6] | 9/67 (`<=` by default, `=` with `--deep`) | 1/7 | (0, 39, 37, 51, 62, 54)/67 | no |

## Q3 Shift-averaged measure
- Step 18: for fixed `t`, `(v_i t + alpha_i)_i` is Haar, so `E lambda(G_d(V;alpha)) = (1-2d)^k` for every `V`.
- Step 19: `c_d(s) = P(||x|| >= d, ||x+s|| >= d) = max(0, 1 - 2d - min(2d, ||s||))` for all `0 < d < 1/2`. The outer `max` is active only for `d > 1/4`. Replay: 427 exact values.
- Step 20: `E lambda^2 = M_2(V,d) = int_0^1 prod_v c_d(vs) ds`, with `(1-2d)^(2k) <= M_2 <= (1-2d)^k`. `M_2({1,2},1/3) = 5/324` also by direct integration over `alpha_2`.
- Step 21 (Paley–Zygmund): `P_alpha(L(V;alpha) > d) >= (1-2d)^(2k)/M_2`. On `[k]` at `d = 1/(k+1)`: `4/5, 162/191, 15116544/17101925, 4096000000/4554143933` for `k = 2..5`, above `9/10` at `k = 6`. On `[6]` at `d = 2/7` the bound is still above `9/50`. At `alpha = 0`, `G_{1/(k+1)}([k])` is null.

## Barrier Ledger
- B1 `BARRIER_W31A_SHIFT_INVARIANCE`: any bound uniform in `alpha` stops at `L_shift(V)`. Fatal for LRC at `k = 5` (`15/94`) and `k = 6` (`9/67`, `2/15`). Covers covering radius, successive minima, volume and every invariant of `(Lambda_v*, K_v)` blind to the target point.
- B2 (Step 14): the isolated-frequency inequality cannot exceed `c = 1/2`.
- B3 (Steps 17, 21): on `[k]`, `k = 2..6`, a Haar shift clears `1/(k+1)` with probability at least `4/5`, and the origin of `[5]` is locally rigid. Neither says anything about the global minimum, so neither a typical-shift nor a first-order argument at the origin decides `L_shift = L`.
- F1 `FALSE_W31A_SLRC_DISTINCT`, F2 `FALSE_W31A_HALF_LATTICE_HOLES`: witnesses `EX_W31A_SLRC_RANGE5`, `EX_W31A_SLRC_K6`, `EX_W31A_HOLE_124`.

## Open
- O1 `OPEN_W31A_SHIFT_CONSTANT`: `liminf c_k` lies in `[1/2, 287/288]` (upper end from the literature, not replayed). Is it `1/2`? `Gamma(V)` for `k >= 4` is the natural test object.
- O2: decide `Phi_V >= 0` exactly (a small LP) and find what separates rigid from non-rigid sets. In the 3-box `[1,12]`: 62 simple-peak sets are rigid, 61 simple-peak sets are not, and 10 rigid sets have a non-simple top peak (replayed).

## Limits of this run
- Step 04 is my proof and is unaudited. Support: the engine reproduces `15/94`, `9/67`, `2/15` and the three tight 4-sets from the literature. Offline (not in the replay), 38150 random rational shifts and seven full grids never went below a certified value.
- `[7]` was attempted and did not finish. Nothing is claimed for `k >= 7`.
- The 3-box `[1,16]` is replayed only as a floor (`> 1/4`), not value by value.
