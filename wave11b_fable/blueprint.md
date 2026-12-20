# Wave 11B blueprint: Carry Subshift, Jitter Plateau, Entropy Trichotomy

Status: PROVED_UNAUDITED. Exact replay: `bash reproduce.sh` (about 8 s, int/Fraction only).
Not one of the 8 dead ends: no moments, LP, polynomials, Tutte, homotopy, scalar spectra, square flattening, or energy.

## Notation
- `V` finite subset of `Z_{>0}`, `|V| = k`, `H = max V`, `||x|| = dist(x, Z)`.
- `G_d(V) = {t in R : ||v t|| >= d for all v in V}` (closed, 1-periodic); `L(V) = max{d : G_d(V) nonempty}`.

## Definitions (new)
- D1 (jitter phase). `theta : I -> R` on an integer interval `I` has jitter `<= w` if every unit increment
  `theta(n+1) - theta(n)` lies in one interval `[alpha, alpha + w]`. It has clearance `d` on `V` if
  `||theta(n+v) - theta(n)|| >= d` whenever `n, n+v in I`, `v in V`. Linear phases `n t + c` are jitter 0.
- D2 (jitter profile). `Lambda_w(V) = sup{d : some theta : Z -> R has jitter <= w and clearance d}`.
  `Lambda_0 = L(V)`, `Lambda_1 = 1/chi_c(G(Z,V))`, nondecreasing in `w`. One dial from LRC to colouring.
- D3 (carry subshift). For integers `q >= 2p >= 2`, `a`, `m >= 1`:
  `Y_V(q,p;a,m) = {e in {a..a+m-1}^Z : (e_n + ... + e_{n+v-1}) mod q in [p, q-p] for all n, all v in V}`.
  `theta(n) = (e_0 + ... + e_{n-1})/q` is a `(q,p)`-circular colouring of `G(Z,V)` with jitter `(m-1)/q`.
  Cell set `G_a = G_{p/q}(V) cap [a/q, (a+m-1)/q]`.
- D4 (LRC instance). `Y_V = union_a Y_V(k+1,1;a,2)`: proper `(k+1)`-colourings whose unit increments take
  two adjacent values, i.e. binary words `s` with `a v + s_n + ... + s_{n+v-1} != 0 mod (k+1)`.

## Proof DAG
Step 1 [def]: Put `d_v(n) = theta(n+v) - theta(n)`. Then `d_v(n+1) - d_v(n) = Dtheta(n+v) - Dtheta(n)`,
  where `Dtheta(n) = theta(n+1) - theta(n)`.

Step 2 [uses 1] (gap confinement, discrete IVT): if jitter `<= w < 2d` and clearance `d`, then
  `|d_v(n+1) - d_v(n)| <= w < 2d`, while `d_v` avoids every open band `(j-d, j+d)` of width `2d`.
  So one integer `j_v` has `d_v(n) in J_v = [j_v + d, j_v + 1 - d]` for all `n` in the window.
  Only the generator 1 is used: `Cay(Z,{1})` is a path, so the real lift has no holonomy.

Step 3 [uses 1] (closed walk): for `u != v`, `g = gcd(u,v)`, let `x_0 = 0`, `x_{i+1} = x_i + v` if `x_i < u`,
  else `x_i - u`. Then `x_i = i v mod (u+v)` stays in `[0, u+v-1]` and closes after `u/g` plus-steps (from the
  multiples of `g` in `[0,u)`) and `v/g` minus-steps. Telescoping, for every base point `n0`:
  `sum_{x<u, g|x} d_v(n0+x) = sum_{y<v, g|y} d_u(n0+y)`.

Step 4 [uses 2,3] (Helly): the left side lies in `(u/g) J_v`, the right in `(v/g) J_u`, so `J_v/v` meets `J_u/u`.
  Also `d_v(n)` is a sum of `v` increments, so `J_v/v` meets `[alpha, alpha+w]` (virtual runner `1'`).
  1-D Helly: `I(theta) = [alpha, alpha+w] cap bigcap_v J_v/v = [rho-, rho+]` is nonempty,
  `rho- = max(alpha, max_v (j_v + d)/v)`.

Step 5 [uses 4]: every `t in I(theta)` has `v t in J_v`, hence `||v t|| >= d`. So `I(theta)` is inside
  `G_d(V) cap [alpha, alpha+w]`. Positions used are `<= u+v-1 <= 2H-2`: the window `{0..2H-1}` suffices.

Step 6 [uses 5] THEOREM A (Jitter Plateau): if `theta : {0..2H-1} -> R` has clearance `d` on `V` and jitter
  `w < 2d`, then `L(V) >= d`, with explicit lonely time `rho-`. Consequently
  `Lambda_w(V) <= max(L(V), w/2)` for all `w`, and `Lambda_w(V) = L(V)` for all `0 <= w < 2 L(V)`.
  Integer form: `Y_V(q,p;a,m)` nonempty with `m <= 2p` forces `L(V) >= p/q`.

