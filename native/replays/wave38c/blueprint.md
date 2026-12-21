# Wave 38C Adversarial Audit — Five `DRAFT_MAIN_REPO` Input Cards

Pinned base: `manthedan/lonely-runner` @ `2f5b80e11d036dc9e946b8d60220c715ace3fde2` (read-only clone).  
Scope: audit the final five `DRAFT_MAIN_REPO` ancestor cards of `THM_CLOCK_REMOVAL`, `THM_DIFFUSE_PACKETS`, and `THM_SPARSE_MEDIAN` (`INPUT_AFFINE_AVERAGES`, `THM_COLOR_RECORD_INPUT`, `THM_PRIME_COLOR_INPUT`, `THM_PROGRESSION_PARTS_INPUT`, `THM_SLOPE_MOMENTS_INPUT`).  
Note on base snapshot: in `2f5b80e1`, `INPUT_AFFINE_COLORS`, `INPUT_AFFINE_WITNESS`, and `INPUT_CLUSTER_RIGIDITY` remain `DRAFT_MAIN_REPO` in `native/claims.jsonl`. This wave audits only the five requested cards and does not alter other cards.

## Scorecard

| Card ID | Verdict | Legacy Sources Audited | Direct Consumer(s) | Legacy Scripts (`python3 -IB`) |
| --- | --- | --- | --- | --- |
| `INPUT_AFFINE_AVERAGES` | `AUDITED` | `averaged-shifts/README.md`, `maximal.md`, `application.md`, `reduction.md`, `flows.md` | `THM_AFFINE_SCALE_CUT` | `check_averages.py` (PASS) |
| `THM_COLOR_RECORD_INPUT` | `AUDITED` | `relative-colors/README.md`, `colored-factors/merge.md`, `dilation-events/record.md` | `THM_ALL_COLORS` | `check_factors.py`, `check_records.py` (PASS) |
| `THM_PRIME_COLOR_INPUT` | `AUDITED` | `prime-colors/README.md`, `frames.md`, `matchings.md`, `row.md`, `plane-colors/limits.md`, `cancellation.md` | `THM_ALL_COLORS` | `prime-colors/check.py`, `plane-colors/check_*.py` (PASS) |
| `THM_PROGRESSION_PARTS_INPUT` | `AUDITED` | `progressions/README.md`, `bases.md` | `THM_SPARSE_MEDIAN` | `progressions/check.py` (PASS) |
| `THM_SLOPE_MOMENTS_INPUT` | `AUDITED` | `slope-colors/README.md`, `centers.md`, `pairs.md` | `THM_ALL_COLORS` | `check_centers.py`, `check_tuples.py` (PASS) |

All 10 companion legacy Python verification scripts pass with exit code `0` under `python3 -IB`.

## Per-Card Verification

**Step 1 [`INPUT_AFFINE_AVERAGES` -> `AUDITED`].**
Uses `archive/legacy/averaged-shifts/README.md` Theorem A, `maximal.md` §1, `application.md` §3, `reduction.md` §§1–4, and `flows.md` §§1–3.
- Hypotheses match `colored-factors/README.md` §1: for horizontal dimension $`d=1`$ with any fixed number $`r\ge 0`$ of offsets, absence of nonzero bounded scaled relations $`aBj+h^\top k=0`$ ($`|Bj|+|k|=O(1)`$) is necessary and sufficient on every restriction once factors are noncomparable.
- `flows.md` §§2–3: nonzero horizontal shear $`\lambda\ne 0`$ acts as an elementary unipotent in $`\mathrm{SL}_2(\mathbb R)`$ ($`D=d+1\ge 2`$), killing the factor by contraction and ruling out nonzero eigenfrequencies by diagonal rescaling. For $`\lambda=0`$, $`\ker(\xi)\cap\mathbb Z^r`$ is saturated; the remaining $`s_0`$ coordinates have $`\mathbb Q`$-independent entries $`\xi_*`$. Taking degree $`0`$ and degree $`1`$ in $`\log z_0`$ of $`d\chi(\log l)\equiv 0`$ kills $`E^{s_0}`$ and $`[E^{s_0},\operatorname{Lie}(U_{\mathrm{ret}})]`$, and $`d\chi`$ vanishes on $`[E^{s_0},\operatorname{Lie}(I)]\subseteq[\operatorname{Lie}(L),\operatorname{Lie}(L)]`$, covering all monomials with $`\ge 2`$ omitted variables (since replacing an omitted variable by $`e`$ preserves total polynomial degree $`b`$).
- `reduction.md` §§2–4: for active lines, moving-frame bounds force $`|(\lambda_{i,N}x+\xi_{i,N}k)/R_N|\le C/s`$, whose Haar probability vanishes as $`s\to\infty`$ (empty if $`\lambda_i=0`$, absolutely continuous if $`\lambda_i\ne 0`$). Symmetric-difference overlap gives

