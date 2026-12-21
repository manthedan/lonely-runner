# Wave 18B Phase 2 · Full `Q=2` (`e_0≥e_1`) & All-`2^k` Wide-Strip Closure (`2<C≤5/2`)
Base pin: `bc1375f08f687eba5dcb7d2b2ef4d565bf953ad7` (`base_native_bc1375f0/`: 221 claims, 136 objects/counterexamples; Wave 17A present as `PROVED_UNAUDITED`).
Phase 1 (`blueprint.md`) kept intact. All Phase 2 assertions run in [verify_phase2.py](verify_phase2.py) via [reproduce.sh](reproduce.sh) under `python3 -OB` with zero binary floats.

## 1. Theorem W18B-4 — Closing the Last `e_0≥e_1` Gap `e∈(3/8,1/2)` for `Q=2` (`THM_W18B_Q2_ALL_E0_GE_E1_5_2`)
Step 1 [uses `THM_W18B_Q2_EQUAL_STRIP_5_2`, `THM_W18B_FINITE_COND_CRT_LIFT`]: Fix `2<C≤5/2`, `Q=2` profile `f=(f_0,f_1):[0,C]→[0,1]^2` extended by zero to `5/2`, `M=(M_0+M_1)/2≤1` (`M_0+M_1≤2`), obeying Band 0, primitive Band 1, `THM_W17_DIFFERENCE_STAR`, and HW at `b=1`. Assume `f_1=1` a.e. on `(2−ε,2+ε)` (`0<ε<1/2`), `e_i=sup{s∈[0,2]:f_i=1 a.e. on (2−s,2)}`, `e_0≥e_1≥ε>0`. By `THM_W18B_Q2_EQUAL_STRIP_5_2`, only `e:=e_1∈(3/8,1/2)` remains; set `t=2−e∈(3/2,13/8)`.
Step 2 [uses Step 1]: Put `L_i=∫_0^e f_i`, `A_i=∫_{t−e}^t f_i`, `a_i=sup{s∈[0,e/2]:f_i=1 a.e. on (0,s)}` (`i=0,1`). Averaging `THM_W18B_FINITE_COND_CRT_LIFT` Step 13 on `(e,t/2)` plus `∫_t^2(f_0+f_1)=2e` gives `L_0+L_1+A_0+A_1≤e`. Note `a_i∈[0,e/2]`.
Step 3 [uses `THM_W17_DIFFERENCE_STAR`, CRT]: For `d∈(0,e/2)`, take `u∈(5/4,min(t−d,3/2−d/2))`. Since `e>3/8`, `t−e<5/4<u<u+d<t`, `2u,2v,u+v>5/2`, and length `≥1/4−d`. CRT-lifting `b∈2G,c∈1+2G` (for `f_0(d)<1`) gives `1/4−d≤2A_1`, hence `a_0≥min(e/2,max(0,1/4−2A_1))`; lifting `b∈1+2G,c∈G` (for `f_1(d)<1`) gives `1/4−d≤A_0+A_1`, hence `a_1≥min(e/2,max(0,1/4−A_0−A_1))`.
Step 4 [boundary cases]:
  - If `a_0=a_1=e/2`, then `L_0+L_1≥e`, forcing `A_0=A_1=0`. Then Step 3 on `d∈(0,1/4)` has length `≥1/4−d>0`, forcing `f_0=f_1=1` a.e. on `(0,1/4)` and `L_0+L_1≥1/2>e`, contradiction.
  - If `a_1<a_0`, then `a_1<e/2` so `a_1≥1/4−A_0−A_1`. Band 0 on `(a_1,e/2)` (using `min(a_0,2a_1)≥a_1`) gives `L_0+L_1≥(2/3)e+(2/3)a_1`. Hence `L_0+L_1+A_0+A_1≥(2/3)e+1/6+(A_0+A_1)/3≥e+(1/2−e)/3>e`, contradiction.
  - If `a_0≤a_1=e/2`, then `a_0<e/2` so `a_0≥1/4−2A_1`. Band 0 on `(a_0,e/2)` gives `L_0≥e/3+a_0/3`, plus `L_1≥e/2`. Hence `L_0+L_1+A_0+A_1≥(5/6)e+a_0/3+A_0+A_1≥(5/6)e+1/12+A_0+A_1/3≥e+(1/2−e)/6>e`, contradiction.
