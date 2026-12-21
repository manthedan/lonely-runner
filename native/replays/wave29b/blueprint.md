# Wave 29B Blueprint — Non-Product Cohn–Elkies / Poisson–Theta Test Functions on `v^perp`

**Verdict: Path B (SHARP STRUCTURAL BARRIER).** Baseline `origin/main` @ `29cbb415` (394 claims, 253 `AUDITED`, 32 `DOUBLE_AUDITED`).
Note: prompt aliases `THM_W20B_COHN_ELKIES_DUAL` / `THM_W15C_INDEX2_COSET_DICT` correspond to `THM_W20B_POISSON_IFF_LOWER` / `THM_W15C_INDEX2_COSET_PACKING` in `29cbb415`. Also the true target body is the **zonotope projection** $`K_v = \pi_{v^\perp}([-1/2,1/2]^k)`$ (strictly containing the cube slice $`S_v = [-1/2,1/2]^k \cap v^\perp`$).

## Numbered Proof DAG

1. **Exact Poisson / Cohn–Elkies duality (`THM_W29B_CE_EXACT_FORM`).**
   For mixed-parity primitive $`v \in \mathbb{Z}_{>0}^k`$ ($`k\ge 2`$), $`\Lambda_v^{\mathrm{even}}`$ has $`\det = 2\|v\|_2`$, $`L_0 = \pi(\mathbb{Z}^k)`$ has $`\det = \|v\|_2^{-1}`$, $`L_1 = L_0 \sqcup (L_0+x_*)`$ with $`x_* = \pi(\frac{1}{2}\mathbf{1})`$, and $`\lambda_1(L_1\setminus L_0, K_v) = 1 - 2L(v)`$ (polar $`K_v^\circ = \{m\in v^\perp : \|m\|_1 \le 2\}`$, facet normals $`m_{ij} = \frac{2}{v_i+v_j}(v_j e_i - v_i e_j)`$).
   For $`0 < \delta < 1/2`$ and $`\rho = 1 - 2\delta`$:

```math
\sum_{y\in L_1\setminus L_0} \widehat{\phi}(y) = \|v\|_2\!\left(\sum_{m\in\Lambda_v^{\mathrm{even}}}\phi(m) - \sum_{m\in\Lambda_v^{\mathrm{odd}}}\phi(m)\right).
```

   - `P_supp(v,delta)`: $`\widehat{\phi}\ge 0`$, $`\mathrm{supp}(\widehat{\phi}) \subseteq \rho\,\mathrm{relint}(K_v)`$, RHS $`> 0`$.
   - `P_CE(v,delta)`: $`\widehat{\phi}(y)\le 0`$ for all $`y \in v^\perp \setminus \rho\,\mathrm{relint}(K_v)`$ (arbitrary sign inside; admits Gaussian–Laguerre), RHS $`> 0`$.
   Both hold $`\iff \lambda_1(L_1\setminus L_0, K_v) < \rho \iff L(v) > \delta`$ (Farkas dual: if $`(L_1\setminus L_0)\cap\rho\,\mathrm{relint}(K_v)=\emptyset`$, LHS $`\le 0`$).

