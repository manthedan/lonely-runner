# Wave 15B · Cross-Audit of Wave 13A & Balanced-Cycle / Base-b Ladder / LRC_k Strike

## Audit Scorecard — Wave 13A (9/9 PROVED_UNAUDITED -> AUDITED)
All 9 cards passed independent line-by-line proof audit and full `python3 -OB` replay (0 floats, SHA-256 pinned):
- `THM_W13A_JITTER_INTERPOLATION` [AUDITED]: PASS. `w>1` follows via integer step shifts mod 1; `U` signatures `0/1/21111222/3` and `W_m` (`m>=2`) hold.
- `THM_W13A_EXACT_JITTER` [AUDITED]: PASS. Strict slack `-1/(18*19)` on length<=19 simple cycles, negative-`l` floor division, edge orientations, polygon cuts, all 312 branches verified.
- `THM_W13A_PALETTE` [AUDITED]: PASS. Wraparound disjointness (`ceil(q/b)>=floor(q/b)>=s`), `b=q/s=1` edge, `sum min(g_r,t)` equality (`s=1,t=1,t>=2`), `EX_W13A_STRANDS` verified.
- `BARRIER_W13A_FORCED_DELAY` [AUDITED]: PASS. `eps=1, s=q-1 => r=1` safe, row-wrap seam `s`, `gcd=1`, padding `n>=q-1`, global mechanical witness, all 1243 histories verified.
- `THM_W13A_LAYERED_SPAN` [AUDITED]: PASS. Odd-`n` toggle prefix, even-`n` invariance, `q`-parity floor steps, exact `[floor(q/2)-A, floor(q/2)+2A-1]`, speed clearance verified.
- `THM_W13A_BALANCED_CYCLES` [AUDITED]: PASS. Fourier-Motzkin `alpha`-elimination (`R=0` pure unit automatic), reversal `K->R-K`, recentered compactness `U_N -> Lambda_w`, `|Q*D_n-y_n|<1` quantization (`H>=1`, `w=1`), `S` cycle verified.
- `THM_W13A_SECOND_THRESHOLD` [AUDITED]: PASS. Open-interval center nudge `c in [0,1/2)`, `l in -3..1`, closed speed gaps, strict unit weights `*(N+1)-1`, all 312 branches and 28-periodic witness verified.
- `BARRIER_W13A_FLIP_COMPRESSION` [AUDITED]: PASS. Unit-rect jump bound, odd-`u` circulation density `2||u/(2g)||`, continuous floor invariance, site degree<=4, `{3,4,5,7}` verified.
- `THM_W13A_TERNARY_ENTROPY` [AUDITED]: PASS. Odd-`q` step `h+(n mod 2)+Delta z` in `{h,h+1,h+2}`, `q=5` even/odd parity split, speed clearance, injective `2g`-blocks giving `h_top>=log(2)/(2g)`.
- Objects `OBJ_W13A_HISTORY`, `OBJ_W13A_BALANCED_CYCLES` upgraded `proved_unaudited -> audited`.

## Proof DAG — New Structural Results & Barriers

Step 01 [uses THM_W13A_BALANCED_CYCLES] Setup: finite nonempty positive `V`, `k=|V|`, `H=max V`, `0<=w<=1`, `N>=H`, gap label `J` on `G_N(V cup {1})`.
  Let `B_N` be the balanced directed closed walks (`P=M`). Record net signed speed counts `lambda(C) in Z^k` (`lambda_v = sum_{v(e)=v} eps(e)`).

Step 02 [uses 01, OBJ_DUAL_LATTICE_ZONOTOPE] Closedness gives `(P-M)*1 + lambda.V = 0`, so `P=M` forces `lambda(C) in Lambda_V = V^perp cap Z^k`.
  Since canceling a `(+v,-v)` pair drops speed count by 2, `R(C) = ||lambda(C)||_1 + 2*S(C)` with `S(C) in Z_{>=0}`.

Step 03 [uses 02] Define integer gap winding `w_tilde(C) = -sum_{speed e in C} eps(e)*j(e) in Z`. Write `R_+ - R_- = 1.lambda(C)`.
  From `K(C) = R_+ + sum eps(e)*j(e) = R_+ - w_tilde(C)` and `R(C) = R_+ + R_-`, obtain exact identity `2K(C) - R(C) = 1.lambda(C) - 2*w_tilde(C)`.