Step 5 [sole subcase `a_0≤a_1<e/2`]: Now BOTH `a_0+2A_1≥1/4` and `a_1+A_0+A_1≥1/4` hold. Split `L_0=a_0+I_1+I_2` with `I_1=∫_{a_0}^{2a_1}f_0`, `I_2=∫_{2a_1}^e f_0` (`a_0≤2a_1≤e`). Band 0 gives:
  - `f_1(x)+f_0(2x)≥1` on `(a_1,e/2)` `⇒ L_1+(1/2)I_2≥e/2`;
  - `f_0(x)+f_0(2x)≥1` on `(a_0,a_1)` `⇒ (3/2)I_1≥a_1−a_0`;
  - `f_0(x)+f_0(2x)≥1` on `(a_1,e/2)` `⇒ I_1+(3/2)I_2≥e/2−a_1`.
  Weighting by `(1,4/9,1/3)` yields `L_1+I_1+I_2≥(2/3)e+(1/9)a_1−(4/9)a_0`, hence `L_0+L_1≥(2/3)e+(5/9)a_0+(1/9)a_1`.
Step 6 [exact 6-row LP dual]: Partition `(e,5/2)` into disjoint blocks `X_1=(e,1/2)`, `X_2=(1/2,t/2)`, `X_3=(t/2,1)`, `H_{ia}=∫_1^{3/2−e}f_i`, `H_{ib}=∫_{3/2−e}^{2−2e}f_i`, `A_i=∫_{t−e}^t f_i`, `U_{i,lo}=∫_2^{5/2−e}f_i`, `U_{i,hi}=∫_{5/2−e}^{5/2}f_i` (`X_j` sum both parities; note `e<1/2<t/2<1<3/2−e<2−2e<t<2<5/2−e<5/2` and `3−3e/2<5/2` for `e>1/3`). Six exact inequalities hold:
  (0) Band 0 (`r=0,1` summed) on `(1/2,t/2)`: `X_2+H_{0a}+H_{0b}+A_0≥1−e`.
  (1) Step 13 (`g` reflected, ×2) on `(e,1/2)`: `X_1+H_{0b}+H_{1b}+U_{0,lo}+U_{1,lo}≥1−2e` (`2t−x>5/2`).
  (2) Step 13 (`g` reflected, ×2) on `(1/2,t/2)`: `X_2+X_3+H_{0a}+H_{1a}+U_{0,hi}+U_{1,hi}≥1−e` (`t+x∈(5/2−e,3−3e/2)` and `2t−x` covers `(3−3e/2,5/2)` disjointly).
  (3) Step 3 (`b∈2G`): `a_0+2A_1≥1/4`.
  (4) Step 3 (`b∈1+2G`): `a_1+A_0+A_1≥1/4`.
  (5) Band 1 `(1,0)` centered at `d↓a_0` on `y∈(t−e+d,t−d)` (`2y−d>4−4e+d>2`, `2b−c` even): `2a_0+A_0+2A_1+(1/2)(U_{0,lo}+U_{0,hi})≥e`.
Step 7 [uses Step 6]: Weight (0)–(5) by `y=(1/18,17/18,17/18,1/3,1/9,1/9)≥0`. Every column on `(a_0,a_1,X_1,X_2,X_3,H_{0a},H_{0b},H_{1a},H_{1b},A_0,A_1,U_{0,lo},U_{0,hi},U_{1,lo},U_{1,hi})` is `(5/9,1/9,17/18,1,17/18,1,1,17/18,17/18,5/18,1,1,1,17/18,17/18)≤(5/9,1/9,1,…,1)`. Summing RHS + `(2/3)e+2e` yields `M_0+M_1≥37/18−e/9=2+(1/2−e)/9>2`, so `M≥1+(1/2−e)/18>1` for ALL `e∈(3/8,1/2)`. Combined with `THM_W18B_Q2_EQUAL_STRIP_5_2`, ALL `Q=2` profiles at `2<C≤5/2` with `e_0≥e_1>0` satisfy `M>1`. `QED`.

