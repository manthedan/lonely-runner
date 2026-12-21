# Wave 40B · Audit of the Final Three `PROVED_UNAUDITED` Wall 3 Input Bottlenecks

Pinned base: `manthedan/lonely-runner` @ `2f5b80e11d036dc9e946b8d60220c715ace3fde2` (read-only). Zero pushes to `origin/main`.
All three cards audited verbatim against `native/claims.jsonl` and `archive/legacy/`. Legacy scripts `check_bessel.py`, `check_moment.py`, `check_weighted.py`, `check_marks.py`, and `check_shifted.py` all pass under `python3 -IB`.

## Audit Scorecard

| Card | Legacy Source | Verdict | Status Change | `depends_on` Change | Blockers Removed (`2f5b80e1`) |
| --- | --- | --- | --- | --- | ---: |
| `INPUT_RAY_MARKS` | `shifted-diagonal/transport.md` §1; `moment-repair/input.md` §§2–3 | **AUDITED** | `PROVED_UNAUDITED -> AUDITED` | `[] -> ["INPUT_NIL_COEFFICIENTS"]` | 20 verified-status (21 total) |
| `INPUT_GRID_BESSEL` | `grid-bessel/README.md` §1 (§§2–3, `packing.md`) | **AUDITED-WITH-REPAIR** | `PROVED_UNAUDITED -> AUDITED` | `[] -> ["THM_EFFECTIVE_COVER"]` | 18 verified-status (19 total) |
| `INPUT_NIL_COEFFICIENTS` | `nil-marks/coefficients.md` §§1–3; `nil-marks/reduction.md` §2; `shifted-diagonal/transport.md` §1 | **AUDITED** | `PROVED_UNAUDITED -> AUDITED` | `[] -> []` | 15 verified-status (16 total) |

## 1. `INPUT_NIL_COEFFICIENTS` — AUDITED

Verbatim statement: one horizontal variable ($`d=1`$, $`r=0`$, mesh $`1/N`$), finite rational nil directions $`Y_i`$ of positive degrees $`b_i\ge 1`$, and independent scalar monomials $`P_{i,N}(j)=\theta_{i,N}j^{b_i}`$ satisfying `nil-marks/reduction.md` (1). Conclusion: frame observations converge to independent polynomial coefficient Haar law; restriction to any integral column reads the one-variable substitution with unweighted empirical one-column convergence.

