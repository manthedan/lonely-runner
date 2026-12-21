# Wave 41E — Independent Cross-Audit of Wave 39B (Zero Astra)

Independent, ruthless audit of `wave39b_fable/` (One-Defect Fold, Collision-Count Minimality & Two-Defect/Zero-Scale Barrier) against
base commit `5a10dce83fff97820237d5167186a5e2fdaee17f`. **Verdict: ALL 5 claims pass mathematical audit.** No theorem is falsified or
needs repair; minor edge-case/presentation clarifications and one `lint_math.py` failure in the source blueprint are recorded below.

## 1. Source Integrity & Gate Audit (`wave39b_fable/`)

- **SHA256 replay:** All 5 files in `wave39b_fable/manifest.json` matched byte-for-byte on reconstruction.
- **AST check:** `native/check_verifier_ast.py wave39b_fable/verify.py` passed (zero floats, `assert`, `float()`, `eval()`, `exec()`).
- **Replay check:** `wave39b_fable/reproduce.sh` (`python3 -OB verify.py`) passed against `repo_ref/native` (`WAVE 39B OK`, 836 base claims + 5 delta claims).
- **Math lint (`FAIL` in source):** `scripts/lint_math.py --check wave39b_fable/blueprint.md` reported **4 errors** (unformatted ```` ```math ```` blocks at lines 37, 69, 92, 125). Content is mathematically unaffected; this audit blueprint is lint-clean.
- **Notation check:** `e_j` in `wave39b_fable` indexes runners by speed value (e.g. `e_3` = speed 3 in `{2,3,4}`, `e_4` = speed 4 in `{1,2,4}`), consistent across prose and `verify.py`.

## 2. Step-by-Step Mathematical Audit

Step 1 [Setting & gauge invariance]. $`C_i(\alpha)=\{p\in\mathbb R/\mathbb Z:v_ip+\alpha_i\in\mathbb Z\}`$ has cardinality $`v_i`$. Under $`\alpha\mapsto\alpha+t_0v`$, $`C_i(\alpha+t_0v)=C_i(\alpha)-t_0`$, preserving $`c(V;\alpha)`$ and defect $`k-c`$. Defect $`0`$ holds iff some $`p`$ lies in every $`C_i(\alpha)`$, i.e. $`\alpha\equiv -pv\pmod{\mathbb Z^k}`$. **PASS.**

Step 2 [Pointwise fold lemma]. For all $`x,a\in\mathbb R/\mathbb Z`$, both sides of

```math
\max(\|x+a\|,\|x-a\|)\ge\min\bigl(\|x\|,\tfrac12-\|a\|\bigr)
```

are even and $`1`$-periodic in $`x`$ and $`a`$. Taking $`x,a\in[0,\tfrac12]`$, if $`x+a\le\tfrac12`$ then $`\|x+a\|=x+a\ge x`$; if $`\tfrac12<x+a\le1`$ then $`\|x+a\|=1-x-a\ge\tfrac12-a`$. Boundary cases $`x\in\{0,\tfrac12\}`$, $`a\in\{0,\tfrac14,\tfrac12\}`$, $`x+a=\tfrac12`$, and $`x=a`$ all hold; $`\phi_0(x)=\|x\|`$ and $`\phi_{1/2}(x)=\tfrac12-\|x\|`$. **PASS.**

Step 3 [Fold identity, `OBJ_W39B_FOLDED_RUNNER`]. For $`\beta\in\{0,\tfrac12\}^k`$, $`2\beta\in\mathbb Z^k`$ gives $`-\beta\equiv\beta\pmod{\mathbb Z^k}`$, so $`g(-t)=g(t)`$ and $`\|-v_jt+\beta_j+a\|=\|v_jt+\beta_j-a\|`$. Distributivity of $`\max`$ over $`\min`$ yields $`L(V;\beta+ae_j)=\max_t\min(g(t),\phi_a(v_jt+\beta_j))`$. *Edge note:* for $`k=1`$, the empty minimum is $`g(t)=+\infty`$, giving $`L=\tfrac12`$ and keeping every bound true. **PASS.**

Step 4 [`THM_W39B_ONE_DEFECT_FOLD`]. Substituting Step 2 into Step 3 and using continuity of $`u\mapsto\min(u,c)`$ gives $`L(V;\beta+ae_j)\ge\min(L(V;\beta),\tfrac12-\|a\|)`$. Repeating at $`\beta'=\beta+\tfrac12e_j`$ with $`a-\tfrac12`$ uses $`\tfrac12-\|a-\tfrac12\|=\|a\|`$. Case split on $`\|a\|\le\tfrac14`$ vs $`\|a\|\ge\tfrac14`$ yields

```math
L(V;\beta+ae_j)\ge\max\Bigl(\min\bigl(L(V;\beta),\tfrac12-\|a\|\bigr),\min\bigl(L(V;\beta'),\|a\|\bigr)\Bigr)\ge\min\bigl(\tfrac14,L(V;\beta),L(V;\beta')\bigr).
```

On the coordinate arc $`\|a\|\le\tfrac12-L(V;\beta)`$, the first term equals $`L(V;\beta)`$ identically, so $`\beta`$ is a global minimum on that arc with no simple-peak hypothesis. Sharpness witness `EX_W39B_QUARTER_CAP`: on $`\{2,3,4\}`$ with runner $`3`$ at $`\tfrac14`$, $`L=\tfrac3{10}<\tfrac13=\min(L(V),L(V;\tfrac12e_3))`$, while $`\tfrac3{10}\ge\tfrac14`$. **PASS.**

Step 5 [Corollaries & global circle minimality]. (a) Setting $`\beta=0`$ is immediate. (b) For $`k\ge3`$, $`1/(k+1)\le\tfrac14`$, so `THM_W31A_HALF_SURVIVAL` (c)–(d) (verified verbatim in `claims.jsonl`: $`L_{\mathrm{half}}([k])=1/(k+1)`$ for $`k\equiv1\pmod4`$, replayed for $`k\le16`$ and the cited gcd-$`1`$ boxes) yields $`L(V;\alpha)\ge1/(k+1)`$. *Edge note:* for $`k=1`$, the cap $`\tfrac14<1/(1+1)=\tfrac12`$, though $`L([1];\alpha)=\tfrac12`$ directly. (c) Exact for $`k\ge3`$. (d) *Analytic completion of grid check:* on all five sets of `EX_W31A_HALF_K6`, the failing class $`\beta`$ has $`L(V;\beta)=\tfrac3{22}`$, so Step 4 secures $`L(\beta+ae_j)\ge\tfrac3{22}`$ for $`\|a\|\le\tfrac4{11}`$. For $`\|a\|\in(\tfrac4{11},\tfrac12]`$, $`\beta'=\beta+\tfrac12e_j`$ cannot share the gauge class of $`\beta`$ (each set has at least two odd speeds, so flipping one runner never equals adding $`v\bmod2`$), and since each set has a unique failing class among its $`32`$ classes, $`L(\beta')\ge\tfrac17>\tfrac3{22}`$, proving global minimality on all six coordinate circles. The same argument proves global minimality at $`\alpha=0`$ since $`L(V)\le\tfrac15<\tfrac14`$ and every single-half-defect satisfies $`L(V;\tfrac12e_j)\ge L(V)`$. **PASS.**

Step 6 [Collision count, `OBJ_W39B_COLLISION_COUNT`]. For $`0<d<\tfrac12`$, arcs around $`p\in\bigcup_iC_i(\alpha)`$ nest with max half-width $`d/m(p)`$, $`m(p)=\min\{v_i:p\in C_i(\alpha)\}`$. Subadditivity gives $`\lambda\{f_\alpha<d\}\le2d\,k_{\mathrm{eff}}(V;\alpha)`$, with equality for $`0<d<d_0=\tfrac12\min_{p\ne p'}\|p-p'\|/(m(p)^{-1}+m(p')^{-1})`$. Since $`v_1<\dots<v_k`$ are distinct, the layer-cake telescoping sum has strictly positive weights $`v_m^{-1}-v_{m+1}^{-1}>0`$ ($`v_{k+1}^{-1}:=0`$). Since $`f_\alpha`$ has finitely many global maxima and $`k_{\mathrm{eff}}\ge1`$, $`L(V;\alpha)\ge1/(2k_{\mathrm{eff}}(V;\alpha))`$ holds including at $`L=\tfrac12`$. At $`\alpha=0`$, $`k_{\mathrm{eff}}(V;0)=k_{\mathrm{eff}}(V)`$ (`THM_KEFF_BOUND`, `oracle.exact_k_eff`). **PASS.**

Step 7 [Coset compression lemma]. For any $`x_i\in\mathbb R/\mathbb Z`$ and $`H_i=\tfrac1{v_i}\mathbb Z/\mathbb Z`$: partition by $`i\sim i'\iff x_i-x_{i'}\in\mathbb Q/\mathbb Z`$. Distinct classes are pairwise disjoint (if $`x_i+h=x_{i'}+h'`$, then $`x_i-x_{i'}=h'-h\in\mathbb Q/\mathbb Z`$). Within each class, translate by a representative so all shifts are rational, placing all cosets inside a finite cyclic group $`G=\tfrac1N\mathbb Z/\mathbb Z\cong\prod_{p\mid N}G_p`$. Every subgroup $`H_i\le G`$ splits as $`\prod_pH_{i,p}`$ (Sylow decomposition), so each coset is a product box. Replacing $`x_{i,p}+H_{i,p}`$ by $`H_{i,p}`$ for one prime $`p`$ leaves the complementary factor $`R_i`$ untouched, preserving box structure for all remaining primes. Over each fibre $`y\in G'`$, since the subgroups of the cyclic $`p`$-group $`G_p`$ form a chain, $`|\bigcup_{y\in R_i}(x_{i,p}+H_{i,p})|\ge\max_{y\in R_i}|H_{i,p}|=|\bigcup_{y\in R_i}H_{i,p}|`$. Subadditivity across $`\mathbb Q/\mathbb Z`$-classes finishes the proof. Cyclicity fails in $`(\mathbb Z/2)^2`$ ($`4`$ vs $`3`$) and $`(\mathbb Z/3)^2`$ ($`9`$ vs $`7`$). **PASS.**

Step 8 [`THM_W39B_COLLISION_COUNT_MIN`]. Each $`C_i(\alpha)=(-\alpha_i/v_i)+H_i`$ is a coset of $`H_i`$. Step 7 applies verbatim to irrational $`\alpha`$, minimizing every prefix union in the layer-cake formula at $`\alpha=0`$. Positive weights yield $`k_{\mathrm{eff}}(V;\alpha)\ge k_{\mathrm{eff}}(V)`$ for all $`\alpha\in\mathbb T^k`$. **PASS.**

Step 9 [`BARRIER_W39B_ZERO_SCALE_TWO_DEFECT` (a)]. Independently verified on all five `EX_W31A_HALF_K6` sets: $`k_{\mathrm{eff}}(V)=11/3,88/21,11/3,253/60,119/30`$, $`k_{\mathrm{eff}}(V;\alpha_{\mathrm{fail}})=50/9,362/63,11/2,256/45,241/45`$, $`1/(2k_{\mathrm{eff}}(V))=3/22,21/176,3/22,30/253,15/119\le\tfrac3{22}<\tfrac17`$, collision numbers $`2,3,2,2,3`$ (defects $`4,3,4,4,3`$), and half-integer $`k_{\mathrm{eff}}`$-minimizer counts $`8,8,4,8,8`$. On $`\{1,2,3,4,6,9\}`$, the $`8`$ minimizers move precisely the subsets of $`\{1,3,9\}`$ with $`L\in\{\tfrac15,\tfrac14\}`$. **PASS.**

Step 10 [`FALSE_W39B_TWO_DEFECT_FOLD`, `EX_W39B_TWO_DEFECT_SADDLE`]. Independently recomputed top peaks from `OBJ_W31A_PEAK_CONE`: on $`\{1,2,4\}`$, $`t=\tfrac13`$ ($`R=\{1,4\},F=\{2\}`$) and $`t=\tfrac23`$, giving $`\Phi_V(\varepsilon(e_1+e_2))=\max(\min(\tfrac\varepsilon3,-\tfrac{2\varepsilon}3),\min(-\tfrac\varepsilon3,\tfrac{2\varepsilon}3))=-\tfrac{|\varepsilon|}3`$, while $`\Phi_V(\varepsilon e_2)=+\tfrac{|\varepsilon|}3`$ (strict saddle; $`e_1,e_4`$ are locally flat). On $`\{1,2,3,5\}`$, $`t=\tfrac14`$ ($`R=\{1,5\},F=\{3\}`$) and $`t=\tfrac34`$, giving $`\Phi_V(\varepsilon(e_1+e_3))=-\tfrac{|\varepsilon|}2`$, while $`\Phi_V(\varepsilon e_3)=+\tfrac{|\varepsilon|}4`$ (strict saddle; $`e_1,e_2,e_5`$ are locally flat). At $`\varepsilon=\tfrac1{12}`$, $`L(\{1,2,3,5\};\tfrac1{12}(e_1+e_3))=\tfrac{17}{72}<\tfrac14`$, strictly below all four corners $`\tfrac14,\tfrac13,\tfrac27,\tfrac14`$, falsifying `FALSE_W39B_TWO_DEFECT_FOLD`. **PASS / FALSIFIED.**

Step 11 [`OPEN_W39B_DEFECT_NUMBER`]. Verified $`L(\{1,2,4\};\tfrac12e_4)=\tfrac3{10}<\tfrac13`$, defect $`3`$ at $`k=6`$ on $`\{1,2,3,4,7,9\}`$ ($`B=\{2,3,4\}`$) and $`\{2,3,4,5,6,9\}`$ ($`B=\{4,6,9\}`$), and no single half defect below $`1/(k+1)`$ on $`[k]`$ ($`k\le16`$). The floating-point two-defect scan mentioned by Wave 39B is non-replay evidence only and properly labeled as such. **OPEN.**

## 3. Independent Stress Replay & Assurance Summary

`wave41e/reproduce.sh` runs `python3 -OB verify.py` (stdlib + `repo_ref/native/oracle.py` only, AST-clean): (1) pointwise fold on denominator-$`120`$ grid ($`14400`$ pairs) and odd primes $`7,11,13`$; (2) $`k=1,2`$ edge cases, non-dyadic shifts ($`p=7,11,13,15`$), `EX_W39B_QUARTER_CAP`, and exact uniqueness of all $`32`$ half-integer classes on `EX_W31A_HALF_K6`; (3) exact small-$`d`$ measure equality, $`500`$ non-dyadic rational shifts ($`D\in\{7,11,13,15,17,19,23,35,77,\mathrm{lcm}(V)\}`$), $`300`$ irrational-mimicking shifts in $`(\mathbb Q/\mathbb Z)\oplus\mathbb Q\sqrt2\oplus\mathbb Q\sqrt3\oplus\mathbb Q\sqrt5`$, $`50`$ step-by-step prime-box compressions, and non-cyclic counterexamples $`(\mathbb Z/2)^2,(\mathbb Z/3)^2`$; (4) exact Step 9–11 values, top peaks, saddle slopes, and defect-$`3`$ witnesses; (5) merged-graph validation with `query_graph.py --validate --assurance`.

**Transitive assurance (merged temp copy):** `THM_W39B_ONE_DEFECT_FOLD`, `THM_W39B_COLLISION_COUNT_MIN`, and `BARRIER_W39B_ZERO_SCALE_TWO_DEFECT` are all **`AUDITED`** and **`unconditional`** (zero unverified ancestors). `FALSE_W39B_TWO_DEFECT_FOLD` is `FALSIFIED` (`killed_by: ["EX_W39B_TWO_DEFECT_SADDLE"]`). `OPEN_W39B_DEFECT_NUMBER` remains `OPEN` (`wave_local`, parent `OPEN_W31A_HALF_RANGE`). Objects `OBJ_W39B_FOLDED_RUNNER` and `OBJ_W39B_COLLISION_COUNT` are promoted to **`audited`**.
