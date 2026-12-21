# Wave 26A blueprint: Motzkin density `mu_ind = 1/chi_f` vs `1/chi_c` vs `L`, and balanced `V`-free words

Base: `native/` @ 46bff82e (265 claims). Replay: `./reproduce.sh` (exact `int`/`Fraction`, about 1.5 s).
Status of every step: PROVED_UNAUDITED unless marked OPEN. Finite facts are replayed by `verify.py`.

## Notation
- N1. `V` finite nonempty set of positive integers, `H = max V`, `k = |V|`. A set `S` of integers is `V`-free if `(S-S) ∩ V = ∅`.
- N2. `mu_ind(V)` = sup of upper densities of `V`-free sets = `1/chi_f(G(Z,V))`. Sandwich: `L ≤ 1/chi_c ≤ mu_ind ≤ 1/2`.
- N3. A word in `{0,1}^Z` is `B`-balanced if equal-length factors have sums differing by at most `B`.
  `mu^(B)(V)` = sup of upper densities of `B`-balanced `V`-free words. `mu^(1) ≤ mu^(2) ≤ ... ≤ mu_ind`.
- N4. `D(V) = max{ d ∈ (0,1/2] : ||v d|| ≥ d for all v ∈ V }` (the lonely-runner condition on the diagonal `t = d`).
- N5. `c_ind = sup{ mu_ind(V) : mu_ind(V) > L(V) }`.

## A. Exact engine for `mu_ind`
- Step 01: De Bruijn graph `G_V`: states are `V`-free words on the last `H` positions, an edge appends a bit `x`
  (allowed iff no `v ∈ V` has a 1 at distance `v`), weight `x`. `G_V` is strongly connected through the zero state.
- Step 02: `mu_ind(V)` = maximum cycle mean of `G_V`, attained by a periodic set with rational density.
- Step 03: Max-plus iteration `x_k = A ⊗ x_{k-1}`, `x_0 = 0`. If `x_k - x_{k-c}` is a constant vector `λ`, then `x_{k-c}`
  is a finite eigenvector of `A^c`, so `mu_ind = λ/c` exactly.
  Independent certificate: integers `h` with `h(s) + q·x - p ≤ h(s')` on every edge give `mu_ind ≤ p/q`.

## B. Question 1: the `1/4` cutoff does not pass from `chi_c` to `chi_f`
- Step 04 [uses THM_W15B_BALANCED_DUAL_DICT]: `L ≤ 1/4` implies `chi_c ≥ 4`, and `L > 1/4` implies `1/chi_c = L`.
  So `mu_ind > 1/4 ≥ L` already gives `mu_ind > 1/4 ≥ 1/chi_c ≥ L`.
- Step 05 (minimal counterexample): `V = {2,6,7,9}`. `S = {0,1,4,5} + 15Z` is `V`-free, potential certificate gives
  `mu_ind = 4/15`. Oracle: `L = 1/4`. Hence `chi_f = 15/4 < 4 = chi_c = 1/L`.
- Step 06: Same values on `{1,3,4,12}` with `S = {0,2,7,9} + 15Z`. Both sets are `C_15(1,3,4)` up to a unit mod 15.
- Step 07: `{1,3,11,12}`: `L = 6/23 > 1/4`, so `1/chi_c = 6/23`, and `mu_ind = 4/15` by the same `S`.
  The fractional gap survives inside the range where circular and linear agree.
- Step 08: `{3,5,15,16}`: `L = 1/chi_c = 6/19`, `mu_ind = 10/31` by `{0,1,2,8,10,12,14,20,21,22} + 31Z`.
- Step 09 (gap at `1/3`): `{1,5,12,19}` has `(L, mu_ind) = (3/10, 1/3)` by `{3,6,10,13,17,19,21,23} + 24Z`.
  `{7,11,12,13,17}` has `(7/24, 1/3)` by `{0,1,2,4,5,6,10,20} + 24Z`. Both triangle-free, `chi_f = 3 < chi_c`.
- Step 10 (gap above `1/3`): `{4,7,20,21}` has `L = 1/chi_c = 8/25` and `mu_ind = 14/41` by
  `{0,1,2,3,11,14,16,17,19,25,27,28,30,33} + 41Z`. So `chi_f = 41/14 < 3 < 25/8 = chi_c`.
- Step 11 [uses Steps 05-10]: `FALSE_W26A_MOTZKIN_CUTOFF`. `mu_ind > c` forces `mu_ind = L` for no `c < 14/41`.
  In particular it fails at `c = 1/4` and at `c = 1/3`. `c_ind ≥ 14/41`.