## 2. Theorem W18B-5 — Full 2-Adic Tower `Q=2^k` Wide-Strip Closure (`THM_W18B_Z2_TOWER_WIDE_STRIP_5_2`)
Step 8 [uses `THM_W18B_FINITE_COND_CRT_LIFT`]: Fix `k≥1`, `Q=2^k`, `2<C≤5/2`, profile `f:[0,C]×G→[0,1]` factoring through `Z/2^kZ` (extended by zero to `5/2`), `M=∫f`, obeying Band 0, `THM_W17_DIFFERENCE_STAR`, and HW at `b=1`. Assume `f=1` a.e. on `(2−ε,2)×G` and `(2,2+ε)×(1+2G)` (`0<ε<1/2`), with `e=sup{s∈[0,2]:f=1 a.e. on (2−s,2)×G}≥1/2`, `t=2−e`.
Step 9 [case `e≥1`]: `M≥∫_1^2∫_G f + ∫_2^{2+ε}∫_{1+2G}f ≥ 1+ε/2>1`.
Step 10 [case `1/2≤e<1`, mod-4 HW split]: Put `g_0=t−1∈(0,1/2]`. Define `a_1=sup{s∈[0,g_0]:f=1 a.e. on (0,s)×(1+2G)}`, `a_0=sup{s∈[0,g_0]:f=1 a.e. on (0,s)×2G}`, `a=min(a_0,a_1)`. Define 11 disjoint unnormalized integrals: `L_S=∫_{(0,g_0)×S}f` and `M_S=∫_{(g_0,1)×S}f` for `S∈{1+2G,2+4G,4G}`; `H_o,H_e` on `(1,t)×{1+2G,2G}`; `U_{14},U_{34},U_e` on `(2,5/2)×{1+4G,3+4G,2G}`. Note `M≥1−g_0+sum(11)` and `U_{14}+U_{34}=U_o≥ε/2`.
Step 11 [uses Step 10]: If `a=g_0`, then `M≥g_0+(1−g_0)+ε/2=1+ε/2>1`. Otherwise `a<g_0`. Since `f=1` a.e. on `(0,a)×G`, HW at `b=1` (`2r` maps `1+2G→2+4G`, `2G→4G`; `1−2r` maps `1+2G→3+4G`, `2G→1+4G`; Haar ratio `2` cancels real Jacobian `1/2`) and Band 0 on `(1/2,(1+g_0)/2)×G` (`⊂(g_0,1)×G` as `g_0≤1/2`) give:
  (1) HW on `(a,g_0)×(1+2G)`: `L_o+L_{24}+M_{24}+U_{34}≥g_0/2+a/4`.
  (2) HW on `(a,g_0)×2G`: `L_{24}+2L_4+M_4+U_{14}≥g_0/2+a/4`.
  (3) Band 0 on `(1/2,(1+g_0)/2)×G`: `M_o+M_{24}+M_4+H_e≥g_0/2`.
