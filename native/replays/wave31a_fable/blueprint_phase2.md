# Wave 31A Phase 2 blueprint: half-integer shifts `L_half(V)` and torsion order

Base: local `native/` @ `674f37db` (649 claims). Phase 1 `blueprint.md` and `verify.py` are untouched.
Replay: `./reproduce.sh` runs both phases (about 12 s). `--deep` widens every Phase 2 box (about 30 s more on Phase 2).

**Verdict (Path B).** Reflection symmetry does not save `1/(k+1)`. The first failure is at `k = 6`: `V = {1,2,3,4,6,9}` with runners `2,3,4,6` started at `1/2` has `L(V;alpha) = 3/22 < 1/7`, while `L(V) = 1/5`. But the failure is sparse, and `[k]` itself survives: `L_half([k]) = 1/(k+1)` for every `k <= 16` although `L_shift([k]) < 1/(k+1)` at `k = 5, 6`.

**Correction to the brief.** The brief puts the minimum on the relation lattice: `1 - 2L(V;alpha) = lambda_1({m in Lambda_v : sigma.m odd}, K_v)`. That is false already on `{1,2}` (`10/3` against `1/3`). The character only labels the class. The minimum is taken in the dual coset `pi(sigma/2) + L_0`, as in native `OBJ_INDEX2_ODD_COSET_ZONOTOPE`.

## Definitions
- N1 `L^(m)(V) = min over alpha in ((1/m)Z/Z)^k of L(V;alpha)`, `L_half = L^(2)`. `L_shift <= L^(m) <= L`.
- N2 A half-integer shift is a split into `A` (start at 0) and `B` (start at 1/2). `sigma = 1 - 2 alpha` is the indicator of `A`.
- N3 `m(V)` = least `m` with `L^(m)(V) < 1/(k+1)`.

## Q2 Index-2 coset dictionary
- Step 01 [uses THM_W15C_INDEX2_COSET_PACKING]: Phase 1 Step 01 with `y = n + 1/2 - alpha = n + sigma/2` gives `1 - 2L(V;alpha) = dist_K(pi(sigma/2), L_0) = min{max_{i<j} |n_i v_j - n_j v_i|/(v_i+v_j) : n = sigma mod 2}`. Replay: all 56 half-integer shifts of seven small sets.
- Step 02: this is `lambda_1(L_1(sigma) \ L_0, K_v)` with `L_1(sigma) = L_0 u (L_0 + pi(sigma/2))`, the dual of `{m in Lambda_v : sigma.m even}`.
- Step 03 (`FALSE_W31A_CHARACTER_COSET_PRIMAL`): on `{1,2}`, `Lambda_v = Z(2,-1)`, the odd coset has `K_v`-minimum `10/3`, but `1 - 2L = 1/3`.
- Step 04 (gauge): `t -> t + 1/2` adds `v mod 2` to `sigma`. For primitive `v` the kernel of `Z^k -> L_0/2L_0` is `2Z^k + Zv`, so there are `2^(k-1)` classes, `L_0/2L_0 = Hom(Lambda_v, Z/2)`. `L = 1/2` exactly on the class of `0` (`vt in (1/2)Z^k` forces `2t in Z`). Unshifted LRC is the one class `sigma = 1`.
- Step 05: for `0 < d < 1/4`, `{t : ||vt + 1/2|| <= d} = B_2v(2d) \ B_v(d)`, since `||2x|| <= 2d` iff `||x|| <= d` or `||x + 1/2|| <= d`, disjointly. At `d = 1/4` the two pieces share boundary points and the identity fails there.

## Q1 Does `L_half(V) >= 1/(k+1)` hold?
- Step 06 (floor): `L^(m)(V) >= L(V)/m`. If `t*` is lonely for `V`, then `m(v_i t*/m + alpha_i) = v_i t* mod 1`, and `||mx|| <= m||x||`.
- Step 07 (2-adic class): if all `v_i` have 2-adic valuation `a`, then at `t = 2^(-a-2)` every runner of every half-integer shift is at distance exactly `1/4`. So `L_half >= 1/4`. Sharp: `L_half({1,3,5,7}) = 1/4 = L/2`. All-odd sets are never counterexamples; the brief's candidate `{1,3,5,7,9}` has `L_half = 1/4`.
- Step 08 (`[k]`): for `k = 1 mod 4` put `h = (k+1)/2` (odd). At `t = 1/(k+1)` a runner `i` in `A` is at `i/(k+1)`, and a runner `i != h` in `B` is at distance `|2i - (k+1)|/(2(k+1)) >= 1/(k+1)`. So `t` works when `h` is in `A`. Otherwise use `t + 1/2`, which flips the odd runners and moves `h` into `A`. Hence `L_half([k]) = 1/(k+1)`. Replay: the proof time on all shifts for `k = 5, 9, 13`, and exhaustively `L_half([k]) = 1/(k+1)` for all `k <= 16` (`<= 20` deep).
- Step 09 (failure, `k = 6`): among the 2996 gcd-1 6-subsets of `[1,14]` exactly five have a half-integer shift below `1/7`. Each fails on exactly one of its 32 classes, with value `3/22 = 1/7 - 1/154` every time. Deep: still exactly these five among 228486 sets in `[1,26]`.
- Step 10 (`k = 8`): `{1,3,4,5,6,7,9,11}` with `B = {3,4,5,6,7}` gives `3/28 < 1/9`, the only failure in `[1,13]`. Deep: three failures in `[1,16]`.
- Step 11 (no failure): `k = 3` in `[1,20]`, `k = 4` in `[1,16]`, `k = 5` in `[1,20]` (deep `[1,36]`, 367616 sets), `k = 7` in `[1,13]` (deep `[1,18]`). For `k <= 4` this also follows from the literature result `L_shift >= 1/(k+1)`.