```math
\|P_NF_N-P_NA_{T,N}F_N\|_2
  \le \frac{2T}{(a_1-a_0)R_N}\,\|F_N\|_2 \longrightarrow 0.
```

- `maximal.md` §1: $`\sigma_N=\max_i N(|a_i|+|h_i|)\to\infty`$ because $`a_i`$ takes a nonzero integer value on a shrinking basis vector. For $`H\ge AT/\sigma_N`$, the split $`|U_HF_N-U_HD_N|\le 2\|F_N\|_\infty/A+U_H|U_{T/\sigma_N}F_N-D_N|`$ combines with the period-independent Hardy–Littlewood $`L^2`$ bound (and $`\le 2\|g\|_1`$ for $`H>N!`$). Truncation to the unit disk or $`[0,1]`$ is $`1`$-Lipschitz. On $`l=\sigma_N H\in[0,AT]`$, uniform equicontinuity on compacta holds independently of colors since shears preserve original indices.
- `application.md` §3: greedy offset elimination preserves absence of nonzero bounded scaled relations (a relation $`gj+h^\top l=0`$ yields $`sH=gj'+h'^\top l'`$ at its largest nonzero $`l_{i_0}`$). Two groups with steps $`g,g'`$ have $`\operatorname{lcm}(g,g')\mid ss'(v_1-v_2)`$ on an overlap interval of length $`\le 2C_0^2 N\min(g,g')`$, giving $`\le 1+2C_0^2 N\gcd(g,g')/\max(g,g')=o_{C_0}(N)`$.
- Interface (`THM_AFFINE_SCALE_CUT` Steps 3, 7): exact match; `INPUT_AFFINE_AVERAGES` keeps `depends_on: ["INPUT_AFFINE_COLORS"]`. Transitive unconditional status of `THM_CLOCK_REMOVAL` / `THM_DIFFUSE_PACKETS` requires the Wave 38B audit of `INPUT_AFFINE_COLORS` (and `INPUT_AFFINE_WITNESS`, `INPUT_CLUSTER_RIGIDITY`) to be merged into `main`.

**Step 2 [`THM_COLOR_RECORD_INPUT` -> `AUDITED`].**
Uses `archive/legacy/relative-colors/README.md` §§1–2, `colored-factors/merge.md` §§2–5, and `dilation-events/record.md` §§1–6.
- `merge.md` §2: omitted dyadic intervals have $`<2^{j/2}`$ primes and reciprocal sum $`<2^{-j/2}`$ (summable); each retained interval has reciprocal sum $`\le 1`$, yielding disjoint blocks in $`[2,3]`$. Choosing $`k_j=\lfloor n_j/2\rfloor`$ ensures $`k_j/n_j\ge 1/3`$ for $`n_j\ge 3`$, so $`\sum_{p\mid q,p\in B_e}1/p\ge 1/3`$. Moreover $`\log P=O(J2^J)=o(2^{n_J}/(n_J+1))=o(|\mathcal Q|)`$.
- `merge.md` §3: $`qCc=\Gamma^{-1}(qj,n,qk)`$ is primitive because $`(j,n,k)`$ is primitive and $`(n,q)=1`$. For distinct $`q,q'\in\mathcal Q`$, some prime $`p'\mid q'`$ satisfies $`p'\mid(P/q)`$, so $`qCc=\pm q'C'c'`$ contradicts $`(j_1,P/q)=1`$.
- `merge.md` §4: for each nontarget position, $`p\mid n`$ exchanges with $`\lceil n_{j_0}/2\rceil\gg\sqrt R`$ unused primes $`p'\in I_{j_0}`$, multiplying the vertical coordinate by $`p'/p\in(1/2,2)`$; the ordinary record determines list lengths, so $`H(D'\mid\mathcal Z)\ll_\epsilon 1+\log P+|\mathcal Q|/\sqrt R`$.
- `record.md` §§2–6: by CRT orthogonality of $`1/p-1_{p\mid m}`$ (for $`p\le N`$, $`p_1p_2\mid N!\mid vN!`$), Bessel's inequality gives