Step 7 [uses 1,2] (curvature form): Step 2 only needs `sup_n |Dtheta(n+v) - Dtheta(n)| < 2d` for `v in V`.
  In particular second differences `|D^2 theta| < 2d/H` suffice: "gamma'' = 0 is mandatory" becomes
  "|gamma''| < 2d/H is as good as 0", measured along the single carry word.

Step 8 [uses 6] (gap dichotomy at the LRC level): let `w*(V) = inf{w : Lambda_w(V) >= 1/(k+1)}`.
  Greedy `(k+1)`-colouring gives `w*(V) <= k/(k+1)` unconditionally. Theorem A gives
  `w*(V) in {0} cup [2/(k+1), k/(k+1)]`, and `LRC(V) <=> w*(V) = 0 <=> w*(V) < 2/(k+1) <=> Y_V nonempty`.
  The jitter budget `2/(k+1)` is exactly one bad-arc width: exact `1/(k+1)` and linearity in one object.

Step 9 [uses 5] (rotation set): for `e in Y_V(q,p;a,m)`, `m <= 2p`, and `N` a common multiple of `V`,
  the block mean `(e_n + ... + e_{n+N-1})/N` lies in `I(e)` (telescope `d_v` along `n, n+v, ...`).
  Conversely for `rho in q G_a` the mechanical word `e_n = floor((n+1) rho) - floor(n rho)` lies in `Y`:
  letters are in `{floor(rho), ceil(rho)}`, and `v`-sums are `floor(v rho)` or `ceil(v rho)`, both inside
  `[j q + p, (j+1) q - p]` because the endpoints are integers. Hence `Rot(Y) = q G_a`.
  Corollary: a two-step colouring of period `P` (increment sum `R` over a period) gives the linear witness
  `t = R/(qP)`, a fraction `a'/P`. The fixed-period statement refuted in FALSE_W11A_PERIOD is true on `Y`.

Step 10 [uses 9] THEOREM B(i): for `1 <= m <= 2p`, `Y_V(q,p;a,m)` is empty iff `G_a` is empty.

Step 11 [uses 3,4] THEOREM B(ii) (crystalline rigidity): suppose `G_a` is finite and `e in Y`. Then
  `I(e) = {rho}`, so some `b-` in `V cup {1'}` has lower endpoint `rho` and some `b+` has upper endpoint `rho`.
  If `b- = u`, `b+ = v` are distinct speeds, the chain in Step 4 is an equality `(u/g) hi_v = (v/g) lo_u`,
  forcing `d_v(n) = hi_v` and `d_u(n) = lo_u` for every `n`; so `e_{n+u} = e_n = e_{n+v}` and `e` has
  period `gcd(u,v)`. If one of them is `1'`, the sum bound is tight and `e` is constant. If `b- = b+`
  (`q = 2p` or `m = 1`), `d_v` is constant and `e` has period `v`. So `Y` is a finite set of periodic
  words of period `<= H`.

Step 12 [uses 9] THEOREM B(iii) (free pair): suppose `m >= 2` and `G_a` contains `[t1, t2]`, `t1 < t2`,
  rational, inside one unit cell `a' <= q t <= a'+1`. The gap indices `j_v` agree at `t1, t2`. Let `w_i` be
  the lower Christoffel word of slope `x_i = q t_i - a'`. In any concatenation of `w_1, w_2`, a length-`v`
  window is suffix + full blocks + prefix, with sum `S = ceil(l x_i) + sum |B| x_B + floor(l' x_j)`.
  Hence `v x_1 - 1 < S < v x_2 + 1`, so `floor(v x_1) <= S <= ceil(v x_2)` and `a' v + S in [lo_v, hi_v]`.
  So `{w_1, w_2}^Z` is inside `Y`. Slopes differ, so `w_1 w_2 != w_2 w_1`, the pair is free, and
  `h_top(Y) >= log 2 / max|w_i| > 0`.

Step 13 [uses 10,11,12] THEOREM B (Entropy Trichotomy): for `2 <= m <= 2p`,
  `Y_V(q,p;a,m)` is empty / finite nonempty / of positive entropy
  iff `G_a` is empty / finite nonempty / contains an interval. No fourth case exists.
  Taking the union over `a`: `L(V) < p/q`, `= p/q`, `> p/q` iff empty, finite, positive entropy.
  (At level `L(V)` the lonely set is finite: `min_v ||v t||` is piecewise linear with slopes `+-v != 0`.)

Step 14 [uses 13 at (q,p,m) = (k+1,1,2)] (LRC form): `LRC(V) <=> Y_V nonempty`;
  `L(V) = 1/(k+1)` (tight instance) `<=> Y_V` finite; `L(V) > 1/(k+1) <=> h_top(Y_V) > 0`.
  Contrast with the full colouring shift `X_V` (zero entropy only for grids `g[1..k]`): on the two-step
  core `Y_V` inside `X_V`, the sign of the entropy is the sign of `L(V) - 1/(k+1)`.

