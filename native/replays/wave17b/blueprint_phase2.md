# Wave 17B Phase 2 | Does `Σ±₃ > 2/5` + `Π₂ = o(n)` Force Near-Cubic Energy?

## Verdict (Mixed Path A Breakthrough + Exact Moment Barrier)
Step 01 [uses THM_W17B_SIGNED_SURPLUS, THM_W17B_MESOSCOPIC_SHELL]. **Path A breakthrough on the short-interval regime (`THM_W17B_SHIFTED_ENERGY`):** whenever `(1−o(1))n` speeds lie in a short interval `[M, M+M/(4Kn)]` of polynomial diameter `≤n^C` (in particular any `V=M+A` with `A⊂[1,n^C], M>4Kn^{C+1}`, where `Π₂=0`), `p_{1000n/1003}(V)=o(1)` forces **`E(V) ≥ n^{7/3−o(1)}`**, breaking the `n^{2+o(1)}` quadratic barrier by a full **`n^{1/3−o(1)}`** power (and squeezing any `E=n^{3−γ}` set into `n^{γ/2−o(1)} ≤ H₁ ≤ n^{1−γ+o(1)}`).
Step 02 [uses OBJ_W17B_SIGNED_SURPLUS]. **Pure moment barrier (`BARRIER_W17B_MOMENT_LP`):** the distributional constraints `E[X]=x, E[(X)_2]≤x²` do NOT forbid `E[C₅(X)]>x³+2/5`; arithmetic structure of `b·v=0` is mandatory. For wide-range sets without `b₁+b₂+b₃=0`, unsigned `T₃(V,2H₁)≥cn²H₁/log n` alone permits `E=n^{2+o(1)}` (`EX_W15A_QUADRATIC`, `EX_W17B_RAND_QUAD`).

## 1. Exact Moment-LP Barrier | `BARRIER_W17B_MOMENT_LP`
Step 03 [uses 02]. Fix `c=1003/1000`, `μ=2c`, `z=1/3`, `x=μ−z=2509/1500` (`x²=6295081/2250000`, `x³=15794358229/3375000000`), `C₅(k)=k(k−1)min(5,(k−2)_+)`.
Step 04 [uses 03]. Solve the 3-point system `∑p_i=1, ∑kp_i=x, ∑k(k−1)p_i=x²` on `{1,2,7}` and `{0,1,4}` (exact `Fraction` in `verify_phase2.py`):
- On `{1,2,7}`: all three probabilities are strictly positive (`p₀=0`) and `E[C₅]=22876567/2250000 > 10 > x³+2/5`.
- On `{0,1,4}`: `p₄=x²/12`, `p₁=x−4p₄`, `p₀=1−p₁−p₄>0` gives `E[C₅]=24p₄=2x² > 559/100 > x³+2/5`.
Step 05 [uses 04]. Hence `E[X]=x` and `E[(X)_2]≤x²` (the sole global moment constraints from `Π₂=o(n)`) cannot refute `Σ±₃>2/5` or even `P(X=0)=0`. Any proof pushing `E(V)≫n²` must use the arithmetic of `b·v=0`.