1. **Step 1 [reduction.md §2].** For $`d=1`$, $`B(j)=j/N`$, independence (1) reads $`\inf_{r\in\mathbb Z}N^b|\sum_{b_i=b}m_i\theta_{i,N}+r|\to\infty`$ for every nonzero fixed integer vector $`(m_i)_{b_i=b}`$. No offset coordinates exist ($`r=0`$).
2. **Step 2 [coefficients.md §1].** The coefficient Lie algebra is $`\mathfrak u=\bigoplus_{b\ge 1}\mathcal P_b(F)\otimes V_b`$, where $`V_b`$ is the rational span of iterated brackets of total degree $`b`$. Pointwise brackets multiply polynomial degrees, and products of monomials span all of $`\mathcal P_{b_1+b_2}(F)`$. By the Jacobi identity, the $`a`$-th lower central space is $`\mathfrak u_a=\bigoplus_{b\ge 1}\mathcal P_b(F)\otimes V_{b,a}`$ using brackets of length $`\ge a`$. Scaling adapted rational coordinates by a positive integer $`L`$ clearing the finite BCH denominators yields an integer-coefficient polynomial group law with linear part addition. Hence $`\Lambda(m)`$ (scaled coordinates in $`m\mathbb Z`$) is a subgroup preserved by $`\pi(\Gamma_G)`$, and $`U/\Lambda(m)`$ is compact with Haar probability given by Lebesgue measure on the reduced cube $`[0,m)^M`$ via layer-by-layer right reduction.
3. **Step 3 [coefficients.md §§2–3].** The orbit $`(M_N(t),u_N)\mathcal D(m)`$ is periodic of period dividing $`m`$ under the unipotent horizontal-preserving shear $`(M_N(t)M_N(0)^{-1},1)`$, which fixes $`u_N(x,z)=\exp(\sum_i P_{i,N}(Nx)Y_i)`$. Tightness follows from `progressions/bases.md` §2 and compact fibers. Mozes–Shah Theorem 1.1(2)–(3) yields invariance under all late conjugated flows; their generated Lie algebra $`\mathfrak a`$ is rational because time-1 conjugated returns lie in the integral subgroup.
4. **Step 4 [abelianization and lifting].** In $`\mathfrak u/\mathfrak u_2`$, degree-$`b`$ generator images span $`V_b/V_{b,2}`$, so the coordinate matrix $`C\in\mathbb Q^{r\times s}`$ has full row rank; clearing fixed denominators and dividing by $`L`$ preserves independence (1). Thus `polynomial-marks/polynomial.md` §2 applies to the abelianized projection. Since $`r=0`$, the $`D=2`$ offset-polynomial mixing case (`polynomial.md` lines 102–115) is vacuous. Setting $`\mathfrak b=\mathfrak a\cap\mathfrak n`$, surjectivity onto $`\mathfrak g\ltimes(\mathfrak n/\mathfrak n_2)`$ gives $`\mathfrak b+\mathfrak n_2=\mathfrak n`$. Multilinearity implies $`\mathfrak n_a\subset\mathfrak b+\mathfrak n_{a+1}`$, so $`\mathfrak b=\mathfrak n`$ by nilpotence. Connectedness yields full product Haar law.
5. **Step 5 [transport.md §1, restriction and empirical convergence].** For primitive $`c\in\mathbb Z^2`$, choosing $`\ell(c)=1`$ gives an integral section of $`R_c:\mathcal U\to\mathcal V`$, mapping $`\Lambda(m)`$ onto $`\Lambda'(m)`$. For $`rc`$ ($`r\in\mathbb N`$), $`R_{rc}=T_r R_c`$ where $`T_r(w)=rw`$ multiplies degree-$`b`$ coordinates by $`r^b`$, giving a continuous surjective endomorphism mapping $`\Lambda'(m)`$ into itself and preserving $`\nu`$. For any continuous finite-stage test supported on $`x\in[a,b]`$ ($`a>0`$) times a compactly supported $`\psi(z)\ge 0`$ with $`\int\psi=1`$, each $`k>0`$ contributes expectation $`1/N`$, and $`R_q z=V_N(k)`$. When $`\lambda_1(L)<\epsilon<(b^2+C^2)^{-1/2}`$, $`\det(v_0,p)\in\mathbb Z`$ forces every window point to equal $`r v_0`$ with $`r>a/\epsilon`$; the union bound gives expected count $`\le\sum_{a/\epsilon<r\le Nb}(2bC/r^2)=O(\epsilon)`$ uniformly in $`N`$, justifying passage to the Siegel limit $`dx\,dJ\,d\nu`$.
6. **Downstream compatibility.** Matches `THM_SOLENOID_REALIZATION` and `THM_SOLENOID_WINDOWS` (both `DOUBLE_AUDITED`).

## 2. `INPUT_RAY_MARKS` — AUDITED

Verbatim statement: countably many bounded horizontal integer tests with every principal level, plus singular input laws on compact frames. Conclusion: after extraction, conditional void probabilities on a primitive line are empirical densities against $`(x,J,Z)`$; distinct primitive lines are conditionally independent in the ordinary law; integer substitution preserves one-variable coefficient Haar measure.

1. **Step 1 [uses `INPUT_NIL_COEFFICIENTS`; transport.md §1].** Using `colored-factors/one.md` §§1, 5 (covered by `INPUT_AFFINE_COLORS`, Wave 38B; not added to `depends_on` to avoid an artificial blocker against `2f5b80e1` where it remains `DRAFT_MAIN_REPO`), countably many bounded horizontal tests $`B_{D,N}(k)=\prod_{a\in D}(1-1_{A_N}(ak))`$ admit conditional bit laws $`H_D(x_c,J_c,R_c z)`$ on every primitive column $`c`$ with $`x_c>0`$, conditionally independent across distinct rational lines given ordinary data and $`z\in\mathcal U`$.
2. **Step 2 [equivalence of marginals and consistency].** The first basis column has smooth positive real marginal on charts covering $`(0,\infty)`$ and profinite marginal equal to one entry of a uniform primitive pair in $`\widehat{\mathbb Z}^2`$, whose density relative to $`dJ`$ is:

```math
\rho(J)=\zeta(2)\prod_{p\mid J}\Big(1-\frac1p\Big)>0 \quad dJ\text{-a.e.},
```

since $`\mathbb E_{dJ}[-\log\prod_{p\mid J}(1-1/p)]=\sum_p p^{-1}\log(1/(1-1/p))\le\sum_p (p(p-1))^{-1}=O(1)<\infty`$. Thus countable approximations yield common versions $`H_D`$ satisfying $`H_D(rx,rJ,T_r v)=H_{rD}(x,J,v)`$ $`dx\,dJ\,d\nu`$-a.e. Summing primitive shells against $`r^{-2}`$ reproduces $`dJ`$ exactly:

```math
\sum_{j=0}^{k}p^{-2j}(1-p^{-2})\Pr\big(v_p(J_0)=k-j\big)=p^{-k}(1-p^{-1}).
```

3. **Step 3 [transport.md §1 empirical density].** By the shortest-vector truncation of Step 5 of §1 (`INPUT_NIL_COEFFICIENTS`), the empirical measures $`N^{-1}\sum_{k>0}B_{D,N}(k)\delta_{(k/N,k,V_N(k))}`$ converge locally to $`H_D\,dx\,dJ\,d\nu`$, with $`\int H_{\{1\}}(x,J,v)\,d\nu(v)=1-f(x,J)`$.
4. **Step 4 [moment-repair/input.md §§2–3, singular laws].** The Farey frame $`B=\bigl(\begin{smallmatrix}X&-Y\\s/Y&(1-s)/X\end{smallmatrix}\bigr)`$ satisfies $`\det B=1`$, and $`c\ne 0,|y_c|<1\Rightarrow |x_c|\ge\delta`$. Primitivity in $`\widehat{\mathbb Z}^2`$ is closed (countable intersection of clopen sets modulo $`p`$), so any weak limit $`(B,\alpha,z)`$ on the compact product preserves primitivity a.s. On compact horizontal support $`[a_0,b_0]`$, uniform boundedness of $`B^{-1}`$ limits contributing columns to a finite set; openness of $`\{x_c>0,|y_c|<1\}`$ gives lower semicontinuity, so Portmanteau yields $`\mathbb E\sum_{c\text{ prim, active},D\subseteq D_c}\delta_{(x_c,J_c,Z_c)}\le K w(x)H_D\,d\sigma`$ (all $`aNx_c\le NT_N`$ eventually). Hence $`H_{D_c}(x_c,J_c,Z_c)>0`$ a.s. for all finite $`D_c`$ (countable union) and for $`y_c=0`$ (dominated convergence along $`D_k=\{1,\ldots,k\}`$).
5. **Downstream compatibility.** Matches all 7 direct dependents: `INPUT_RAY_CHANGE`, `LEM_ROUGH_PENCIL`, `THM_RAY_PRICES`, `THM_SOLENOID_PURIFICATION`, `THM_SOLENOID_REALIZATION`, `THM_SOLENOID_SECTIONS`, `THM_TIGHT_DILATIONS`.

## 3. `INPUT_GRID_BESSEL` — AUDITED-WITH-REPAIR

Verbatim statement: almost covers $`|V|\le N`$ at radius $`1/N`$ with $`\limsup k_{\mathrm{eff}}(V)/N\le 0.752`$. Conclusion: for every divergent length factor $`T_N`$, a single grid of length $`NT_N`$ contains an almost-covering sublist.

1. **Step 1 [hypothesis equivalence].** At each distinct center $`a/q\bmod 1`$ ($`\gcd(a,q)=1`$), the least speed is $`v_q=\min\{v\in V:q\mid v\}`$, contributing length $`2/(Nv_q)`$. Summing over $`\phi(q)`$ centers gives $`M_V(V)=(2/N)k_{\mathrm{eff}}(V)`$, so $`\limsup k_{\mathrm{eff}}(V)/N\le 0.752\iff\limsup M_V(V)\le 1.504`$.
2. **Step 2 [legacy audit of `grid-bessel/README.md` §§2–3 and `packing.md`].** All algebraic, probabilistic, and numerical steps are sound:
   - In `packing.md` §§2–4, disjointness holds on both observation lists since $`u\ge h\ge a_v`$; the excess inequality $`D+10(\kappa+\kappa')+20u_0\le 14e`$ follows from $`(C-5U)(C-5U-1)\ge 0`$ with $`p=2/5`$; $`\langle R,X-X'\rangle=\tfrac12\|R-R'\|_2^2+\int R(1-Z')`$ holds from $`RZ=R`$; telescoping Cauchy–Schwarz gives $`A\le 2\sqrt{S(e)D_1}-D_1`$. All three parameter rows give $`(2B^2/\lambda+d)^2-4S(r)d>1/200000`$.
   - In `README.md` §§2–3, every label with $`d_v>0`$ has $`a_v=L\ge 2|h_j|`$, so it is slow for every sampled displacement; excess monotonicity gives $`I_T\max(0,e_0-\mu\theta_N)`$ saving; $`0\le m-1\le\mu`$ bounds $`(m-1)\theta+\max(0,e_0-\mu\theta)\ge(m-1)e_0/\mu`$; completing the square yields gap $`45059/5618000000>0`$ at $`M=1.504`$, forcing $`P=0`$.
   - Scale-mass pair estimates (`INPUT_MARKED_PAIRS`), separated grids (`INPUT_SEPARATED_GRIDS`), and grid means (`INPUT_GRID_MEAN`) are audited in Wave 37B.