Step 04 [uses 03, THM_W13A_BALANCED_CYCLES] Because `B_N` is closed under reversal (`K -> R-K`, `R,P` fixed), `R*d <= K + P*w` on all `C in B_N` is equivalent to
  `|w_tilde(C) - (1/2)*1.lambda(C)| <= (1/2 - d)*(||lambda(C)||_1 + 2*S(C)) + P(C)*w` for all `C in B_N` (iff `b_J(w) >= d`).
  Every `C in B_N` decomposes into nonnegative integer combinations of balanced simple cycles and balanced pairs of oppositely unbalanced simple cycles.

Step 05 [uses 04] Evaluate on `ker(Phi)` generators: commuting square `Square(n;u,v)` has `lambda=0, P=0, R=4`, so `|circ_J| <= 2-4d < 2` (`d>0`),
  hence `circ_J in {-1,0,1}` always and `circ_J = 0` for `d>1/4`. Unit-speed rectangle `Rect(n;v)` has `lambda=0, P=1, R=2`, so `|Delta_1 j_v| <= 1-2d+w < 2`
  (`w<=1, d>0`), hence `Delta_1 j_v in {-1,0,1}` always and `Delta_1 j_v = 0` for `w<2d`.

Step 06 [uses 04, 05, THM_W11B_JITTER_PLATEAU] Exact plateau collapse: if `w<2d` and `N>=H`, `Rect(n;v)` forces `j_v(n)=j_v` constant on `G_N(V)`,
  so `w_tilde(C) = (-j).lambda(C)` vanishes on `ker(Phi)` and factors through `Lambda_V^* = Hom(Lambda_V,Z) = pi_{V^perp}(Z^k)`.
  Any `m in Lambda_V` is realized by an uncancelled walk (`P=S=0, R=||m||_1`) ordering all `+v` steps before all `-v` steps inside `[0, sum_{m_v>0} m_v*v]`.

Step 07 [uses 06, OBJ_DUAL_LATTICE_ZONOTOPE] If `w<2d` and `Lambda_w(V)>=d`, bounded labels `j_N in prod [0,2v]` stabilize along a subsequence to one `j`
  satisfying `|(-j).m - (1/2)*1.m| <= (1/2-d)*||m||_1` for all `m in Lambda_V`. Since `Lambda_V` spans `V^perp`, extending via Hahn-Banach in `ell_1/ell_infty`
  gives `w_0 in [-(1/2-d), 1/2-d]^k` with `u=(1/2)*1+w_0 in [d,1-d]^k` and `u+j in (V^perp)^perp = R*V`, i.e. `||v_i*t||>=d`, matching `pi((1/2)*1) in Lambda_V^*+(1-2d)*K_V` iff `L(V)>=d`.

Step 08 [uses 04, 06, AUDIT_9D_THM1_GIRTH] Universal all-`w` odd-girth sandwich: for any nonzero `m in Lambda_V^odd`, the uncancelled walk of Step 06 has
  `P=S=0, R=||m||_1`, and `w_tilde(C)-(1/2)*1.m in Z+1/2` forces `|.|>=1/2 <= (1/2-d)*||m||_1`. Minimizing `||m||_1` to odd girth `g(V)` yields
  `1/2 - k/(2*g(V)) < L(V) <= Lambda_w(V) <= 1/2 - 1/(2*g(V))` for ALL `w>=0` (`1/inf=0`; if `k=1`, `Lambda_V={0}`, `L=Lambda_w=1/2`).

Step 09 [uses 04, 05, 07, THM_W12C_WINDING_DUAL] Cutoff without `1 in V`: given any phase `theta: Z->R` of clearance `d>1/4` (even `w=1`), pull back to
  `theta_tilde(x)=theta(x.V)` on `Z^k` and set `j_i(x)=floor(theta_tilde(x+e_i)-theta_tilde(x))`. Every unit square has `|circ|<=2-4d<1`, hence `circ=0`,
  so axis-ordered integration gives `F: Z^k->Z` with `j_i(x)=F(x+e_i)-F(x)`. Put `Psi=theta_tilde-F`; steps of `Psi` lie in `[d,1-d]`.

