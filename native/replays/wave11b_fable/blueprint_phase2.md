# Wave 13B blueprint (Phase 2 of Wave 11B): the profile above the plateau, and the jitter ladder

Status: PROVED_UNAUDITED. Replay: `bash reproduce.sh` (Phase 1 then Phase 2, about 15 s, int/Fraction only).
Notation and Theorems A, B, objects `Lambda_w(V)`, `Y_V(q,p;a,m)`, `LRC_m(k)`: see `blueprint.md` (Phase 1).

## Verdict on the Phase 1 guess `Lambda_w(V) = min(w/2, 1/chi_c(V))` for `w >= 2L(V)`
- TRUE, as a theorem, on every `V` whose even elements share one 2-adic valuation (Step 4). This covers
  `{1,3,4,7}`, `{1,3,4,5}`, EX_W11A_QUARTER, every `W_m` of EX_CHIC_LT_LIN, and every pairwise-coprime set.
- FALSE in general (Step 7): for `V = {2,3,6,8,10}`, `Lambda_w(V) < 1/4 = min(w/2, 1/chi_c)` on `[1/2, 7/12]`.

## Proof DAG
Step 1 (Grid Transfer Lemma): let `theta : Z -> R` have jitter `<= w` and clearance `p/q`, and let `c >= 1`
  with `W = c q w` an integer. Then `F(n) = floor(c q theta(n))` lies in `Y_V(cq, cp; a, m)` with `m <= W + 2`.
  Proof: `floor(x) - floor(y)` is an integer strictly within 1 of `x - y`. For speed windows `x - y` lies in
  `[j cq + cp, (j+1) cq - cp]`, whose endpoints are integers, so the floor difference stays inside. Unit
  increments lie strictly between `cq alpha - 1` and `cq alpha + W + 1`: at most `W + 2` integers.

Step 2 [uses 1] (certificates): `Lambda_w` is attained (pointwise compactness, closed constraints). Hence
  (a) `Y_V(q', p'; a, m')` nonempty with `(m'-1)/q' <= w` gives `Lambda_w(V) >= p'/q'`;
  (b) `Y_V(cq, cp; a, m)` empty for every `a` gives `Lambda_w(V) < p/q` for all `w <= (m-2)/(cq)`.
  Every value of the profile at rational points is therefore decidable up to the grid slack `1/(cq)`.

Step 3 (Flip Lemma): let `t0` be real, `B = {v in V : v t0 in Z}` nonempty, `g = gcd(B)`, and suppose `v/g`
  is odd for every `v in B`. Put `sigma(n) = (-1)^floor(n/g)` and `theta(n) = n t0 + (d/2) sigma(n)`.
  For `v in B`, `sigma(n+v) = -sigma(n)`, so `theta(n+v) - theta(n)` is an integer `+- d`. For `v notin B` it is
  `v t0 + {0, +-d}`. So `theta` has clearance `d` whenever `d <= (1/2) min_{v notin B} ||v t0||`, and its unit
  increments are `t0 + {0, +-d}`: jitter `2d`. With the flip level `F(V)` = sup of that bound over admissible
  `t0`: `Lambda_w(V) >= min(w/2, F(V))` for all `w`. The linear part `t0` is not lonely; the flip repairs it.

Step 4 [uses 3, Phase 1 Theorem A, BARRIER_W11A_CUTOFF] THEOREM C (exact profile, homogeneous class):
  if all even elements of `V` have the same 2-adic valuation `nu`, take `t0 = 1/2`, `g = 2^nu`: odd speeds sit
  at `1/2`, so `F(V) = 1/4`. Hence `chi_c(G(Z,V)) <= 4` and
  `Lambda_w(V) = max(L(V), min(w/2, 1/4))` for every `w in [0,1]`.
  Upper bounds: `Lambda_w <= max(L, w/2)` is Theorem A; `Lambda_1 <= max(L, 1/4)` is the audited cutoff
  (self-contained when `1 in V`: clearance `d > 1/4` forces unit jitter `<= 1 - 2d < 2d`).
  So the profile is plateau `L`, ramp of slope `1/2` from `w = 2L`, cap `1/4` from `w = 1/2`; no other shape.

Step 5 [uses 3] THEOREM D (unconditional rung `LRC_3`): let `k >= 3`, `q = k+1`, and let `V` be any `k`-set
  whose even elements share one 2-adic valuation `nu` (every pairwise-coprime set, every set with exactly
  one even element; with no even element `t = 1/2` is already lonely). Then `F(n) = floor((q n + sigma(n))/2)`, `sigma(n) = (-1)^floor(n/2^nu)`, is a proper
  `(k+1)`-colouring of `G(Z,V)` whose unit increments take at most 3 consecutive values. So `LRC_3` holds
  on this class with an explicit word, for all `k`, with no height or size condition. The word has jitter
  exactly `2/(k+1)`: the threshold of Theorem A. On this class LRC is the single step `m = 3 -> 2`.

