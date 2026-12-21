# Wave 33A blueprint: `OPEN_MARKED_GAP_EQUALITY`, variable versus equal interval lengths under `g_2 <= 1`

Base: brief pins `native/` @ `674f37db` (649 claims). `native/` was resynced during the run and held 744 claims at replay (Wave 32A is now merged). Collisions and dangling refs are checked against the live copy; `depends_on` uses only cards present at the pinned base.
Replay: `./reproduce.sh` (about 3 s, exact `int`/`Fraction`, imports `native/oracle.py` unmodified).

**Verdict.** Not resolved. Neither `mu_var < mu_*` (Path B) nor `mu_var = mu_*` (Path A) is proved, and `OPEN_MARKED_GAP_EQUALITY` stays `OPEN`. What this wave adds:
- the question is confined to a window of relative width below `19/18` (`8195/7776` with the unaudited Wave 32A bound), and any gain needs `l_max/lbar > mu_*/m` (Step 07);
- the only mechanism that can produce a gain is identified exactly: gaps longer than the mean length that are strictly unsaturated and flanked by longer-than-average intervals (Steps 08-10);
- exact word thresholds `j_n = floor(3n/2)` for `n = 2..8`, and a two-length word test at `n = 4` with the same threshold as equal length (Steps 02-06). Both sit on the first-order `3/2` line, so these finite tests cannot separate the two infima;
- homogenization by subdivision or scale mixing is falsified with exact witnesses (Step 13).

**Not new here.** `mu_var > 3/2` is `THM_VARIABLE_PALM`. The Gram mechanism of Step 12 is that of `THM_W23B_MU_STAR_GT_3Q`, restated at exact saturation. `j_2 = 3` and `j_n > n` are `THM_STATIONARY_WORDS` Step 11.

## Definitions
- N1 Marked process: stationary points `(x_i, L_i)`, marked intensity `dx lambda(da)`, ordered distinct-point factorial measure at most `dx lambda(da) dy lambda(db)`, origin covered a.s. `mu = lambda(0,oo)` when finite, `pi = lambda/mu`, `m = int a lambda(da)`, `lbar = m/mu`.
- N2 `mu_var = inf m` over N1. `mu_*` is the equal-length value (`OBJ_MU_STAR_G2`). `g(r)` is the ground pair density over `mu^2`; `f_1` is the Palm density of the gap `T_1` to the next center, `f_1 <= mu g`.
- N3 Word test, `j_n`: `OBJ_STATIONARY_WORD_LP`. Two-length test `T_n^l(j_1,j_2)`: `OBJ_W33A_MARKED_WORD_TEST`.
- N4 Lattice bathtub `b_n`: `OBJ_W33A_NN_BATHTUB`. Uniform ladder: `OBJ_W33A_UNIFORM_LADDER`.

## Q2.1 Exact `j_n`
- Step 01 [uses THM_STATIONARY_WORDS]: a law on the full word restricts to any window of `W <= 2n^2` cells. If `Y_i, Z_ik >= 0` satisfy `min_w (sum Y_i w_i + sum_{i<k} Z_ik w_i w_k) > p sum Y + p^2 sum Z` over binary words with every `n`-window nonempty, then `p` fails. Lowering a count `>= 2` to `1` keeps validity and cannot raise the form, so the certificate covers symbols up to `512n`, and it kills every smaller `p`.
- Step 02: such certificates hold for `(n, j, W) = (2,2,4), (3,3,5), (4,5,6), (5,6,8), (6,8,9), (7,9,10), (8,11,13)`. Each is checked twice: by direct enumeration and through `oracle.verify_lp_dual_exact`.
- Step 03: feasibility. Take a law on cyclic binary words of length `2n^2` with no `n` cyclic zeros, rotate uniformly, cut open. Means are `E|w|/2n^2`, lag-`d` pair expectations `E A_d(w)/2n^2`. Laws with `3, 8, 14, 24, 31, 40, 52` words meet `p - p^2/(512n) <= mean <= p` and all pair bounds at `j = 3, 4, 6, 7, 9, 10, 12`.
- Step 04: hence `j_n = floor(3n/2)` for `2 <= n <= 8`, and this equals `b_n` in every case (`THM_W33A_WORD_THRESHOLDS`). `j_3 = 4` is borderline: it passes only inside the `p^2/(512n)` mean window.