```math
\sum_{p\le N} p\,d_{p,N}^2 \le \frac{|W|}{N} \le 1,
  \qquad
\sum_{p\mid q} 2K d_p \le 2K\Big(\sum_{p\mid q}\frac1p\Big)^{1/2}
\Big(\sum_{p\ge R} p d_p^2\Big)^{1/2}.
```

- Decoding assigns each hit with $`(n,q)>1`$ uniquely to the least prime $`p\mid\gcd(n,q)`$. For fixed $`x=N(vbt-m)`$, $`\{p:px\in I_v\}`$ is an interval regardless of the sign of $`x`$, and its intersection with the initial segment $`(\forall p'<p,\ p'\nmid\gcd(b,m))`$ remains an interval. The number of $`b=q/p`$ for fixed $`j`$ is $`|\mathcal Q|\cdot k_j/(n_j-k_j+1)<|\mathcal Q|`$, giving $`H(D)\ll_F|\mathcal Q|(\log R)/R`$. Lost-hit cost on $`E_q`$ is $`\le C_F c_q e^{-L/3}`$ with $`C_F=4\sum K_i`$ independent of $`L`$; sending $`R\to\infty`$, $`\epsilon\downarrow 0`$, then $`L\to\infty`$ in that order yields exact cancellation. Independent thinning with $`0<z_i<1`$ yields the PGF $`\prod_i z_i^{X_i}`$, uniquely determining all joint coefficients; mesh rounding costs $`\le 2\delta`$.
- Interface (`THM_ALL_COLORS` Steps 4, 10, 11): exact match.

**Step 3 [`THM_PRIME_COLOR_INPUT` -> `AUDITED`].**
Uses `archive/legacy/prime-colors/README.md` §1, `frames.md` §§1–4, `matchings.md` §§1–3, `row.md` §§1–3, and `plane-colors/limits.md` §§1–2, `cancellation.md` §§1–4.
- `frames.md` §2: with $`b=b_{N,p}`$, $`v^\circ=v_N/b`$, $`t'=pt+a/b`$, $`n'=pn-av^\circ(j,k)`$, and $`m\mid a`$, vertical errors satisfy $`N(v_Nt'+n')=pN(v_Nt+n)`$ and $`n\equiv p^{-1}n'\bmod m`$. Discarding $`v^\circ(j,k)\equiv 0\bmod p`$ costs $`O_s(1/p)`$ in both $`r=0`$ and $`r=1`$ ($`k=1`$).
- `frames.md` §§3–4: with $`L=P^{1/D}`$, $`\det(LJ_P^{-1})=1`$, edges for distinct $`a\bmod p`$ are disjoint (sharing a vertex implies $`v^\circ\equiv 0\bmod p`$), and the congruence probability on a fixed $`C`$ with $`\det U_0=p`$ is exact:

```math
\frac{p-1}{p^D-1}\,p^{-r},
  \qquad
  \frac{1}{M_0}\cdot\frac{P}{p}\cdot\frac{p-1}{p^D-1}\,p^{-r}
  = O(L^{-Dn_0}\log P).
```