Step 15 [uses 6] BARRIER (the constant 2 is sharp, at several scales): `V = {1,3,4,7}`, `L = 1/5`.
  For `d = p/q in {1/4, 2/9, 3/14, 3/13}`, `Y_V(q,p;a,2p)` is empty for all `a`, yet `Y_V(q,p;a,2p+1)`
  contains a periodic word: jitter exactly `2d`, clearance `d > L`. So `Lambda_{2d}(V) = d = w/2` there.
  Witnesses (increment words): `1/4: [1,3,3,3] mod 4`; `2/9: [6,4,5,5,2,4,5,5] mod 9`;
  `3/14: [9,6,8,8,3,6,8,8] mod 14`; `3/13: [9,6,7,7,3,6,7,7] mod 13`. Each jumps one forbidden band
  (speed 3 or 4). Every colouring of `G(Z,V)` that beats `L(V)` has jitter at least twice its clearance.

Step 16 [uses 6,15] (relation to dead ends): #5 fails because `k` independent monotone loops have no
  common variable; here one carry word drives all runners and IVT runs in the speed variable `n`.
  #6 (`chi_c < 1/L`) is now located: the colouring world separates from the linear world exactly at
  jitter `2d`. #7 is bypassed: below `2d` nothing needs flattening, the rotation number is already lonely.

Step 17 OPEN (jitter ladder): `LRC_m(k)`: every `k`-set has a proper `(k+1)`-colouring of `G(Z,V)` whose
  unit increments lie in `m` cyclically consecutive residues. `LRC_{k+1}` is greedy (true), `LRC_2 <=> LRC`
  (Step 8), `LRC_1` is false (`V = {1,3}`). Each rung keeps the exact constant `1/(k+1)` and relaxes only
  linearity. First open rung: `LRC_k` (one forbidden increment residue) when `1 notin V`, and
  `LRC_{k-1}` when `1 in V` (there `LRC_k` is automatic, since increments avoid 0).

## Exact verification (`verify.py`, run by `reproduce.sh`)
- C0: `oracle.run_all_checks` (shared toolbox reused unmodified; `exact_L`, `dist_to_int`).
- C1 (Theorem B): 7473 subshifts (47 sets, `q <= 7`, all `p`, `a`, `m in {1,2,2p}`): SFT class from the
  essential graph (pruning + Tarjan SCC) equals the lonely-set class from exact interval arithmetic.
  Tally: 4395 empty, 1578 finite, 1500 positive entropy, 0 other. Global form checked against `exact_L`.
  One periodic point per nonempty subshift (3078) has lonely mean slope `R/(qP)`.
- C2 (Theorem A): all 858340 valid words on windows `{0..2H-1}` over 3007 instances (`V` inside `[1..5]`,
  `q <= 7`, `m in {2,2p}`): gap confinement, Helly, and `rho-` lonely via `dist_to_int`.
- C3 (Barrier): five threshold witnesses at four levels for `{1,3,4,7}`; `m = 2p` empty for every `a`.
- C4 (oracle-first): all 10 `CANONICAL_SETS` plus `{1,3,4,7}` at `(q,p,m) = (k+1,1,2)`: mechanical point,
  up to 217 accepted non-Sturmian swaps still give a lonely time, a free Christoffel pair exists exactly
  for the strict sets, and `[12]`, `2[12]`, `{1,3,4,7}` are tight with zero accepted swaps.

## Relation to merged cards (main DAG as of 140 claims)
- THM_W11A_FLAT / OPEN_W11A_BRIDGE: flatness on every speed square of `0..4H` is replaced by a 1-local
  alphabet restriction on `0..2H-1`. The bridge becomes: show the binary subshift `Y_V` is nonempty.
- BARRIER_W11A_CUTOFF (`d > 1/4` circular implies linear): for `1 in V` this is the case `w = 1 - 2d < 2d`
  of Theorem A, since unit increments then lie in `[d, 1-d]`. Theorem A gives the same conclusion at
  every `d`, but only under unit jitter `< 2d`; it does not reprove the cutoff when `1 notin V`.
- THM_W12C_ARC_FLAT confines each speed increment to an arc with pairwise lengths `< 1`. Theorem A assumes
  nothing per speed; it derives the gap `J_v` (length `1 - 2d`, pair sums near 2) from unit jitter alone.
- THM_W11A_RIGID (`h_top(X_V) = 0` iff grid) versus Step 14 (`h_top(Y_V) = 0` iff tight).
- BARRIER_CHIC_LT_LIN already has `chi_c({1,3,4,7}) = 4 < 5`; Step 15 adds that the minimal jitter is `2d`.

## Not claimed
- No new case of LRC is proved. Theorems A and B are equivalences and rigidity statements.
- `Lambda_w(V)` above the plateau is known only at the listed points. The guess
  `Lambda_w = min(w/2, 1/chi_c)` for `w >= 2L` held at all 4 tested levels of `{1,3,4,7}`, untested elsewhere.
- Overlap with Waves 11A/12C was judged from their cards only (blueprints not read); audit should confirm.