| `n` | `j_n` | lower `(j_n-1)/n` | upper `(n+1)(j_n+5/4)/n^2` |
|---|---|---|---|
| 2 | 3 | 1 | 51/16 |
| 3 | 4 | 1 | 7/3 |
| 4 | 6 | 5/4 | 145/64 |
| 5 | 7 | 6/5 | 99/50 |
| 6 | 9 | 4/3 | 287/144 |
| 7 | 10 | 9/7 | 90/49 |
| 8 | 12 | 11/8 | 477/256 |

  Every lower bound is below `3/2`. The word hierarchy has not left the bathtub line at `n <= 8`; it can show `mu_* - 3/2` only once `n (mu_* - 3/2)` is of order one, so `n >= 12` at least (heuristic, from `mu_* <= 8195/5184`).

## Q1 Path B: two-length search at the same resolution
- Step 05 [uses THM_VARIABLE_PALM]: at `n = 4` add a long type of `6`, `8` or `12` cells (length `3/2`, `2`, `3`). A stationary marked cover with lengths `{1, l}` and intensities at most `(j_1/4, j_2/4)` passes `T_4^l(j_1,j_2)` on every window. Failure is certified as in Step 01 with unit-unit, long-long and unit-long pair terms; three symbols per cell suffice because a long window contains the unit window of the same cell. Failure at a pair kills every componentwise smaller pair.
- Step 06: `THM_W33A_TWO_LENGTH_WORD_TEST`.

| long length | cells | window | certified failing corners `(j_1,j_2)` | two-length threshold | equal-length threshold, same cost grid |
|---|---|---|---|---|---|
| 3/2 | 6 | 10 | (5,0), (3,1), (2,2), (0,3) | at least 11/2 | 11/2 (fails at `p = 5/16`, passes at `p = 11/32`) |
| 2 | 8 | 10 | (5,0), (3,1), (1,2) | 6 | 6 = `j_4` |
| 3 | 12 | 14 | (5,0), (2,1) | 6 | 6 = `j_4` |

  Every integer pair of cost `j_1 + l j_2 <= 5` fails. A longer second length does not lower the threshold at this resolution. This is a statement about the finite test only: all these corners cost at most `5/4 < 3/2` and are already excluded in the continuum by `THM_VARIABLE_PALM`.
  Not run: ratio `4` and above need windows of `3^18` words. Shorter second lengths and any lattice set containing a one-cell interval are left out on purpose: the all-ones lattice covers at cost `1` with `g_2 = 1`, a cell-size artifact, not a mixing gain.

## Q1 Path A: what a gain would have to look like
- Step 07 `THM_W33A_MARK_RATIO_BARRIER` [uses OBJ_MU_STAR_G2]: integrate out marks: the ground process is simple with factorial measure at most `mu^2 dx dy`. Replace every length by `l_max`: still a cover, so the ground process scaled by `1/l_max` is admissible and `mu l_max >= mu_*`. Hence `m = mu lbar >= mu_* lbar/l_max`. Lengths within a ratio `1+delta` gain at most that factor. With `mu_var > 3/2`: `mu_*/mu_var < 19/18`.
- Step 08 `THM_W33A_SATURATION_RIGIDITY` (a): the marked bound divided by the ground pair density says that, given two points at displacement `r`, their marks have joint density at most `1/g(r)` against `pi x pi`; given consecutive centers at gap `r`, at most `mu/f_1(r)`. A subprobability dominated by a probability of the same mass equals it, so at saturated `r` the two marks are independent of each other and of the pair.
- Step 09 (b): assume no interval contains another. If a point of the gap `(x_i, x_{i+1})` is covered by an interval with center left of `x_i` and not by interval `i`, that interval reaches further right and starts further left, so it contains interval `i`. Hence each gap is covered by its two end intervals and `L_0 + L_1 >= 2 T_1` Palm a.s. If `E[L_0 + L_1 | T_1] <= 2 lbar` a.s. (for instance marks mean-independent of the adjacent gap), then all gaps are at most `lbar`, the ground process scaled by `1/lbar` is admissible, and `m >= mu_*`.
- Step 10 (c): so a containment-free process with `m < mu_*` has `P(T_1 > lbar) > 0`; on those gaps `r <= E[(L_0+L_1)/2 | T_1 = r]`, which by Step 08 forces `f_1(r) < mu` and a tilt of the mark pair by at most `mu/f_1(r)`. Equal lengths have no gap above `lbar`. Two lengths `a < b` with mean-independent marks: a gap above `a` forbids the pair `(a,a)`, so `P(a) <= 1/2` and `lbar >= (a+b)/2`, no gain. This is `OPEN_W33A_UNSATURATED_LONG_GAPS`: does the loss from unsaturating long gaps always outweigh the saving `lbar < l_max`?