## 2. Short-Interval Power-Saving Theorem | `THM_W17B_SHIFTED_ENERGY`
Step 06 [uses THM_W17B_SIGNED_SURPLUS]. **Hypothesis.** Fix `C≥1` and `K=10^9`. Let `V` be `n` distinct positive integers with `p_{1000n/1003}(V)=o(1)` (large `n`). Suppose `V₀ := V ∩ [M, M+M/(4Kn)]` has size `n₀=|V₀|=(1−o(1))n` and diameter `max V₀ − min V₀ ≤ n^C` (for some real `M>0`). Write `A := {v−min V₀+1 : v∈V₀} ⊆ [1, n^C+1]`.
Step 07 [uses 06]. **Reduction to `V₀`.** Removing `n−n₀=o(n)` speeds adds at most `2·(1003/(1000n))(n−n₀)=o(1)` hit measure. Since `n₀≤n`, `1003/(1000n)≤1003/(1000n₀)`, hence `p_{1000n₀/1003}(V₀) ≤ p_{1000n/1003}(V₀) = o(1)`.
Step 08 [uses 06,07]. **Automatic `Π₂(V₀)=0` and `b₁+b₂+b₃=0`.** For distinct `v,u∈V₀`, `gcd(v,u)≤|v−u|≤M/(4Kn)`, so `H(v,u)=max(v,u)/gcd(v,u)≥4Kn>Kn`. Thus `Π₂(V₀)=0` and `U=V₀`. For any triple `v=(v₁,v₂,v₃)∈V₀³` and nonzero `b∈ℤ³` with `‖b‖_∞≤Kn` and `b·v=0`, writing `v_i=M+δ_i` (`0≤δ_i≤M/(4Kn)`) gives `|b₁+b₂+b₃|M = |−(b₁δ₁+b₂δ₂+b₃δ₃)| ≤ 3Kn·M/(4Kn) = (3/4)M < M`. Hence `b₁+b₂+b₃=0` and `b₁a₁+b₂a₂+b₃a₃=0` (where `a_i=v_i−min V₀+1∈A`).
Step 09 [uses 08]. **Ratio-height equivalence.** All pairwise `H>Kn` implies any nonzero `b` with `‖b‖_∞≤Kn, b·v=0` has all three entries nonzero. Put `g=gcd(|a₁−a₃|,|a₂−a₃|)≥1`, `u₁=(a₁−a₃)/g`, `u₂=(a₂−a₃)/g` (`gcd(u₁,u₂)=1`, `u₁,u₂≠0`). Then `b₁u₁+b₂u₂=0` forces `u₂|b₁` and `u₁|b₂`, so `H(a₁−a₃,a₂−a₃)=max(|u₁|,|u₂|)≤λ`. Conversely `(u₂,−u₁,u₁−u₂)` gives `λ≤2H(a₁−a₃,a₂−a₃)`.
Step 10 [uses 07–09, THM_W17B_SIGNED_SURPLUS, W15A P2 Steps 29–30]. **Dyadic triple count.** Apply `THM_W17B_SIGNED_SURPLUS` to `V₀` (note `n₀=(1−o(1))n`, relabel `n₀` as `n`): `∑_{1≤λ≤Kn} s_{vuw} > 2/5`. Partition `[1,⌊Kn⌋]` into `L=⌊log₂(Kn)⌋+1` dyadic shells `[H₁,2H₁)`. Some `H₁=2^j≤Kn` carries `∑_{λ∈[H₁,2H₁)} s_{vuw} ≥ 2/(5L)`. By W15A P2 Steps 29–30, there exists an absolute `C_K>0` with `s_{vuw} ≤ C_K/(n²λ) ≤ C_K/(n²H₁)` on `1≤λ≤Kn` (`8d²/λ` for `λ≤n/10`, and `b_vb_ub_w+O_K(n^{−3})≤C_K/(n²λ)` for `n/10<λ≤Kn`). Hence for `c₁=1/(5C_K)` and large `n` (`L≤2 log n`),
`T(A,2H₁) := #{(a₁,a₂,a₃)∈A³ dist : H(a₁−a₃,a₂−a₃)<2H₁} ≥ c₁ n² H₁ / log n`.
Step 11 [uses 10, W15A P2 Step 13]. **Lower bound 1 (Step 13 Cauchy-Schwarz).** For each triple in `T(A,2H₁)`, `(p,q)=((a₁−a₃)/g,(a₂−a₃)/g)` satisfies `1≤|p|,|q|<2H₁, p≠q` (`<16H₁²` pairs) and `qa₁−pa₂+(p−q)a₃=0` with all coefficients nonzero. By W15A P2 Step 13 each `(p,q)` has `≤√(nE(A))` solutions. Thus `c₁ n² H₁/log n ≤ 16 H₁² √(nE(A))`, so
`H₁ ≥ c₁ n^{3/2} / (16 (log n) E(A)^{1/2})`.  **(1)**
Step 12 [uses 10]. **Bucketing by `(g,r,j)`.** For `g≥1`, `0≤r<g`, `j∈ℤ`, define
`B_{g,r,j} := {a∈A : a≡r (mod g), 4H₁gj ≤ a < 4H₁g(j+2)}`.
Every triple in `T(A,2H₁)` with `g=gcd(|a₁−a₃|,|a₂−a₃|)` satisfies `a₁≡a₂≡a₃ (mod g)` and `max(a₁,a₂,a₃)−min(a₁,a₂,a₃)<4H₁g`, so taking `j=⌊min(a₁,a₂,a₃)/(4H₁g)⌋` puts all three in `B_{g,r,j}`. Let `ℬ={B_{g,r,j} : |B_{g,r,j}|≥3}`, `S_k := ∑_{B∈ℬ} |B|^k`, and `τ_max := max_{1≤m≤n^C+1} τ(m) = n^{o(1)}`.
Step 13 [uses 12]. **Moment bounds on `ℬ`.**
- `S₃ ≥ T(A,2H₁) ≥ c₁ n² H₁ / log n`.
- `S₂`: since `|B|≥3 ⇒ |B|²≤(3/2)|B|(|B|−1)`, charge each ordered distinct pair `(x,y)∈A²` to containing buckets. Then `g||x−y|∈[1,n^C]` (`≤τ_max` choices), `r=x mod g` (unique), and `x/(4H₁g)−2<j≤x/(4H₁g)` (`2` choices). Thus `S₂ ≤ 3 τ_max n²`.
- `S₄`: each `B_{g,r,j}` lies in an AP of step `g` and `8H₁` consecutive terms, so `|B+B| < 16H₁`. By Cauchy-Schwarz, `|B|⁴ ≤ |B+B| E(B) ≤ 16H₁ E(B)`. In `E(B)`, trivial quadruples (`x₁=x₃` or `x₁=x₄`) give `≤2|B|²`; each nontrivial quadruple `(x₁,x₂,x₃,x₄)∈A⁴` (`x₁+x₂=x₃+x₄, x₁≠x₃,x₁≠x₄`) lies in `≤2τ_max` buckets (since `g||x₁−x₃|∈[1,n^C]`, `r=x₁ mod g`, `2` choices of `j`). Thus `S₄ ≤ 16H₁(2τ_max E(A)+2S₂) ≤ 32 H₁ τ_max (E(A)+3n²)`.
Step 14 [uses 12,13]. **Lower bound 2 (Bucket Cauchy-Schwarz).** From `S₃² ≤ S₂ S₄`:
`(c₁² n⁴ H₁²)/(log n)² ≤ 96 τ_max² n² H₁ (E(A)+3n²)`, hence
`E(A) + 3n² ≥ c₁² n² H₁ / (96 (log n)² τ_max²)`.  **(2)**
Step 15 [uses 11,14]. **Synthesis (`E ≥ n^{7/3−o(1)}` + shell sandwich).** Substituting **(1)** into **(2)** gives
`E(A) + 3n² ≥ c₁³ n^{7/2} / (1536 (log n)³ τ_max² E(A)^{1/2})`.
If `E(A)≤3n²`, LHS `≤6n²` while RHS `≫n^{5/2−o(1)}`, contradiction for large `n`. Thus `2E(A)>E(A)+3n²`, forcing
**`E(V) ≥ E(A) ≥ (c₁³/(3072 (log n)³ τ_max²))^{2/3} n^{7/3} = n^{7/3−o(1)}`**. `□`
In particular, if `E(A)=n^{3−γ}` (`0<γ≤2/3`), then **(1)–(2)** squeeze `H₁` into **`n^{γ/2−o(1)} ≤ H₁ ≤ n^{1−γ+o(1)}`**. If `H₁≥n^{1−ε}`, **(2)** gives `E(A)≥n^{3−ε−o(1)}`. This holds verbatim for `R` Vandermonde-separated short-interval blocks (add block index `j` to `B_{j,g,r,t}`) and kills `M+EX_W15A_QUADRATIC`, `M+{i²}`, and `M+Sidon` unconditionally (plus any `Σ±₃>2/5` set in the short-interval regime, even without `p=o(1)`).