Step 12 [Case A: `a=a_1≤a_0`]: Since `G_{2^k}=1+2G` is a finite union of cosets, maximality of `a_1<g_0` yields a unit coset `b_0+2^kG⊂1+2G` with `f(d,b_0)<1` accumulating at `a^+`. By `THM_W18B_FINITE_COND_CRT_LIFT`(1), CRT gives `b_m∈b_0+2^kG` with `ρ(b_m)>1−δ_m→1`. Integrating `THM_W17_DIFFERENCE_STAR` over `u∈(1,t−d_m)` and primitive `c` gives (4A) `2H_o+2H_e+U_{14}+U_{34}+2U_e≥g_0−a`. Together with (5A) `L_o≥a/2`, weight (1,2,4A,3,5A) by `y_A=(1/2,1/2,1/4,1/2,1/2)`: column vector is `(1,1,1,1/2,1,1,1/2,1,3/4,3/4,1/2)≤1`, RHS is `g_0+a/4`. Hence `M≥1+a/4+U_o/4≥1+a/4+ε/8>1`! (Note: the exact same `y_A` holds on full `Ẑ` whenever `f=1` on `(t,2)×G∪P_sat` and `R_{g_0}=g_0`, giving `M≥1+εμ(Ω_η)/4>1`.)
Step 13 [Case B: `a=a_0<a_1=g_0`]: Maximality of `a_0<g_0` gives an even coset `b_0+2^kG⊂2G` (`d_0=gcd(b_0,2^k)=2^j`, `1≤j≤k`) with `f(d,b_0)<1` accumulating at `a^+`. CRT gives `b_m∈b_0+2^kG` with `∏_{p|b_m,p odd}(1−1/p)>1−δ_m→1`. Integrating `THM_W17_DIFFERENCE_STAR` over `c∈1+2G` with `(b_m,c)` primitive (measure `(1/2)(1−δ_m)`) yields odd `c,c+b_m` (`2H_o`) and even `2c,2c+2b_m,2c+b_m` (`≤6U_e` after dividing by `1/2`), giving (4B) `4H_o+6U_e≥g_0−a`. Together with (5B) `L_o≥g_0/2` (since `a_1=g_0`), weight (1,2,4B,3,5B) by `y_B=(1/2,1/2,1/6,1/2,1/2)`: column vector is `(1,1,1,1/2,1,1,2/3,1/2,1/2,1/2,1)≤1`, RHS is `(7/6)g_0+a/12`. Hence `M≥1+g_0/6+a/12>1`! (Same proof holds for every even `Q≥2` when `a_1` is attained on `G_Q`, and for odd `Q` only Case A occurs when `f=1` on `(t,2)×G`.) `QED`.

## 3. Exact Phase 2 Barrier (`BARRIER_W18B_PHASE2_Q2_AND_Z2`)
Step 14 [barrier]: After Phase 2, under `M≤1` at `2<C≤5/2`:
  - `Q=2`: `e_0≥e_1>0` is **100% CLOSED**. The **SOLE** surviving `Q=2` regime is strict even deficit `0≤e_0<e_1` (`D_0>0`), where `0<e_1<1/4` obeys `L_0+L_1+A_1≤e_1` and `A_1≤e_1/3`. Perturbing `EX_W18B_Q2_SWAP_FAIL` to `eps=e/10` (`EX_W18B_Q2_SHRINK_FAIL`, `M=401/400`) dies at Band 0 `x=233/320∈(3/4−e/2,3/4−e/4)` (sum `1/2<1`); adding the compensating `(3/4−e/2,3/4−e/4)` / `(3/2−e,3/2−e/2)` swap (`EX_W18B_Q2_CASCADE_FAIL`, `M=807/800`) dies at Band 1 `(y,x)=(1931/1600,391/1600)` for all `(b,c)∈{(0,1),(1,0),(1,1)}` (score `3/4<1`).
  - `Q=2^k` (`k≥1`, 2-adic tower `Z_2`): `e≥1/2` (full left strip on `G`) is **100% CLOSED** (`THM_W18B_Z2_TOWER_WIDE_STRIP_5_2`). Remaining open on `Q=2^k`: narrow full strip `0<e<1/2` (for `k≥2`) and strict `2G`-deficit `D_{2G}>0` (where `0<e_Q<1/4` already forces `A_{1+2G}≤e_Q/6` unconditionally).
  - General `Q` (odd prime factors): non-unit odd residues `b_0∈(1+2G)\G_Q` lose a `φ(d_0)/d_0` factor in `ρ(b)` under CRT lift; full all-`Q` and full-`Ẑ` Case-1 closure at `2<C≤5/2` remain open.