2. **Exact radial ceiling (`THM_W29B_CE_EXACT_FORM`, `BARRIER_W29B_RADIAL_ELLIPSOID`).**
   Euclidean inradii: $`r_{\mathrm{in}}(K_v) = \min_{i<j}\frac{v_i+v_j}{2\sqrt{v_i^2+v_j^2}} \in (\frac{1}{2}, \frac{1}{\sqrt{2}}]`$ and $`r_{\mathrm{in}}(S_v) = \frac{1}{2\sqrt{1-v_{\min}^2/\|v\|_2^2}} \le r_{\mathrm{in}}(K_v)`$ (strict for $`k\ge 2`$). Any radial $`\phi \in \mathcal{S}(v^\perp)`$ feasible in `P_CE` (all-degree isotropic Gaussian–Laguerre, heat-kernel differences, arbitrary radial Schwartz) forces $`\widehat{\phi}(y) \le 0`$ for $`\|y\|_2 \ge \rho\,r_{\mathrm{in}}(K_v)`$. Hence a radial certificate exists $`\iff \lambda_1(L_1\setminus L_0, B_2) < \rho\,r_{\mathrm{in}}(K_v)`$ (attained by degree-1 Laguerre $`(R^2-\|y\|_2^2)e^{-\pi s\|y\|_2^2}`$ as $`s\to\infty`$), yielding exact $`\delta_{\mathrm{rad}}(v) = \frac{1}{2}(1 - \lambda_1(L_1\setminus L_0, B_2)/r_{\mathrm{in}}(K_v))`$.
   On $`V=[k]`$, $`\lambda_1(L_1\setminus L_0, B_2)^2 = \min_{t\in[0,1]}\sum_{i=1}^k(\frac{1}{2}-\|it\|)^2`$:
   - Exact rational value for $`k=2..21`$: $`\frac{k(k-1)}{8(2k+1)}`$ at $`t = \frac{3}{2(2k+1)}`$ (strictly $`> r_{\mathrm{in}}(K_{[k]})^2`$ for $`k\ge 7`$, $`> r_{\mathrm{in}}(S_{[k]})^2`$ for $`k\ge 6`$, strictly misses $`1/(k+1)`$ for all $`k\ge 3`$).
   - Analytic tail for all $`k\ge 2`$: $`\frac{1}{2}-\|x\| \ge \frac{1}{\pi}\cos(\pi x)`$ on $`[0,\frac{1}{2}]`$ and Dirichlet kernel $`C_k(t) = \frac{\sin((2k+1)\pi t)}{2\sin(\pi t)}-\frac{1}{2} \ge -\frac{2k+3}{4}`$ ($`\sin\pi t\ge 2t`$) give $`\lambda_1^2 \ge \frac{2k-3}{8\pi^2} > \frac{2k-3}{80} > \frac{1}{2} \ge r_{\mathrm{in}}(K_{[k]})^2`$ for all $`k\ge 22`$ (and $`> \frac{91}{360} = r_{\mathrm{in}}(S_{[6]})^2 \ge r_{\mathrm{in}}(S_{[k]})^2`$ for all $`k\ge 12`$).

