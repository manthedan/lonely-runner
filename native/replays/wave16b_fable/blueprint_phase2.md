# Wave 16B Phase 2 blueprint: the width floor fails, the mediant conjecture fails

Notation as in `blueprint.md`. `|V'| = k-1`, `q = k+1`, `d = 1/q`, `H = max V'`, `W = W_{1/q}(V')`,
`mu = mu_{1/q}(V')`. `p(N)` = least integer `>= 2` coprime to `N`.
Family: `V'_N = [N-1] u {N+1}` for even `N >= 4`, so `k = N+1`, `q = N+2`, `H = k`. `T_{N,m} = V'_N u {mN}`.
Every step is replayed by `verify_phase2.py` (function in brackets) unless marked otherwise.
Status of every theorem card: PROVED_UNAUDITED.

## A. Path A: where the floor `W*H >= c/k` does hold (no induction hypothesis)

- Step 30 [THM_W16B_ARC_COUNT_FLOOR; check_class_floors, 3025 sets]: the left end of a component is
  the right end of a bad arc, distinct components use distinct arcs, and `R/Z` carries `sum_v v`
  bad arcs. So `M <= sum_v v`, `W >= mu / sum_v v`, and `W*H >= mu*H / sum_v v >= mu/(k-1)`.
  With Phase 1 Step 04: every `w` with `L(V' u {w}) <= 1/q` has `w <= 2 sum_v v/(q*mu) < 2H/mu`.
  Limit of the method: `mu([k-1]) = (2/(k(k+1))) sum_{e unit mod k} 1/e` and `mu(V'_N)` (Step 36)
  tend to 0, so this says nothing on the sets that matter.
- Step 31 [THM_W16B_UNIT_GAP_FLOOR part (a); 6070 points]: for `t` in `G_d` put `a(t) = min_v {vt}`,
  `b(t) = min_v {-vt}`. The component of `t` contains `[t-(a-d)/H, t+(b-d)/H]`, because the left
  reach is `min_v ({vt}-d)/v`. So `W_d * H >= a(t) + b(t) - 2d` for every `t` in `G_d`.
- Step 32 [part (b)]: if no `v` in `V'` is divisible by `q` and some unit `e mod q` is not a residue
  of `V'`, take `c = -e^{-1}`, `t = c/q`. All residues `rho_v = vc mod q` lie in `[1, q-2]`, so the
  right reach is `min_v (q-1-rho_v)/(qv) >= 1/(qH)`. Hence `W*H >= 1/q` and every `w` with
  `L(V' u {w}) <= 1/q` is `<= 2H`. This always applies when `q` is prime and no speed is `0 mod q`
  (`q-2` speeds, `q-1` nonzero residues). So the floor can fail only if `q` divides a speed or
  `V' mod q` contains every unit.
- Step 33 [part (c); uses 31 at a maximiser]: `W*H >= 2(L(V') - 1/q)`. So `k*W*H < 2*delta` forces
  `L(V') < 1/(k+1) + delta/k`. Only near-extremal `(k-1)`-sets can break the floor.

## B. Path B: the family `V'_N = [N-1] u {N+1}`, `N` even

- Step 34 [check_family]: a local maximum of `f` is `c/s` reduced with `s <= 2N+2`
  (`s` divides `u+v <= 2N` or `2v <= 2N+2`). Values: `0` for `s <= N-1` and `s = N+1`; `1/N` for
  `s = N`; `1/q` for `s = q` (residues of `V'c` are all nonzero classes except `-2c`, which is even,
  so `+-1` occur); at most `1/s` for `N+3 <= s <= 2N+2` (one of `+-c^{-1} mod s` is a speed; it cannot
  be `N` since for `s` even units are odd, and for `s = 2N+1` the partner `N+1` is a speed).
  So the only local maxima above `1/q` are `j/N`, `j` a unit mod `N`, with value `1/N`.
  The units `c/q` are isolated points of `G_{1/q}`. `L(V'_N) = 1/N`.
- Step 35 [THM_W16B_PRIMORIAL_COMPONENTS]: at `t = j/N` put `e = j^{-1} mod N`. Speed `v` sits at
  residue `rho = vj mod N`, and speed `N+1` at `rho = j`, the same place as speed 1.
  Left reach of `v` is `((rho-1)N + 2rho)/(Nqv)`: equal to `2/(Nqe)` for `rho = 1`, at least
  `(N+4)/(Nq(N+1))` otherwise. Right reach is symmetric with `N-e`.
  For `e` not in `{1, N-1}` the component is `[j/N - 2/(Nqe), j/N + 2/(Nq(N-e))]`: binding pair
  `(e, N-e)`, `r = 2`, width `2/(q e (N-e))`.
  For `e = 1` speed `N+1` also has `rho = 1` and binds first: `[1/N - 2/(Nq(N+1)), 1/N + 2/(Nq(N-1))]`,
  pair `(N+1, N-1)`, `r = 4`, width `4/(q(N+1)(N-1))`. `e = N-1` is the mirror image.
  These `phi(N)` intervals are all the nondegenerate components (Step 34).
- Step 36: if `phi(N) > 2` then `W = 2/(q p (N-p))` with `p = p(N)`, and
  `k*W*H = 2k^2/((k+1) p (k-1-p))`, which lies in `(2/p, 3/p]` when `4p <= N`.
  `mu = 8/(qk(N-1)) + sum over units 2 <= e <= N-2 of 2/(q e (N-e))`.
  Replayed by full sweep for even `4 <= N <= 64` and `N = 210`.
