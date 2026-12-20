# Wave 16B blueprint: killer spectrum `K_d(V')` and pre-exposure set `G_d(V')`

Notation: `V'` finite subset of `Z_{>0}`, `H = max V'`, `f(t) = min_{v in V'} ||vt||`, `0 < d < 1/2`.
`q = k+1` when `|V'| = k-1`. Steps are replayed exactly by `verify.py` (function named in brackets),
except the Step 16 scan, of which only three instances are replayed.
Status of every theorem card: PROVED_UNAUDITED. Nothing here proves LRC(k).

## A. Objects

- Step 00 [OBJ_W16B_GOOD_SET, OBJ_W16B_KILLER_SPECTRUM]: `G_d = {f >= d}`, `W_d` = widest component,
  `mu_d` = measure, `lambda_{V'}(w) = L(V' u {w})`, `K_d = {w : lambda < d}`, `K_d^<= = {w : lambda <= d}`.
  LRC(k) is `K_{1/q}(V') = empty` for all `(k-1)`-sets.
- Step 01: every component of `G_d` is `[a,b] = [(i+d)/u, (i''-d)/v]` with `u,v in V'`, `i,i'' in Z`
  (`a` ends an open bad arc of `u`, `b` starts one of `v`). Call `(u,v)` its binding pair.
- Step 02: `w in K_d^<=` iff every nondegenerate component lies in one closed bad arc
  `[(j-d)/w, (j+d)/w]`. `w in K_d` iff every component lies in one open bad arc.
  Proof: `L(V' u {w}) <= d` iff `{f > d}` is inside `{||wt|| <= d}`. `f` is piecewise linear with
  nonzero slopes, so the closure of `{f > d}` is the union of nondegenerate components. Bad arcs of `w`
  are disjoint because `2d < 1`. Isolated points of `G_d` matter only for the strict spectrum.

## B. Local laws (all `V'`, all `d`)

- Step 03 [THM_W16B_QUANTIZED_COMPONENTS; check_local_laws]: with `Delta = i''u - iv in Z`,
  `|I| = (Delta - d(u+v))/(uv)`. At `d = 1/q`: `r = q*Delta - u - v` is an integer `>= 0`,
  `r = -(u+v) mod q`, and `|I| = r/(q u v)`. A nondegenerate component has `|I| >= 1/(q u v)`.
- Step 04 [uses 02, 03]: `K_d^<=` lies in `[1, 2d/W_d]`. At `d = 1/q`, if `L(V') > 1/q` then
  `max K^<= <= 2uv/r` for every nondegenerate component, with no induction hypothesis.
- Step 05 [THM_W16B_KILLER_EQUATION; check_killer_equation, 1041 oracle comparisons]: `w` kills
  `(u,i,v,i'')` weakly iff some integer `j` has `A = ju - iw <= d(w+u)` and `B = i''w - jv <= d(w+v)`
  (strict: `<`). Such `j` is unique. Always `vA + uB = w*Delta`.
  If `w > max(u,v)` then `A,B >= 1`, so `w*Delta` is a positive integer combination of `u, v`.
  At `d = 1/q`: `alpha = w+u-qA >= 0`, `beta = w+v-qB >= 0`, and `v*alpha + u*beta + w*r = 2uv`.
  Proof: `(j-d)/w <= a` is `A <= d(w+u)`. `b <= (j+d)/w` is `B <= d(w+v)`.
  `j/w >= b - d/w >= a - d/w = i/u + d(1/u - 1/w) > i/u` when `w > u`. Same on the right.
- Step 06 [THM_W16B_MEDIANT_CRITERION; check_local_laws]: for `w = u+v` the only candidate is
  `j = i+i''` (then `j/w` is the mediant of `a, b`, so it lies in `[a,b]`), and `A = B = Delta`.
  So `u+v` kills the component weakly iff `Delta <= d(u+v+min(u,v))`. At `d = 1/q` iff `r <= min(u,v)`
  (strict: `r < min(u,v)`).
- Step 07 [THM_W16B_MAXIMIZER_BOUND; check_harmonic_ceiling, 289 killers]: let `f(t*) = L* > d` and
  let `(u,v)` bind the level-`d` component of `t*`. If `w in K_d^<=` then `x = wt* - j` lies in
  `[-d, d]` and `w(L*-d) <= min(u(d+x), v(d-x))`. Hence `w <= (d/(L*-d)) * 2uv/(u+v)` and
  `lambda_{V'}(w) >= L* w/(w+h)` with `h = 2uv/(u+v) <= H`.
  Proof: `||ut||` is `u`-Lipschitz, `||ut*|| >= L*`, `||ua|| = d`, so `t*-a >= (L*-d)/u`. Same for `b`.
  Insert into Step 05.
