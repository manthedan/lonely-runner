# Wave 78A Summary — Zero-Miss Gate-Coverage Coupling & Single-Chart Rigidity

## Executive Result (Target B — Qualitative Structural Collapse + Sharp Barrier)

Wave 78A attacks the zero-miss gate-coverage coupling on tight anchored adelic charts $`f \in \mathcal{C}`$ directly, separating what marginal/tangent/Farey score inequalities can prove from what zero-miss gate coverage actually forces.

### New Cards (`delta_claims.jsonl` / `delta_objects.yaml`)

1. **`THM_W78A_BOOLEAN_CORE` (`AUDITED`):**
   - For any zero-miss chart with finite raw mass $`\sigma`$ and conditionally independent primitive lines given $`(B, F, z)`$, $`\max_v (1 - H_{A_v}) = 1`$ (attained on a finite set) a.s.
   - Quantitative miss floor: for any conditioning-data-fixed measurable subset $`\mathcal{S}`$ of lines (or gate positions) with miss probability $`p_S > 0`$, complement $`\mathcal{B}`$ satisfying $`Y_v \le 1 - \delta`$ (resp. $`f \le 1 - \delta`$), and mean hit sum $`2\sigma_B`$, concavity of $`\log(1 - u)`$ plus conditional Jensen gives $`\operatorname{miss} \ge p_S \cdot \delta^{2\sigma_B / ((1 - \delta) p_S)}`$.
   - Consequently, any strictly fractional chart ($`\sup_v Y_v \le 1 - \delta`$) has positive miss, and every zero-miss independent-bit mask $`f`$ reduces to its Boolean core $`f_1 = \mathbf{1}_{\{f = 1\}}`$ with $`\sigma(f_1) \le \sigma(f)`$.

2. **`BARRIER_W78A_MARGINAL_REPAIR` (`AUDITED`):**
   - Constructs the explicit Borel mask $`f_{C, \epsilon} = \alpha \mathbf{1}_{(0, C] \times K} + (1 - \alpha) \mathbf{1}_E`$ on $`A_+`$ (`EX_W78A_MARGINAL_REPAIR`) for any integer $`B \ge 1`$ and $`\epsilon \in (0, 1/10]`$, with raw mass $`\sigma(f_{C, \epsilon}) < \frac{1}{2} + \frac{3\epsilon}{4} < \frac{1}{2} + \epsilon`$.
   - Simultaneously satisfies `THM_RATIONAL_DILATIONS` Step 1 ($`\mathcal{M}(F_{\rho, 1}) =\infty`$) at **every** $`\rho \in \mathbb{Q}_{>0}`$, `THM_ADELIC_TANGENT` Step 1 for all $`A, \eta > 0`$ and $`b \ge 1`$, and `THM_ADELIC_FAREY` Step 1 ($`M(s, a; E, D) > 1`$) for all coprime $`c, g \le B`$, all $`s > 0`$, and all $`a > g`$ (using $`M_J = \Delta d_J \mid c \le B`$).
   - Under independent-bit marking, `THM_W78A_BOOLEAN_CORE` forces $`\operatorname{miss}(f_{C, \epsilon}) \ge (1 - \epsilon)(49/50)^{50(1 + \epsilon/2)/(1 - \epsilon)} > 1/4`$ for all $`B \ge 1`$ and $`\epsilon \in (0, 1/10]`$. No zero miss or speed-list realizability is claimed.

3. **`THM_W78A_HALF_EXTENSION` (`AUDITED`):**
   - Uses the exact embedded region $`R_c = \{B \in \mathrm{SL}_2(\mathbb{R}) : X, Z \in (c, 1),\; y_1 < 0 < y_2\} \hookrightarrow \mathrm{SL}_2(\mathbb{R})/\mathrm{SL}_2(\mathbb{Z})`$ ($`c \in [1/2, 1)`$) of Haar probability $`\mu(R_c) = 6(\ln(1/c))^2/\pi^2`$.
   - For **any** zero-miss chart $`f \in \mathcal{C}`$ (arbitrary coefficient group, correlations, height, denominators $`b \ge 1`$, conductor, and multi-prime correlations) and any decomposition $`f_* = g + h`$ with $`0 \le g \le \mathbf{1}_{(0, c] \times K}`$, $`g`$ has zero hits on $`R_c \times \mathrm{SL}_2(K)`$, forcing $`\sigma(h) \ge 3(\ln(1/c))^2/\pi^2`$.
   - Every zero-miss prefix extension $`f_* = \mathbf{1}_{(0, c] \times K} + h`$ ($`c \in [1/2, 1)`$) satisfies $`\sigma(f) \ge \frac{1}{2} + \frac{3(\ln 2)^2}{\pi^2} > 64603/100000 = 0.64603`$ (and $`> 74022/100000 = 0.74022`$ when $`h(x, J) = h(x)`$ is supported on $`(1/2, 1] \times K`$).