- Step 12: Top level is rigid. `mu_ind = 1/2` iff `G(Z,V)` is bipartite iff every `v/gcd(V)` is odd iff `L = 1/2`.
  An odd closed walk of length `g` gives `mu_ind ≤ (g-1)/(2g)`. So `c_ind ≤ 1/2`.
- Step 13 (screens, gcd-1 sets, outside the replay): no gap for `k = 3`, `H ≤ 16`. Largest gap density among
  triangle-free sets: `14/41` for `k = 4`, `H ≤ 21`. `1/3` for `k = 5`, `H ≤ 18`. `7/24` for `k = 6`, `H ≤ 16`.
  Replayed boxes: `|V| ≤ 5` in `[1,10]`, 3-sets in `[1,13]`, 4-sets in `[1,12]` (1024 sets, 41 gaps, none with `k ≤ 3`).
  First gap above `1/4` is at `H = 9`: exactly `{2,6,7,9}`, `{3,5,8,9}`, `{2,6,7,8,9}`.

### Exact table `(L, 1/chi_c, mu_ind)`
| V | L | 1/chi_c | mu_ind | reason for 1/chi_c |
|---|---|---|---|---|
| {1,2,3,4} | 1/5 | 1/5 | 1/5 | sandwich |
| {1,2,4,7}, {1,2,5,7} | 1/3 | 1/3 | 1/3 | sandwich |
| {2,3,4,6} | 1/4 | 1/4 | 1/4 | sandwich |
| {1,3,4,7} | 1/5 | 1/4 | 1/4 | 4-colouring mod 8 |
| {1,3,4,5} | 2/9 | 1/4 | 1/4 | 4-colouring mod 8 |
| {2,3,6,8,10} | 2/9 | 1/4 | 1/4 | 4-colouring mod 16 |
| W_3 | 1/8 | 1/4 | 1/4 | K4 and 4-colouring mod 8 |
| {2,6,7,9}, {1,3,4,12} | 1/4 | 1/4 | 4/15 | Step 04 |
| {1,3,11,12} | 6/23 | 6/23 | 4/15 | Step 04 |
| {3,5,15,16} | 6/19 | 6/19 | 10/31 | Step 04 |
| {1,5,12,19} | 3/10 | 3/10 | 1/3 | Step 04 |
| {7,11,12,13,17} | 7/24 | 7/24 | 1/3 | Step 04 |
| {4,7,20,21} | 8/25 | 8/25 | 14/41 | Step 04 |

## C. Question 2: 1-balanced `V`-free words are the diagonal of the lonely-runner problem
- Step 14 (Morse-Hedlund): a balanced bi-infinite word of density `d` is mechanical of slope `d`
  (`S = {n : {nd + ρ} ∈ I}`, `I` a half-open arc of length `d`), or a skew word whose tails are periodic mechanical
  words of the same rational slope. The rotation number equals the density.
- Step 15: For irrational `d` the orbit is dense, so `v ∈ S-S` iff `I ∩ (I + vd) ≠ ∅` iff `||vd|| < d`.
  For `d = p/q` in lowest terms, `S = {n : (np + r) mod q ∈ [q-p, q)}` and `v ∈ S-S` iff `dist(vp, qZ) ≤ p-1`.
  A skew word is `V`-free only if its periodic tail is. In all cases: `V`-free iff `||vd|| ≥ d` for all `v ∈ V`.
- Step 16 [uses Steps 14-15]: `THM_W26A_BALANCED_DIAGONAL`. `mu^(1)(V) = D(V) ≤ L(V)`.
  Each constraint is `d ∈ ∪_j [j/(v-1), (j+1)/(v+1)]`, so `D(V)` is the largest feasible point of
  `{(j+1)/(v+1)} ∪ {1/2}`, and `D(V) ≥ 1/(H+1)`.
- Step 17: The premise "a Bohr set at a lonely time is 1-balanced" is false. `{2,3}`: `L = 2/5` at `t = 1/5`,
  the Bohr word `11000` has defect 2, and `D({2,3}) = 1/4` (set `4Z`). Also `D({1,3,4}) = 1/5 < 2/7`,
  `D({1,3,4,5}) = 1/6 < 2/9`, `D({3,5,15,16}) = 1/6 < 6/19`.
- Step 18 (exact bridge): `||uv·d|| ≥ d` for all `v` says `t = ud` is lonely at level `d`. So `D(uV) ≤ L(V)`.
  For irrational `d < L`, `ud mod 1` is dense and `{t : min ||vt|| ≥ d}` has interior, so some `u` has `D(uV) ≥ d`.
  Hence `L(V) = sup_{u ≥ 1} mu^(1)(uV)`, while `mu_ind(uV) = mu_ind(V)`.
  `L` is the dilation hull of the 1-balanced density. `mu_ind` is the dilation-invariant unbalanced density.