Step 6 THEOREM E (layered flip, any `V`): let `nu_1 < ... < nu_r` be the distinct 2-adic valuations of the
  even elements of `V` (`r >= 1`), `sigma_i(n) = (-1)^floor(n/2^nu_i)`, `c_r = d/2`, `c_{r-i} = d 2^(i-1)`, and
  `theta(n) = n/2 + sum_i c_i sigma_i(n)`. For `v` of valuation `nu_i`: `sigma_j` is fixed for `j < i`,
  `sigma_i` flips, and `2 c_i - 2 sum_{j>i} c_j = d`. Odd `v` move by at most `2 sum c_i = (2^r - 1) d`.
  So `theta` has clearance `d` for every `d <= 2^-(r+1)`, with jitter at most `(3*2^(r-1) - 1) d`.
  Ladder form [uses 1]: if `k+1 >= 2^(r+1)` then `LRC_m(V)` holds with `m <= 3*2^(r-1) + 1`.
  This beats greedy (`m = k+1`) exactly when `V` has few distinct even valuations.
  Explicit rungs: EX_SQRT_GRIDS_4x4 `m = 6` of 17, EX_N32_OUTLIER `m = 24` of 33, EX_COPRIME_POWERS_12 `m = 3`.

Step 7 [uses 1,2] FALSIFIED (the guess, in general): `V = {2,3,6,8,10}`, `L = 2/9`, `k = 5`.
  (i) `Y_V(4,1;a,4)` is nonempty (period-16 word in `verify_phase2.py`), so `1/chi_c(V) >= 1/4 > L`.
  (ii) `Y_V(8,2;a,6)` and `Y_V(12,3;a,9)` are empty for every `a`. By Step 2(b), no phase of jitter
  `<= 7/12` has clearance `1/4`: `Lambda_w(V) < 1/4` for all `w <= 7/12`, while the guess predicts `1/4`
  on `[1/2, 7/12]`. (iii) `Y_V(12,3;a,10)` is nonempty, so `Lambda_{3/4}(V) >= 1/4`.
  The critical jitter for clearance `1/4` lies in `(7/12, 3/4]`. Second instance: `{2,5,6,7,8,10}`,
  `L = 1/6`, clearance `1/5` impossible at jitter `2/5`, possible at `3/5`.
  Minimal grid jitter is exactly `3d` on grids `4, 8, 12` (first set) and `5, 10` (second set).

Step 8 (what controls the second regime; data, not a theorem): both counterexamples have even elements
  of two different valuations and no admissible flip time with level above `L`. Theorem A gives
  `w_min(d) >= 2d` for `d > L`; Step 4 gives equality on the homogeneous class; here `w_min(d) > 7d/3`.
  Working definition: jitter multiplier `mu_V(d) = w_min(d)/d`, with `mu = 2` iff one band is jumped between
  the two extreme increments. Evidence points to `mu = 3` for the two examples.

Step 9 (entropy along the ladder; bonus): for grids `g[1..k]` the full shift is finite, so
  `Y_V(k+1,1;a,m)` is EMPTY or FINITE for every `m <= k+1` (checked for `k = 3,4,5` and `2[4]`).
  So `m = 3` does not give positive entropy for all `k`-sets. For the tight non-grid sets `{1,3,4,7}`,
  `{1,3,4,5,9}`, `{1,2,3,4,5,7,12}` positive entropy first appears at `m = 3`; for strict sets at `m = 2`
  (Theorem B). Guess, untested beyond these: a tight set has `h_top > 0` at `m = 3` iff it is not a grid.

## Exact verification (`verify_phase2.py`)
- P1 (Steps 3-5): 493 homogeneous sets (all 3,4,5-subsets of `[1..12]` in the class, plus `W_2`, `W_3`,
  EX_W11A_QUARTER, EX_COPRIME_POWERS_12, ...): 3944 exact phases at 8 levels `d <= 1/4` with jitter `<= 2d`;
  493 explicit `LRC_3` words; 507 flips at base times `1/3, 1/4, 1/5, 1/6, 2/5`; subshift cross-check of the
  ramp (empty at `2p`, nonempty at `2p+1`) and of the cap on `{1,3,4,7}`, `{1,3,4,5}`.
- P2 (Step 6): 895 mixed-valuation sets and all `CANONICAL_SETS`: clearance `2^-(r+1)` at the stated jitter;
  ladder words for the canonical sets with `k+1 >= 2^(r+1)`.
- P3 (Step 7): both counterexamples, with the emptiness certificates and the jitter-`3d` witnesses.
- P4 (Step 9): entropy classes for grids and for six named sets.

## Not claimed / still open
- No new case of LRC. `LRC_3` on the coprime class is one rung short; the missing rung is the coprime wall.
- For sets with many even valuations (`2^(r+1) > k+1`) nothing below greedy `m = k+1` is proved here.
  No obstruction theorem for bounded-lookahead carry transducers was obtained.
- The exact critical jitter of the counterexamples (`3d`?) and a general formula for `mu_V` are open.
- The cap in Step 4 for `1 notin V` rests on BARRIER_W11A_CUTOFF (audited card; its blueprint was not read).