4. **`THM_W78A_ROUGH_CONDUCTOR_AND_FOURIER` (`AUDITED`, transitively depends on `INPUT_TWELVE_SPEEDS`):**
   - Explicit step weight $`w_0`$ gives $`R_0 = 263399/280280`$, $`\sup_{x > 0} W_0(x) = 32353/30030`$, and $`c_{\mathrm{rough}} = 790197/905884 > 0.87229`$.
   - For zero-miss tight charts supported on $`(0, \infty) \times K`$ of finite conductor $`M`$ (arbitrary unbounded height $`C`$): every 13-rough $`M`$ satisfies $`\sigma(f) \ge \frac{17}{16} c_* \frac{\varphi(M)}{M} = \frac{65846219}{80720640}\frac{\varphi(M)}{M}`$ ($`> 0.54`$ for $`\varphi(M)/M > 0.662`$ and $`>0.5435`$ for $`\varphi(M)/M>1096791696/1646155475`$, including all prime-power products of `17..71`); every prime power $`M = p^k`$ (all $`p`$, all $`k \ge 1`$) satisfies $`\sigma(f) \ge c_* = 3873307/5045040 > 0.76774`$; bounded height $`C`$ with $`p_{\min}(M) > 14C`$ upgrades to $`\sigma(f) \ge c_{\mathrm{rough}} \frac{\varphi(M)}{M}`$ ($`> 0.5409`$ for `43..487` at $`C = 3`$).
   - Exact Ramanujan-Fourier bias floors for arbitrary $`M`$ and unbounded $`C`$: Wiener $`\ell^1`$ bias $`\le \eta p(x)`$ gives $`\sigma(f) \ge c_{\mathrm{rough}}/(1 + \eta)`$ ($`> 0.545`$ for $`\eta \le 3/5`$); $`\ell^\infty`$ bias $`\le \varepsilon p(x)`$ gives $`\sigma(f) \ge c_{\mathrm{rough}}/(1 + \varepsilon \Lambda_{M, C})`$ using the exact identity $`\lambda_M(m) = g_m 2^{\omega(M/g_m)} - 1`$ ($`\Lambda_M = M - 1`$ for unbounded $`C`$).

5. **`OPEN_W78A_ZERO_MISS_FLOOR` (`OPEN`):**
   - Prove a floor $`\sigma(f)\ge c_0>0.5357`$ for **all** zero-miss marked charts $`f\in\mathcal C`$. `THM_W78A_BOOLEAN_CORE` reduces only the independent-bit case to Boolean charts. At each fixed rational $`0<c<\min(c_0,0.752)`$, a subsequence with $`kL(V_k)<c`$ would almost cover at $`N=\lceil k/c\rceil`$ by the rounding estimate in `THM_W78C_REGIME1_CHART` with $`\limsup 2k_{\mathrm{eff}}/N\le2c<1.504`$. `THM_EFFECTIVE_COVER` with the tight chart extraction of `THM_W78C_REGIME1_CHART` and `THM_ATLAS_CLOSURE` then give a zero-miss chart of mass at most $`c`$, a contradiction. This route gives $`\liminf kL(V_k)\ge\min(c_0,0.752)`$.

The Boolean core and half-extension use a mix of `DOUBLE_AUDITED` and `AUDITED` results. The repair and conductor cards retain conditional dependencies via `THM_PRIME_DILATIONS` on `INPUT_TWELVE_SPEEDS` (`PROVED_UNAUDITED`) and `INPUT_SZEMEREDI` (`LITERATURE`). Wave 77A supplies a separate route for its own conclusions.