- Step 08 [uses 07; conditional on LRC(k-1)]: at `d = 1/q`, `L* >= 1/k` gives `d/(L*-d) <= k`, so
  `max K^<= <= k*2uv/(u+v) < k(H - 1/2)` for `k >= 3` (if `u = v` the component is a whole good arc
  and `w <= 2H/(k-1)`). Also `W_{1/q} * H >= 2/(k(k+1))`. This only shaves `k/2` off the trivial
  `kH`. Rule 1: tuning stops here, see Step 17.

## C. Complete answer for `V' = [k-1]`

- Step 09: `I_1(d) = [d, (1-d)/(k-1)]` lies in `G_d([k-1])` for `d <= 1/k`
  (`vt` stays in `[vd, v(1-d)/(k-1)]`, inside `[d, 1-d]`, for `v <= k-1`).
- Step 10 [check_consecutive, `2 <= k <= 16`]: a local maximum of `f` is `c/s` reduced with `s`
  dividing some `u+v` or `2v`, so `s <= 2k-2`. `f(c/s) = 0` if `s <= k-1`, and `= 1/s` if
  `k <= s <= 2k-2` (one of `+-c^{-1} mod s` lies in `[1,k-1]`). So the local maxima of value
  `>= 1/q` are `a/k` (value `1/k`, `a` a unit) and `c/q` (value `1/q`, `c` a unit, `c != +-1`).
  `a/(k-1)` is a zero of `f` between `a/k` and `(a+1)/k`. Therefore for `1/q <= d < 1/k` the
  nondegenerate components are exactly `I_a(d) = [a/k - (1/k-d)/e, a/k + (1/k-d)/(k-e)]`,
  `e = a^{-1} mod k`, one per unit `a` (no other speed binds first because
  `(2/k-d) > (k-1)(1/k-d)` for `d >= 1/q`). Consequences: `W_d = (1-kd)/(k-1)`,
  `mu_d = 2(1/k-d) * sum_{e unit} 1/e`. At `d = 1/q` each `I_a` has `r = 1`, and there are
  `phi(q)-2` extra isolated points `c/q`, so `M = phi(k)+phi(k+1)-2`.
- Step 11 [THM_W16B_CONSEC_SPECTRUM; uses 02, 09, 10]: for `0 < d < 1/k`,
  `K_d^<=([k-1]) = {jk : j >= 1, j/(jk+1) <= d}` and `K_d([k-1]) = {jk : j/(jk+1) < d}`.
  Proof of inclusion: `I_1(d)` inside the arc centred `j/w` gives `wd >= j-d` and
  `w(1-d)/(k-1) <= j+d`. With `d < 1/k` these read `jk-1 < w < jk+1`, so `w = jk`, and then
  `d >= j/(jk+1)`. Converse: `(1/k-d)/min(e,k-e) <= 1/k-d <= d/(jk)` iff `d >= j/(jk+1)`, so every
  `I_a(d)` sits in the arc of `jk` centred `a/k`. For the strict case `d > 1/q`, so Step 10 has no
  isolated points.
- Step 12 [corollary; oracle replay `k <= 8`]: `lambda_{[k-1]}(w) = 1/k` if `k` does not divide `w`
  (take `t = 1/k`), and `lambda_{[k-1]}(jk) = j/(jk+1)`. In particular `K^<=_{1/q}([k-1]) = {k}` and
  `K_{1/q}([k-1])` is empty: exact LRC for `[k-1] u {w}` from one interval.
  Novelty not checked against the literature (the values `j/(jk+1)` are the known spectrum family).

## D. Reductions and tables

- Step 13 [THM_W16B_DILATION; check_dilation]: for `g >= 2` and `d < min(1/4, L(V'))`,
  `K_d(gV') = g K_d(V')` and the same for `K^<=`. Proof: if `g` divides `w` use `L(gX) = L(X)`.
  Otherwise let `s` maximise `f` and `t_m = (s+m)/g`. `||w t_m||` runs over a coset of a cyclic group
  of order `g/gcd(g,w) >= 2`, so some `m` has `||w t_m|| >= 1/4`, giving `L(gV' u {w}) > d`.
