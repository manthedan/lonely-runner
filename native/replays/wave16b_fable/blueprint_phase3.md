# Wave 16B Phase 3 — OPEN_W16B_WIDTH_RATE: `1/log k` is the exact rate wherever it can be proved

Notation as in Phases 1-2: `|V'| = k-1`, `q = k+1`, `d = 1/q`, `H = max V'`, `W = W_d(V')`.
New: `c_1(y)` = least `c` with `cy in V'`; `v_1(e)` = largest speed in the class `e mod y`. A term
containing `c_1` or `v_1` is dropped when no such speed exists. `u_n(M)` = `n`-th positive integer
coprime to `M` (`u_1 = 1`, `u_2 = p(M)`); `mex(V')` = least positive integer not in `V'` (always
`<= q-1`); an essential hole is an `M` with `2 <= M < q` dividing no speed.
Tags: [check] = replayed by `verify_phase3.py`; EXTERNAL = cited, not checked; ONE-OFF = run once
in the sprint, not replayed.

Verdict: Path B failed on every family tried (C). Path A gives two exact floors (A) that prove
`k*W*H >= c/log k` on the class "mex is an essential hole" and on all subsets of `[k]` (B). The
Phase 2 family is extremal there within a factor 3/2. Still open: sets whose mex has a multiple
in `V'` and `H > k` (D).

## A. Two unconditional floors

- Step 50 [THM_W16B_ANNULUS_FLOOR; check, 3355 sets, 7990 annuli]: let `2 <= y < q`, `j` a unit
  mod `y`, `e = j^{-1}`, and `R(c) = min((2q-y)/(yqH), (q-y)/(yq v_1(c)))`. Then
  `[j/y + 1/(q y c_1(y)), j/y + R(-e)]` lies in `G_d`. So for every unit class `e`:
  `W*H >= (1/y) * [ min((2q-y)/q, (q-y)H/(q v_1(e))) - H/(q c_1(y)) ]`,
  and at `y = 1`: `W*H >= 1 - 1/q - H/(q min V')`. Crude form: `W*H >= (1/y)(1 - y/q - H/(q c_1(y)))`.
  Proof: at `t = j/y + delta` a speed `v` with `y` not dividing `v` has fractional part
  `rho/y + v*delta`, `rho = vj mod y` in `[1, y-1]`. It is `>= 1/y > d` and stays `<= 1-d` while
  `delta <= ((y-rho)q - y)/(yqv)`. `rho = y-1` iff `v = -e mod y`, giving `(q-y)/(yqv)`; otherwise
  the bound is at least `(2q-y)/(yqH)`. A multiple `cy` has fractional part `cy*delta`, inside
  `[d, 1-d]` for `1/(q y c_1) <= delta <= (q-1)/(qH)`, and `(q-1)/(qH) >= (2q-y)/(yqH)` for `y >= 2`.
- Step 51 [THM_W16B_ESSENTIAL_HOLE_FLOOR; check, 3361 holes, 9687 points]: if `M` is an essential
  hole, the component containing `j/M` has width `>= R(e) + R(-e)` for every unit (Step 50 on both
  sides, nothing to subtract). Hence `L(V') >= 1/M`, `W*H >= 2(1/M - 1/q)`, and
  `W*H >= (1/M) * min(1, (q-M)H/(q m_*))` with `m_* = min v_1(e)` over unit classes
  (`W*H >= 1/M` if some unit class is empty).
  Equality case: on `V'_N = [N-1] u {N+1}` the only hole is `N` and the width at `j/N` equals
  `R(e) + R(-e)` at every unit (even `4 <= N <= 40`). Phase 2 Step 35 is this theorem.