- Step 37 [FALSE_W16B_WIDTH_FLOOR, killed by EX_W16B_PRIMORIAL]: for `N = lcm(1..m)`, `p(N) > m`,
  so `inf_k k * min_{V'} W*H = 0`. The answer to OPEN_W16B_WIDTH_FLOOR is NO, already inside
  `V' subset [1, k]`. Values: `961/2576` (`N = 30`), `44521/232034` (`N = 210`), below `1/11` at
  `N = 9699690` (closed form only beyond 210). Along primorials `p(N) = p_{n+1}`, so the decay is
  of order `1/log k` (uses `theta(x) < 1.02x`, external, not replayed).
  Scan of all `[k] minus {m}`, `5 <= k <= 40`: the minimum is this family at `k = 31`.

## C. Killers of the family and the two refutations

- Step 38 [THM_W16B_TIGHT_LADDER; check_ladder, even `4 <= N <= 40`]: `{w : L(V'_N u {w}) <= 1/q}`
  `= {mN : 2m <= p(N)}`, and no `w` has `L < 1/q`.
  Proof: `1/N` lies in a nondegenerate component and `||w/N|| <= 1/q < 1/N` forces `N | w`.
  The bad arc of `mN` at `j/N` has radius `1/(qmN)`. By Step 35 it holds the component iff
  `e >= 2m` and `N-e >= 2m` for every unit `e` not `+-1`, and `N-1 >= 2m`, i.e. iff `2m <= p(N)`.
  At an isolated point `c/q`, `||mN c/q|| = ||2mc/q|| >= 1/q`, so the kill is never strict.
- Step 39 [uses 38]: `T_{N,m}` is a tight `(N+1)`-set iff `2m <= p(N)`. Examples: `{1,2,3,4,5,7,12}`
  (`N = 6`), `[11] u {13,24}`, `[29] u {31,60}`, `[29] u {31,90}`. Oracle: `L = 1/32` for the last
  two, `L([29] u {31,120}) = 4/127 > 1/32`.
  [FALSE_W16B_MEDIANT_KILLER, killed by EX_W16B_T30_3]: for `V'_30`, `w = 90` is a weak killer,
  `90 > 2H = 62`, and the component mediants are only `30` and `60`. Phase 1 Step 20 is false.
  Tight sets of this accelerated-runner type are probably in Goddyn-Wong (2006); not checked.
- Step 40 [BARRIER_W16B_TOP_GAP]: `T_{N,m}` with `m = floor(p(N)/2)` is tight with
  `v_k/v_{k-1} = mN/(N+1)`. So no statement `v_k >= C v_{k-1} => L(V) > 1/(k+1)` holds with a
  constant `C`; any such `C(k)` is at least `floor(p(k-1)/2)(k-1)/k`, of order `log k` on primorials.
  The width ceiling is `2d/W = p(N-p)` against the true top killer `((p-1)/2) N`: sharp within a
  factor close to 2 at the LRC threshold itself (Phase 1 Step 17 had this only above `1/(k+1)`).
  Non-strict form is unaffected: LRC(k-1) still gives `L >= 1/(k+1)` for `v_k >= k v_{k-1}`.
- Step 41 [data; check_ladder]: perturbations that bounce back.
  Adding the shadow speed `N+p` to `V'_N` raises `q` by one and reopens a component with binding
  pair `(1, N+1)`, `r = 1`: `W*H = (N+p)/(q(N+1)) >= 1/q` (replayed for `N = 12, 30, 60`).
  Keeping 1 and replacing `2..R` by `k..k+R-2` gives `k*W*H >= 5/2` for `k = 13, 19, 25, 31`.
  One-off, not replayed: 150 to 400 random single swaps inside `[1, 2k+2]` from `V'_N` found no
  smaller value for `k = 19, 25, 31, 37`; multiscale `g_1[a] u g_2[b]` stayed above `1/2`.

## D. What is left

- Step 42 [OPEN_W16B_WIDTH_RATE]: let `omega(k) = min_{V'} k*W*H`. Known: `omega(k) >= 2/(k+1)`
  assuming LRC(k-1) (Phase 1 Step 08), and `omega(k) <= 3/p(k-1)` for odd `k` with `4p <= k-1`.
  Is `omega(k) >= c/log k`? Equivalently, is every `w` with `L(V' u {w}) <= 1/(k+1)` at most
  `C*H*log k`? A surviving weak form of the mediant pattern: on the Phase 1 table and on `V'_N`,
  every top killer has `A = B` in the killer equation on at least one nondegenerate component
  (the arc of `w` is centred at that component's mediant point). `A = B` on all components fails
  for `{1,4,5,6,7,11} + 13`. One-off check (table, `N <= 36`); only `V'_30`, `w = 90` is replayed.
- Step 43 [merge note]: Phase 1 cards OPEN_W16B_WIDTH_FLOOR and OPEN_W16B_MEDIANT_KILLER are
  answered by the two FALSE cards here and should be closed at merge. THM_W16B_MEDIANT_TABLE
  stays true as a finite statement for `k <= 7`.
- Step 44: no closed dead end was reopened.