| V | B (started at 1/2) | L(V;alpha) | 1/(k+1) | L(V) |
|---|---|---|---|---|
| {1,2,3,4,6,9} | {2,3,4,6} | 3/22 | 1/7 | 1/5 |
| {1,2,3,4,7,9} | {2,3,4} | 3/22 | 1/7 | 1/5 |
| {1,2,3,4,8,12} | {2,3,4,8} | 3/22 | 1/7 | 1/5 |
| {1,3,4,5,6,9} | {3,4,5,6} | 3/22 | 1/7 | 2/13 |
| {2,3,4,5,6,9} | {4,6,9} | 3/22 | 1/7 | 1/5 |
| {1,3,4,5,6,7,9,11} | {3,4,5,6,7} | 3/28 | 1/9 | 2/15 |
| {1,2,3,4,6,8,10,15} | {2,3,4,6,8,10} | 5/46 | 1/9 | 1/6 |
| {1,2,3,4,8,11,12,16} | {2,3,4,8,16} | 1/10 | 1/9 | 1/5 |

Twin gauge of the minimal witness: on `{1,2,3,4,6,9}`, runner `3` alone at `0` and the other five at `1/2` also gives `3/22`.

## Q3 Minimal failing torsion order
- Step 12: `m(V)` by exhaustive search on the grid `1/(m(k+1) lcm V)`. Open bad combs become bitmasks, the pivot runner coprime to `m` is fixed by the time-shift gauge, and `t -> -t` halves the next one. The engine agrees with exact `L_alpha` on every shift of four small sets for `m = 2, 3, 5`.

| V | m(V) | witness alpha | L(V;alpha) | 1/(k+1) | L_shift |
|---|---|---|---|---|---|
| [5] | 17 | (0,8,9,7,2)/17 | 11/68 | 1/6 | 15/94 |
| [6] | 15 | (0,6,5,6,7,4)/15 | 23/165 | 1/7 | 9/67 |
| {2,3,4,5,6,8} | 17 | (0,9,7,8,8,4)/17 | 26/187 | 1/7 | 2/15 |
| the five 6-sets above | 2 | B as listed | 3/22 | 1/7 | not computed |

- Step 13 (deep): the failing orders of `[5]` up to 48 are exactly `17, 19, 23, 24, ..., 48`. Failure is not monotone in `m`: `18, 20, 21, 22` survive.

## Barrier Ledger
- B4 `BARRIER_W31A_REFLECTION_SYMMETRY`: an argument that uses only `f(-t) = f(t)`, or that treats all classes `sigma` alike, stops at `L_half(V) = 3/22 < 1/7` on five 6-sets. It cannot prove LRC at `k = 6`.
- B5 (Step 06): the transfer `L^(m) >= L/m` loses the full factor `m` and is sharp at `m = 2` on `{1,3,5,7}`. It gives no route from LRC to a torsion statement.
- F3 `FALSE_W31A_HALF_LRC` (witnesses `EX_W31A_HALF_K6`, `EX_W31A_HALF_K8`), F4 `FALSE_W31A_CHARACTER_COSET_PRIMAL` (witness `EX_W31A_CHARACTER_12`).
- Survivor: on `[k]` the half-integer statement holds (`k <= 16`, proved for `k = 1 mod 4`) exactly where the arbitrary-shift statement fails. So for `[k]` the deep hole needs torsion order at least 17 (`k = 5`) or 15 (`k = 6`).

## Open
- O3 `OPEN_W31A_HALF_RANGE` (i): prove `L_half([k]) = 1/(k+1)` for all `k`. The case `k = 3 mod 4` with `h` even in `B` needs a second time; `t = 2/(k+1)` works unless `h/2` or `3h/2` is in `B`, which suggests a 2-adic descent.
- O4 (ii): is there a 5-set with `L_half < 1/6`? None in `[1,36]`. The literature reports `[5]` as the only 5-set with `L_shift < 1/6` up to sum 100 (not replayed), and `L_half([5]) = 1/6`.
- O5 (iii): why exactly one failing class per 6-set, always at `3/22`, and why no 7-set in `[1,18]` fails.

## Limits of this run
- All exhaustive statements are box statements. Nothing is proved for all `V` at `k = 5` or `k = 7`.
- `L_shift` of the five 6-sets was not computed, so `L_half = L_shift` there is not claimed.
- The exact value of `L^(m)(V)` at the minimal order is not claimed, only a witness below `1/(k+1)`.