Step 10 [uses 09] For `m in Lambda_V`, `g_m(x)=F(x+m)-F(x)` has `g_m(x+e_i)-g_m(x)=j_i(x+m)-j_i(x)=0` since `(x+m).V=x.V`; thus `y(m)=F(m)-F(0)` is additive in `Hom(Lambda_V,Z)`.
  Because `Z^k/Lambda_V = gZ` (`g=gcd(V)`) is free (choose `a.V=g`), `j_i=-y(e_i-(v_i/g)*a)` satisfies `j.m=-y(m)` on `Lambda_V`.
  Since `Psi(x+m)-Psi(x)=-y(m)`, telescoping `||m||_1` unit steps yields `|j.m-(1/2)*1.m|<=(1/2-d)*||m||_1` for all `m in Lambda_V`.
  By Step 07 Hahn-Banach, `L(V)>=d`. Hence `Lambda_1(V)>1/4 => Lambda_w(V)=L(V)` for ALL `w>=0` (`chi_c<4 => chi_c=1/L(V)`), sharp at `d=1/4` by `EX_CHIC_LT_LIN`.
  (Steps 01-10 establish `THM_W15B_BALANCED_DUAL_DICT`.)

Step 11 [uses OBJ_W15B_BADIC_LAYERS] Fix finite nonempty positive `V`, integer base `b>=2` (prime or composite). Let `e_1<...<e_r` be distinct maximal `e>=1`
  with `b^e|v, b^{e+1} nmid v` for some `v in V` (`r=r_b(V)`), and `omega_i(n)=floor(n/b^{e_i}) mod b in {0..b-1}`, `S(n)=sum_{i=1}^r b^{r-i}*omega_i(n)`.

Step 12 [uses 11] If `r=0` and `q>=b`, put `F(n)=floor(qn/b)`. For `v=bm+c` (`1<=c<=b-1`), `floor(q(n+c)/b)-floor(qn/b) in [floor(qc/b), ceil(qc/b)] subset [1,q-1]`.
  Unit increments lie in `{floor(q/b), ceil(q/b)}`, exact span `m=1+[b nmid q]<=2`, giving `chi_c<=b`.

Step 13 [uses 11] If `r>=1` and `q>=b^{r+1}`, put `F(n)=floor(qn/b)+S(n)`. Period mod `q` divides `b^{e_r+1}` since `q*b^{e_r}=0 mod q` and `b^{e_r+1-e_i}>=b`.
  For `v` with `b^e_i || v`: `j<i` unchanged (`b^{e_i-e_j}` mult of `b`), `j=i` shifts `!=0 mod b` (`|Delta omega_i| in [1,b-1]`), `j>i` bounded by `b^{r-i}-1`;
  hence `1 <= |Delta S| <= b^r-1 <= q/b-1 <= q/2-1`, so `F(n+v)-F(n) = Delta S != 0 mod q`.
  For `b nmid v`, Step 12 gives base shift in `[floor(q/b), q-floor(q/b)]`, and `floor(q/b)>=b^r > b^r-1 >= |Delta S|` keeps `F(n+v)-F(n) in [1,q-1]`.

Step 14 [uses 13, THM_W13A_LAYERED_SPAN] Unit steps of `F(n)`: if `b nmid (n+1)`, `S(n+1)=S(n)`, step in `{floor(q/b), ceil(q/b)}`.
  If `b|(n+1)`, `q(n+1)/b in Z`, so base step is `ceil(q/b)`. Let `t` be max `i` with `b^{e_i}|(n+1)`. All `i<t` wrap `b-1 -> 0` (`-(b-1)`).
  If `b^{e_t+1}|(n+1)`, `t` wraps too, giving `Delta S = -(b^r-b^{r-t}) in [-(b^r-1),0]`; else `t` adds `+1`, giving `(b+1)b^{r-t}-b^r` (`b^{r-1}` at `t=1`, `<0` for `t>=2` since `b^2-b-1>=1`).
  Since `floor(q/b)>=ceil(q/b)-1>=ceil(q/b)-(b^r-1)`, unit steps span `[ceil(q/b)-(b^r-1), ceil(q/b)+b^{r-1}]`, attained at `b^{e_r+1}` and `b^{e_1}`:
  exact width `m=(b+1)*b^{r-1}`, and `q-1-m >= (b^2-b-1)*b^{r-1}-1 >= 0`, so `m<=k` at `q=k+1`.
  Continuously `theta(n)=n/b+d*S(n)` clears `d<=b^{-(r+1)}` at width `((b+1)b^{r-1}-1)*d`, giving `chi_c<=b^{r+1}`.
  Beats `b=2` when `b=4` collapses consecutive 2-adic valuations (`r_2=3, q=16 => m=5<12`) or `b=3, r_3=1, q>=9 => m=4` for arbitrary `r_2`.
  (Steps 11-14 establish `THM_W15B_BADIC_LADDER`.)