- Step 14 [THM_W16B_MEDIANT_TABLE; check_exhaustive, 10355 sets]: for all primitive `(k-1)`-sets
  with `k = 3..7` and `H <= 40, 26, 18, 15, 13`, at `d = 1/q`:
  (a) every `w in K^<=` lies in `(V'+V') u (V'-V')`;
  (b) every `w in K^<=` with `w > H` equals `u+v` for the binding pair of a nondegenerate component
      with `r <= min(u,v)`, and `w < 2H`;
  (c) the strict spectrum is empty;
  (d) the completed tight sets are `[k]`, `{1,3,4,7}`, `{1,3,4,5,9}`, `{1,2,3,4,5,7,12}`,
      `{1,4,5,6,7,11,13}`. Mediant data `(u,v,r)`: `(1,k-1,1)`, `(3,4,3)`, `(5,4,3)`, `(7,5,4)`, `(7,6,3)`.
- Step 15 [FALSE_W16B_CONSEC_MIN_WIDTH, killed by EX_W16B_1345]: `min W_{1/q} * H` over the same
  sets is `1/4, 1/5, 1/8, 3/28, 3/40` for `k = 3..7`, at `{1,2}`, `{1,2,3}`, `{1,3,4,5}`,
  `{1,3,4,5,7}`, `{1,2,5,6,7,8}`. `[k-1]` gives `1/(k+1)` and is not minimal for `k >= 5`.
  The minimisers for `k = 5,6,7` have `L(V') = 2/(2k-1)` and widest binding pair with `u+v = 2k-1`, `r = 3`.
- Step 16 [data, EX_W16B_TWO_BLOCK]: two-block sets `[a] u [x, x+k-2-a]`, `5 <= k <= 24`,
  `x < 3k`: in a one-off 15 s exact scan (not replayed) the minimum of `k * W_{1/q} * H` stayed in
  `[0.45, 0.80]`. Replayed instances: `W*H = 65/1848` (`k=13`), `25/867` (`k=16`), `279/10000`
  (`k=24`). No family with `W*H = O(1/k^2)` was found. Path B is NOT proved and the data point
  the other way.

## E. Barrier ledger

- Step 17 [BARRIER_W16B_WIDTH_ONLY; uses 07, 11]: at `d_j = j/(jk+1)` the top weak killer of `[k-1]`
  is `jk`, while the width ceiling is `2d/W = 2j(k-1)`. The ratio is `k/(2(k-1)) > 1/2` for every
  `j >= 1`. Step 07 with `x = 0`, `min(u,v) = 1` gives `w <= d/(1/k-d) = jk` exactly.
  So Step 07 is attained at every scale, and no argument that uses only one component's
  `(L*, u, v, x)` can beat `w <= min(u(d+x), v(d-x))/(L*-d)`. At `d = 1/q` the unused information
  is the residue system of Step 05 (`alpha = w+u`, `beta = w+v mod q`) over ALL components.
- Step 18 [check_data]: at `d = 1/q` the ceiling `floor(2d/W)` versus the true top killer:
  `{1,3,4}`: 8 vs 7. `{1,3,4,5}`: 13 vs 9. `{1,2,3,4,5,7}`: 17 vs 12. `{1,4,5,6,7,11}`: 28 vs 13.
  The trivial `kH` gives 16, 25, 49, 77.
- Step 19 [ladder, uses 07]: if `wt*` is an integer at a maximiser then
  `lambda(w) >= L* w/(w+min(u,v))`. Equality: `[k-1]` for all `j`; `L({1,3,4,7j}) = 2j/(7j+3)` for
  `j <= 5`; `L({1,3,4,5,9j}) = 2j/(9j+4)` for `j = 2,3,4` but `1/6 > 2/13` at `j = 1`, where a second
  local maximum of value exactly `1/6` at `t = 1/6` has `9t = 3/2`.
- Step 20 [OPEN_W16B_MEDIANT_KILLER]: prove (b) of Step 14 for all `V'`. It would give
  `v_k < 2 v_{k-1}` for every `k`-set with `L <= 1/(k+1)`, replacing the gap `k v_{k-1}`.
  Available tools: Step 05 forces `w*Delta = Av + Bu` with `1 <= A <= (w+u)/q`, `1 <= B <= (w+v)/q`
  on every nondegenerate component. Missing: a reason for `A = B = Delta` on one of them.
- Step 21 [OPEN_W16B_WIDTH_FLOOR]: is `inf_k k * min_{V'} W_{1/(k+1)}(V') max V' > 0`? A yes answer
  gives `K^<= subset [1, C*H]` from width alone. Step 08 gives only the floor `2/(k(k+1))`.
- Step 22: no closed dead end was reopened (no moments, LPs, polynomial, toric, homotopy, colouring
  spectra, square flattening, degree-2 SDPs or random signs are used).
