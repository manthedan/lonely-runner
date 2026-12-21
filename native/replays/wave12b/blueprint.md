# Wave 12B · Level-2 Matrix-Valued Edge-Spectrum SDP: Shattering `{1,3,4,7}` and the `1/6` Infinite-Level Barrier

## 0. Setup and Exact Spectral Collapse

Step 0.1 [uses OBJ_L_V, OBJ_DUAL_LATTICE_ZONOTOPE, oracle.py] Booted on PROTOCOL v2.0 `main/native/` (`24246bd`): `query_graph.py --validate` (71 claims, 38 objects) and `python3 -O oracle.py` passed. All Wave 11A references (`THM_W11A_FLAT`, `THM_W11A_EDGE_SPECTRUM`, `THM_W11A_RIGID`, `BARRIER_W11A_CONTACTS`, `EX_W11A_OPTIMAL`) are cited by name (not yet in `main/native/claims.jsonl`). Let $`V=\{v_1,\dots,v_k\}\subset\mathbb{Z}_{>0}`$, $`\gcd V=1`$, $`H=\max V`$, $`\delta\in(0,1/2]`$, $`r=1/2-\delta`$, and $`\Lambda_V=\{w\in\mathbb{Z}^k : w\cdot V=0\}`$.

Step 0.2 [uses 0.1] Start from Wave 11A `THM_W11A_EDGE_SPECTRUM`: a stationary proper circular coloring $`f:\mathbb{Z}\to\mathbb{T}`$ at separation $`\delta`$ (or rounded $`q`$-letter coloring with $`\delta=1/q`$) defines normalized positive edge lifts $`Y_v(n)\in[\delta,1-\delta]`$, matrix spectral measure $`S`$ with moments $`R(m)=\mathbb{E}[Y(n+m)Y(n)^\top]`$, $`\tau=\operatorname{tr}S`$, $`B=dS/d\tau`$, and $`a_v(t)=e(vt)-1`$. Zero square circulation $`\int(\|a\|^2\operatorname{tr}B-a^*Ba)\,d\tau=0`$ holds (for $`\gcd V=1`$, so $`a(t)\neq 0`$ for $`t\neq 0`$) iff $`dS(t)=a(t)a(t)^*\,d\nu(t)`$ on $`\mathbb{T}\setminus\{0\}`$ for a nonnegative even scalar measure $`\nu`$, while $`S(\{0\})=M_0\succeq\mu\mu^\top`$ ($`\mu=\mathbb{E}[Y(0)]`$).

Step 0.3 [uses 0.2] Symmetrizing $`f\mapsto -f`$ ($`Y_v\mapsto 1-Y_v`$) sets $`\mu=\frac{1}{2}\mathbf{1}`$, $`Z=Y-\frac{1}{2}\mathbf{1}\in[-r,r]^k`$, and $`M_0=\frac{1}{4}\mathbf{1}\mathbf{1}^\top+\Sigma`$ with $`\Sigma\succeq 0`$. For every $`w\in\Lambda_V`$ realized by any closed speed walk $`\Gamma`$, the signed edge sum $`W_w=\sum_{e\in\Gamma}\pm Y_e\in\mathbb{Z}`$ annihilates $`dS(t)=a(t)a(t)^*\,d\nu(t)`$ identically because $`\sum_{e\in\Gamma}\pm(e(\mathrm{head}(e)t)-e(\mathrm{tail}(e)t))=0`$ (verified symbolically on all $`\Gamma_{uv}`$ for $`\{1,3,4,7\}`$). Hence $`\mathbb{E}[W_w]=s_w/2`$ ($`s_w=\sum_i w_i`$) and $`\operatorname{Var}(W_w)=w^\top\Sigma w`$ depend **only** on $`\Sigma`$, while $`\operatorname{Var}(Y_v)=\Sigma_{vv}+4\int\sin^2(\pi vt)\,d\nu(t)\ge\Sigma_{vv}`$.