- `matchings.md` §§2–3: symmetric subset matrix $`A_H(S,S\triangle e)=w_e/(P\rho_e)`$ on $`l=\lceil 2an^{1-1/a}\rceil`$ subsets satisfies $`\rho_e\ge\rho/2\asymp_a 1/n`$, $`\|A_H\|\ll_a 1`$, and exact quadratic form $`u_x^T A_H u_x = F_H(x)`$ for $`x\in\{\pm 1\}^n`$. Trace method at $`b=\lceil\log(2M)\rceil`$ gives $`O(P^{-1/(2a)}\log P)\to 0`$.
- `row.md` §2: nonproportionality provides $`y_j\in\mathbb F_l^{n_0}`$ with $`y_j v_{j+1}=0`$, $`y_j v_1=1`$ for large primes $`l\asymp L`$. Iterated Cauchy–Schwarz gives $`\mathbb E[|B|^{2^b}\mid\mathcal Z]\le\binom{2^b}{2}/l`$, hence $`\mathbb E[|B|\mid\mathcal Z]\ll_s L^{-1/2^b}`$, absorbing $`O(\log P)`$.
- Interface (`THM_ALL_COLORS` Steps 5, 8, 9): exact match for $`(d\ge 2, r=0, k=0)`$ and $`(d\ge 1, r=1, k=1)`$, including Vandermonde/dehomogenization interpolation of coefficient observations.

**Step 4 [`THM_PROGRESSION_PARTS_INPUT` -> `AUDITED`].**
Uses `archive/legacy/progressions/README.md` Theorem 1 and proof §§1–4, and `bases.md` §1.
- Partition (`README.md` §1): let $`c_j=\lim c_j(N)\uparrow\sigma`$, and set $`U_j=\bigcup_{l=1}^j\bigcup\mathcal F_{l,N}`$ (at most $`M_j=\binom{j+1}{2}`$ GAPs of rank $`\le j`$, volume $`\le jN`$). Since $`\limsup|V_N\cap U_j|/N\le c_{M_j}\le\sigma`$, diagonal selection $`j_N\to\infty`$ gives $`|V_N\cap U_{j_N}|/N\to\sigma`$, yielding a tight part and a remainder $`R`$. If $`E_+(R)\ge cN^3`$, then $`|R|\ge c^{1/3}N`$ and BSG+Freiman extract $`\delta_c N`$ labels in one GAP $`Q_N`$, pushing $`c_J>\sigma`$, contradiction.
- Merged presentations (`bases.md` §1): absorbing a bounded relation $`(b,k)`$ with $`k\ne 0`$ replaces $`B`$ by $`B'=B+\mathbb Z(b/l)`$ with $`[B':B]\mid l`$; for $`k=0`$, projecting to $`b^\perp`$ requires $`d\ge 2`$ and $`|b|\gg 1`$ (volume bound). The greedy short-basis lemma gives basis norm $`\le C_d\delta`$ with $`C_d=\sqrt{1+(d-1)/4}\le (d+1)/2`$. Comparability is an equivalence relation; merging sums transported lattices inside a bounded-denominator enlargement.
- Accounting (`README.md` §§2–4): signed count $`F_i`$ has mean $`4\rho_i`$, so $`1\le M_R+\frac12\sum_{d_i\ge 2}F_i+\eta`$. Weak/strict (C) plus scale-mass when $`\sigma_1=\sigma_2=0`$ give $`M_R-r>1-\rho`$. Setting $`\alpha=(M_R-r-1+\rho)/4>0`$ and dropping $`\omega_v\le 1/2+\alpha`$ costs $`\le 2\alpha N`$, leaving $`\sum_{v\in W_N}(2\omega_v-1)\ge N-|V|+\alpha N`$, hence $`|W_N|\ge\alpha N`$, contradicting tightness when $`P_{\mathrm{tight}}`$ almost covers under (G).
- Interface (`THM_SPARSE_MEDIAN` Steps 3, 4, 5): exact match (rank-1 restriction works verbatim without BSG; slab volume bound forces $`|a|/B=O(1)`$ and $`|(h\cdot k)/B|=O(1)`$ on every positive-density layer with bounded $`v/B`$).