- Step 19: The supremum is attained iff a maximiser of `min ||vt||` lies in `Z·L + Z`.
  Attained: `{2,3}` at `u = 2`, `{3,...,7}` at `u = 3`, `{3,5,15,16}` at `u = 6`.
  Not attained on `{2,3,4,6}`: maximisers at level `1/4` are only `1/8, 7/8`, and `D(4mV) = 2m/(8m+1) < 1/4`.

## D. No balance plateau
- Step 20: `V_{p,q} = {p,...,q-p}` with `q ≥ max(2p, 3p-2)`. Two points of a `V`-free set are close (`≤ p-1`)
  or far (`≥ q-p+1`). Closeness is transitive because `2p-2 ≤ q-p`. So `S` splits into clusters of diameter `≤ p-1`.
- Step 21: A cluster with `c` points and the next cluster start at distance `≥ c + q - p`. With `c ≤ p`:
  `mu_ind ≤ p/q`. `t = 1/q` gives `L ≥ p/q`. So `L = 1/chi_c = mu_ind = p/q`.
- Step 22: Between clusters lies a zero run of length `≥ q-p ≥ p`, so some window of length `p` has sum 0, while a
  cluster fits in a window of length `p`. A `B`-balanced word therefore has `c ≤ B`, and density `≤ B/(B+q-p)`.
- Step 23: The block word `1^B 0^(q-p)` is `V`-free and `B`-balanced for `1 ≤ B ≤ p`.
- Step 24 [uses Steps 20-23]: `THM_W26A_BALANCE_STAIRCASE`. `mu^(B)(V_{p,q}) = B/(B+q-p)` for `1 ≤ B ≤ p`.
  Strictly increasing to `L = p/q` at `B = p`. The lonely Bohr set `{0,...,p-1} + qZ` has defect exactly `p`.
  Example `{3,...,7}`: `1/8 < 2/9 < 3/10 = L`.
- Step 25: In the other direction `{0,2} + 8Z` is `{1,3,4,7}`-free with defect exactly 2 and density
  `1/4 = mu_ind > 1/5 = L`. So `mu^(1) ≤ L` always, and for each fixed `B ≥ 2` the quantities `mu^(B)` and `L` are
  incomparable. Unlike the jitter plateau of THM_W11B_JITTER_PLATEAU, balance has no plateau at `L`:
  `B = 1` undershoots `L`, `B = 2` can overshoot it, and no finite `B` dominates `L`.

## Barrier ledger
- X1 (FALSIFIED): `mu_ind > 1/4 ⇒ mu_ind = L`, and the same at `1/3`. Killed by Steps 05, 09, 10.
- X2 (BARRIER): `14/41 ≤ c_ind ≤ 1/2`. The W15B mechanism (integer floors with zero square circulation) is a
  statement about maps to the circle and gives nothing for independent sets.
- X3 (BARRIER): 1-balanced `V`-free sets do not characterise `L(V) ≥ d`. They characterise `D(V) ≥ d`.
  The correct statement needs the dilation hull of Step 18.
- X4 (BARRIER): no finite balance defect `B` bounds `L` from above or below uniformly (Steps 24-25).

## Open
- O1 (OPEN_W26A_CIND_VALUE): value of `c_ind ∈ [14/41, 1/2]`. The odd-girth window
  `1/2 - k/(2g) < L ≤ mu_ind ≤ 1/2 - 1/(2g)` leaves room for gaps at every level below `1/2`.
- O2: `{m, 2m-1, 5m, 5m+1}` gives the gaps of Steps 08 and 10 at `m = 3, 4` (`mu_ind = (4m-2)/(10m+1)`,
  `L = 2m/(6m+1)`), but at `m = 5` the oracle gives `L = 6/17 = 18/51`. No infinite gap family is established.
- O3: Is `mu_ind(V) = L(V)` for every 3-set? No counterexample with `H ≤ 16`.
- O4: Exact `mu^(B)` for `B ≥ 2` in general. It is not of finite type, so Step 01 does not apply.

## Replay map
- `q1_boxes` → Step 13. `q1_headlines` → Steps 05-10. `q1_table` → table. `q2_diagonal` → Steps 16-19.
  `q2_staircase` → Steps 20-25 on `(p,q) ∈ {(2,5),(2,6),(3,10),(3,7),(1,4)}`. `schema` → delta card checks.