- Step 52 [BARRIER_W16B_NARROW_STRUCTURE; from 50-51]: what a set with `k*W*H <= eps` must look like.
  (i) every `M < (1-eps)q` divides some speed (else `k*W*H >= 2k(1/M - 1/q) > eps`);
  (ii) `c_1(y) * (q - y - eps*q*y/k) <= H` for every `y < q`; at `y = 1`: `H >= (k - 2 eps) min V'`;
  (iii) at every hole `M`, every unit class holds a speed `>= k(q-M)H/(eps*M*q)`.
  So a narrow set is divisor-complete below `(1-eps)q`, has small least multiples, and must shadow
  every unit class of every hole by a large speed. Each added shadow raises `q - M` by one.

## B. The rate on two classes

- Step 53 [THM_W16B_MEX_HOLE_RATE; check, 714 sets with `s >= 2`]: let `M = mex(V')` be an
  essential hole and `s = k - M >= 1` (so `V' = [M-1] u S`, `|S| = s`, `S` above `M`, `H >= k`). Then
  `k*W*H >= 2k(s+1)/(Mq)`, and if `s+1 <= phi(M)`: `k*W*H > min(1, (s+1)/u_{s+1}(M))`.
  Proof: `q - M = s+1`. The classes of `u_1, .., u_{s+1}` are distinct and only `s` speeds exceed
  `M`, so one `u_i` has `v_1 = u_i <= u_{s+1}`. Step 51 with `H >= k` and `k^2 - Mq = M(s-1) + s^2 > 0`.
- Step 54 [check, 814 sets]: `s = 1`, `V' = [M-1] u {x}`, `M >= 3` not dividing `x`:
  `k*W*H > 2/p(M)`, and `>= k/M > 1` unless `x = 1 mod M`. Phase 2 gave `2/p < k*W*H <= 3/p` on
  `V'_N`, so the floor is sharp within `3/2`. For `4 <= M <= 40`, `x <= 2M+1` the minimiser is
  `x = M+1` at every `M` (ONE-OFF: same for `M <= 70`, `x <= 3M+1`).
  Two-shadow sets `[M-1] u {M+1, M+3}`, `M` even, 3 not dividing `M`: here `q = M+3` is a speed, so
  the Phase 2 unit-gap floor is void, yet `k*W*H = 3k/(u_3 (M-u_3))` with `u_3 <= 9` for all such
  `14 <= M <= 100`: `6/11, 24/61, 102/217` at `M = 40, 70, 100`. More shadows do not help.
- Step 55 [THM_W16B_SUBSETS_OF_K; check, all 810 sets, `5 <= k <= 40`]: every `V' = [k] minus {m}`.
  `m > k/2`: `m` is the mex and an essential hole, Step 53 with `s = k-m`.
  `2 <= m <= k/2`: `c_1(m) = 2`. Let `x = k-m+u` be the least integer above `k-m` coprime to `m`.
  It is the top of its class, and Step 50 at `y = m` gives
  `k*W*H >= (k^2/(2mq)) * (k-m+2-u)/(k-m+u)`. Equality at `[13] minus {6}`: `845/1848`, the least
  value of this bound for `k <= 40`. `m = 1`: `>= k^2/(2q)`. `m = k`: `k/q`.
  `u <= 2^omega(m)` [check on the range; in general Kanold's bound on the Jacobsthal function,
  EXTERNAL], so the middle case is `>= (k/q)(1 - O(k^{-1/2}))`.
- Step 56 [check, `M <= 3000`, `n <= 31`]: `u_n(M) <= p_{omega(M)+n-1}` (1 and the primes not
  dividing `M`), `phi(M)/M >= 1/(omega(M)+1)`, `omega(M)! <= M`. With Chebyshev `p_m <= C m log(m+1)`
  [EXTERNAL]: `u_n(M) <= C' n log M` for `2 <= n <= phi(M)`. So Step 53 gives `k*W*H >= c/log k` in
  both branches, and with Step 55:
  `c/log k <= min over (k-1)-subsets of [k] of k*W*H <= 3/p(k-1)` (upper bound: odd `k`, `4p <= k-1`).
  Data only, no proof claimed: `u_n(M) <= n*ceil(log2 M)` on the whole range, which would make
  the Step 53 floor `1/ceil(log2 k)`.