Step 0.4 [uses 0.3] Set $`I(w,r)=\{m-s_w/2 : m\in\mathbb{Z},\ |m-s_w/2|\le\|w\|_1 r\}`$, $`m_{\min}=\min_{x\in I}|x|`$, $`m_{\max}=\max_{x\in I}|x|`$. Every true realization satisfies $`W_w\in\mathbb{Z}`$ and $`|W_w-s_w/2|\le\|w\|_1 r`$, hence: (i) $`I(w,r)\neq\emptyset`$; (ii) $`(W_w-m_{\mathrm{lo}})(m_{\mathrm{hi}}-W_w)\ge 0\Rightarrow w^\top\Sigma w\le m_{\max}^2`$; (iii) $`(W_w-m)(W_w-m-1)\ge 0`$ for all $`m\in\mathbb{Z}\Rightarrow w^\top\Sigma w+x(x+1)\ge 0`$ for $`x\in\mathbb{Z}-s_w/2`$, which equals $`w^\top\Sigma w\ge 1/4=m_{\min}^2`$ for odd $`s_w`$ and is vacuous ($`w^\top\Sigma w\ge 0`$) for even $`s_w`$. Since dropping $`\nu\ge 0`$ only relaxes $`\operatorname{Var}(Y_v)\le r^2`$ to $`\Sigma_{vv}\le r^2`$, for any horizon $`W\ge 4H`$ and any $`\mathcal{W}\subseteq\Lambda_V`$ the full-lag Toeplitz-moment SDP collapses **exactly** to $`\mathrm{SDP}(\mathcal{W},\delta)`$:
`Sigma >= 0,  Sigma_{vv} <= r^2,  m_min(w,r)^2 <= w^T Sigma w <= m_max(w,r)^2  (w in W)`.
Infeasibility certifies an **upper bound** $`L(V)\le\delta`$ (same direction as Wave 11A's $`M(V)\le\cos(2\pi L(V))`$). Define levels $`\mathcal{W}_2`$ (primitive pairwise $`e_{uv}=(v/g)e_u-(u/g)e_v`$), $`\mathcal{W}_{2,3}=\mathcal{W}_2\cup\{\|w\|_1=3\}`$, and $`\mathcal{W}_{\le d}=\{\text{primitive }w\in\Lambda_V\setminus\{0\}:\|w\|_1\le d\}`$. Baseline: $`\mathcal{W}=\emptyset`$ accepts the rank-1 trivial fake $`\Sigma=0`$ ($`\nu=0`$, $`Y_v\equiv 1/2`$) for all $`V`$ and all $`\delta\le 1/2`$.

## 1. Shattering `{1,3,4,7}` and Exact Rational Dual Table

Step 1.1 [uses 0.4, EX_COPRIME_1347] Wave 11A's non-lonely scalar optimizer `01012323` on $`\{1,3,4,7\}`$ ($`q=5`$, $`M=C=-1/3`$, $`\arccos(-1/3)/(2\pi)>1/4`$) is proper but curved: its mean square curvature energy per period is $`1>0`$ (e.g. $`K_{1,3}(1)=1`$).

Step 1.2 [uses 0.4, 1.1] **Theorem (`THM_W12B_SHATTER_1347`): $`\mathcal{W}_{2,3}`$ shatters `{1,3,4,7}` to exact `1/5`.** Write $`A=4Z_1-Z_4`$, $`B=Z_1+Z_3-Z_4`$, $`C=Z_3+Z_4-Z_7`$, so $`7Z_3-3Z_7=4B+3C-A`$ and $`7Z_4-4Z_7=4C-4B+A`$. For every $`\delta>1/5`$ ($`r<3/10`$), $`I(w,r)`$ forces $`A^2\le 1/4`$ ($`2\cdot 5r<3`$), $`B^2,C^2\ge 1/4`$ (odd sum), $`(4B+3C-A)^2\le 4`$ ($`2\cdot 10r<6`$), and $`(4C-4B+A)^2\le 25/4`$ ($`2\cdot 11r<33/5`$). Using the exact identity
`4(4B+3C-A)^2 + 3(4C-4B+A)^2 - 28(A-B)^2 = -21 A^2 + 84 B^2 + 84 C^2`
and $`\Sigma\succeq 0`$ (so $`\operatorname{tr}(\Sigma(A-B)(A-B)^\top)\ge 0`$) gives $`139/4=4\cdot 4+3\cdot 25/4\ge(-21+84+84)/4=147/4`$, contradiction. Combined with $`t=2/5`$, $`\sup\delta_{\mathcal{W}_{2,3}}(\{1,3,4,7\})=1/5=L(\{1,3,4,7\})`$.

Step 1.3 [uses 0.4] **Exact 1-line duals for `[3]`, `EX_TWOGRID_ZERO`, `{1,3,4}`, `[4]`, `RANDOM3`:**
- `[3]` (and `EX_TWOGRID_ZERO` via $`\{2,4,6\}=2[3]`$), $`\mathcal{W}_2`$, $`\delta>1/4`$ ($`r<1/4`$): $`(3Z_1-Z_3)^2=0`$, $`(3Z_2-2Z_3)^2\le 1/4`$, $`(2Z_1-Z_2)^2\ge 1/4`$. Identity $`3(3Z_1-Z_3)^2+(3Z_2-2Z_3)^2-\frac{27}{7}(2Z_1-Z_2)^2=\frac{1}{7}(7(3Z_1-Z_3)-6(2Z_1-Z_2))^2\ge 0`$ yields $`0\le -5/7`$, certifying $`L\le 1/4`$ (exact).
- `{1,3,4}`, $`\mathcal{W}_2`$, $`\delta>2/7`$ ($`r<3/14`$): $`(3Z_1-Z_3)^2=0`$, $`(4Z_3-3Z_4)^2\le 1/4`$, $`(4Z_1-Z_4)^2\ge 1/4`$. Identity $`(4Z_3-3Z_4)^2+16(3Z_1-Z_3)^2-3(4Z_1-Z_4)^2=6(4Z_1-Z_4-2(3Z_1-Z_3))^2+8(3Z_1-Z_3)^2\ge 0`$ yields $`0\le -1/2`$, certifying $`L\le 2/7`$ (exact).
- `[4]`, $`\mathcal{W}_{2,3}`$, $`\delta>1/5`$ ($`r<3/10`$): exact zero-dual-matrix ($`D=0`$) identity `3(4Z_1-Z_4)^2+2(3Z_2-2Z_3)^2+(4Z_3-3Z_4)^2 = 6(2Z_1-Z_2)^2+12(Z_1+Z_2-Z_3)^2+12(Z_1+Z_3-Z_4)^2` verified via `oracle.verify_lp_dual_exact` gives lower bound $`4>0`$ (i.e. $`14/4\ge 30/4`$), certifying $`L([4])\le 1/5`$ (exact).
- `RANDOM3` $`\{4,7,10\}`$, $`\mathcal{W}_2`$, $`\delta>3/7`$ ($`r<1/14`$): $`w=(5,0,-2)`$ has $`I(w,r)=\emptyset`$ ($`2\cdot 7r<1`$, odd sum), certifying $`L=3/7`$ at Level 0.

Step 1.4 [uses 0.4, verify_w12b.py] **Exact rational Farkas PSD duals (`certs_w12b.json`):** For any finite list of constraints $`\pm w_j^\top\Sigma w_j\le b_j`$ and $`\Sigma_{vv}\le r^2`$, exact rational weights $`y_j>0`$ with $`D=\sum_j y_j A_j\succeq 0`$ (verified by exact `Fraction` pivoted symmetric elimination) and $`\sum_j y_j b_j<0`$ refute feasibility. Using `strict_lt=True` certifies every $`\delta>\delta_0`$ simultaneously (since $`r<r_0`$ only shrinks $`I(w,r)`$ and $`r^2`$). Exact checks certify:
- `[5]`, $`\mathcal{W}_{\le 6}`$: $`L([5])\le 1/6`$ exact (`18` terms, `rhs < -9e-3`, `rank(D)=5`).
- `RANDOM7` $`\{3,4,6,10,16,18,20\}`$, $`\mathcal{W}_{2,3}`$: $`L\le 3/13`$ exact (`19` terms, `rhs < -3e-3`, `rank(D)=7`).
- `EX_N12_CAP` (E12a), $`\mathcal{W}_{2,3}`$: $`L\le 7/30`$ (`64` terms, `rank(D)=12`), beating Wave 11A scalar bound ($`\cos(\pi/2)=0>-1/5=M\Rightarrow\arccos(M)/(2\pi)>1/4>7/30`$).
- `EX_V6PP_12`, $`\mathcal{W}_{2,3}`$: $`L\le 11/40`$ (`56` terms, `rank(D)=12`), beating Wave 11A scalar bound ($`\pi<22/7\Rightarrow\cos(11\pi/20)=-\sin(\pi/20)>-\pi/20>-299816/10^6\ge M`$).

Step 1.5 [uses 1.2–1.4] **Summary table (`THM_W12B_TABLE`):**

| Set | exact `L` | `W_2` | `W_{2,3}` | `W_{<=6}` | Wave 11A `M` |
|---|---|---|---|---|---|
| `[3]` | `1/4` | `1/4` exact | `1/4` exact | `1/4` exact | `-1/3` |
| `EX_TWOGRID_ZERO` | `1/4` | `1/4` exact | `1/4` exact | `1/4` exact | `-1/3` |
| `{1,3,4}` | `2/7` | `2/7` exact | `2/7` exact | `2/7` exact | `—` |
| `[4]` | `1/5` | `>=1/4` (fake r3) | `1/5` exact | `1/5` exact | `-1/4` |
| `{1,3,4,7}` | `1/5` | `>=1/4` (fake r4) | `1/5` exact | `1/5` exact (fake r4 at `1/5`) | `-1/3` |
| `[5]` | `1/6` | `>=1/5` | `1/5` (fake r5 in `W_{<=5}`) | `1/6` exact | `-1/5` |
| `[6]` | `1/7` | `>=3/20` | `in [3/20,1/5]` | `>=3/20` (even `W_{<=7}`) | `-1/6` |
| `EX_N12_CAP` (E12a) | `1/12` | — | `<=7/30` | — | `-1/5` |
| `EX_V6PP_12` | `9/41` | — | `<=11/40` | — | `A(EX_V6PP_12)` |
| `RANDOM3` | `3/7` | `3/7` exact (L0) | `3/7` exact | `3/7` exact | `A(RANDOM3)` |
| `RANDOM7` | `3/13` | — | `3/13` exact | `3/13` exact | `A(RANDOM7)` |

Note: the `[6]` row tests `W_2 U W_{<=7}` at `3/20` (see Step 2.3), and the `[5]` row's `W_{<=5}` fake sits at `1/5` (same bound as `[4] subset [5]`).

## 2. Sharp SDP-Hierarchy Barriers

Step 2.1 [uses 0.4] **Barrier A (`BARRIER_W12B_PAIR`): Pair-only $`\mathcal{W}_2`$ fails on both `[4]` and `{1,3,4,7}`.** Exact rational PSD matrices in `certs_w12b.json` (verified by exact `Fraction` elimination) satisfy $`\mathrm{SDP}(\mathcal{W}_2, 1/4)`$ despite $`L=1/5<1/4`$:
- `EX_W12B_PAIR_CONSEC4`: explicit rank-3 matrix on $`Z_4=2Z_1+Z_2`$ with $`(Z_1,Z_2,Z_3)`$ Gram entries $`(1/32,1/32,1/32)`$ on diag and $`(-3/128,-1/64,5/384)`$ off-diag.
- `EX_W12B_PAIR_1347`: explicit rank-4 matrix feasible in $`\mathrm{SDP}(\mathcal{W}_2,1/4)`$.
Thus pairwise closed walks alone do not shatter `{1,3,4,7}`; speed triples ($`\ell_1=3`$) are essential.

Step 2.2 [uses 0.4, 1.2] **Barrier B (`BARRIER_W12B_EXACT_1347`): Non-lonely rank-4 fake at exact $`\delta=1/5`$ on `{1,3,4,7}`.** On `{1,3,4,7}`, $`G_{1/5}=\{1/5,2/5,3/5,4/5\}`$ spans the 2D subspace $`\operatorname{span}\{(-3,1,3,-1),(-1,-3,1,3)\}`$, orthogonal to $`u_1=(1,0,1,0)`$ and $`u_2=(0,1,0,1)`$. The exact rational rank-4 PSD matrix `EX_W12B_FAKE_L6_1347` in `certs_w12b.json` satisfies $`\mathrm{SDP}(\mathcal{W}_{\le 6},1/5)`$ yet has $`u_1^\top\Sigma u_1>0`$ and $`u_2^\top\Sigma u_2>0`$. Hence infeasibility for $`\delta>1/5`$ does **not** force $`\Sigma`$ onto $`G_{1/5}`$ at $`\delta=1/5`$.

Step 2.3 [uses 0.4, 1.4] **Barrier C (`BARRIER_W12B_CONSEC`): Fixed-$`\ell_1`$ barrier on `[5]` and `[6]`.** Exact rational PSD matrices in `certs_w12b.json` prove:
- `EX_W12B_L5_CONSEC5` (rank 5) is feasible in $`\mathrm{SDP}(\mathcal{W}_2\cup\mathcal{W}_{\le 5},1/5)`$ despite $`L([5])=1/6`$, so $`\ell_1=6`$ is sharp/necessary on `[5]`.
- `EX_W12B_L7_CONSEC6` (rank 6) is feasible in $`\mathrm{SDP}(\mathcal{W}_2\cup\mathcal{W}_{\le 7},3/20)`$ despite $`L([6])=1/7<3/20`$, so even $`\mathcal{W}_{\le k+1}`$ fails to see $`1/(k+1)`$ at $`k=6`$.

Step 2.4 [uses 0.4] **Barrier D (`BARRIER_W12B_SUMFREE_INF`): Full $`\infty`$-level $`\Lambda_V`$-SDP is stuck at $`\ge 1/6`$ on EVERY sum-free $`V`$.** Let $`V\subset\mathbb{Z}_{>0}`$ ($`|V|=k`$) be sum-free (no $`u+v=w`$, allowing $`u=v`$). Set $`\Sigma=\frac{1}{20}I_k\succ 0`$ (rank $`k`$, $`M_0=\frac{1}{4}\mathbf{1}\mathbf{1}^\top+\frac{1}{20}I_k`$, $`\nu=0`$) at $`\delta=1/6`$ ($`r=1/3`$). Check **every** $`w\in\Lambda_V\setminus\{0\}`$ (all $`\ell_1`$ norms to $`\infty`$):
1. Diag: $`\Sigma_{vv}=1/20\le 1/9=r^2`$ and $`(M_0)_{vv}=3/10\le 1/2-(1/6)(5/6)=13/36`$.
2. Min norm: $`V>0`$ and sum-free forbid $`\|w\|_1\le 3`$, so $`t=\|w\|_1\ge 4`$; hence $`t/3>1/2`$ and $`m_{\min}(w,1/3)=1/2`$ for odd $`s_w`$ ($`0`$ for even $`s_w`$).
3. Lower bound (odd $`s_w`$): $`\|w\|_2^2\in\{1,3\}`$ is impossible ($`V>0`$ forbids $`1`$; sum-free forbids $`v_a+v_b=v_c`$), and $`\|w\|_2^2\in\{2,4\}`$ forces even $`s_w`$. Thus $`\|w\|_2^2\ge 5`$ and $`w^\top\Sigma w\ge 5/20=1/4`$.
4. Upper bound (all $`w`$): $`V>0`$ gives at least two nonzero entries, so $`\|w\|_2^2\le(t-1)^2+1`$. Since $`s_w\equiv t\pmod 2`$, $`m_{\max}(w,1/3)=t/2-\lceil t/6\rceil`$. We need $`5(t-2\lceil t/6\rceil)^2\ge(t-1)^2+1`$:
   - $`4\le t\le 6`$ ($`\lceil t/6\rceil=1`$): $`4t^2-18t+18=(t-3)(4t-6)\ge 10>0`$.
   - $`7\le t\le 12`$ ($`\lceil t/6\rceil=2`$): $`4t^2-38t+78\ge 8>0`$ (at $`t=7`$, derivative $`8t-38>0`$).
   - $`t\ge 13`$ ($`\lceil t/6\rceil\le(t+5)/6`$): $`5(2t-5)^2-9((t-1)^2+1)=11t^2-82t+107\ge 900>0`$ (at $`t=13`$, derivative $`22t-82>0`$).

Step 2.5 [uses 2.4, oracle.py] **Explicit witness (`EX_W12B_SUMFREE_14`, refuting `FALSE_W12B_INF_TIGHT`):** $`V=\{10,24,27,38,44,46,49,53,58,60,66,74,78,79\}`$ has $`k=14`$, $`H=79`$, $`\gcd V=1`$, is sum-free, and has exact $`L(V)=17/132<1/6`$ (at $`t=47/132`$). For every $`s\ge 0`$, the lacunary extension $`V_s=V\cup\{100\cdot 3^j:1\le j\le s\}`$ remains sum-free ($`79+79=158<300`$, $`2m_j<3m_j=m_{j+1}`$), has $`|V_s|=14+s\to\infty`$ and $`L(V_s)\le 17/132<1/6`$, yet $`\Sigma=\frac{1}{20}I_{14+s}`$ satisfies $`\mathrm{SDP}(\Lambda_{V_s},1/6)`$.

## 3. Conclusion and Next Bridge

Step 3.1 [uses 1.2, 2.1–2.5] **Verdict:** Level-2 (`W_{2,3}`) **does shatter** `{1,3,4,7}` (exact `1/5` via a 3-line SOS proof, beating Wave 11A's scalar bound on `{1,3,4,7}`, `[4]`, `EX_TWOGRID_ZERO`, `E12a`, and `EX_V6PP_12`), **yet** degree-2 edge-lift SDPs hit a **fundamental barrier**: pairwise-only `W_2` fails at `k=4`; `W_{<=6}` fails support rigidity at `delta=1/5`; `W_{<=7}` fails `[6]`; and the full $`\infty`$-level $`\mathrm{SDP}(\Lambda_V,\delta)`$ is stuck at $`\ge 1/6`$ on all sum-free sets despite $`L\le 17/132`$. Bypassing `BARRIER_W12B_SUMFREE_INF` (and reversing `L<=delta` to `L>=1/(k+1)`) requires degree-$`\ge 3`$ non-Gaussian moments or direct flat-word construction on `[0,4H]` (`OPEN_W11A_BRIDGE`).

Step 3.2 [uses 0–2] Run `./reproduce.sh` offline (Python 3.9+, PyYAML): validates merged DAG against `main/native/` (`24246bd`), reruns `python3 -O oracle.py`, and verifies all exact identities, `certs_w12b.json` (4 duals + 5 primals via exact `Fraction` elimination and `oracle.verify_lp_dual_exact`), `01012323`, and `EX_W12B_SUMFREE_14` with zero binary floats.