Step 15 [uses 14] GCD reduction for `LRC_k(k)` (`k>=2, q=k+1`): if `gcd(V)=g>=2` and `f` is a proper `q`-coloring of `V/g` avoiding `r`:
  for `r!=0`, `c(gj+s)=f(j)` uses steps `{0} cup steps(f)` and avoids `r`; for `r=0`, `c(gj+s)=f(j)+[s=g-1] mod q` keeps every `V`-edge inside one `s`-strand,
  uses internal steps `{0,1}` and cross-block steps `f(j+1)-f(j)-1 != -1 mod q`, avoiding `r=q-1` (as `q>=3`). Thus `LRC_k(k)` reduces to `gcd(V)=1`.

Step 16 [uses 15, THM_W13A_PALETTE, THM_W15B_BADIC_LADDER] Unconditional `LRC_k(k)` coverage:
  `1 in V` (`r=0`); or `bs<=q` for some `2<=b<=q` (`m<=k`); or `q>=b^{r_b(V)+1}` for some `b>=2` (`m<=k`);
  or `V` misses `{0,1,-1} mod bq` for some `b>=1` (`floor(n/b) mod q`, `m<=2`, incl. `V subset [2,2q-2]`).

Step 17 [uses 16] Conditional `r=+-1` from `LRC`: for `k>=3` (`q>=4`), `L(V)>=1/q` gives `t in (0,1/2]` (replace `t` by `1-t` if needed) with `||vt||>=1/q`.
  Then `floor(qnt) mod q` is a proper `(q,1)`-coloring with steps in `{floor(qt), ceil(qt)} subset [0, ceil(q/2)] subset [0, q-2]`, avoiding `r=q-1` (`-c` avoids `r=1`) even if `1 in V`.

Step 18 [uses EX_W15B_NONCLIQUE_R0] Exact `r=0` non-clique obstruction (refutes `chi(V cup {1})=k+2 => K_{k+2}`):
  For all `q>=3` and `t>=2` (`t` odd if `q=3`), `V_{q,t}={2,...,q-1,tq}` has `1 notin V`, `gcd(V)=1`. Any `(q+1)`-clique with min `0` must be `{0,1,...,q-1,tq}`, missing edge `tq-1 in (q-1,tq)`.
  Yet any proper `q`-coloring of `V_{q,t} cup {1}` permutes `Z/qZ` on every `q`-window, forcing `c(n+q)=c(n)` and colliding on `tq`, so `chi=q+1=k+2`.
  At `q=4, m>=2`, `{2m,2m+1,2m+2}` also fails 4-coloring with speed `1` and is `K_5`-free. Every `V_{q,t}` (`t>=1`) achieves `LRC_2` avoiding `r=q-1` via `t_lin=1/q-1/(2tq)`
  (`tq*t_lin = t-1/2`; for `2<=v<=q-1`, `(2/q)(1-1/(2t)) >= 1/q` and `v*t_lin < (q-1)/q`; `q*t_lin in [1/2,1)`).
  (Steps 15-18 establish `THM_W15B_LRCK_REDUCTIONS`.)

## Barrier & Open Ledger
- `BARRIER_W13A_FORCED_DELAY` [AUDITED]: unrestricted local extension guarantees begin at `m=q-epsilon`.
- `BARRIER_W13A_FLIP_COMPRESSION` [AUDITED]: homogeneous mixed-parity flips carry positive square circulation density `2||u/(2g)||`, blocking local compression to binary.
- `EX_W15B_NONCLIQUE_R0`: `r=0` fails on infinite `K_{q+1}`-free primitive families `V_{q,t}` (`q>=3, t>=2`, `t` odd if `q=3`), so `LRC_k(k)` cannot proceed via `chi(V cup {1})<=k+1`.
- `OPEN_W11B_JITTER_LADDER` [OPEN]: universal `LRC_k(k)` remains open precisely on primitive 1-free `k`-sets violating all four conditions of Step 16 (and `L(V)>=1/q`); smallest unresolved regime requires `bs>q` for all `2<=b<=q` and `q<b^{r_b+1}` for all `b>=2` (e.g. `S={2,3,6,8,10}` escapes Steps 12-16, solved only by `L(S)=2/9>=1/6`).
- `OPEN_DUAL_LATTICE_ODD` [OPEN]: Step 08 extends the upper odd-girth ceiling to all `w>=0`; closing the `k`-factor gap in `1/2-k/(2g)` remains open.