**Step 5 [`THM_SLOPE_MOMENTS_INPUT` -> `AUDITED`].**
Uses `archive/legacy/slope-colors/README.md` §1 Theorem 1 and §2, `centers.md` §§1–3, and `pairs.md` §§1–4.
- `centers.md` §§1–2: CRT orthogonality of $`1/p-1_{p\mid n}`$ bounds $`\sum\Delta_{i,v,p}/p\le\sqrt H`$; solving $`pn\equiv j\pmod{Tv}`$ gives exact preimage count $`p1_{p\mid j}`$, yielding $`\|B-L\|_1\le 2K/\sqrt H`$. For dyadic $`Q\le p<2Q`$, integrality gives $`\|A_Q\|_{4/3}\le(\mathbb E A_Q^2)^{3/4}\ll_K Q^{-3/4}`$, paired with $`L^4`$ martingale bound $`O_F(Q^{1/2})`$ to give summable $`O_{F,K}(Q^{-1/4})`$.
- `pairs.md` §§3–4: for target pair $`(v,w)`$, numerators $`(n,l)`$, $`g=\gcd(v,w)`$, $`d=|vl-wn|/g>0`$, and $`b=\nu_p(g)\le e(p)`$, averaging over $`0\le u<p^b`$ and summing over $`0\le j<p`$ yields preimage multiplicity identically $`1_{p\mid d}`$ in all three cases ($`b=0,p\nmid vw`$; $`b=0,p\mid v,p\nmid w`$; $`b\ge 1`$), and $`b\le e(p)`$ guarantees $`F(pt)=F(t')`$. For dyadic $`Q\le p<2Q`$ capped by $`A_p\le B`$, $`\|\min(B^2,(A_Q)_2)\|_{6/5}\le B^{1/3}(\mathbb E(A_Q)_2)^{5/6}\ll_{B,K} Q^{-5/3}`$, paired with $`L^6`$ martingale bound $`O_F(Q^{1/2})`$ and factor $`Q`$ to give summable $`O_{B,K,F}(Q^{-1/6})`$.
- `slope-colors/README.md` §2: phase $`u=\log|N(vt-n)|-\log v\bmod 1`$ is independent of $`v`$ at shared centers. For $`|N(vt-n)|\ge\epsilon`$, each phase arc cuts $`I_{i,v}`$ into $`O_{K,\epsilon}(1)`$ subintervals; Lebesgue density on $`[-K,K]`$ is bounded by $`C_K=2K/(1-e^{-1})`$. With $`\epsilon=1/H`$, cutoff loss is $`\le 4/H`$ and distinct-center same-arc mass is $`\le 2KC_K/H+o(1)`$, so $`S_H\to L`$ in $`L^1`$, proving measurability in countably many outside counts.
- `centers.md` §3: radial Gram identity $`\langle U_jf_{1,N},U_kf_{2,N}\rangle=\mathbb E L_{j,k}`$ holds by $`ga\in\widehat{\mathbb Z}`$ measure $`g=\gcd(jv,kw)`$.
- Interface (`THM_ALL_COLORS` Step 12): exact match.

## Exact Replay Summary

`verify.py` (stdlib + `native/oracle.py`, zero `assert`s, zero binary floats) independently verifies all finite identities above: shift-average overlap and large-$`H`$ splitting bounds, group-overlap bounds, omitted-variable bracket surjectivity, dyadic multiplier bounds, primitivity and distinctness of dilated target lines, CRT orthogonality and Bessel bounds, least-prime decoding bijection and interval preservation, thinning PGF identities, prime-shift frame identity and exact $`\frac{p-1}{p^D-1}p^{-r}`$ enumeration, subset-matching quadratic forms, Cauchy–Schwarz shift distinctness, greedy short-basis bounds, progression accounting inequalities, exact preimage multiplicity $`1_{p\mid d}`$ in all three cases, Hölder exponent arithmetic, log-phase density bounds, radial Gram identity, and exact `claims.jsonl` interface checks.