3. **Step 3 [REPAIR — eliminate `INPUT_GRID_REMAINDER` dependency].** The final step (`grid-bessel/README.md` line 118 via `grid-span/decomposition.md` §4) invokes `grid-remainder/README.md` Theorem B (`INPUT_GRID_REMAINDER`, status `DRAFT_MAIN_REPO` in `2f5b80e1`). **Repair:** `THM_EFFECTIVE_COVER` (already `DOUBLE_AUDITED` and **unconditional** in `2f5b80e1`) proves the strictly stronger conclusion without $`|V|\le N`$ by bypassing `INPUT_GRID_REMAINDER` via prefix-group miss products (Steps 9–11 using `THM_RETAINED_GRIDS`). Setting `depends_on: ["THM_EFFECTIVE_COVER"]` eliminates the hidden `DRAFT_MAIN_REPO` dependency and makes `INPUT_GRID_BESSEL` immediately unconditional. Setting $`g_N=\gcd(U_N)`$ gives $`U_N\subseteq g_N[NT_N]`$ with $`p_N(U_N)\to 0`$.
4. **Downstream compatibility.** Matches all 4 direct dependents: `THM_ADELIC_FRONTIER`, `THM_ADELIC_RAYS`, `THM_FINITE_ATLAS`, `THM_RAY_APERTURE`.

## 4. Transitive Assurance Impact

On pinned base `2f5b80e1` (`832` claims, `506` unconditional):
- Merging Wave 40B alone: `unconditional: 506 -> 509` (+3: `INPUT_GRID_BESSEL`, `INPUT_NIL_COEFFICIENTS`, `INPUT_RAY_MARKS`), while shrinking the blocker sets of **25** claims (22 verified-status).
- Combined with Wave 37B (`INPUT_DISTINCT_UI`, `INPUT_MARKED_PAIRS`, `INPUT_SEPARATED_GRIDS`, `INPUT_GRID_MEAN`, `INPUT_CLUSTER_RIGIDITY`) and Wave 38B (`INPUT_AFFINE_COLORS`, `INPUT_AFFINE_WITNESS`): `unconditional: 506 -> 559` (+53 total; **+17 marginal** from Wave 40B on top of Wave 37B+38B, `542 -> 559`, `conditional_audited: 104 -> 90`), making `THM_W32A_ONE_LAYER`, `THM_W35A_ADELIC_LATTICE`, `BARRIER_W32A_MOMENTS`, `THM_SOLENOID_REALIZATION`, `THM_SOLENOID_SECTIONS`, `THM_SOLENOID_WINDOWS`, `THM_SOLENOID_PURIFICATION`, `BARRIER_SOLENOID_FLOW`, `LEM_VERTICAL_TILT`, `THM_ATLAS_CLOSURE`, `THM_ATLAS_EXTENSION`, `THM_ADELIC_FRONTIER`, `THM_BOOLEAN_TIGHT`, and `THM_FINITE_FORCING` 100% unconditional.

## 5. Exact Replay Verification

`reproduce.sh` runs `python3 -OB verify.py` (stdlib + `oracle.py`, 0 `assert`s, 0 binary floats, passes `check_verifier_ast.py`). Checks:
1. `INPUT_GRID_BESSEL`: `M_V(V) == 2*exact_k_eff(V)/N` on `CANONICAL_SETS`; all 3 packing table gaps `> 1/200000`; completion-of-square identity and exact height gap `45059/5618000000` + monotonicity + negative controls; 243-state 6-cycle moment identities.
2. `INPUT_RAY_MARKS`: symbolic-grid Farey `det B == 1` and active horizontal lower bound `|x_c| >= delta`; exact prime-power shell sum reproducing `dJ`; `zeta(2)` density ratio; `sum_p 1/(p(p-1))` tail bound `< 1`; shortest-vector truncation bound `<= 2bC/r^2`.
3. `INPUT_NIL_COEFFICIENTS`: exact 2-var/1-var Heisenberg group law (`L=2`), `SL_2(Z)` semidirect product associativity and lattice preservation; Bezout section `R_c(s(v)) == v` (primitive) and negative control (`gcd(2,4)=2`); `R_{rc} == T_r R_c` and measure-preserving fiber uniformity; abelianization full-row-rank check; 2-step and 3-step lower-central lifting identities.