## 3. Screening Summary & Exact Residual Gap (`OPEN_W17B_GENERAL_ENERGY`)
Step 16 [uses 01,05,15]. Empirical screen (`E[C₅(θ+bα)]−x³` for `V=M+B`, 40k–100k samples, diagnostic only): `AP [1..160]` (`+0.70`), `rand[1..2n]` (`+0.17`), `rand[1..4n]` (`+0.00`), `primes(80)` (`+0.14`), `{0,1}^7 base 3` (`+0.15`), `{0,1,2}^5 base 4` (`+0.01`), `mult_table 20×20` (`−0.22`), `Sidon+10⁴Sidon` (`−0.02`), `cubes` (`−0.05`). Only dense `E=Θ(n³)` sets exceeded `+2/5`.
Step 17 [uses 15,16]. **Remaining open target (`OPEN_W17B_GENERAL_ENERGY`):** (i) short-interval regime: upgrade `n^{7/3−o(1)}` to `n^{3−o(1)}` (closing BSG/Freiman for all `V₀⊂[M,M+M/(4Kn)]`); (ii) wide-range regime: exploit **signed** cancellation in `Σ±₃>2/5` beyond unsigned `T₃(V,2H₁)` (which alone allows `E=n^{2+o(1)}` on `EX_W15A_QUADRATIC` and `EX_W17B_RAND_QUAD`).