- Step 57 [THM_W16B_LOG_TOP_GAP; check, 130 sets]: Phase 1 Step 04 gives `w <= 2/(qW)` for every
  `w` with `L(V' u {w}) <= 1/q`. On the mex-hole class this is `w/H < 2 max(1, u_{s+1}(M)/(s+1))`
  if `s+1 <= phi(M)` and `w/H < M/(s+1) < omega(M)+1` otherwise; for `s = 1`:
  `w <= max(2MH/q, p(M) M)`. So `w = O(H log k)` there, unconditionally, against the
  conditional `k(H - 1/2)` of Phase 1 Step 08. The Phase 2 ladder has `w = floor(p/2) N`, so the
  order `log k` is exact and the constant is pinned within a factor 2.
  New sets checked for their top killer: `[39] u {41,43}`, `[29] u {31,37}`, `[19] u {21,23}` have
  no `w` at all with `L <= 1/q`. `[13] minus {6}` has only `w = 6`.

## C. Path B ledger: nothing beats `1/log k`

- Step 58 [FALSE_W16B_SHIFTED_UNITS_NARROW, killed by EX_W16B_SHIFTED_UNITS; check]: Step 52(iii)
  suggests replacing every unit `e <= N/2` of `[N-1]` by `N+e`: then `N` is the only hole and all
  its unit classes are large, so Step 51 only gives `O(1/k)`. But `min V' = 2` and `H < 2k`, so
  Step 50 at `y = 1` gives `W*H >= 1 - 1/q - H/(2q) > 1/5` (six `N` from 12 to 42):
  `k*W*H = 42/13, 255/31, 483/43` at `N = 12, 30, 42`, binding pair `(2, H)`, linear in `k`.
- Step 59 [check where stated]: searches.
  Exhaustive, primitive 7-subsets of `[1,18]` (`k = 8`): minimum `60/91` at `{2,9,11,12,13,14,15}`.
  Double removal `[k+1] minus {a,b}`: minimum is the family value at `k = 19, 31` (`961/2576`).
  ONE-OFF: exhaustive `k = 9` inside `[1,19]`, minimum `33/50` at `{1,2,6,..,11}`; double removal
  for all `8 <= k <= 44` (odd `k`: family value; even `k`: two-shadow type, `6/11` at `k = 42`);
  single-swap annealing inside `[1, 2k+2]` from three starts returns the family for
  `k = 19, 25, 31` and `[13] minus {6}` for `k = 13`.
- Step 60 [why perturbations bounce]: dropping a small speed violates 52(ii). Dropping a large one
  creates a hole whose small unit classes are unshadowed (52(iii)). Shadowing `n` classes costs
  `q - M = n+1` and wins only `u_{n+1}(M)`, and `(n+1)/u_{n+1}(M) >= c/log M` by Step 56.
  Pushing shadows far out raises `H`, which enters Step 51 in the numerator.

## D. What is left

- Step 61 [OPEN_W16B_DOUBLED_MEX]: the mex `M` always exists below `q`. If it is an essential
  hole, Step 53 settles the rate. Otherwise `c_1(M) >= 2`, `H >= 2M`, and Step 50 at `y = M` is
  non-positive exactly when `H >= c_1 (2q - M)` or every unit class mod `M` is nonempty with
  `v_1(e) >= c_1 (q-M)`. Is `k*W*H >= c/log k` for these sets? For `H <= k` this is Step 55. First
  open shape: `[M-1] u {2M} u S` with every unit below `2(q-M)` shadowed and no new hole in `(M, q)`
  left with an unshadowed small unit. No instance was found (`k <= 9` exhaustive in a box,
  `k <= 31` local search).
- Step 62 [merge note]: OPEN_W16B_WIDTH_RATE is answered on the mex-hole class and on subsets of
  `[k]`, and should be replaced by OPEN_W16B_DOUBLED_MEX. The `A = B` remark of Phase 2 Step 42 was
  not revisited. Literature not checked: the floors are elementary and may be known in the
  "invisible runner" or gap-of-loneliness literature. No closed dead end was reopened.