## Q2.2 Why the first-order bound stops at `3/2`
- Step 11 `THM_W33A_LADDER_GRAM`: equal lengths at `mu = 3/2`. `f_1 <= mu` on `[0,1]` and `E T_1 = 2/3` force `T_1` uniform on `[1/3, 1]`. Then `sum_{k>=2} f_k = 0` there, so `T_2 >= 1`; `E T_2 = 4/3` and `f_2 <= mu` force `T_2` uniform on `[1, 5/3]`; inductively `T_k` is uniform on `[(2k-1)/3, (2k+1)/3]`. The slots tile `(1/3, oo)`: pair density `0` below `1/3` and exactly `mu^2` above. The renewal process with this gap law is not that object: `f_1 + f_2 = 3/2 + (9/4)(r - 2/3)` on `(2/3, 1)`, reaching `9/4`.
- Step 12 [uses THM_W23B_MU_STAR_GT_3Q]: no process has the ladder. Under Palm, `x_n - x_m` has the law of `T_{n-m}`, so `D_k = x_k - 2k/3` has every pairwise difference uniform on `[-1/3, 1/3]`. The Gram matrix of `exp(i t D_k)` is `(1-c) I + c J`, `c = sin(t/3)/(t/3)`. At `t = 9 pi/2`, `c = -2/(3 pi)` lies in `(-2/9, -7/33)`, so `1 + 4c > 0` and `1 + 5c < -2/33 < 0`: six consecutive points are impossible. Packing dual: hard core `1`, intensity `1/2`, slots `[2k-1, 2k+1]`, same `c`. Lattice `n = 2`: zeros with hard core `2` at density `1/3`, slots `{3k-1, 3k, 3k+1}`, `c = -1/3`, five zeros fail. Variable lengths: `THM_VARIABLE_PALM` Step 9 forces the cores `(l - L)_+` to be a packing of mass `1/2` with vanishing excess; for equal cores this is the packing ladder, and in general `THM_MARKED_PACKING` excludes it. The pair-charge identity `int_A^B (r-u)_+ dr = a a'/2` holds for every pair of lengths, so the first-order bound is `3/2` for every length law and marks do not remove the obstruction.

## Homogenization
- Step 13 `FALSE_W33A_HOMOGENIZATION`: (i) subdivision. Bernoulli(`p`) parents on even cells, two children each, uniform phase: lag-1 pair expectation `(p+p^2)/2 > p^2`. In the continuum a length-`L` interval cut in `k` puts an atom at displacement `L/k`. (ii) Scale or mark mixture with weight `w`: `g_2` becomes `1/w`. The pair bound is convex only at fixed marked intensity. (iii) Replacing a long interval by an independent equal-length cover of it multiplies its cost by `mu_*`. (iv) Scale separation does not help: `g_2 <= 1` gives `Var N(I) <= E N(I)` for each mark class, so a class cannot follow the gaps of a much longer class beyond `sqrt` fluctuations (heuristic consequence, not carded).

## Barrier Ledger
- B1 Certified refutation (Path B) needs a certified lower bound for `mu_*` above an explicit variable-length mean length. Available: `3/2 + 10^-8` and `(j_n-1)/n <= 11/8` (`n <= 8`), while `mu_var > 3/2`. Blocked at these sizes.
- B2 Finite word tests, `n <= 8`: equal and two-length thresholds coincide on the bathtub line. Uninformative about the gap.
- B3 First-order relaxations: `3/2` for every length law. Cannot separate.
- B4 Homogenization (Path A): subdivision and mixing break the pair bound; independent patches cost `mu_*`.
- B5 Independent or mean-independent marks: no gain (Step 09). Nearly equal lengths: gain at most the ratio (Step 07).
- B6 Not covered: processes with contained intervals, infinite ground intensity, and any `n >= 9`.
- `BARRIER_W33A_FIRST_ORDER_BLIND` records B1-B3.

## Numerics seen but not asserted (floats, not in `verify.py`)
- Two-sided window thresholds `n p_min`: `n = 2`: `1.3325` for `W = 4..12`, `1.3355` at `W = 14` (the five-zero Gram obstruction appearing); `n = 3`: `1.3329` for `W = 6..10`, and `j = 4` keeps the same slack up to `W = 18`; `n = 4`: `1.3333` for `W = 6..9`.
- Length `3/2`: `(4,1)` passes the 10-cell window; `(1,3)` is exactly borderline at `W = 10, 12`. Neither was decided on the full word.
- Concatenating independent blocks cannot certify feasibility: coverage across a block edge forces boundary means near `1/2`.

## Deliverables
`verify.py` (S1 duals, S2 primals and table, S3 two-length test, S4 ladder, S5 homogenization and window, S6 schema), `delta_claims.jsonl` (8 cards: 5 theorems, 1 barrier, 1 falsified, 1 open), `delta_objects.yaml` (3 objects, 2 counterexamples), `reproduce.sh`.