3. **Exact tight-frame ellipsoid volume & eccentricity barrier (`BARRIER_W29B_RADIAL_ELLIPSOID`).**
   For every $`v\in\mathbb{Z}_{>0}^k`$, $`\sum_{1\le i<j\le k}\frac{(v_i+v_j)^2}{4\|v\|_2^2} m_{ij} m_{ij}^T = I_{v^\perp}`$ (exact). For any ellipsoid $`E = \{y\in v^\perp : y^T Q y \le 1\} \subseteq K_v`$ (including John's ellipsoid $`E_J(K_v)`$ and ellipsoidal Gaussian–Laguerre level sets $`\{y^T A y \le R^2\} \subseteq \rho K_v`$), $`m_{ij}^T Q^{-1} m_{ij}\le 1`$ gives:
   - $`\mathrm{tr}_{v^\perp}(Q^{-1}) \le \frac{(k-2)\|v\|_2^2 + \|v\|_1^2}{4\|v\|_2^2} \le \frac{k-1}{2}`$ (on $`S_v`$, $`\sum_i e_i^\perp (e_i^\perp)^T = I_{v^\perp}`$ gives $`\le \frac{k}{4}`$).
   - $`\mathrm{Vol}_{k-1}(E) \le \mathrm{Vol}_{k-1}(B_2^{k-1}(0,1/\sqrt{2})) = (\pi/2)^{(k-1)/2}/\Gamma((k+1)/2)`$; since $`\mathrm{Vol}_{k-1}(K_v) = \|v\|_1/\|v\|_2 \ge 1`$, the volume ratio collapses as $`k^{-(1/2-o(1))k}`$ (with the tight trace bound, ratio$`^2 < 10^{-4}`$ at $`k=12`$, $`< 10^{-6}`$ at $`k=15`$ on $`[k]`$; universal ball bound $`< 1/5000`$ and $`< 1/500000`$).
   - If $`E`$ has semiaxis ratio $`\le \kappa`$, then $`\lambda_{\max}(Q^{-1}) \le \kappa^2 \frac{\mathrm{tr}(Q^{-1})}{k-1} \le \frac{\kappa^2}{2}`$, so $`E \subseteq B_2(0,\kappa/\sqrt{2})\cap v^\perp`$; hence every $`E\subseteq K_{[k]}`$ with $`\kappa < \sqrt{\frac{2k-3}{4\pi^2}}`$ (in particular for $`k \ge 20\kappa^2+2`$) fails even $`\delta=0`$. Only a witness-aligned needle ellipsoid ($`\kappa=\Omega(\sqrt{k})`$) succeeds on $`[k]`$.

4. **Exact Fourier-slice equivalence & rank-1/rank-2 collapse (`THM_W29B_FOURIER_SLICE_RANK`).**
   For $`\Phi(x) = \sum_{a=1}^r c_a \prod_{i=1}^k f_{a,i}(x_i) \in \mathcal{S}(\mathbb{R}^k)`$ and $`\psi = \Phi|_{v^\perp}`$: $`\widehat{\psi}(y) = \int_{\mathbb{R}}\widehat{\Phi}(y+s\hat{v})\,ds`$. If $`\mathrm{supp}(\widehat{f}_{a,i}) \subseteq (-\rho/2,\rho/2)`$ then $`\mathrm{supp}(\widehat{\psi}) \subseteq \pi_{v^\perp}((-\rho/2,\rho/2)^k) = \rho\,\mathrm{relint}(K_v)`$ automatically, and

```math
\frac{1}{\|v\|_2}\sum_{y\in L_1\setminus L_0}\widehat{\psi}(y) = \sum_{\Lambda_v^{\mathrm{even}}}\Phi - \sum_{\Lambda_v^{\mathrm{odd}}}\Phi = \int_0^1 G(v_1 t,\dots,v_k t)\,dt,
```

   $`G(x) = \sum_a c_a \prod_i g_{a,i}(x_i)`$, $`g_{a,i}(u) = \sum_{b\in\mathbb{Z}}\widehat{f}_{a,i}(b+\frac{1}{2}-u)`$ supported on $`\{\|u\|>\delta\}`$, $`\widehat{g}_{a,i}(m)=(-1)^m f_{a,i}(m)`$.
   - **Fixed $`v`$, rank 1:** exact ($`g\ge 0`$ bump on $`(\delta,1-\delta)`$ certifies $`L(v)>\delta`$ iff $`L(v)>\delta`$; 1D trig degree still $`\ge H`$ by `THM_W20B_1D_LOWER_BARRIER`).
   - **Universal sign-free $`\mathcal{C}_{k,\infty}(\delta)`$, rank 1 ($`k\ge 2, \delta>0`$):** fixing $`x_i\in[-\delta,\delta]`$ and averaging forces $`g_i\le 0`$ on $`[-\delta,\delta]`$; if any $`g_i(x_i^*)<0`$ then every $`g_j`$ ($`j\neq i`$) satisfies $`g_j\ge 0`$ everywhere and $`g_j\equiv 0`$ on $`[-\delta,\delta]`$. Kills all real-analytic / trig-poly / Gaussian–Laguerre rank-1 products.
   - **Rank 2 border-rank lift:** $`F_{k,1,\varepsilon}(x) = \prod_i q_1(x_i) - (1-\varepsilon^2)\prod_i(q_1(x_i)+\varepsilon(1-q_1(x_i)))`$ ($`q_1(u)=2\sin^2\pi u`$) lies in $`\mathcal{C}_{k,k}(\delta)`$ for all $`\delta < \frac{1}{\pi}\arcsin((k+1)^{-1/2})`$ (exact rational check at $`k=9,\delta=1/10,\varepsilon=1/1000`$ since $`q(1/10)<24/125`$), and $`F_{k,1,\varepsilon}/\varepsilon \to F_{k,1}`$ (exact border rank 2). Yet $`F_{k,1}`$ fails on `[3]..[8]`, `{1,3,4,7}`, `EX_TWOGRID_ZERO`, and `EX_W12B_SUMFREE_14` ($`-14621/4096`$; even weighted $`F_{14,1,\alpha}`$ fails at $`\delta=1/15`$, while $`\alpha_{44}=\alpha_{46}=15`$, others $`1`$, certifies $`L>1/21>1/(2k)`$).
   - **Rank-2 Jacobi heat-kernel difference:** $`H_{k,t,\varepsilon,\lambda}(x) = \prod_i \theta_t(x_i) - \lambda\prod_i \theta_{t+\varepsilon}(x_i)`$ has $`\widehat{\theta}_t(m) = (-1)^m e^{-\pi t m^2}`$, so its $`v^\perp`$ Fourier transform is strictly radial for all $`t,\varepsilon,\lambda>0`$ ($`\varepsilon\to 0`$ limit is degree-1 radial Laguerre, radius $`\frac{\rho}{2}\sqrt{1-1/k}`$), collapsing into Step 2.

5. **Exact interaction-order hierarchy $`\mathcal{O}_{k,r}(\delta)`$ (`THM_W29B_ORDER_HIERARCHY`, `EX_W29B_MU_R_DUALS`).**
   For $`\mathcal{O}_{k,r}(\delta) = \{G\in L^1(\mathbb{T}^k) : |\mathrm{supp}(m)|\le r,\ \widehat{G}(0)>0,\ G\le 0\text{ on }\bigcup_i\{\|x_i\|\le\delta\}\}`$ (monotone decreasing in $`\delta`$, contains $`\mathcal{C}_{k,r}(\delta)`$), lift any $`r`$-wise independent $`\mathrm{Bern}(p)`$ ($`p=2\delta`$) on $`\{S\ge 1\}`$ via $`1\mapsto\mathrm{Unif}[-\delta,\delta]`$, $`0\mapsto\mathrm{Unif}(\delta,1-\delta)`$: then $`\widehat{\mu}_r(m)=\mathbf{1}_{m=0}`$ for all $`|\mathrm{supp}(m)|\le r`$ (unbounded $`\ell_1`$, sign-free on $`(2\mathbb{Z})^k`$).
   - **$`r=1`$ (additive):** exact $`\delta_{\max}(k,1)=\frac{1}{2k}`$ ($`k\ge 2`$; even for fixed $`v`$, since writing $`G=A-\sum\tilde{h}_i`$ with $`\min\tilde{h}_i=0`$ forces $`\tilde{h}_i\ge A`$ on $`[-\delta,\delta]`$ and $`\int_0^1 G(vt)\,dt = \widehat{G}(0) \le A(1-2k\delta)`$).
   - **$`r=2`$ (pairwise):** exact $`\delta_{\max}(k,2)=\frac{1}{2(k-1)}`$ ($`k\ge 3`$; strictly $`<\frac{1}{k+1}`$ for $`k\ge 4`$), attained by $`G_2(S)=\frac{1}{k}(1-S)(k-S)`$ and killed by $`\mu_2`$ ($`q_1=\frac{k(k-2)}{(k-1)^2}`$, $`q_k=\frac{1}{(k-1)^2}`$).
   - **$`r=3`$ (triple):** exact sandwich $`\frac{1}{k+1} < \delta_{\max}(k,3) \le \frac{1}{k-1}`$ for all $`k\ge 4`$ ($`\delta_{\max}(k,3) = \frac{1}{k}+O(k^{-2})`$, Poisson limit $`\lambda_3=2`$ via $`\frac{2}{3}\delta_1+\frac{1}{3}\delta_4`$). Lower bound: $`G_3(S)=\frac{1}{12}(1-S)(S-3)(S-4)=1-\binom{S}{1}+\frac{5}{6}\binom{S}{2}-\frac{1}{2}\binom{S}{3}\le 0`$ for all $`S\ge 1`$, $`\mathbb{E}_{\mathrm{Bin}(k,2/(k+1))}[G_3]=\frac{(k-1)^2}{(k+1)^3}>0`$. Upper bound: closed-form $`\mu_3`$ on $`\{1,2,3,4\}`$ at $`p=\frac{2}{k-1}`$, $`q=(\frac{2(k-2)(k-3)}{3(k-1)^2},\frac{2(k-3)}{(k-1)^2},\frac{4}{(k-1)^2},\frac{(k-3)(k+1)}{3(k-1)^2})`$.

6. **Fejér smoothing & finite-set $`G_3`$ evaluation (`THM_W29B_ORDER_HIERARCHY`).**
   By multilinearity of $`G_3(u_1,\dots,u_k)`$ on $`[0,1]^k`$ ($`|\partial_{u_j}G_3|\le k^2`$), convolving $`\mathbf{1}_{[-\delta-\eta,\delta+\eta]}`$ with Fejér kernel $`F_D`$ ($`\eta=\frac{1}{300k^2}`$, $`\varepsilon=\frac{1}{100k^3}`$, $`D=15000k^5`$) gives $`G_3^{\mathrm{sm}} \in \mathcal{C}_{k,3D}(1/(k+1))`$ with $`\widehat{G_3^{\mathrm{sm}}}(0) \ge \frac{(k-1)^2}{(k+1)^3}-\frac{1}{20k} > 0`$ for all $`k\ge 2`$; certifying $`L(v)>1/(k+1)`$ requires $`\ell_1`$-girth $`>3D=\Omega(k)`$, already subsumed by `AUDIT_9D_THM1_GIRTH` ($`L>1/2-k/(2g)`$). On low-girth sets at $`\delta=1/(k+1)`$, $`G_3`$ is killed by the $`S(t)=k`$ spike near $`t=0`$ and short 3-runner relations.

7. **Decisive residual (`OPEN_W29B_NONPRODUCT_RESIDUAL`, `FALSE_W29B_RADIAL_OR_ORDER2_LRC`).**
   Note: `V_m = {1,2m+1,2m^2}` ($`k=3`$, $`L\to 1/2`$) and shifted clusters $`\{M,\dots,M+k-1\}`$ ($`M\gg k`$) allow radial certificates only because $`\lambda_1(L_1\setminus L_0, B_2) \le \sqrt{k}(\frac{1}{2}-L)`$ is small; uniformly for $`\delta=1/(k+1)`$ on low-girth sets, non-product coupling of order $`\ge 3`$ (or genuinely non-factorizing `v^perp` test functions) is necessary.

## Exact Witness Table (`verify.py`, pure `int`/`Fraction`)

| Set | `k` | `L(V)` | `l2^2 / r_in(K)^2` | `delta_rad` | `F_{k,1}` bal | `G_3` @ `1/(k+1)` |
|---|---:|---:|---:|---:|---:|---:|
| `[2]` | 2 | `1/3` | `1/9` | `1/3` (exact) | n/a | `-1/18` |
| `[3]` | 3 | `1/4` | `15/56` | `(0.241,0.242)` | `-3/4` | `-1/36` |
| `[4]` | 4 | `1/5` | `34/75` | `(0.163,0.164)` | `-1` | `-7/180` |
| `[5]` | 5 | `1/6` | `65/99` | `(0.094,0.095)` | `-3/2` | `-101/1080` |
| `[6]` | 6 | `1/7` | `555/637` | `(0.033,0.034)` | `-23/16` | `-211/1260` |
| `[7]` | 7 | `1/8` | `35/32` | `<0` (dead) | `-11/8` | `<0` |
| `[8]` | 8 | `1/9` | `>1` | `<0` (dead) | `-77/64` | `<0` |
| `{1,3,4,7}` | 4 | `1/5` | `17/32` | `<1/5` | `-3/2` | `-11/315` |
| `EX_TWOGRID_ZERO` | 4 | `1/4` | `35/104` | `in (1/5,1/4)` | `-3/4` | `+1/45` |
| `V_3={1,7,18}` | 3 | `7/19` | `<1/4` | `in (1/4,7/19)` | `0` | `+19/504` |
| `{1,2,4,7}` | 4 | `1/3` | `<1` | `<1/3` | n/a | `+19/210` |
| `EX_ODDS_2N_5` | 5 | `>1/6` | n/a | n/a | n/a | `+1/105` |
| `EX_COPRIME_5` | 5 | `>1/6` | n/a | n/a | n/a | `+1543/55440` |
| `EX_W12B_SUMFREE_14` | 14 | `17/132` | `>1` | `<0` (dead) | `-14621/4096` | `<0` |
| `E12A_CAP` | 12 | `1/12` | `>1` | `<0` (dead) | n/a | `<0` |
| `W32_OUTLIER` | 32 | `3/91` | `>1` | `<0` (dead) | n/a | `<0` |

## Barrier Ledger

| Class / Ansatz | Status | Exact Sharp Ceiling / Killer |
|---|---|---|
| Radial `P_CE` (any degree Gaussian–Laguerre / Schwartz) | **KILLED** | Exact $`\delta_{\mathrm{rad}}(v)`$; $`<1/(k+1)`$ on `[k]` ($`k\ge 3`$), $`<0`$ on `[k]` ($`k\ge 7`$), `S_[k]` ($`k\ge 6`$), `SUMFREE_14`, `E12A`, `W32` |
| Bounded-eccentricity ellipsoid $`E\subseteq K_v`$ (incl. John $`E_J`$) | **KILLED** | $`\mathrm{Vol}(E)/\mathrm{Vol}(K_v)=k^{-(1/2-o(1))k}`$; $`\kappa=o(\sqrt{k})`$ fails $`\delta=0`$ on `[k]` ($`k\ge 20\kappa^2+2`$) |
| Witness-aligned needle ellipsoid $`E\subseteq \rho K_v`$ | **CIRCULAR** | Trivially feasible iff $`L(v)>\delta`$; needs $`\kappa=\Omega(\sqrt{k})`$ aligned to known $`y_0`$ |
| Rank-1 product restriction (fixed $`v`$) | **COLLAPSES** | Exact iff $`L(v)>\delta`$, reduces to 1D integral $`p_{1/\delta}(V)>0`$ (1D degree $`\ge H`$) |
| Rank-1 real-analytic / trig-poly in $`\mathcal{C}_{k,\infty}(\delta)`$ | **KILLED** | Empty for all $`k\ge 2, \delta>0`$ ($`\ge k-1`$ factors vanish on $`[-\delta,\delta]`$) |
| Rank-2 Jacobi heat-kernel diff $`H_{k,t,\varepsilon,\lambda}`$ | **KILLED** | Strictly radial on $`v^\perp`$ for all $`t,\varepsilon,\lambda>0`$; hits radial kill |
| Rank-2 border-rank $`F_{k,1,\varepsilon}`$ / $`F_{k,1}`$ | **FAILS LOW GIRTH** | $`\frac{1}{\pi}\arcsin((k+1)^{-1/2})`$ for $`g\ge k+1`$; fails `[3]..[8]`, `{1,3,4,7}`, `TWOGRID`, `SUMFREE_14` |
| Order $`r=1`$ (additive) in $`\mathcal{O}_{k,1}(\delta)`$ | **KILLED** | Exact $`\delta_{\max}=1/(2k)`$ ($`k\ge 2`$, even for fixed $`v`$) |
| Order $`r=2`$ (pairwise) in $`\mathcal{O}_{k,2}(\delta)`$ | **KILLED** | Exact $`\delta_{\max}=1/(2(k-1))`$ ($`k\ge 3`$); $`<1/(k+1)`$ for $`k\ge 4`$ via $`\mu_2`$ |
| Order $`r=3`$ (triple) $`G_3`$ in $`\mathcal{O}_{k,3}(\delta)`$ | **SUBSUMED / FAILS** | $`\frac{1}{k+1}<\delta_{\max}\le\frac{1}{k-1}`$ ($`\lambda_3=2`$); fails `[2..6]`, `{1,3,4,7}`, `SUMFREE_14`, `E12A`, `W32`; smoothing needs $`g=\Omega(k)`$ |
